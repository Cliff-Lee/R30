from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "fixed_width_rigidity" / "scripts"))

import graph


def test_reachable_includes_start_and_target_only_nodes() -> None:
    edges = {"a": ["b"], "b": ["c"], "x": ["y"]}
    assert graph.reachable(edges, ["a"]) == frozenset({"a", "b", "c"})


def test_tarjan_scc_partition() -> None:
    edges = {
        0: [1],
        1: [2],
        2: [0, 3],
        3: [4],
        4: [3, 5],
    }
    components = {frozenset(component) for component in graph.strongly_connected_components(edges)}
    assert components == {
        frozenset({0, 1, 2}),
        frozenset({3, 4}),
        frozenset({5}),
    }


def test_topological_order_and_height() -> None:
    edges = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}
    order = graph.topological_order(edges)
    positions = {node: i for i, node in enumerate(order)}
    assert all(positions[source] < positions[target] for source in edges for target in edges[source])
    assert graph.dag_longest_path_height(edges) == 2


def test_cycle_is_rejected_by_topological_sort() -> None:
    try:
        graph.topological_order({0: [1], 1: [0]})
    except ValueError as error:
        assert "cycle" in str(error)
    else:
        raise AssertionError("cycle was not rejected")

