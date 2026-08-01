"""Exact one-sided constant-trace fibres for the eight-rule family.

The initial right tail is zero.  Both constructors determine the phase-zero
left fibre for an identically one centre column.  One uses literal column
inversion; the other uses the triangular dependence of the time-k centre on
the initial cell at -k.  They intentionally share only the local rule.
"""

from __future__ import annotations

from .ca import left_permutive_g, step_set
from .c1_periodicity import FAMILY, boundary_c1


def fibre_by_column_inverse(rule: int, depth: int) -> tuple[int, ...]:
    """Return ``x_0,x_-1,...,x_-depth`` by column reconstruction."""

    if rule not in FAMILY:
        raise ValueError("rule is not in the campaign family")
    if depth < 0:
        raise ValueError("depth must be nonnegative")
    g = left_permutive_g(rule)
    current = [1] * (depth + 1)  # C_0
    right = list(boundary_c1(rule, depth))  # C_1
    result = [1]
    for _ in range(depth):
        left = [
            current[t + 1] ^ g[2 * current[t] + right[t]]
            for t in range(len(current) - 1)
        ]
        result.append(left[0])
        right, current = current, left
    return tuple(result)


def _centre_at_time(rule: int, initial: frozenset[int], time: int) -> int:
    row = initial
    for _ in range(time):
        row = step_set(rule, row)
    return int(0 in row)


def fibre_by_triangular_trace(rule: int, depth: int) -> tuple[int, ...]:
    """Return the same fibre by successively solving centre-trace equations.

    At time ``k`` the coefficient of ``x_-k`` is one by left permutivity, and
    no more distant initial cell is in the light cone.  Trying the two possible
    values therefore determines the unique bit without using column inversion.
    """

    if rule not in FAMILY:
        raise ValueError("rule is not in the campaign family")
    if depth < 0:
        raise ValueError("depth must be nonnegative")
    bits: list[int] = []
    for distance in range(depth + 1):
        base = frozenset(-k for k, bit in enumerate(bits) if bit)
        values = tuple(
            _centre_at_time(
                rule,
                base | (frozenset({-distance}) if candidate else frozenset()),
                distance,
            )
            for candidate in (0, 1)
        )
        if values not in ((0, 1), (1, 0)):
            raise AssertionError("triangular coefficient is not one")
        bits.append(values.index(1))
    return tuple(bits)


def predicted_fibre_bit(rule: int, distance: int) -> int:
    """Closed form for the proved constant-one one-sided initial fibre."""

    if rule not in FAMILY:
        raise ValueError("rule is not in the campaign family")
    if distance < 0:
        raise ValueError("distance must be nonnegative")
    if rule == 30:
        return int(distance % 2 == 0)
    if rule in (60, 150):
        return int(distance == 0)
    if rule == 90:
        return int(distance == 0 or distance % 3 != 0)
    if rule == 120:
        return int(distance <= 3 or (distance >= 5 and distance % 5 == 0))
    if rule == 180:
        return int(distance == 0 or distance >= 2)
    if rule in (210, 240):
        return 1
    raise AssertionError("unreachable")


def first_forced_one_after(rule: int, ell: int) -> int | None:
    """First occupied fibre distance beyond ``ell``; ``None`` means no such bit."""

    if ell < 0:
        raise ValueError("ell must be nonnegative")
    if rule in (60, 150):
        return None
    distance = ell + 1
    while not predicted_fibre_bit(rule, distance):
        distance += 1
    return distance


def proved_left_axis_horizon(rule: int, ell: int) -> int | None:
    """Exact ``M_1^F(ell,0)``; ``None`` denotes infinity.

    The convention for a box with no successful first comparison is ``-1``.
    """

    if ell < 0:
        raise ValueError("ell must be nonnegative")
    first = first_forced_one_after(rule, ell)
    if first is None:
        return None
    one_branch = first - 2
    zero_branch = ell - 2 if ell >= 1 else -2
    return max(one_branch, zero_branch)
