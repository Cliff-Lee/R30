from __future__ import annotations

from itertools import product

from research.p2_sideways_fibre.scripts.rule30_literal import (
    inverse_left,
    rule30_formula,
    rule30_table,
)


def test_left_inverse_on_all_eight_neighbourhoods() -> None:
    for left, centre, right in product((0, 1), repeat=3):
        assert inverse_left(rule30_table(left, centre, right), centre, right) == left
        assert inverse_left(rule30_formula(left, centre, right), centre, right) == left
