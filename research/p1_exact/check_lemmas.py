#!/usr/bin/env python3
"""Exhaustive counterexample search for every finite Boolean lemma used."""

from __future__ import annotations

import argparse
from itertools import product

from p1_tools import (
    agreement_holds,
    centre_trace,
    classified_extremals,
    constructive_witness,
    enumerate_agreeing,
    extremal_count,
    nonerasing_prefix,
    rule30,
    zero_trace_function,
)


def check_truth_table() -> None:
    expected = (0, 1, 1, 1, 1, 0, 0, 0)
    actual = tuple(rule30((n >> 2) & 1, (n >> 1) & 1, n & 1) for n in range(8))
    assert actual == expected


def check_prefix_lemma(max_length: int) -> None:
    for length in range(2, max_length + 2):
        assert all(nonerasing_prefix(bits) for bits in product((0, 1), repeat=length))


def check_zero_trace_functions(max_trace: int) -> None:
    # Construct each forced left half and verify the actual centre trace.
    for horizon in range(1, max_trace + 1):
        for right in product((0, 1), repeat=horizon):
            left = {-k for k in range(1, horizon + 1) if zero_trace_function(right, k)}
            config = left | {j for j, bit in enumerate(right, 1) if bit}
            assert centre_trace(config, horizon) == (0,) * (horizon + 1)


def check_widths(max_width: int) -> None:
    for width in range(max_width + 1):
        actual = set(enumerate_agreeing(width, width))
        classified = set(classified_extremals(width))
        assert actual == classified
        assert len(actual) == extremal_count(width)
        assert not enumerate_agreeing(width, width + 1)


def check_construction(max_width: int) -> None:
    for width in range(max_width + 1):
        witness = constructive_witness(width)
        assert witness
        assert min(witness) >= -width and max(witness) <= width
        assert agreement_holds(witness, width)
        assert not agreement_holds(witness, width + 1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-trace", type=int, default=10)
    parser.add_argument("--max-exhaustive-width", type=int, default=10)
    parser.add_argument("--max-construction-width", type=int, default=256)
    arguments = parser.parse_args()
    check_truth_table()
    check_prefix_lemma(arguments.max_trace)
    check_zero_trace_functions(arguments.max_trace)
    check_widths(arguments.max_exhaustive_width)
    check_construction(arguments.max_construction_width)
    print(
        "all checks passed: truth table; prefix and reconstruction lemmas through "
        f"{arguments.max_trace}; exhaustive widths 0..{arguments.max_exhaustive_width}; "
        f"construction widths 0..{arguments.max_construction_width}"
    )


if __name__ == "__main__":
    main()
