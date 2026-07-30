from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_final_closure" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import replay_local_collision_cycles as replay


def test_rule30_truth_table() -> None:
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
    assert {
        neighbourhood: replay.rule30(*neighbourhood)
        for neighbourhood in expected
    } == expected


def test_all_local_cycle_witnesses_replay() -> None:
    payload = replay.build_payload()
    assert payload["witness_count"] == 4
    for witness in payload["witnesses"]:
        assert witness["centre_agreement_through_H"]
        assert witness["path_is_real"]
        assert witness["charged_collisions"]
        assert not witness["stored_path_is_selector"]
        assert not witness["selector_collisions"]


def test_negative_proper_strip_forces_zero_product_centres() -> None:
    witness = replay.replay_specification(
        replay.witness_specifications()[1]
    )
    for record in witness["records"][1:]:
        assert tuple(record["defect_parent_pattern"]) == (0, 0, 1)
        assert record["parent_layer_product_centre"] == "00"


def test_positive_proper_strip_has_distinct_local_algebra() -> None:
    witness = replay.replay_specification(
        replay.witness_specifications()[2]
    )
    for record in witness["records"][1:]:
        assert tuple(record["defect_parent_pattern"]) == (1, 0, 0)
    # Unlike 001, the 100 pattern permits an output defect for either
    # equal parent-layer centre product state.
    possible_equal_centres = set()
    for a_left in (0, 1):
        for a_centre in (0, 1):
            for a_right in (0, 1):
                a = (a_left, a_centre, a_right)
                for b_left in (0, 1):
                    b = (b_left, a_centre, a_right)
                    disagreement = tuple(x ^ y for x, y in zip(a, b))
                    output_defect = replay.rule30(*a) ^ replay.rule30(*b)
                    if disagreement == (1, 0, 0) and output_defect:
                        possible_equal_centres.add(
                            f"{a_centre}{a_centre}"
                        )
    assert possible_equal_centres == {"00", "11"}


def test_full_collision_changes_local_product_data() -> None:
    witness = replay.replay_specification(
        replay.witness_specifications()[3]
    )
    collision = witness["charged_collisions"][0]
    earlier = collision["earlier_time"]
    later = collision["later_time"]
    records = witness["records"]
    assert records[earlier]["cone"] == (-1, 1)
    assert records[later]["cone"] == (-1, 1)
    assert records[earlier]["phase"] == records[later]["phase"]
    assert (
        records[earlier]["product_neighbourhood"]
        != records[later]["product_neighbourhood"]
    )
