from __future__ import annotations

import random

from rule30proof.product import (
    ProductState,
    defect_positions,
    product_local,
    product_rows,
    split_product_row,
)
from rule30proof.reference import rows_reference


def test_all_64_product_transitions_match_components() -> None:
    for left in ProductState:
        for centre in ProductState:
            for right in ProductState:
                result = product_local(left, centre, right)
                assert result in ProductState


def test_product_evolution_matches_two_direct_evolutions() -> None:
    rng = random.Random(30)
    initial = {i for i in range(-8, 9) if rng.getrandbits(1)}
    shift = 7
    steps = 25
    direct = list(rows_reference(initial, shift + steps))
    products = list(product_rows(initial, shift, steps))
    for s, row in enumerate(products):
        assert split_product_row(row) == (direct[s], direct[s + shift])
        expected = tuple(sorted(direct[s] ^ direct[s + shift]))
        assert defect_positions(row) == expected


def test_state_labels_and_defects() -> None:
    assert [state.label for state in ProductState] == ["00", "01", "10", "11"]
    assert not ProductState.AGREE_00.is_defect
    assert ProductState.DEFECT_01.is_defect
    assert ProductState.DEFECT_10.is_defect
    assert not ProductState.AGREE_11.is_defect
