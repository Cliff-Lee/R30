from __future__ import annotations

import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "fixed_width_rigidity" / "scripts"))
sys.path.insert(0, str(ROOT / "src"))

import core
from rule30proof.reference import rows_reference, rule30 as inherited_rule30


def test_rule_truth_table_and_explicit_equation() -> None:
    for left, centre, right in itertools.product((0, 1), repeat=3):
        expected = left ^ (centre | right)
        assert core.rule30(left, centre, right) == expected
        assert core.rule30(left, centre, right) == inherited_rule30(
            left, centre, right
        )


def test_sparse_and_packed_against_independent_reference() -> None:
    for left, right in ((-2, 2), (-1, 3), (-3, 0)):
        width = right - left + 1
        for word in range(1 << width):
            initial = core.word_to_sparse(word, left, right)
            expected = list(rows_reference(initial, 7))
            actual_sparse = core.sparse_rows(initial, 7)
            assert actual_sparse == expected
            packed, offset = core.packed_rows(word, left, right, 7)
            actual_packed = [
                frozenset(
                    i
                    for i in range(left - t, right + t + 1)
                    if (packed[t] >> (offset + i)) & 1
                )
                for t in range(8)
            ]
            assert actual_packed == expected


def test_asymmetric_word_roundtrip() -> None:
    for left, right in ((0, 4), (-4, 0), (-2, 5)):
        for word in range(1 << (right - left + 1)):
            row = core.word_to_sparse(word, left, right)
            assert core.sparse_to_word(row, left, right) == word


def test_disagreement_anf_all_neighbourhood_pairs() -> None:
    for x_bits in itertools.product((0, 1), repeat=3):
        for y_bits in itertools.product((0, 1), repeat=3):
            d_bits = tuple(x ^ y for x, y in zip(x_bits, y_bits, strict=True))
            literal = core.rule30(*x_bits) ^ core.rule30(*y_bits)
            assert literal == core.disagreement_formula(*x_bits, *d_bits)


def test_every_child_defect_has_a_parent_defect() -> None:
    for x_bits in itertools.product((0, 1), repeat=3):
        for y_bits in itertools.product((0, 1), repeat=3):
            child = core.rule30(*x_bits) ^ core.rule30(*y_bits)
            if child:
                assert any(x != y for x, y in zip(x_bits, y_bits, strict=True))


def test_first_failure_and_least_divisor_period() -> None:
    trace = [0, 1, 0, 1, 0, 0, 0]
    assert core.first_period_failure(trace, 2) == 3
    assert core.first_period_failure([0, 1, 0, 1], 2) is None
    assert core.least_valid_divisor_period([0] * 8, 4, 3) == 1
    assert core.least_valid_divisor_period([0, 1] * 5, 4, 3) == 2


def test_minimum_noninward_path() -> None:
    layers = [
        {-3, 2},
        {-2, 2, 1},
        {-1, 1},
        {0},
    ]
    path = core.minimum_noninward_path(layers, 3)
    assert path is not None
    assert path.coordinates == (-3, -2, -1, 0)
    assert path.noninward_steps == 0
    stalled = core.minimum_noninward_path([{2}, {2}, {1}, {0}], 3)
    assert stalled is not None
    assert stalled.noninward_steps == 1


def test_disagreement_rows_match_sparse_comparison() -> None:
    for word in range(1, 1 << 7):
        packed, offset = core.packed_rows(word, -3, 3, 10)
        defects = core.disagreement_rows(packed, 3)
        sparse = core.sparse_rows(core.word_to_sparse(word, -3, 3), 10)
        for t, defect in enumerate(defects):
            expected = sparse[t] ^ sparse[t + 3]
            assert set(core.set_bit_positions(defect, offset)) == expected


def test_local_sensitivity_literal_flip() -> None:
    word = 0b10101
    sensitive = core.local_sensitivity(word, -2, 2, 2, 4)
    trace = core.packed_trace(word, -2, 2, 6)
    baseline = trace[4] ^ trace[6]
    expected = []
    for bit in range(5):
        changed = core.packed_trace(word ^ (1 << bit), -2, 2, 6)
        if (changed[4] ^ changed[6]) != baseline:
            expected.append(bit - 2)
    assert sensitive == tuple(expected)

