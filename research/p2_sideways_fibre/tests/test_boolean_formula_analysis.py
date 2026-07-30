from __future__ import annotations

from research.p2_sideways_fibre.scripts.boolean_formula_analysis import (
    essential_variables,
    minimal_dependency_radius,
    verify_anf,
)


def test_exact_anf_reconstruction_through_depth_eight() -> None:
    for epsilon in (0, 1):
        for distance in range(1, 9):
            assert verify_anf(epsilon, distance) == 1 << distance


def test_exact_small_dependency_sets() -> None:
    assert essential_variables(0, 1) == (1,)
    assert essential_variables(0, 2) == (1,)
    assert essential_variables(0, 3) == (1, 2, 3)
    assert essential_variables(0, 4) == ()
    assert essential_variables(1, 1) == ()
    assert essential_variables(1, 2) == (1, 2)
    assert essential_variables(1, 3) == (1, 2)
    assert essential_variables(1, 4) == (1, 2, 3, 4)
    assert minimal_dependency_radius(0, 4) == 0
    assert minimal_dependency_radius(1, 4) == 4
