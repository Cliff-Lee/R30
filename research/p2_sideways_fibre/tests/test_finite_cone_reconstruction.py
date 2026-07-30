from __future__ import annotations

from itertools import product

from research.p2_sideways_fibre.scripts.finite_cone_reconstruction import (
    completion_prefix,
    completion_prefix_bitparallel,
    reconstruct_finite_cone,
    verify_cone_equations,
)
from research.p2_sideways_fibre.scripts.rule30_literal import evolve_finite


def test_reconstruction_matches_every_small_literal_complete_row() -> None:
    for depth in range(5):
        positions = tuple(range(-depth, depth + 1))
        for values in product((0, 1), repeat=len(positions)):
            initial = {
                position: value
                for position, value in zip(positions, values)
                if value
            }
            rows = evolve_finite(initial, depth)
            centre = tuple(row.get(0, 0) for row in rows)
            right_initial = tuple(
                initial.get(position, 0) for position in range(depth + 1)
            )
            cone = reconstruct_finite_cone(centre, right_initial)
            assert verify_cone_equations(cone) == depth * depth
            for time in range(depth + 1):
                radius = depth - time
                for position in range(-radius, radius + 1):
                    assert cone.value(time, position) == rows[time].get(position, 0)


def test_bitparallel_completion_matches_literal_cone_exhaustively() -> None:
    for depth in range(9):
        for centre in product((0, 1), repeat=depth + 1):
            for right in product((0, 1), repeat=depth):
                assert completion_prefix_bitparallel(centre, right) == (
                    completion_prefix(centre, right)
                )
