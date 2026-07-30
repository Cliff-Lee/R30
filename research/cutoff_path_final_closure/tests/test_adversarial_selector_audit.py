from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_final_closure" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import adversarial_selector_audit as audit


def test_packed_instances_match_literal_exhaustively_small() -> None:
    maxima = audit.load_maxima()
    for width in range(0, 3):
        for period in range(1, 4):
            maximum = audit.maximum_for(maxima, period, width)
            for word in audit.exhaustive_words(width):
                _trace, packed_defects, packed_failure = (
                    audit.packed.packed_instance(
                        word, width, period, maximum
                    )
                )
                literal_defects, literal_failure = (
                    audit.independent_instance(
                        word, width, period, maximum
                    )
                )
                assert packed_failure == literal_failure
                assert tuple(packed_defects) == literal_defects


def test_audit_case_counts_every_admissible_cutoff() -> None:
    result = audit.audit_case(
        period=2,
        width=2,
        maximum=4,
        words=audit.exhaustive_words(2),
        independent_crosscheck_limit=31,
    )
    counts = result["counts"]
    literal_cutoffs = 0
    for word in audit.exhaustive_words(2):
        _defects, failure = audit.independent_instance(
            word, 2, 2, 4
        )
        literal_cutoffs += failure
    assert counts["configuration_periods"] == 31
    assert counts["admissible_cutoffs"] == literal_cutoffs
    assert counts.get("selector_collisions", 0) == 0


def test_word_sample_is_deterministic_and_mixed() -> None:
    first = audit.word_sample(8, 256, 12345)
    second = audit.word_sample(8, 256, 12345)
    assert first == second
    assert len(first) == 256
    weights = {word.bit_count() for word in first}
    assert min(weights) == 1
    assert max(weights) == 17
    assert len(weights) > 5


def test_collision_profile_detects_all_four_geometries() -> None:
    witnesses = audit.independent.witness_specifications()
    expected = {
        "empty_negative_outer_ray": "empty",
        "proper_negative_001_zero": "proper_negative",
        "proper_positive_100": "proper_positive",
        "full_nonselected_collision": "full",
    }
    for specification in witnesses:
        multiplicity, collisions = audit.collision_profile(
            specification["path"],
            specification["p"],
            specification["W"],
        )
        assert multiplicity == 2
        assert {collision["kind"] for collision in collisions} == {
            expected[specification["name"]]
        }
