from __future__ import annotations

import sys
from itertools import product
from pathlib import Path

RESEARCH = Path(__file__).resolve().parents[1] / "research" / "p1_exact"
sys.path.insert(0, str(RESEARCH))

from p1_tools import (  # noqa: E402
    agreement_holds,
    centre_trace,
    classified_extremals,
    constructive_witness,
    enumerate_agreeing,
    extremal_count,
    local_agreement_rows,
    nonerasing_prefix,
    rule30,
    zero_trace_function,
)
from rule30proof.reference import rule30 as project_rule30  # noqa: E402


def test_truth_table_orientation_and_agreement_cases() -> None:
    assert all(
        rule30(left, centre, right) == project_rule30(left, centre, right)
        for left, centre, right in product((0, 1), repeat=3)
    )
    agreeing = {(left, centre, right) for left, centre, right, _, defect in local_agreement_rows() if not defect}
    assert agreeing == {(0, 0, 0), (0, 1, 0), (0, 1, 1), (1, 0, 1)}


def test_closed_form_family_for_large_range() -> None:
    for width in range(129):
        witness = constructive_witness(width)
        assert agreement_holds(witness, width)
        assert not agreement_holds(witness, width + 1)


def test_nonerasing_prefix_boolean_lemma() -> None:
    for length in range(2, 11):
        assert all(nonerasing_prefix(bits) for bits in product((0, 1), repeat=length))


def test_zero_trace_reconstruction_functions() -> None:
    for horizon in range(1, 9):
        for right in product((0, 1), repeat=horizon):
            left = {-k for k in range(1, horizon + 1) if zero_trace_function(right, k)}
            config = left | {j for j, bit in enumerate(right, 1) if bit}
            assert centre_trace(config, horizon) == (0,) * (horizon + 1)


def test_exhaustive_classification_and_first_impossible_horizon() -> None:
    for width in range(8):
        actual = set(enumerate_agreeing(width, width))
        assert actual == set(classified_extremals(width))
        assert len(actual) == extremal_count(width)
        assert enumerate_agreeing(width, width + 1) == ()
