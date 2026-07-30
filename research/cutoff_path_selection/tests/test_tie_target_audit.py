from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
INHERITED = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(INHERITED))

import optimal_multiplicity as optimal
import tie_target_audit as audit


def test_nearest_radius_targets_keep_both_signs_on_tie() -> None:
    assert audit.nearest_radius_targets({-7, -2, 2, 5}) == (-2, 2)
    assert audit.nearest_radius_targets({-7, -3, 2, 5}) == (2,)


def test_first_hostile_target_failure_is_rescued_by_other_sign() -> None:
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
    assert result["targets"] == (-2, 2)
    by_target = {
        item["target"]: item for item in result["target_results"]
    }
    assert by_target[2]["injective_path"] is None
    assert by_target[-2]["injective_path"] is not None
    assert by_target[-2]["injective_minimum_path"] is not None
    assert result["some_nearest_target_injective"]
    assert result["some_nearest_target_minimum_injective"]


def test_small_targeted_run_has_no_all_target_failure() -> None:
    result = audit.run(period=2, width=2, witness_cap=1)
    assert result["counts"].get("all_nearest_target_failure", 0) == 0
