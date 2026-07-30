from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "fixed_width_rigidity" / "scripts"))

import causal_label_audit
import core


def test_tight_case_step_labels_and_repetitions() -> None:
    payload = json.loads(
        (
            ROOT
            / "research"
            / "fixed_width_rigidity"
            / "data"
            / "phase1-results.json"
        ).read_text(encoding="utf-8")
    )
    case = causal_label_audit.tight_case(payload)
    assert case["path"] == (2, 1, 1, 2, 2, 1, 1, 2, 1, 0)
    assert case["minimum_noninward_steps"] == 5
    assert case["all_minimum_paths"]["count"] == 2
    assert all(
        not item["label_summary"]["labels"]["coordinate"]["distinct"]
        for item in case["all_minimum_paths"]["paths"]
    )
    charged = [record for record in case["step_records"] if record["charged"]]
    assert [record["time"] for record in charged] == [2, 3, 4, 6, 7]
    assert [record["coordinate"] for record in charged] == [1, 2, 2, 1, 2]
    labels = case["label_summary"]["labels"]
    assert not labels["coordinate"]["distinct"]
    assert not labels["coordinate_phase"]["distinct"]
    assert labels["coordinate_phase_product_state"]["distinct"]
    assert not labels["directed_local_transition"]["distinct"]


def test_recorded_neighbourhoods_replay_rule30() -> None:
    word, width, period, failure = 527, 5, 4, 9
    rows, offset = core.packed_rows(word, -width, width, failure + period)
    path = (2, 1, 1, 2, 2, 1, 1, 2, 1, 0)
    records = causal_label_audit.step_records(
        rows, offset, period, width, path
    )
    for record in records[1:]:
        a_output = core.rule30(*record["A_rule30_neighbourhood"])
        b_output = core.rule30(*record["B_rule30_neighbourhood"])
        assert f"{a_output}{b_output}" == record["product_state"]


def test_local_transition_graph_contains_charged_cycles() -> None:
    result = causal_label_audit.exact_local_path_transition_graph(4, "positive")
    assert result["nodes"] > 0
    assert result["charged_nodes"] > 0
    assert result["cyclic_components_containing_charged_node"] > 0
    positive = causal_label_audit.directed_transition_type_catalogue(
        "positive"
    )
    negative = causal_label_audit.directed_transition_type_catalogue(
        "negative"
    )
    assert (positive["directed_types"], positive["charged_types"]) == (52, 36)
    assert (negative["directed_types"], negative["charged_types"]) == (52, 32)


def test_minimum_path_enumeration_and_failed_cycle_splice() -> None:
    word, width, period, failure = 527, 5, 4, 9
    rows, offset = core.packed_rows(word, -width, width, failure + period)
    layers = causal_label_audit.layers_for_case(
        rows, offset, period, failure
    )
    paths, truncated = causal_label_audit.enumerate_minimum_paths(
        layers, failure
    )
    assert not truncated
    assert len(paths) == 2
    assert all(
        causal_label_audit.segment_charge(path, 0, failure) == 5
        for path in paths
    )
    canonical = (2, 1, 1, 2, 2, 1, 1, 2, 1, 0)
    attempts = causal_label_audit.cycle_deletion_attempts(
        rows,
        offset,
        period,
        width,
        canonical,
        "coordinate_phase",
    )
    assert attempts
    assert all(not attempt["splice_is_causal"] for attempt in attempts)
    assert all(
        not attempt["strict_charge_reduction_available"]
        for attempt in attempts
    )


def test_trajectory_summary_empty_and_repeated_labels() -> None:
    assert causal_label_audit.trajectory_label_summary([])["charged_steps"] == 0
    records = [
        {"charged": True, "time": 1, "labels": {name: 0 for name in causal_label_audit.LABEL_ORDER}},
        {"charged": True, "time": 2, "labels": {name: 0 for name in causal_label_audit.LABEL_ORDER}},
    ]
    summary = causal_label_audit.trajectory_label_summary(records)
    assert all(
        not summary["labels"][name]["distinct"]
        for name in causal_label_audit.LABEL_ORDER
    )
