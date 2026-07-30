from __future__ import annotations

import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "cutoff_path_selection" / "scripts"))

import audit_inherited as audit


def test_literal_rule30_truth_table() -> None:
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
        triple: audit.rule30(*triple)
        for triple in itertools.product((0, 1), repeat=3)
    } == expected


def test_brute_paths_and_minimum_costs() -> None:
    layers = [
        {-2, 1},
        {-1, 1, 2},
        {-1, 0, 1},
    ]
    paths = audit.enumerate_paths(layers, target=0)
    assert paths
    costs = audit.minimum_charge_costs(layers)
    assert costs[-1][0] == min(audit.path_charge(path) for path in paths)


def test_tiny_synthetic_audit() -> None:
    result = audit.audit_synthetic_family(
        coordinates=(-1, 0, 1), final_time=2, periods=(1, 2)
    )
    assert result["layered_graphs"] == 7**3
    assert result["reachable_targets"] > 0
    assert result["failure_count"] == 0


def test_tiny_rule30_audit() -> None:
    result = audit.audit_rule30(
        maximum_width=2, maximum_period=3, horizon_cap=7
    )
    assert result["configuration_periods"] == (1 + 7 + 31) * 3
    assert result["agreement_cutoffs"] > 0
    assert result["failure_count"] == 0


def test_nested_cone_audit() -> None:
    result = audit.audit_nested_cones(
        maximum_width=2, maximum_period=3, maximum_horizon=4
    )
    assert result["nearest_neighbour_paths"] > 0
    assert result["failure_count"] == 0
