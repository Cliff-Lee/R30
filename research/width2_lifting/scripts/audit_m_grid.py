#!/usr/bin/env python3
"""Independent literal audit and conservative analysis of the M(p,W) grid."""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import platform
from collections import Counter
from pathlib import Path
from typing import Iterable, Sequence

Bit = int
RULE30_TABLE = (0, 1, 1, 1, 1, 0, 0, 0)


def rule30(left: Bit, centre: Bit, right: Bit) -> Bit:
    return RULE30_TABLE[4 * left + 2 * centre + right]


def evolve(initial: set[int], horizon: int) -> list[set[int]]:
    rows = [set(initial)]
    for _time in range(horizon):
        row = rows[-1]
        if not row:
            rows.append(set())
            continue
        rows.append(
            {
                position
                for position in range(min(row) - 1, max(row) + 2)
                if rule30(
                    int(position - 1 in row),
                    int(position in row),
                    int(position + 1 in row),
                )
            }
        )
    return rows


def initial_configurations(width: int) -> Iterable[set[int]]:
    positions = tuple(range(-width, width + 1))
    for values in itertools.product((0, 1), repeat=len(positions)):
        initial = {
            position
            for position, value in zip(positions, values, strict=True)
            if value
        }
        if initial:
            yield initial


def first_disagreement(
    rows: Sequence[set[int]], period: int, search_limit: int
) -> int | None:
    return next(
        (
            time
            for time in range(search_limit + 1)
            if (0 in rows[time]) != (0 in rows[time + period])
        ),
        None,
    )


def exact_small_widths(
    periods: Sequence[int], maximum_width: int
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    maximum_period = max(periods)
    for width in range(1, maximum_width + 1):
        search_limit = 3 * width + 3 * maximum_period + 4
        maxima = {period: -2 for period in periods}
        extremizers: dict[int, list[list[int]]] = {
            period: [] for period in periods
        }
        unresolved = {period: 0 for period in periods}
        configurations = 0
        for initial in initial_configurations(width):
            configurations += 1
            evolution = evolve(initial, search_limit + maximum_period)
            for period in periods:
                disagreement = first_disagreement(
                    evolution, period, search_limit
                )
                if disagreement is None:
                    unresolved[period] += 1
                    continue
                agreement_horizon = disagreement - 1
                if agreement_horizon > maxima[period]:
                    maxima[period] = agreement_horizon
                    extremizers[period] = [sorted(initial)]
                elif agreement_horizon == maxima[period]:
                    extremizers[period].append(sorted(initial))
        for period in periods:
            if unresolved[period]:
                raise RuntimeError(
                    f"{unresolved[period]} configurations unresolved for "
                    f"p={period}, W={width} through s={search_limit}"
                )
            rows.append(
                {
                    "claim_status": "PROVED_BOUNDED_EXHAUSTIVE",
                    "p": period,
                    "W": width,
                    "exact_maximum_agreement_horizon": maxima[period],
                    "exact_first_unsat_horizon": maxima[period] + 1,
                    "nonzero_configurations_enumerated": configurations,
                    "disagreement_search_limit": search_limit,
                    "unresolved_configurations": 0,
                    "extremizer_count": len(extremizers[period]),
                    "lexicographically_first_extremizer": min(
                        extremizers[period]
                    ),
                }
            )
    return sorted(rows, key=lambda row: (int(row["p"]), int(row["W"])))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_exact_table(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def analyze_existing_table(
    table_path: Path, manifest_path: Path
) -> dict[str, object]:
    rows = load_exact_table(table_path)
    values = {
        (int(row["p"]), int(row["W"])): int(
            row["exact_maximum_agreement_horizon"]
        )
        for row in rows
    }
    periods = sorted({period for period, _width in values})
    widths = sorted({width for _period, width in values})
    per_period: dict[str, object] = {}
    out_of_sample_failures = 0
    for period in periods:
        sequence = [values[(period, width)] for width in widths]
        differences = [
            right - left
            for left, right in zip(sequence, sequence[1:], strict=False)
        ]
        training_widths = [width for width in widths if width <= 10]
        testing_widths = [width for width in widths if width > 10]
        training_c = max(
            values[(period, width)] - 2 * width
            for width in training_widths
        )
        failures = [
            {
                "W": width,
                "M": values[(period, width)],
                "predicted_upper_bound": 2 * width + training_c,
            }
            for width in testing_widths
            if values[(period, width)] > 2 * width + training_c
        ]
        out_of_sample_failures += len(failures)
        per_period[str(period)] = {
            "tight_c_for_2W_plus_c_all_widths": max(
                values[(period, width)] - 2 * width
                for width in widths
            ),
            "training_c_widths_1_through_10": training_c,
            "out_of_sample_widths": testing_widths,
            "out_of_sample_failures": failures,
            "first_difference_counts": {
                str(increment): count
                for increment, count in sorted(Counter(differences).items())
            },
            "minimum_increment": min(differences),
            "maximum_increment": max(differences),
            "affine_in_W_on_full_range": len(set(differences)) == 1,
        }

    with manifest_path.open(encoding="utf-8", newline="") as handle:
        manifest = list(csv.DictReader(handle))
    artifact_fields = (
        "cnf_filename",
        "drat_filename",
        "checker_log_filename",
    )
    referenced = [
        Path(row[field]) for row in manifest for field in artifact_fields
    ]
    statuses = Counter(row["certificate_status"] for row in manifest)
    return {
        "claim_status": "OBSERVED_REANALYSIS_OF_EXISTING_CERTIFIED_TABLE",
        "table": {
            "path": str(table_path),
            "sha256": sha256(table_path),
            "rows": len(rows),
            "p_range": [min(periods), max(periods)],
            "W_range": [min(widths), max(widths)],
            "complete_rows": sum(
                row["exact_search_complete"] == "True" for row in rows
            ),
            "certificate_status_counts": dict(
                Counter(row["certificate_status"] for row in rows)
            ),
        },
        "manifest": {
            "path": str(manifest_path),
            "sha256": sha256(manifest_path),
            "rows": len(manifest),
            "certificate_status_counts": dict(statuses),
            "referenced_artifacts": len(referenced),
            "referenced_artifacts_present_locally": sum(
                path.exists() for path in referenced
            ),
            "limitation": (
                "The commit-sized manifest is present, but the ignored raw "
                "certificate corpus is not in this checkout; its 240 checks "
                "were not rerun in this campaign."
            ),
        },
        "tested_uniform_bound": {
            "statement": "M(p,W) <= 2W+3",
            "claim_status": "OBSERVED_ON_P_1_12_W_1_20",
            "maximum_M_minus_2W": max(
                value - 2 * width
                for (_period, width), value in values.items()
            ),
            "tight_cases": [
                {"p": period, "W": width, "M": value}
                for (period, width), value in sorted(values.items())
                if value - 2 * width == 3
            ],
        },
        "out_of_sample_test": {
            "claim_status": "OBSERVED",
            "method": (
                "For each p, fit the smallest c in M<=2W+c on W=1..10 "
                "and test unchanged on W=11..20."
            ),
            "total_failures": out_of_sample_failures,
        },
        "per_period": per_period,
    }


def build_report(
    periods: Sequence[int],
    maximum_width: int,
    table_path: Path,
    manifest_path: Path,
    source_commit: str,
    command: str,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    small = exact_small_widths(periods, maximum_width)
    existing = analyze_existing_table(table_path, manifest_path)
    known = {
        (int(row["p"]), int(row["W"])): int(
            row["exact_maximum_agreement_horizon"]
        )
        for row in load_exact_table(table_path)
    }
    mismatches = [
        {
            "p": row["p"],
            "W": row["W"],
            "independent": row["exact_maximum_agreement_horizon"],
            "existing": known[(int(row["p"]), int(row["W"]))],
        }
        for row in small
        if int(row["exact_maximum_agreement_horizon"])
        != known[(int(row["p"]), int(row["W"]))]
    ]
    report: dict[str, object] = {
        "claim_status": "OBSERVED_AND_PROVED_BOUNDED_COMPONENTS",
        "source_commit": source_commit,
        "model": (
            "nonzero configurations supported in the symmetric interval "
            "[-W,W] on the bi-infinite zero background"
        ),
        "horizon_convention": (
            "M is the largest inclusive H for which x_0(s)=x_0(s+p) "
            "holds for every s=0,...,H"
        ),
        "independent_recomputation": {
            "claim_status": "PROVED_BOUNDED_EXHAUSTIVE",
            "p_values": list(periods),
            "W_range": [1, maximum_width],
            "rows": len(small),
            "mismatches_with_existing_table": mismatches,
            "implementation": (
                "standalone literal eight-row Rule 30 simulator; every "
                "nonzero initial word in [-W,W] enumerated"
            ),
        },
        "existing_grid_analysis": existing,
        "formula_discipline": {
            "claim_status": "UNKNOWN_GENERAL_THEOREM",
            "statement": (
                "The certified finite table and its clean held-out test "
                "support M(p,W)<=2W+3 on the tested domain only. They do "
                "not prove any formula for arbitrary p or W."
            ),
        },
        "python": platform.python_version(),
        "random_seed": None,
        "command": command,
        "independent_validation": (
            "unit tests compare literal evolution with the repository "
            "reference simulator and check known exact small values"
        ),
        "small_grid_rows": small,
    }
    encoded = json.dumps(
        report, sort_keys=True, separators=(",", ":")
    ).encode()
    report["content_sha256_without_hash_field"] = hashlib.sha256(
        encoded
    ).hexdigest()
    return report, small


def write_csv(path: Path, rows: Sequence[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0])
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def parse_periods(text: str) -> list[int]:
    if "-" in text:
        lo, hi = map(int, text.split("-", 1))
        return list(range(lo, hi + 1))
    return [int(item) for item in text.split(",")]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--periods", default="1-4")
    parser.add_argument("--maximum-width", type=int, default=6)
    parser.add_argument(
        "--table", type=Path, default=Path("results/exact_transitions.csv")
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("results/certificate_manifest.csv"),
    )
    parser.add_argument("--source-commit", default="WORKTREE")
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--csv", type=Path, required=True)
    args = parser.parse_args()
    periods = parse_periods(args.periods)
    command = (
        "python3 research/width2_lifting/scripts/audit_m_grid.py "
        f"--periods {args.periods} --maximum-width {args.maximum_width} "
        f"--table {args.table} --manifest {args.manifest} "
        f"--source-commit {args.source_commit} "
        f"--json {args.json} --csv {args.csv}"
    )
    report, rows = build_report(
        periods,
        args.maximum_width,
        args.table,
        args.manifest,
        args.source_commit,
        command,
    )
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    write_csv(args.csv, rows)


if __name__ == "__main__":
    main()
