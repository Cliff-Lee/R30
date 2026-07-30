from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "fixed_width_rigidity" / "scripts"))

import verify_a_cone_phase as verify


def test_independent_truth_table() -> None:
    expected = {
        (0, 0, 0): 0,
        (0, 0, 1): 1,
        (0, 1, 0): 1,
        (0, 1, 1): 1,
        (1, 0, 0): 1,
        (1, 0, 1): 0,
        (1, 1, 0): 0,
        (1, 1, 1): 0,
    }
    assert {
        key: verify.local_rule(*key) for key in expected
    } == expected


def test_independent_minimum_path_collision_detector() -> None:
    # One path 2->1->1->0 has two charged arrivals only if the first edge is
    # counted; here it is inward, so there is no repeated label.
    layers = [
        frozenset({2}),
        frozenset({1}),
        frozenset({1}),
        frozenset({0}),
    ]
    charge, starts, edges = verify.minimum_path_edges(layers, 3)
    assert charge == 1
    assert starts == (2,)
    assert verify.any_minimum_path_collision(edges, period=2, width=3) is None


def test_independent_tiny_exhaustive_case() -> None:
    result = verify.verify_case(period=2, width=1, maximum=4)
    assert result["rows_checked"] == 7
    assert result["unresolved_at_inherited_first_unsat"] == 0
    assert result["first_collisions"] == []
