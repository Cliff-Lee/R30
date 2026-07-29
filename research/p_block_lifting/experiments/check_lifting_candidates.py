#!/usr/bin/env python3
"""Search finite rings for counterexamples to candidate p=2 lifting lemmas."""

from __future__ import annotations

import argparse
import json
from typing import Any

from p2_common import rule30


def ring_step(row: tuple[int, ...]) -> tuple[int, ...]:
    size = len(row)
    return tuple(
        rule30(row[(i - 1) % size], row[i], row[(i + 1) % size])
        for i in range(size)
    )


def orbit_decomposition(row: tuple[int, ...]) -> tuple[list[tuple[int, ...]], int]:
    seen: dict[tuple[int, ...], int] = {}
    rows: list[tuple[int, ...]] = []
    while row not in seen:
        seen[row] = len(rows)
        rows.append(row)
        row = ring_step(row)
    return rows, seen[row]


def search_unrestricted_counterexample(max_ring: int = 12) -> dict[str, Any] | None:
    for size in range(2, max_ring + 1):
        for value in range(1 << size):
            row = tuple((value >> i) & 1 for i in range(size))
            rows, cycle_start = orbit_decomposition(row)
            cycle = rows[cycle_start:]
            if not cycle:
                continue
            centre_p2 = all(
                cycle[index][0] == cycle[(index + 2) % len(cycle)][0]
                for index in range(len(cycle))
            )
            centre_alternates = all(
                cycle[index][0] != cycle[(index + 1) % len(cycle)][0]
                for index in range(len(cycle))
            )
            neighbour_p2 = all(
                cycle[index][1] == cycle[(index + 2) % len(cycle)][1]
                for index in range(len(cycle))
            )
            if centre_p2 and centre_alternates and not neighbour_p2:
                return {
                    "status": "REFUTED",
                    "candidate": (
                        "d_0^t=0 for all cycle times implies d_1^t=0 "
                        "for all cycle times"
                    ),
                    "ring_size": size,
                    "initial_word_lsb_is_site_0": "".join(map(str, row)),
                    "preperiod": cycle_start,
                    "period": len(cycle),
                    "cycle_rows_lsb_is_site_0": [
                        "".join(map(str, item)) for item in cycle
                    ],
                    "centre_trace": "".join(str(item[0]) for item in cycle),
                    "right_trace": "".join(str(item[1]) for item in cycle),
                }
    return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-ring", type=int, default=12)
    args = parser.parse_args()
    result = search_unrestricted_counterexample(args.max_ring)
    if result is None:
        result = {
            "status": "OBSERVED_NO_COUNTEREXAMPLE",
            "max_ring": args.max_ring,
        }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
