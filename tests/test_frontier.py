from __future__ import annotations

from rule30proof.frontier import build_frontier_graph, strongly_connected_components


def test_tarjan_detects_cycle_and_singleton() -> None:
    adjacency = {"a": {"b"}, "b": {"a"}, "c": set()}
    assert strongly_connected_components(set(adjacency), adjacency) == [["a", "b"], ["c"]]


def test_graph_from_synthetic_motifs_reports_cycle() -> None:
    record = {
        "run_id": "synthetic",
        "analysis": {
            "boundary_motifs": [
                {"time": 0, "side": "left", "coordinate": -1, "product": "00 01 00"},
                {"time": 1, "side": "left", "coordinate": -2, "product": "00 10 00"},
                {"time": 2, "side": "left", "coordinate": -3, "product": "00 01 00"},
            ]
        },
    }
    graph = build_frontier_graph([record])
    assert len(graph["nodes"]) == 2
    assert len(graph["edges"]) == 2
    assert graph["nontrivial_cycles"][0]["kind"] == "multi-node-scc"

