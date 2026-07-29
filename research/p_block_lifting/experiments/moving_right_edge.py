#!/usr/bin/env python3
"""Exact moving-frame formulas at the right edge of finite support."""

from __future__ import annotations

from collections.abc import Sequence

Bit = int


def rule30_literal(left: Bit, middle: Bit, right: Bit) -> Bit:
    """Rule 30, written locally rather than imported from production code."""

    return int(left) ^ (int(middle) | int(right))


def moving_step(row: Sequence[Bit]) -> tuple[Bit, ...]:
    """Advance ``y_j^t=x_{N+t-j}^t`` for j=0,...,J.

    The two sites beyond the right edge are zero, so y_-1=y_-2=0.
    """

    return tuple(
        int(row[j])
        ^ ((int(row[j - 1]) if j >= 1 else 0)
           | (int(row[j - 2]) if j >= 2 else 0))
        for j in range(len(row))
    )


def moving_orbit(initial: Sequence[Bit], steps: int) -> tuple[tuple[Bit, ...], ...]:
    rows = [tuple(map(int, initial))]
    for _ in range(steps):
        rows.append(moving_step(rows[-1]))
    return tuple(rows)


def generate_initial_frame(
    rightmost_index: int,
    initial_prefix: Sequence[Bit],
    centre_trace: Sequence[Bit],
) -> tuple[Bit, ...]:
    """Triangularly append the unique moving-frame bits giving ``centre_trace``.

    ``initial_prefix`` supplies y_0^0,...,y_{N-1}^0.  Necessarily y_0^0=1.
    At time t the centre is y_{N+t}^t.  Since that value is its initial
    value XOR a function of lower-index initial values, trying 0 and 1
    determines the unique new bit without using any reconstruction helper.
    """

    if rightmost_index < 0 or len(initial_prefix) != rightmost_index:
        raise ValueError("initial_prefix must have length rightmost_index")
    if rightmost_index and int(initial_prefix[0]) != 1:
        raise ValueError("the moving right-edge bit y_0 must be one")

    result = list(map(int, initial_prefix))
    for time_index, wanted in enumerate(centre_trace):
        candidates = []
        for bit in (0, 1):
            trial = tuple(result + [bit])
            value = moving_orbit(trial, time_index)[time_index][-1]
            if value == int(wanted):
                candidates.append(bit)
        if len(candidates) != 1:
            raise AssertionError("moving-frame dependence was not triangular")
        result.append(candidates[0])
    return tuple(result)
