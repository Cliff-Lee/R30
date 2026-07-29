#!/usr/bin/env python3
"""Independent checks of the p=2 left-column reconstruction formulas."""

from __future__ import annotations

import argparse
import itertools
import json
from typing import Any

from p2_common import (
    alternating,
    bits_from_int,
    configuration_from_word,
    reconstruct_left_triangle,
    rule30,
    simulate_finite,
)


def predicted_01(a0: int, a1: int, a2: int) -> dict[int, tuple[int, int]]:
    return {
        -1: (1 ^ a0, 1),
        -2: (a0, a1),
        -3: (1 ^ a1, 1 ^ a1),
        -4: (a0 & a1, a2),
    }


def predicted_10(b0: int, b1: int) -> dict[int, tuple[int, int]]:
    return {
        -1: (1, 1 ^ b0),
        -2: (b0, b0),
        -3: (1 ^ b0, 1 ^ b1),
        -4: (b1, b0 & b1),
    }


def check_left_inverse_truth_table() -> int:
    checked = 0
    for left, centre, right in itertools.product((0, 1), repeat=3):
        output = rule30(left, centre, right)
        reconstructed = output ^ (centre | right)
        assert reconstructed == left
        checked += 1
    return checked


def check_symbolic_formulas() -> dict[str, int]:
    counts = {"01": 0, "10": 0}

    for right_bits in itertools.product((0, 1), repeat=7):
        centre = tuple(alternating("01", t) for t in range(7))
        columns = reconstruct_left_triangle(centre, right_bits, 4)
        a0, a1, a2 = right_bits[0], right_bits[2], right_bits[4]
        expected = predicted_01(a0, a1, a2)
        for position, block in expected.items():
            assert columns[position][:2] == block
        counts["01"] += 1

    for right_bits in itertools.product((0, 1), repeat=7):
        centre = tuple(alternating("10", t) for t in range(7))
        columns = reconstruct_left_triangle(centre, right_bits, 4)
        b0, b1 = right_bits[1], right_bits[3]
        expected = predicted_10(b0, b1)
        for position, block in expected.items():
            assert columns[position][:2] == block
        counts["10"] += 1

    return counts


def check_literal_simulator(radius: int = 6, horizon: int = 6) -> dict[str, int]:
    """Filter literal finite-support evolutions and check every surviving patch."""

    if horizon < 5:
        raise ValueError("horizon must be at least 5")
    counts = {"01": 0, "10": 0}
    width = 2 * radius + 1
    for value in range(1 << width):
        initial = configuration_from_word(bits_from_int(value, width), -radius)
        rows = simulate_finite(initial, horizon)
        centre = tuple(row.get(0, 0) for row in rows)
        for pattern in ("01", "10"):
            if centre != tuple(alternating(pattern, t) for t in range(horizon + 1)):
                continue
            right = tuple(row.get(1, 0) for row in rows)
            columns = reconstruct_left_triangle(centre, right, 4)
            for position in range(-1, -5, -1):
                literal = tuple(rows[t].get(position, 0) for t in range(2))
                assert columns[position][:2] == literal
            if pattern == "01":
                expected = predicted_01(right[0], right[2], right[4])
            else:
                expected = predicted_10(right[1], right[3])
            for position, block in expected.items():
                assert columns[position][:2] == block
            counts[pattern] += 1
    return counts


def verify() -> dict[str, Any]:
    result: dict[str, Any] = {
        "status": "PROVED_BY_EXHAUSTIVE_FINITE_CASE_CHECK",
        "left_inverse_truth_table_rows": check_left_inverse_truth_table(),
        "symbolic_right_columns_checked": check_symbolic_formulas(),
        "literal_simulator_matches": check_literal_simulator(),
    }
    assert all(result["literal_simulator_matches"].values())
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if not args.verify:
        parser.error("use --verify")
    print(json.dumps(verify(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
