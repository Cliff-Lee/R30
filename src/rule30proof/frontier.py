"""Build and analyze a graph of observed defect-boundary motifs."""

from __future__ import annotations

import hashlib
import json
from collections import defaultdict, deque
from pathlib import Path
from typing import Any


def motif_key(side: str, product: str) -> str:
    return f"{side}|{product}"


def _node_id(key: str) -> str:
    return "m" + hashlib.sha256(key.encode("ascii")).hexdigest()[:12]


def strongly_connected_components(
    nodes: set[str], adjacency: dict[str, set[str]]
) -> list[list[str]]:
    """Tarjan's algorithm with deterministic traversal and output."""

    index = 0
    indices: dict[str, int] = {}
    lowlinks: dict[str, int] = {}
    stack: list[str] = []
    on_stack: set[str] = set()
    components: list[list[str]] = []

    def visit(node: str) -> None:
        nonlocal index
        indices[node] = index
        lowlinks[node] = index
        index += 1
        stack.append(node)
        on_stack.add(node)
        for successor in sorted(adjacency.get(node, set())):
            if successor not in indices:
                visit(successor)
                lowlinks[node] = min(lowlinks[node], lowlinks[successor])
            elif successor in on_stack:
                lowlinks[node] = min(lowlinks[node], indices[successor])
        if lowlinks[node] == indices[node]:
            component: list[str] = []
            while True:
                member = stack.pop()
                on_stack.remove(member)
                component.append(member)
                if member == node:
                    break
            components.append(sorted(component))

    for node in sorted(nodes):
        if node not in indices:
            visit(node)
    return sorted(components, key=lambda component: (component[0], len(component)))


def build_frontier_graph(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Add edges for successive observations of the same model frontier."""

    observations: dict[str, int] = defaultdict(int)
    edge_counts: dict[tuple[str, str], int] = defaultdict(int)
    starts: set[str] = set()
    contributing_runs: list[str] = []
    for record in records:
        analysis = record.get("analysis")
        if not analysis:
            continue
        contributing_runs.append(record.get("run_id", "unknown"))
        by_side: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for motif in analysis.get("boundary_motifs", []):
            by_side[motif["side"]].append(motif)
        for side, motifs in sorted(by_side.items()):
            motifs.sort(key=lambda item: (item["time"], item["coordinate"]))
            if not motifs:
                continue
            keys = [motif_key(side, motif["product"]) for motif in motifs]
            starts.add(keys[0])
            for key in keys:
                observations[key] += 1
            for previous, current, a, b in zip(keys, keys[1:], motifs, motifs[1:]):
                if b["time"] == a["time"] + 1:
                    edge_counts[(previous, current)] += 1

    nodes = set(observations)
    adjacency: dict[str, set[str]] = defaultdict(set)
    for source, target in edge_counts:
        adjacency[source].add(target)
    reachable: set[str] = set(starts)
    queue = deque(sorted(starts))
    while queue:
        node = queue.popleft()
        for successor in sorted(adjacency.get(node, set())):
            if successor not in reachable:
                reachable.add(successor)
                queue.append(successor)
    components = strongly_connected_components(reachable, adjacency)
    cyclic_components = [
        component
        for component in components
        if len(component) > 1 or (len(component) == 1 and component[0] in adjacency.get(component[0], set()))
    ]
    ids = {key: _node_id(key) for key in nodes}
    return {
        "schema_version": 1,
        "contributing_runs": sorted(contributing_runs),
        "nodes": [
            {
                "id": ids[key],
                "key": key,
                "side": key.split("|", 1)[0],
                "product": key.split("|", 1)[1],
                "observations": observations[key],
                "reachable": key in reachable,
            }
            for key in sorted(nodes)
        ],
        "edges": [
            {
                "source": ids[source],
                "target": ids[target],
                "source_key": source,
                "target_key": target,
                "observations": edge_counts[(source, target)],
            }
            for source, target in sorted(edge_counts)
        ],
        "reachable_sccs": [[ids[key] for key in component] for component in components],
        "nontrivial_cycles": [
            {
                "node_ids": [ids[key] for key in component],
                "keys": component,
                "kind": "self-loop" if len(component) == 1 else "multi-node-scc",
            }
            for component in cyclic_components
        ],
        "interpretation": (
            "Edges are empirical transitions between radius-limited motifs. "
            "Cycles are finite evidence only, not a proof that a full CA frontier can cycle."
        ),
    }


def load_records(paths: list[str | Path]) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for path in paths:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        if isinstance(data, list):
            records.extend(data)
        else:
            records.append(data)
    return records


def graph_to_dot(graph: dict[str, Any]) -> str:
    """Return a Graphviz DOT rendering with short stable node identifiers."""

    lines = ["digraph frontier {", "  rankdir=LR;"]
    for node in graph["nodes"]:
        label = f'{node["side"]}: {node["product"]}\\nobs={node["observations"]}'
        lines.append(f'  {node["id"]} [label="{label}"];')
    for edge in graph["edges"]:
        lines.append(
            f'  {edge["source"]} -> {edge["target"]} '
            f'[label="{edge["observations"]}"];'
        )
    lines.append("}")
    return "\n".join(lines) + "\n"

