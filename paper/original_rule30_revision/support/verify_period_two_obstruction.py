#!/usr/bin/env python3
"""Literal-table audit of the spatial-period-seven Rule 30 obstruction."""

from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path


CAMPAIGN_COMMIT = "6c12779208b3f42757c70436d3cce01699f1e621"
RULE30_TABLE = {
    "111": "0",
    "110": "0",
    "101": "0",
    "100": "1",
    "011": "1",
    "010": "1",
    "001": "1",
    "000": "0",
}
WITNESS = ("1111101", "0000001", "1000011", "0100110")


def update_ring(row: str) -> str:
    """Apply the literal truth table to cyclic triples in left-to-right order."""
    width = len(row)
    triples = (
        row[(site - 1) % width] + row[site] + row[(site + 1) % width]
        for site in range(width)
    )
    return "".join(RULE30_TABLE[triple] for triple in triples)


def eventual_cycle(initial: str) -> tuple[str, ...]:
    first_seen: dict[str, int] = {}
    history: list[str] = []
    row = initial
    while row not in first_seen:
        first_seen[row] = len(history)
        history.append(row)
        row = update_ring(row)
    return tuple(history[first_seen[row] :])


def invariant_under_shift(word: str, shift: int) -> bool:
    return all(
        bit == word[(index + shift) % len(word)]
        for index, bit in enumerate(word)
    )


def least_period(word: str) -> int:
    for period in range(1, len(word) + 1):
        if invariant_under_shift(word, period):
            return period
    raise AssertionError("a finite cyclic word must have a period")


def has_stated_property(cycle: tuple[str, ...]) -> bool:
    centre = "".join(row[0] for row in cycle)
    right = "".join(row[1 % len(row)] for row in cycle)
    return least_period(centre) == 2 and not invariant_under_shift(right, 2)


def obstruction_count(width: int) -> int:
    return sum(
        has_stated_property(eventual_cycle("".join(bits)))
        for bits in product("01", repeat=width)
    )


def verify_left_inverse() -> int:
    checks = 0
    for left, centre, right in product("01", repeat=3):
        output = RULE30_TABLE[left + centre + right]
        reconstructed = str(int(output) ^ (int(centre) | int(right)))
        assert reconstructed == left
        checks += 1
    return checks


def verify_witness() -> dict[str, object]:
    successors = tuple(update_ring(row) for row in WITNESS)
    assert successors == WITNESS[1:] + WITNESS[:1]
    centre = "".join(row[0] for row in WITNESS)
    right = "".join(row[1] for row in WITNESS)
    assert (centre, least_period(centre)) == ("1010", 2)
    assert (right, least_period(right)) == ("1001", 4)
    return {
        "centre_least_period": 2,
        "centre_site": 0,
        "centre_trace": centre,
        "cycle": list(WITNESS),
        "right_least_period": 4,
        "right_neighbour_site": 1,
        "right_trace": right,
    }


def build_report() -> dict[str, object]:
    counts = {str(width): obstruction_count(width) for width in range(1, 8)}
    assert all(counts[str(width)] == 0 for width in range(1, 7))
    assert counts["7"] > 0
    return {
        "campaign_commit_checked": CAMPAIGN_COMMIT,
        "checker": "independent literal Rule 30 truth-table enumeration",
        "coordinate_convention": (
            "word sites 0,...,n-1 increase rightward; neighbours are modulo n"
        ),
        "counts_by_ring_size": counts,
        "minimum_ring_size": 7,
        "property": (
            "on the eventual cycle, site 0 has least temporal period 2 and "
            "site 1 is not invariant under temporal shift 2"
        ),
        "status": "PASS",
        "width_two_inverse_truth_table_checks": verify_left_inverse(),
        "witness": verify_witness(),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-report", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(build_report(), indent=2, sort_keys=True) + "\n"
    if args.write_report:
        args.write_report.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
