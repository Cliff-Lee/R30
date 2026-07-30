from __future__ import annotations

from itertools import product

from research.p2_sideways_fibre.scripts.product_defect_diagnostics import (
    product_diagnostics,
)
from research.p2_sideways_fibre.scripts.rule30_literal import (
    evolve_finite,
    product_state_rows,
)


def test_product_rows_are_two_literal_time_slices() -> None:
    positions = tuple(range(-2, 3))
    for values in product((0, 1), repeat=len(positions)):
        initial = {
            position: value
            for position, value in zip(positions, values)
            if value
        }
        literal = evolve_finite(initial, 6)
        products = product_state_rows(initial, 2, 4)
        for time, row in enumerate(products):
            all_positions = set(literal[time]) | set(literal[time + 2])
            assert row == {
                position: (
                    literal[time].get(position, 0),
                    literal[time + 2].get(position, 0),
                )
                for position in all_positions
            }


def test_product_report_is_explicitly_secondary() -> None:
    report = product_diagnostics({0: 1}, 2, 4)
    assert report["role"] == "secondary diagnostic only"
    assert report["time_shift"] == 2
