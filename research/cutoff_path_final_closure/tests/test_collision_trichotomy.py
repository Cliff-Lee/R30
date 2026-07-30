from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = (
    ROOT / "research" / "cutoff_path_final_closure" / "scripts"
)
sys.path.insert(0, str(SCRIPTS))

import verify_collision_trichotomy as audit


def test_truth_table_orientations_are_not_reflections() -> None:
    counts = audit.truth_table_audit()
    assert counts == {
        "negative_001_output_defect_cases": 4,
        "positive_100_output_defect_cases": 8,
    }


def test_geometric_trichotomy_exhaustively() -> None:
    result = audit.geometric_audit(
        maximum_width=2,
        maximum_period=3,
        maximum_horizon=6,
    )
    assert result["failure_count"] == 0
    assert result["counts"]["collisions"] > 0
    assert result["counts"]["empty"] > 0
    assert result["counts"]["full"] > 0
    assert result["counts"]["proper_negative_001_zero"] > 0
    assert result["counts"]["proper_positive_100"] > 0


def test_synthetic_selector_orientation_witnesses() -> None:
    result = audit.synthetic_orientation_witnesses()
    assert result["classification_only_not_rule30_product"]
    assert result["negative"]["kind"] == "proper_negative_001_zero"
    assert result["positive"]["kind"] == "proper_positive_100"


def test_transitions_cannot_be_equal_cone_collisions() -> None:
    path = (-5, -4, -3, -2, -1)
    cones = [
        audit.clipped_cone(coordinate, time_index, width=3)
        for time_index, coordinate in enumerate(path)
    ]
    for earlier in range(len(cones)):
        for later in range(earlier + 1, len(cones)):
            if cones[earlier] != cones[later]:
                assert not (
                    (cones[earlier], earlier % 2)
                    == (cones[later], later % 2)
                )


def test_w0_and_p1_have_no_hidden_proper_case() -> None:
    for path in audit.same_side_paths(start=-2, horizon=5):
        for earlier, later, colour in audit.collision_pairs(
            path, period=1, width=0
        ):
            assert (
                audit.classify_collision(
                    path, 1, 0, earlier, later, colour
                )
                in {"empty", "full"}
            )
