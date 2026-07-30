"""Exact finite-cone sideways reconstruction for left-permutive Rule 30.

For inclusive depth ``T``, the cone is

    Delta_T = {(t,j): 0 <= t <= T and |j| <= T-t}.

The input consists of centre values at times ``0,...,T`` and initial
nonnegative sites ``0,...,T``.  The site-zero prescriptions must agree.
The output includes the unique reconstructed initial values at
``-1,...,-T``.  Thus ``y_k = x[-k]``.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import TypeAlias

from .rule30_literal import Bit, checked_bit, inverse_left, rule30_formula

Cell: TypeAlias = tuple[int, int]


@dataclass(frozen=True)
class FiniteCone:
    """A complete exact Rule 30 patch on ``Delta_T``."""

    inclusive_depth: int
    cells: dict[Cell, Bit]

    def value(self, time: int, position: int) -> Bit:
        return self.cells[(time, position)]

    @property
    def left_initial(self) -> tuple[Bit, ...]:
        """Return ``(x[-1],...,x[-T])``."""

        return tuple(
            self.cells[(0, -distance)]
            for distance in range(1, self.inclusive_depth + 1)
        )

    @property
    def right_initial(self) -> tuple[Bit, ...]:
        """Return initial sites ``(x[0],...,x[T])``."""

        return tuple(
            self.cells[(0, position)]
            for position in range(self.inclusive_depth + 1)
        )

    @property
    def centre(self) -> tuple[Bit, ...]:
        return tuple(
            self.cells[(time, 0)]
            for time in range(self.inclusive_depth + 1)
        )


def reconstruct_finite_cone(
    centre: Sequence[int | bool],
    right_initial: Sequence[int | bool],
) -> FiniteCone:
    """Reconstruct the unique Rule 30 cone from centre and right initial data."""

    if not centre:
        raise ValueError("centre must contain at least time zero")
    depth = len(centre) - 1
    if len(right_initial) != depth + 1:
        raise ValueError("right_initial must contain sites 0,...,T")
    centre_bits = tuple(checked_bit(value) for value in centre)
    right_bits = tuple(checked_bit(value) for value in right_initial)
    if right_bits[0] != centre_bits[0]:
        raise ValueError("initial centre and right_initial[0] must agree")

    cells: dict[Cell, Bit] = {}
    for position, value in enumerate(right_bits):
        cells[(0, position)] = value
    for time, value in enumerate(centre_bits):
        cells[(time, 0)] = value

    # Forward-fill the shrinking positive triangle.
    for time in range(depth):
        next_radius = depth - time - 1
        for position in range(1, next_radius + 1):
            cells[(time + 1, position)] = rule30_formula(
                cells[(time, position - 1)],
                cells[(time, position)],
                cells[(time, position + 1)],
            )

    # Sideways-fill one negative column at a time.
    for distance in range(1, depth + 1):
        target = -distance
        current = target + 1
        maximum_time = depth - distance
        for time in range(maximum_time + 1):
            cells[(time, target)] = inverse_left(
                cells[(time + 1, current)],
                cells[(time, current)],
                cells[(time, current + 1)],
            )

    expected_cells = sum(2 * (depth - time) + 1 for time in range(depth + 1))
    assert len(cells) == expected_cells
    patch = FiniteCone(depth, cells)
    assert verify_cone_equations(patch) == depth * depth
    return patch


def completion_prefix(
    centre: Sequence[int | bool],
    right_positive: Sequence[int | bool],
) -> tuple[Bit, ...]:
    """Return ``(y_1,...,y_T)`` from centre times and sites ``1,...,T``."""

    if len(centre) != len(right_positive) + 1:
        raise ValueError(
            "centre must contain one more value than right_positive"
        )
    right_initial = (checked_bit(centre[0]),) + tuple(
        checked_bit(value) for value in right_positive
    )
    return reconstruct_finite_cone(centre, right_initial).left_initial


def verify_cone_equations(cone: FiniteCone) -> int:
    """Check every local Rule 30 equation internal to ``Delta_T``."""

    checked = 0
    depth = cone.inclusive_depth
    for time in range(depth):
        next_radius = depth - time - 1
        for position in range(-next_radius, next_radius + 1):
            assert cone.value(time + 1, position) == rule30_formula(
                cone.value(time, position - 1),
                cone.value(time, position),
                cone.value(time, position + 1),
            )
            checked += 1
    return checked


def alternating_centre(epsilon: int | bool, inclusive_depth: int) -> tuple[Bit, ...]:
    """Return phase ``epsilon XOR (t mod 2)`` through the inclusive depth."""

    phase = checked_bit(epsilon)
    if inclusive_depth < 0:
        raise ValueError("inclusive_depth must be nonnegative")
    return tuple(phase ^ (time & 1) for time in range(inclusive_depth + 1))


def completion_prefix_bitparallel(
    centre: Sequence[int | bool],
    right_positive: Sequence[int | bool],
) -> tuple[Bit, ...]:
    """Compute the same finite completion using Python-integer bit columns.

    Bit ``t`` of a temporal column is its value at time ``t``.  This
    implementation stores only the shrinking positive row, the temporal trace
    at site ``+1``, and two adjacent temporal columns during left
    reconstruction.  It is exact and uses ``O(n)`` bits of live state rather
    than a dictionary for all ``O(n^2)`` cone cells.
    """

    if len(centre) != len(right_positive) + 1:
        raise ValueError(
            "centre must contain one more value than right_positive"
        )
    depth = len(right_positive)
    centre_values = tuple(checked_bit(value) for value in centre)
    right_values = tuple(
        checked_bit(value) for value in right_positive
    )
    centre_bits = sum(
        value << time for time, value in enumerate(centre_values)
    )
    positive_row = sum(
        value << index for index, value in enumerate(right_values)
    )

    # Boundary-driven evolution of the positive half, recording site +1.
    right_trace = 0
    for time in range(depth):
        right_trace |= (positive_row & 1) << time
        next_length = depth - time - 1
        if next_length:
            left_inputs = (positive_row << 1) | centre_values[time]
            positive_row = (
                left_inputs ^ (positive_row | (positive_row >> 1))
            ) & ((1 << next_length) - 1)

    # Sideways inverse, one full temporal column at a time.
    current_column = centre_bits
    right_column = right_trace
    output: list[Bit] = []
    for distance in range(1, depth + 1):
        column_length = depth + 1 - distance
        left_column = (
            (current_column >> 1) ^ (current_column | right_column)
        ) & ((1 << column_length) - 1)
        output.append(left_column & 1)
        right_column, current_column = current_column, left_column
    assert len(output) == depth
    return tuple(output)
