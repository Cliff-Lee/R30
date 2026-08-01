#!/usr/bin/env python3
"""Independent literal replay of the classified period-seven component."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROWS = ("1111101", "0000001", "1000011", "0100110")


def r30(left: int, centre: int, right: int) -> int:
    return left ^ (centre | right)


def step(row: str) -> str:
    n = len(row)
    return "".join(
        str(r30(int(row[(i - 1) % n]), int(row[i]), int(row[(i + 1) % n])))
        for i in range(n)
    )


def block(row: str, j: int) -> str:
    n = len(row)
    return row[(2 * j - 1) % n] + row[(2 * j) % n]


def build_report() -> dict[str, object]:
    for i, row in enumerate(ROWS):
        assert step(row) == ROWS[(i + 1) % 4]

    even_rows = (ROWS[0], ROWS[2])
    centre_blocks = [block(row, 0) for row in even_rows]
    right_blocks = [block(row, 1) for row in even_rows]
    interfaces = [int(value != "00") for value in right_blocks]
    left_periods = [[block(row, -j) for j in range(1, 8)] for row in even_rows]
    assert centre_blocks == ["11", "11"]
    assert right_blocks == ["11", "00"]
    assert interfaces == [1, 0]
    assert [period[0] for period in left_periods] == ["10", "01"]
    assert all(any(value != "00" for value in period) for period in left_periods)

    # Pairing positions advances by 2 modulo the odd spatial period 7, so
    # every displayed seven-block list repeats in both spatial directions.
    for row, period in zip(even_rows, left_periods):
        assert [block(row, -j) for j in range(8, 15)] == period

    return {
        "status": "PROVED",
        "verification": "literal Rule 30 replay",
        "rule30_spatial_period": 7,
        "rule30_temporal_period": 4,
        "rule30_rows": list(ROWS),
        "blocked_temporal_period": 2,
        "central_blocks": centre_blocks,
        "first_right_blocks": right_blocks,
        "interface_period": "10",
        "other_phase_interface_period": "01",
        "left_block_periods": left_periods,
        "left_completion_eventually_zero": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(build_report(), indent=2, sort_keys=True) + "\n"
    if args.emit:
        args.emit.parent.mkdir(parents=True, exist_ok=True)
        args.emit.write_text(rendered)
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
