#!/usr/bin/env python3
"""Build exact finite-height and globally-period-two Rule 30 transducers."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any

from p2_common import (
    Block,
    bits_from_int,
    finite_height_triple_is_legal,
    reconstruct_left_column,
    triple_is_legal,
)

BLOCKS: tuple[Block, ...] = ((0, 0), (0, 1), (1, 0), (1, 1))
State = tuple[Block, Block]


def periodic_graph() -> dict[State, list[State]]:
    graph: dict[State, list[State]] = {
        (left, centre): [] for left in BLOCKS for centre in BLOCKS
    }
    for left, centre, right in itertools.product(BLOCKS, repeat=3):
        if triple_is_legal(left, centre, right):
            graph[(left, centre)].append((centre, right))
    return graph


def strongly_connected_components(
    graph: dict[State, list[State]],
) -> list[list[State]]:
    index = 0
    stack: list[State] = []
    on_stack: set[State] = set()
    indices: dict[State, int] = {}
    lowlinks: dict[State, int] = {}
    components: list[list[State]] = []

    def visit(node: State) -> None:
        nonlocal index
        indices[node] = index
        lowlinks[node] = index
        index += 1
        stack.append(node)
        on_stack.add(node)
        for neighbour in graph[node]:
            if neighbour not in indices:
                visit(neighbour)
                lowlinks[node] = min(lowlinks[node], lowlinks[neighbour])
            elif neighbour in on_stack:
                lowlinks[node] = min(lowlinks[node], indices[neighbour])
        if lowlinks[node] == indices[node]:
            component: list[State] = []
            while True:
                member = stack.pop()
                on_stack.remove(member)
                component.append(member)
                if member == node:
                    break
            components.append(sorted(component))

    for node in graph:
        if node not in indices:
            visit(node)
    return sorted(components, key=lambda component: (len(component), component))


def serialise_block(block: Block) -> str:
    return f"{block[0]}{block[1]}"


def serialise_state(state: State) -> str:
    return f"{serialise_block(state[0])}|{serialise_block(state[1])}"


def finite_height_counts(height: int) -> dict[str, int]:
    if height < 1:
        raise ValueError("height must be positive")
    if height > 7:
        raise ValueError("explicit enumeration is capped at height 7")
    columns = [bits_from_int(value, height) for value in range(1 << height)]
    legal = 0
    reconstructed = 0
    for centre in columns:
        for right in columns:
            prefix = reconstruct_left_column(centre, right)
            for terminal in (0, 1):
                left = prefix + (terminal,)
                assert finite_height_triple_is_legal(left, centre, right)
                reconstructed += 1
    for left, centre, right in itertools.product(columns, repeat=3):
        legal += int(finite_height_triple_is_legal(left, centre, right))
    assert legal == reconstructed
    return {
        "height": height,
        "columns": len(columns),
        "legal_triples": legal,
        "left_reconstructions": reconstructed,
    }


def build_report(pattern: str, depth: int, finite_height: int | None) -> dict[str, Any]:
    if pattern not in {"01", "10"}:
        raise ValueError("pattern must be 01 or 10")
    graph = periodic_graph()
    components = strongly_connected_components(graph)
    report: dict[str, Any] = {
        "status": "OBSERVED_EXACT_FINITE_GRAPH",
        "scope": (
            "SCC and depth results below concern the restriction in which every "
            "spatial column is exactly period two. They do not describe every "
            "orbit having only B_0(k) fixed."
        ),
        "pattern": pattern,
        "spatial_path_depth": depth,
        "states": len(graph),
        "edges": sum(map(len, graph.values())),
        "allowed_triples": sum(map(len, graph.values())),
        "sccs": [
            [serialise_state(state) for state in component]
            for component in components
        ],
        "cyclic_scc_count": sum(
            len(component) > 1
            or any(node in graph[node] for node in component)
            for component in components
        ),
        "centre_incident_states": sorted(
            serialise_state(state)
            for state in graph
            if serialise_block(state[0]) == pattern
            or serialise_block(state[1]) == pattern
        ),
    }
    if finite_height is not None:
        report["finite_height_transducer"] = finite_height_counts(finite_height)
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pattern", choices=("01", "10"), default="01")
    parser.add_argument("--depth", type=int, default=200)
    parser.add_argument("--finite-height", type=int)
    parser.add_argument("--emit", type=Path)
    args = parser.parse_args()
    report = build_report(args.pattern, args.depth, args.finite_height)
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.emit:
        args.emit.parent.mkdir(parents=True, exist_ok=True)
        args.emit.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
