#!/usr/bin/env python3
"""Run dependency-free Phase-1 fixed-width reconnaissance.

The exhaustive symmetric run validates the inherited maxima for p=1..6 and
W=1..8 by enumerating every nonzero initial row.  The causal-path computation
is enabled for every configuration through W=7 by default.  Selected
asymmetric intervals are also exhausted through a conservative time cap.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import platform
import random
import shlex
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import core

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_TABLE = ROOT / "results" / "exact_transitions.csv"
DEFAULT_MANIFEST = ROOT / "results" / "certificate_manifest.csv"
DEFAULT_OUTPUT = (
    ROOT / "research" / "fixed_width_rigidity" / "data" / "phase1-results.json"
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_table(path: Path) -> tuple[list[dict[str, str]], dict[tuple[int, int], int]]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    values = {
        (int(row["p"]), int(row["W"])): int(
            row["exact_maximum_agreement_horizon"]
        )
        for row in rows
    }
    return rows, values


def validate_table_structure(
    table_path: Path, manifest_path: Path
) -> dict[str, Any]:
    rows, values = load_table(table_path)
    with manifest_path.open(encoding="utf-8", newline="") as handle:
        manifest = list(csv.DictReader(handle))
    expected = {(p, width) for p in range(1, 13) for width in range(1, 21)}
    keys = set(values)
    manifest_keys = {(int(row["p"]), int(row["W"])) for row in manifest}
    transition_checks = []
    for row in rows:
        maximum = int(row["exact_maximum_agreement_horizon"])
        first_unsat = int(row["exact_first_unsat_horizon"])
        transition_checks.append(first_unsat == maximum + 1)
    manifest_transition_checks = [
        int(row["exact_transition_horizon"]) == values[(int(row["p"]), int(row["W"]))] + 1
        for row in manifest
    ]
    return {
        "claim_status": "OBSERVED",
        "table_path": str(table_path.relative_to(ROOT)),
        "table_sha256": sha256(table_path),
        "manifest_path": str(manifest_path.relative_to(ROOT)),
        "manifest_sha256": sha256(manifest_path),
        "table_rows": len(rows),
        "manifest_rows": len(manifest),
        "missing_table_keys": sorted(expected - keys),
        "extra_table_keys": sorted(keys - expected),
        "missing_manifest_keys": sorted(expected - manifest_keys),
        "extra_manifest_keys": sorted(manifest_keys - expected),
        "all_searches_marked_complete": all(
            row["exact_search_complete"] == "True" for row in rows
        ),
        "table_certificate_statuses": dict(
            Counter(row["certificate_status"] for row in rows)
        ),
        "manifest_certificate_statuses": dict(
            Counter(row["certificate_status"] for row in manifest)
        ),
        "all_first_unsat_equal_max_plus_one": all(transition_checks),
        "all_manifest_horizons_match_table": all(manifest_transition_checks),
        "raw_artifact_presence": {
            field: sum((ROOT / row[field]).exists() for row in manifest)
            for field in ("cnf_filename", "drat_filename", "checker_log_filename")
        },
    }


def v2(value: int) -> int:
    exponent = 0
    while value % 2 == 0:
        exponent += 1
        value //= 2
    return exponent


def table_statistics(values: dict[tuple[int, int], int]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for period in range(1, 13):
        sequence = [values[(period, width)] for width in range(1, 21)]
        differences = [
            sequence[index] - sequence[index - 1]
            for index in range(1, len(sequence))
        ]
        records = []
        for width, maximum in enumerate(sequence, start=1):
            records.append(
                {
                    "W": width,
                    "M": maximum,
                    "M_minus_W": maximum - width,
                    "M_minus_2W": maximum - 2 * width,
                    "twoW_plus_3_slack": 2 * width + 3 - maximum,
                    "first_difference": (
                        None if width == 1 else maximum - sequence[width - 2]
                    ),
                    "W_parity": width % 2,
                    "W_mod_4": width % 4,
                }
            )
        train_c = max(
            values[(period, width)] - 2 * width for width in range(1, 11)
        )
        result[str(period)] = {
            "v2_p": v2(period),
            "rows": records,
            "first_difference_counts": dict(Counter(map(str, differences))),
            "minimum_first_difference": min(differences),
            "maximum_first_difference": max(differences),
            "tight_c_for_2W_plus_c": max(row["M_minus_2W"] for row in records),
            "tight_c_for_3W_plus_c": max(
                row["M"] - 3 * row["W"] for row in records
            ),
            "training_W_1_10_c_for_2W_plus_c": train_c,
            "out_of_sample_failures_W_11_20": [
                row
                for row in records[10:]
                if row["M"] > 2 * row["W"] + train_c
            ],
            "twoW_plus_3_attainments": [
                row["W"] for row in records if row["twoW_plus_3_slack"] == 0
            ],
            "near_twoW_plus_3_slack_at_most_2": [
                row["W"] for row in records if row["twoW_plus_3_slack"] <= 2
            ],
        }
    return result


def bitstring(word: int, left: int, right: int) -> str:
    return "".join(
        "1" if word & (1 << (coordinate - left)) else "0"
        for coordinate in range(left, right + 1)
    )


def actual_support(word: int, left: int, right: int) -> tuple[int, int]:
    ones = core.word_to_sparse(word, left, right)
    return min(ones), max(ones)


def path_for_rows(
    rows: list[int], offset: int, period: int, first_failure: int
) -> core.DefectPath | None:
    defects = core.disagreement_rows(rows, period)
    layers = [
        core.set_bit_positions(defects[t], offset)
        for t in range(first_failure + 1)
    ]
    return core.minimum_noninward_path(layers, first_failure)


def describe_extremizer(
    word: int,
    left: int,
    right: int,
    period: int,
    maximum: int,
) -> dict[str, Any]:
    first_failure = maximum + 1
    rows, offset = core.packed_rows(
        word, left, right, first_failure + period
    )
    trace = [(row >> offset) & 1 for row in rows]
    path = path_for_rows(rows, offset, period, first_failure)
    support_left, support_right = actual_support(word, left, right)
    initial = core.word_to_sparse(word, left, right)
    triple = (
        None
        if first_failure == 0
        else core.product_triple(rows, offset, period, first_failure - 1)
    )
    sensitivity = core.local_sensitivity(
        word, left, right, period, first_failure
    )
    if left in sensitivity and right in sensitivity:
        boundary_sensitivity = "both"
    elif left in sensitivity:
        boundary_sensitivity = "left"
    elif right in sensitivity:
        boundary_sensitivity = "right"
    elif sensitivity:
        boundary_sensitivity = "interior-only"
    else:
        boundary_sensitivity = "none"
    return {
        "word_integer": word,
        "word_left_to_right": bitstring(word, left, right),
        "ones": sorted(initial),
        "weight": word.bit_count(),
        "actual_support": [support_left, support_right],
        "centre_period_word": "".join(map(str, trace[:period])),
        "least_divisor_period_through_maximum": core.least_valid_divisor_period(
            trace, period, maximum
        ),
        "first_failure_time": first_failure,
        "first_failure_predecessor_product_triple": triple,
        "failed_equality_sensitivity_coordinates": sensitivity,
        "boundary_sensitivity_class": boundary_sensitivity,
        "minimum_noninward_path": (
            None
            if path is None
            else {
                "coordinates": path.coordinates,
                "noninward_steps": path.noninward_steps,
                "initial_coordinate": path.initial_coordinate,
            }
        ),
    }


def enumerate_symmetric(
    values: dict[tuple[int, int], int],
    periods: tuple[int, ...],
    maximum_width: int,
    causal_width: int,
) -> dict[str, Any]:
    started = time.monotonic()
    cases: list[dict[str, Any]] = []
    causal = {
        period: {
            "configurations_checked": 0,
            "no_path": 0,
            "violations_cost_gt_W": 0,
            "maximum_cost_minus_W": -10**9,
            "maximum_cost": -1,
            "argmax": None,
            "cost_histogram": Counter(),
        }
        for period in periods
    }
    for width in range(1, maximum_width + 1):
        left, right = -width, width
        bounds = {period: values[(period, width)] + 1 for period in periods}
        steps = max(bounds[period] + period for period in periods)
        maxima = {period: -2 for period in periods}
        extremizers: dict[int, list[int]] = {period: [] for period in periods}
        unresolved = Counter()
        for word in range(1, 1 << (2 * width + 1)):
            rows, offset = core.packed_rows(word, left, right, steps)
            trace = [(row >> offset) & 1 for row in rows]
            for period in periods:
                bound = bounds[period]
                failure = next(
                    (
                        t
                        for t in range(bound + 1)
                        if trace[t] != trace[t + period]
                    ),
                    None,
                )
                if failure is None:
                    unresolved[period] += 1
                    continue
                horizon = failure - 1
                if horizon > maxima[period]:
                    maxima[period] = horizon
                    extremizers[period] = [word]
                elif horizon == maxima[period]:
                    extremizers[period].append(word)
                if width <= causal_width:
                    path = path_for_rows(rows, offset, period, failure)
                    record = causal[period]
                    record["configurations_checked"] += 1
                    if path is None:
                        record["no_path"] += 1
                    else:
                        cost = path.noninward_steps
                        record["cost_histogram"][str(cost)] += 1
                        difference = cost - width
                        if difference > record["maximum_cost_minus_W"]:
                            record["maximum_cost_minus_W"] = difference
                            record["maximum_cost"] = cost
                            record["argmax"] = {
                                "W": width,
                                "word_integer": word,
                                "word_left_to_right": bitstring(word, left, right),
                                "p": period,
                                "first_failure": failure,
                                "path": path.coordinates,
                            }
                        if cost > width:
                            record["violations_cost_gt_W"] += 1
        for period in periods:
            inherited = values[(period, width)]
            details = [
                describe_extremizer(
                    word, left, right, period, maxima[period]
                )
                for word in extremizers[period]
            ]
            cases.append(
                {
                    "claim_status": "PROVED_BOUNDED",
                    "p": period,
                    "W": width,
                    "initial_interval": [left, right],
                    "nonzero_configurations_enumerated": (1 << (2 * width + 1)) - 1,
                    "comparison_search_bound": bounds[period],
                    "unresolved_at_bound": unresolved[period],
                    "computed_M": maxima[period],
                    "inherited_M": inherited,
                    "matches_inherited": (
                        unresolved[period] == 0 and maxima[period] == inherited
                    ),
                    "extremizer_count": len(extremizers[period]),
                    "extremizers": details,
                }
            )
    causal_json = {}
    for period, record in causal.items():
        causal_json[str(period)] = {
            **record,
            "cost_histogram": dict(record["cost_histogram"]),
        }
    return {
        "claim_status": "PROVED_BOUNDED",
        "periods": periods,
        "W_range": [1, maximum_width],
        "causal_exhaustive_W_range": [1, causal_width],
        "cases": cases,
        "all_cases_match_inherited": all(case["matches_inherited"] for case in cases),
        "causal_path_test": causal_json,
        "elapsed_seconds": time.monotonic() - started,
    }


def enumerate_interval(
    left: int, right: int, periods: tuple[int, ...], cap: int
) -> list[dict[str, Any]]:
    steps = cap + max(periods)
    maxima = {period: -2 for period in periods}
    extremizers: dict[int, list[int]] = {period: [] for period in periods}
    unresolved = Counter()
    width = right - left + 1
    for word in range(1, 1 << width):
        trace = core.packed_trace(word, left, right, steps)
        for period in periods:
            failure = next(
                (
                    t
                    for t in range(cap + 1)
                    if trace[t] != trace[t + period]
                ),
                None,
            )
            if failure is None:
                unresolved[period] += 1
                continue
            horizon = failure - 1
            if horizon > maxima[period]:
                maxima[period] = horizon
                extremizers[period] = [word]
            elif horizon == maxima[period]:
                extremizers[period].append(word)
    return [
        {
            "claim_status": (
                "PROVED_BOUNDED" if unresolved[period] == 0 else "OBSERVED_CENSORED"
            ),
            "p": period,
            "initial_interval": [left, right],
            "initial_variable_count": width,
            "nonzero_configurations_enumerated": (1 << width) - 1,
            "comparison_search_cap": cap,
            "unresolved_at_cap": unresolved[period],
            "computed_M": maxima[period],
            "extremizer_count": len(extremizers[period]),
            "lexicographically_first_extremizer": describe_extremizer(
                min(extremizers[period]), left, right, period, maxima[period]
            )
            if extremizers[period]
            else None,
        }
        for period in periods
    ]


def sampled_causal_test(
    values: dict[tuple[int, int], int],
    periods: tuple[int, ...],
    widths: tuple[int, ...],
    samples: int,
    seed: int,
) -> dict[str, Any]:
    generator = random.Random(seed)
    records = []
    for width in widths:
        left, right = -width, width
        population = (1 << (2 * width + 1)) - 1
        chosen = (
            range(1, population + 1)
            if samples >= population
            else generator.sample(range(1, population + 1), samples)
        )
        steps = max(values[(period, width)] + 1 + period for period in periods)
        by_period = {
            period: {
                "checked": 0,
                "violations": 0,
                "no_path": 0,
                "maximum_cost_minus_W": -10**9,
            }
            for period in periods
        }
        for word in chosen:
            rows, offset = core.packed_rows(word, left, right, steps)
            trace = [(row >> offset) & 1 for row in rows]
            for period in periods:
                bound = values[(period, width)] + 1
                failure = next(
                    t
                    for t in range(bound + 1)
                    if trace[t] != trace[t + period]
                )
                path = path_for_rows(rows, offset, period, failure)
                record = by_period[period]
                record["checked"] += 1
                if path is None:
                    record["no_path"] += 1
                else:
                    difference = path.noninward_steps - width
                    record["maximum_cost_minus_W"] = max(
                        record["maximum_cost_minus_W"], difference
                    )
                    if difference > 0:
                        record["violations"] += 1
        records.extend(
            {"W": width, "p": period, **record}
            for period, record in by_period.items()
        )
    return {
        "claim_status": "OBSERVED_RANDOM_SAMPLE",
        "seed": seed,
        "samples_per_width": samples,
        "records": records,
    }


def build_payload(args: argparse.Namespace) -> dict[str, Any]:
    table_rows, values = load_table(args.table)
    del table_rows
    periods = tuple(range(1, args.maximum_period + 1))
    asymmetric_intervals = ((0, 8), (-8, 0), (-3, 6), (-6, 3))
    return {
        "schema_version": 1,
        "claim_discipline": (
            "Exhaustive claims are bounded to the recorded domains; inherited "
            "certificate metadata is not a newly checked certificate."
        ),
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python_version": platform.python_version(),
        "source_script": str(Path(__file__).relative_to(ROOT)),
        "source_script_sha256": sha256(Path(__file__)),
        "core_script_sha256": sha256(Path(core.__file__)),
        "command": shlex.join([sys.executable, *sys.argv]),
        "random_seed": args.seed,
        "table_validation": validate_table_structure(args.table, args.manifest),
        "table_statistics": table_statistics(values),
        "symmetric_exhaustive": enumerate_symmetric(
            values,
            periods,
            args.maximum_width,
            min(args.causal_width, args.maximum_width),
        ),
        "asymmetric_exhaustive": {
            "intervals": [
                {
                    "initial_interval": interval,
                    "cases": enumerate_interval(
                        *interval, periods=periods, cap=args.asymmetric_cap
                    ),
                }
                for interval in asymmetric_intervals
            ]
        },
        "larger_width_causal_sample": sampled_causal_test(
            values,
            periods,
            tuple(
                width
                for width in range(args.maximum_width + 1, 13)
                if all((period, width) in values for period in periods)
            ),
            args.samples,
            args.seed,
        ),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path, default=DEFAULT_TABLE)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--maximum-period", type=int, default=6)
    parser.add_argument("--maximum-width", type=int, default=8)
    parser.add_argument("--causal-width", type=int, default=7)
    parser.add_argument("--asymmetric-cap", type=int, default=48)
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20260730)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.maximum_period < 1 or args.maximum_width < 1:
        raise SystemExit("period and width maxima must be positive")
    payload = build_payload(args)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    temporary.replace(args.output)
    print(
        json.dumps(
            {
                "output": str(args.output),
                "all_cases_match_inherited": payload["symmetric_exhaustive"][
                    "all_cases_match_inherited"
                ],
                "elapsed_seconds": payload["symmetric_exhaustive"][
                    "elapsed_seconds"
                ],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

