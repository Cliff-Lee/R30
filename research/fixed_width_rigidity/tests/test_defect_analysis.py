from __future__ import annotations

import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "fixed_width_rigidity" / "scripts"))

import core
import defect_analysis


def test_product_transition_catalogue_matches_literal_components() -> None:
    catalogue = defect_analysis.local_transition_catalogue()
    assert len(catalogue["all_64_transitions"]) == 64
    assert catalogue["defect_output_without_any_defect_parent"] == 0
    for triple in itertools.product(range(4), repeat=3):
        output = defect_analysis.product_output(triple)
        expected_a = core.rule30(*(state >> 1 for state in triple))
        expected_b = core.rule30(*(state & 1 for state in triple))
        assert output == (expected_a << 1) | expected_b


def test_local_forced_charge_counts() -> None:
    catalogue = defect_analysis.local_transition_catalogue()
    assert catalogue["positive_side_forced_charge_count"] == 16
    assert catalogue["negative_side_forced_charge_count"] == 12


def test_minimum_path_charge_diversity_on_toy_layers() -> None:
    result = defect_analysis.minimum_path_charge_diversity(
        [
            frozenset({2}),
            frozenset({1}),
            frozenset({1}),
            frozenset({0}),
        ],
        3,
    )
    assert result["minimum_cost"] == 1
    assert result["maximum_distinct_charged_absolute_locations"] == 1
    assert result["best_path"] == (2, 1, 1, 0)
