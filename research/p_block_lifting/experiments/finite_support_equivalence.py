#!/usr/bin/env python3
"""Two exact finite-horizon formulations of finite-support alternating traces.

This module is deliberately standalone: the Rule 30 table and left inverse
are local.  Results are finite-horizon statements only.
"""

from __future__ import annotations

import itertools
from collections.abc import Iterable, Sequence

TABLE = (0, 1, 1, 1, 1, 0, 0, 0)


def rule(left: int, middle: int, right: int) -> int:
    return TABLE[4 * int(left) + 2 * int(middle) + int(right)]


def inverse_left(output: int, middle: int, right: int) -> int:
    values = [
        left for left in (0, 1) if rule(left, middle, right) == int(output)
    ]
    if len(values) != 1:
        raise AssertionError("literal table is not left permutive")
    return values[0]


def alternating(phase: str, time: int) -> int:
    return int(phase[time & 1])


def direct_trace(
    initial_ones: Iterable[int], phase: str, horizon: int
) -> tuple[int, ...]:
    """Literal spacetime evolution with a zero exterior."""

    ones = set(initial_ones)
    radius = max([abs(i) for i in ones] + [0]) + horizon + 2
    row = {i: int(i in ones) for i in range(-radius, radius + 1)}
    trace = [row[0]]
    for _ in range(horizon):
        row = {
            i: rule(row.get(i - 1, 0), row.get(i, 0), row.get(i + 1, 0))
            for i in range(-radius, radius + 1)
        }
        trace.append(row[0])
    return tuple(trace)


def triangular_left(
    right_initial: Sequence[int], phase: str, horizon: int
) -> tuple[int, ...]:
    """Reconstruct x_-1^0,...,x_-horizon^0 from a finite right seed."""

    if len(right_initial) < horizon + 1:
        raise ValueError("right_initial must include the zero dependency tail")
    centre = tuple(alternating(phase, t) for t in range(horizon + 1))
    row = tuple(map(int, right_initial))
    trace = []
    for time in range(horizon + 1):
        trace.append(row[0])
        if time < horizon:
            row = tuple(
                rule(
                    centre[time] if i == 0 else row[i - 1],
                    row[i],
                    row[i + 1],
                )
                for i in range(len(row) - 1)
            )

    older = tuple(trace)
    current = centre
    left_bits = []
    for _ in range(horizon):
        new = tuple(
            inverse_left(current[t + 1], current[t], older[t])
            for t in range(len(current) - 1)
        )
        left_bits.append(new[0])
        older, current = current, new
    return tuple(left_bits)


def triangular_solutions(
    phase: str, right_radius: int, left_radius: int, horizon: int
) -> set[tuple[int, ...]]:
    """Right seeds whose reconstructed cells below -left_radius vanish."""

    if horizon < left_radius:
        raise ValueError("horizon must reach the left boundary")
    solutions = set()
    for seed in itertools.product((0, 1), repeat=right_radius):
        right = seed + (0,) * (horizon + 1 - right_radius)
        left = triangular_left(right, phase, horizon)
        if not any(left[left_radius:]):
            solutions.add(seed)
    return solutions

def direct_solutions(
    phase: str, right_radius: int, left_radius: int, horizon: int
) -> set[tuple[int, ...]]:
    """Project direct finite-spacetime solutions onto their right seed."""

    wanted = tuple(alternating(phase, t) for t in range(horizon + 1))
    solutions = set()
    for seed in itertools.product((0, 1), repeat=right_radius):
        for left in itertools.product((0, 1), repeat=left_radius):
            ones = {
                i + 1 for i, bit in enumerate(seed) if bit
            } | {
                -(i + 1) for i, bit in enumerate(left) if bit
            }
            if alternating(phase, 0):
                ones.add(0)
            if direct_trace(ones, phase, horizon) == wanted:
                solutions.add(seed)
                break
    return solutions
