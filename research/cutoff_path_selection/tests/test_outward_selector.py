from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
INHERITED = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(INHERITED))

import optimal_multiplicity as optimal
import outward_selector as selector


def test_target_and_parent_conventions() -> None:
    assert selector.left_preferred_target({-7, -2, 1, 4}) == -2
    assert selector.left_preferred_target({1, 4}) == 1
    layers = ({-4, -2}, {-3, -2}, {-2})
    assert selector.outward_parent_path(layers) == (-4, -3, -2)


def test_selector_is_real_and_injective_on_small_exact_grid() -> None:
    maxima = optimal.load_maxima(optimal.DEFAULT_TABLE)
    for width in range(0, 3):
        for period in range(1, 4):
            maximum = optimal.maximum_for(maxima, period, width)
            for word in range(1, 1 << (2 * width + 1)):
                _trace, defects, _failure = optimal.packed_instance(
                    word, width, period, maximum
                )
                for horizon in range(len(defects)):
                    layers = defects[: horizon + 1]
                    path = selector.outward_parent_path(layers)
                    assert all(
                        coordinate in layer
                        for coordinate, layer in zip(path, layers)
                    )
                    assert all(
                        abs(child - parent) <= 1
                        for parent, child in zip(path, path[1:])
                    )
                    assert (
                        selector.path_multiplicity(path, period, width)
                        <= 1
                    )


def test_opposite_parent_hostile_witness_and_outward_repair() -> None:
    word, period, width, horizon = 4433, 2, 9, 7
    maximum = optimal.maximum_for(
        optimal.load_maxima(optimal.DEFAULT_TABLE), period, width
    )
    _trace, defects, _failure = optimal.packed_instance(
        word, width, period, maximum
    )
    layers = defects[: horizon + 1]
    path = selector.outward_parent_path(layers)
    assert path == (-11, -12, -11, -10, -9, -8, -7, -6)
    assert selector.path_multiplicity(path, period, width) == 1


def test_proper_collision_normal_form_on_synthetic_selected_path() -> None:
    # A selected negative path with a repeated left-clipped colour.  These
    # layers are geometric, not claimed to be a Rule 30 product orbit.
    period, width = 2, 3
    path = (-1, -2, -3, -4)
    layers = ({-1}, {-2}, {-3}, {-4})
    forms = selector.proper_collision_normal_form(
        path, layers, period, width
    )
    assert len(forms) == 1
    assert forms[0]["defect_parent_patterns"] == (
        (0, 0, 1),
        (0, 0, 1),
    )
