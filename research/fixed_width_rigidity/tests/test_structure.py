from __future__ import annotations

import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "fixed_width_rigidity" / "scripts"))

import structure


def test_anf_roundtrip_all_three_variable_functions() -> None:
    for truth_bits in range(1 << 8):
        truth = [(truth_bits >> assignment) & 1 for assignment in range(8)]
        coefficients = structure.anf_coefficients(truth)
        assert [
            structure.evaluate_anf(coefficients, assignment)
            for assignment in range(8)
        ] == truth


def test_known_boolean_anfs() -> None:
    # f(x0,x1)=x0 OR x1 = x0 XOR x1 XOR x0*x1.
    coefficients = structure.anf_coefficients([0, 1, 1, 1])
    assert [index for index, value in enumerate(coefficients) if value] == [1, 2, 3]
    # Parity has only its three linear monomials.
    truth = [
        sum(bits) % 2
        for bits in itertools.product((0, 1), repeat=3)
    ]
    # itertools makes the leftmost bit slowest; remap to integer assignment.
    integer_order = [
        ((assignment & 1) ^ ((assignment >> 1) & 1) ^ ((assignment >> 2) & 1))
        for assignment in range(8)
    ]
    assert sorted(truth) == sorted(integer_order)
    coefficients = structure.anf_coefficients(integer_order)
    assert [index for index, value in enumerate(coefficients) if value] == [1, 2, 4]


def test_survivor_profile_reaches_exact_empty_transition() -> None:
    failures, _ = structure.truth_data(period=2, width=1, maximum=4)
    profile = structure.survivor_profile(failures, width=1, maximum=4, period=2)
    by_horizon = {record["H"]: record for record in profile["records"]}
    assert by_horizon[4]["model_count"] == 1
    assert by_horizon[5]["model_count"] == 0


def test_small_anf_profiles_agree_with_truth_table() -> None:
    failures, defects = structure.truth_data(period=3, width=2, maximum=2)
    del failures
    profiles = structure.anf_profile(defects, width=2)
    for time, profile in enumerate(profiles):
        coefficients = structure.anf_coefficients(defects[time])
        assert profile["monomial_count"] == sum(coefficients)
        assert profile["degree"] == max(
            (mask.bit_count() for mask, value in enumerate(coefficients) if value),
            default=0,
        )
