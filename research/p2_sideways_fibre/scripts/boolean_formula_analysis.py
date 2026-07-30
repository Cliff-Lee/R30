"""Exact truth tables, essential variables, and ANFs for completion bits."""

from __future__ import annotations

from itertools import product
from typing import TypeAlias

from .alternating_completion import finite_alternating_completion
from .rule30_literal import Bit, checked_bit

Monomial: TypeAlias = tuple[int, ...]


def output_truth_table(epsilon: int | bool, distance: int) -> tuple[Bit, ...]:
    """Return ``y_distance`` in integer-mask assignment order.

    Assignment mask bit ``i-1`` is ``q_i``.  Consequently the returned table
    has length ``2**distance`` and entry ``mask`` is exact.
    """

    phase = checked_bit(epsilon)
    if distance < 1:
        raise ValueError("distance must be positive")
    values: list[Bit] = []
    for mask in range(1 << distance):
        right = tuple(
            (mask >> index) & 1 for index in range(distance)
        )
        values.append(
            finite_alternating_completion(phase, right)[distance - 1]
        )
    return tuple(values)


def essential_variables(epsilon: int | bool, distance: int) -> tuple[int, ...]:
    """Return all one-based right coordinates on which ``y_distance`` depends."""

    table = output_truth_table(epsilon, distance)
    essential: list[int] = []
    for variable in range(distance):
        toggle = 1 << variable
        if any(
            table[mask] != table[mask ^ toggle]
            for mask in range(1 << distance)
            if not (mask & toggle)
        ):
            essential.append(variable + 1)
    return tuple(essential)


def minimal_dependency_radius(epsilon: int | bool, distance: int) -> int:
    """Return the exact largest essential variable index, or zero."""

    variables = essential_variables(epsilon, distance)
    return variables[-1] if variables else 0


def algebraic_normal_form(
    epsilon: int | bool, distance: int
) -> tuple[Monomial, ...]:
    """Return the unique GF(2) algebraic normal form for ``y_distance``."""

    coefficients = list(output_truth_table(epsilon, distance))
    for variable in range(distance):
        bit = 1 << variable
        for mask in range(1 << distance):
            if mask & bit:
                coefficients[mask] ^= coefficients[mask ^ bit]
    return tuple(
        tuple(
            index + 1
            for index in range(distance)
            if mask & (1 << index)
        )
        for mask, coefficient in enumerate(coefficients)
        if coefficient
    )


def evaluate_anf(monomials: tuple[Monomial, ...], right: tuple[Bit, ...]) -> Bit:
    """Evaluate an ANF represented by one-based variable-index monomials."""

    result = 0
    for monomial in monomials:
        term = 1
        for variable in monomial:
            term &= right[variable - 1]
        result ^= term
    return result


def verify_anf(epsilon: int | bool, distance: int) -> int:
    """Exhaustively verify the generated ANF against the completion map."""

    monomials = algebraic_normal_form(epsilon, distance)
    checked = 0
    for right in product((0, 1), repeat=distance):
        actual = finite_alternating_completion(epsilon, right)[distance - 1]
        assert evaluate_anf(monomials, right) == actual
        checked += 1
    return checked
