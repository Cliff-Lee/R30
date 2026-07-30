#!/usr/bin/env python3
"""Independent exhaustive audit of the asymmetric period-one formula."""

from __future__ import annotations

import itertools

RULE30 = (0, 1, 1, 1, 1, 0, 0, 0)


def rule30(left: int, centre: int, right: int) -> int:
    return RULE30[4 * left + 2 * centre + right]


def centre_trace(bits: tuple[int, ...], left_radius: int, steps: int) -> tuple[int, ...]:
    positions = range(-left_radius, len(bits) - left_radius)
    row = dict(zip(positions, bits, strict=True))
    trace = [row.get(0, 0)]
    margin = steps + max(left_radius, len(bits) - left_radius) + 2
    for _ in range(steps):
        row = {
            i: rule30(row.get(i - 1, 0), row.get(i, 0), row.get(i + 1, 0))
            for i in range(-margin, margin + 1)
        }
        trace.append(row[0])
    return tuple(trace)


def predicted_horizon(left_radius: int, right_radius: int) -> int:
    """Exact candidate M_1(L,R) for nonzero support in [-L,R]."""

    if left_radius < 0 or right_radius < 0:
        raise ValueError("radii must be nonnegative")
    if right_radius == 0:
        return left_radius if left_radius % 2 == 0 else left_radius - 1
    return max(left_radius, right_radius - 2)


def predicted_extremizer_count(left_radius: int, right_radius: int) -> int:
    """Number of nonzero rows attaining the predicted exact horizon."""

    if right_radius == 0:
        return 1
    if right_radius < left_radius + 2:
        if left_radius % 2 == 0:
            return 1 << right_radius
        if right_radius <= left_radius:
            return (1 << right_radius) - 1
        return (1 << right_radius) - 2
    if right_radius == left_radius + 2:
        return (
            (1 << right_radius) + 1
            if left_radius % 2 == 0
            else (1 << right_radius) - 3
        )
    return 1


def exhaustive_result(left_radius: int, right_radius: int) -> tuple[int, int]:
    predicted = predicted_horizon(left_radius, right_radius)
    steps = predicted + 3
    best = -1
    count = 0
    width = left_radius + right_radius + 1
    for bits in itertools.product((0, 1), repeat=width):
        if not any(bits):
            continue
        trace = centre_trace(bits, left_radius, steps)
        equalities = 0
        for a, b in zip(trace, trace[1:]):
            if a != b:
                break
            equalities += 1
        horizon = equalities - 1
        if horizon > best:
            best, count = horizon, 1
        elif horizon == best:
            count += 1
    return best, count


def exhaustive_horizon(left_radius: int, right_radius: int) -> int:
    return exhaustive_result(left_radius, right_radius)[0]
