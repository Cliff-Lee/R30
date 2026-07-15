#!/usr/bin/env python3
"""Generate the isolated exploratory p=1 witness table."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from p1_tools import (
    agreement_holds,
    centre_trace,
    constructive_witness,
    dense_pattern,
    enumerate_agreeing,
    extremal_count,
    first_disagreement,
)


def audit_certified_p1(repository: Path) -> None:
    with (repository / "results" / "exact_transitions.csv").open(
        newline="", encoding="utf-8"
    ) as handle:
        rows = [row for row in csv.DictReader(handle) if int(row["p"]) == 1]
    assert [int(row["W"]) for row in rows] == list(range(1, 21))
    for row in rows:
        width = int(row["W"])
        assert int(row["exact_maximum_agreement_horizon"]) == width
        assert int(row["exact_first_unsat_horizon"]) == width + 1
        assert row["exact_search_complete"] == "True"
        assert row["certificate_status"] == "certificate-verified"


def stored_endpoint_record(repository: Path, width: int) -> tuple[str, str]:
    exact = repository / "results" / "exact_search_runs" / f"p01-W{width:02d}-H{width:03d}.json"
    if exact.exists():
        record = json.loads(exact.read_text(encoding="utf-8"))
        return record["model"]["dense_bits"], "exact_search_runs"
    pilot = repository / "results" / "pilot" / "longest_lived_models" / f"p01-W{width:02d}.json"
    record = json.loads(pilot.read_text(encoding="utf-8"))
    return record["model"]["dense_bits"], "pilot/longest_lived_models"


def make_rows(repository: Path, max_width: int, exhaustive_width: int) -> list[dict[str, str | int]]:
    audit_certified_p1(repository)
    exhaustive_counts = {
        width: len(enumerate_agreeing(width, width))
        for width in range(exhaustive_width + 1)
    }
    assert all(exhaustive_counts[width] == extremal_count(width) for width in exhaustive_counts)
    rows: list[dict[str, str | int]] = []
    for width in range(max_width + 1):
        witness = constructive_witness(width)
        trace = centre_trace(witness, width + 2)
        assert agreement_holds(witness, width)
        assert first_disagreement(witness, width + 1) == width + 1
        rows.append(
            {
                "kind": "closed_form",
                "W": width,
                "H": width,
                "pattern_minus_W_through_W": dense_pattern(witness, width),
                "ones": " ".join(map(str, sorted(witness))),
                "centre_trace_t0_through_tWplus2": "".join(map(str, trace)),
                "first_disagreement_s": first_disagreement(witness, width + 1),
                "extremal_count": extremal_count(width),
                "count_basis": "exhaustive" if width in exhaustive_counts else "proved_classification",
                "stored_source": "",
            }
        )
    for width in range(1, 21):
        pattern, source = stored_endpoint_record(repository, width)
        ones = frozenset(j - width for j, bit in enumerate(pattern) if bit == "1")
        trace = centre_trace(ones, width + 2)
        assert agreement_holds(ones, width)
        assert first_disagreement(ones, width + 1) == width + 1
        rows.append(
            {
                "kind": "archived_solver_selected",
                "W": width,
                "H": width,
                "pattern_minus_W_through_W": pattern,
                "ones": " ".join(map(str, sorted(ones))),
                "centre_trace_t0_through_tWplus2": "".join(map(str, trace)),
                "first_disagreement_s": first_disagreement(ones, width + 1),
                "extremal_count": extremal_count(width),
                "count_basis": "exhaustive" if width in exhaustive_counts else "proved_classification",
                "stored_source": source,
            }
        )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--max-width", type=int, default=64)
    parser.add_argument("--exhaustive-width", type=int, default=10)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("witnesses.csv"))
    arguments = parser.parse_args()
    rows = make_rows(arguments.repository.resolve(), arguments.max_width, arguments.exhaustive_width)
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    with arguments.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {arguments.output}")


if __name__ == "__main__":
    main()
