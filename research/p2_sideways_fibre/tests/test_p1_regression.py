from __future__ import annotations

from itertools import product

from research.p2_sideways_fibre.scripts.p1_regression import (
    constant_one_formula,
    constant_zero_formula,
    exhaustive_asymmetric_horizon,
    predicted_asymmetric_horizon,
    reconstructed_constant_fibre,
)


def test_constant_one_fibre_formula() -> None:
    for depth in range(1, 8):
        for right in product((0, 1), repeat=depth):
            actual = reconstructed_constant_fibre(1, right)
            expected = tuple(
                constant_one_formula(distance)
                for distance in range(1, depth + 1)
            )
            assert actual == expected


def test_constant_zero_fibre_formula() -> None:
    for depth in range(1, 8):
        for right in product((0, 1), repeat=depth):
            actual = reconstructed_constant_fibre(0, right)
            expected = tuple(
                constant_zero_formula(right, distance)
                for distance in range(1, depth + 1)
            )
            assert actual == expected


def test_exact_small_asymmetric_horizons() -> None:
    for ell in range(5):
        for r in range(5):
            assert exhaustive_asymmetric_horizon(ell, r) == (
                predicted_asymmetric_horizon(ell, r)
            )
