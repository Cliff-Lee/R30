from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
INHERITED = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(INHERITED))

import optimal_multiplicity as optimal
import side_target_audit as audit


def test_closest_side_targets() -> None:
    assert audit.closest_side_targets({-8, -2, 1, 7}) == (-2, 1)
    assert audit.closest_side_targets({-8, -2}) == (-2, None)


def test_first_nearest_obstruction_has_good_left_side() -> None:
    word, period, width, horizon = 40149, 2, 9, 12
    maximum = optimal.maximum_for(
        optimal.load_maxima(optimal.DEFAULT_TABLE), period, width
    )
    _trace, defects, _failure = optimal.packed_instance(
        word, width, period, maximum
    )
    result = audit.analyze_layers(
        defects[: horizon + 1], period, width
    )
    assert result["left"]["target"] == -2
    assert result["left"]["injective_minimum_path"] is not None
    assert result["right"]["target"] == 2
    assert result["right"]["injective_path"] is None


def test_left_preference_uses_only_available_side() -> None:
    word, period, width, horizon = 1, 2, 9, 0
    maximum = optimal.maximum_for(
        optimal.load_maxima(optimal.DEFAULT_TABLE), period, width
    )
    _trace, defects, _failure = optimal.packed_instance(
        word, width, period, maximum
    )
    result = audit.analyze_layers(
        defects[: horizon + 1], period, width
    )
    assert result["left"] is not None
    assert result["right"] is None
    assert result["left_preferred"] == result["left"]


def test_unique_nearest_obstruction_has_good_closest_left_side() -> None:
    word, period, width, horizon = 295170, 2, 9, 12
    maximum = optimal.maximum_for(
        optimal.load_maxima(optimal.DEFAULT_TABLE), period, width
    )
    _trace, defects, _failure = optimal.packed_instance(
        word, width, period, maximum
    )
    result = audit.analyze_layers(
        defects[: horizon + 1], period, width
    )
    assert result["left"]["target"] == -3
    assert result["left"]["injective_minimum_path"] is not None
    assert result["right"]["target"] == 2
    assert result["right"]["injective_path"] is None
