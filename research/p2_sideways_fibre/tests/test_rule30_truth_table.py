from __future__ import annotations

from itertools import product

from research.p2_sideways_fibre.scripts.rule30_literal import (
    RULE30_TRUTH_TABLE,
    rule30_formula,
    rule30_table,
)


def test_literal_truth_table_and_boolean_formula_on_all_rows() -> None:
    expected = {
        (1, 1, 1): 0,
        (1, 1, 0): 0,
        (1, 0, 1): 0,
        (1, 0, 0): 1,
        (0, 1, 1): 1,
        (0, 1, 0): 1,
        (0, 0, 1): 1,
        (0, 0, 0): 0,
    }
    assert RULE30_TRUTH_TABLE == (0, 1, 1, 1, 1, 0, 0, 0)
    for neighbourhood in product((0, 1), repeat=3):
        assert rule30_table(*neighbourhood) == expected[neighbourhood]
        assert rule30_formula(*neighbourhood) == expected[neighbourhood]
