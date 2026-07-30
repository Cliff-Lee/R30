#!/usr/bin/env python3
"""Small dependency-free directed-graph algorithms used by the campaign."""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

Node = TypeVar("Node", bound=Hashable)


def normalized_graph(
    edges: Mapping[Node, Iterable[Node]],
) -> dict[Node, tuple[Node, ...]]:
    """Include target-only nodes and remove duplicate outgoing edges."""

    nodes = set(edges)
    for targets in edges.values():
        nodes.update(targets)
    return {
        node: tuple(sorted(set(edges.get(node, ())), key=repr))
        for node in sorted(nodes, key=repr)
    }


def reachable(
    edges: Mapping[Node, Iterable[Node]], starts: Iterable[Node]
) -> frozenset[Node]:
    """Return all vertices reachable from a set of starts."""

    graph = normalized_graph(edges)
    seen: set[Node] = set()
    queue = deque(starts)
    while queue:
        node = queue.popleft()
        if node in seen:
            continue
        seen.add(node)
        queue.extend(graph.get(node, ()))
    return frozenset(seen)


def strongly_connected_components(
    edges: Mapping[Node, Iterable[Node]],
) -> tuple[tuple[Node, ...], ...]:
    """Tarjan's SCC algorithm with deterministic output ordering."""

    graph = normalized_graph(edges)
    index = 0
    indices: dict[Node, int] = {}
    lowlink: dict[Node, int] = {}
    stack: list[Node] = []
    on_stack: set[Node] = set()
    components: list[tuple[Node, ...]] = []

    def visit(vertex: Node) -> None:
        nonlocal index
        indices[vertex] = index
        lowlink[vertex] = index
        index += 1
        stack.append(vertex)
        on_stack.add(vertex)
        for target in graph[vertex]:
            if target not in indices:
                visit(target)
                lowlink[vertex] = min(lowlink[vertex], lowlink[target])
            elif target in on_stack:
                lowlink[vertex] = min(lowlink[vertex], indices[target])
        if lowlink[vertex] == indices[vertex]:
            component: list[Node] = []
            while True:
                target = stack.pop()
                on_stack.remove(target)
                component.append(target)
                if target == vertex:
                    break
            components.append(tuple(sorted(component, key=repr)))

    for vertex in graph:
        if vertex not in indices:
            visit(vertex)
    return tuple(sorted(components, key=lambda component: tuple(map(repr, component))))


def topological_order(
    edges: Mapping[Node, Iterable[Node]],
) -> tuple[Node, ...]:
    """Return a topological order, raising ValueError if a cycle exists."""

    graph = normalized_graph(edges)
    indegree = {node: 0 for node in graph}
    for targets in graph.values():
        for target in targets:
            indegree[target] += 1
    queue = deque(sorted((n for n, d in indegree.items() if d == 0), key=repr))
    order: list[Node] = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for target in graph[node]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    if len(order) != len(graph):
        raise ValueError("graph contains a directed cycle")
    return tuple(order)


def dag_longest_path_height(edges: Mapping[Node, Iterable[Node]]) -> int:
    """Number of edges in a longest directed path of an acyclic graph."""

    graph = normalized_graph(edges)
    order = topological_order(graph)
    height = {node: 0 for node in graph}
    for node in reversed(order):
        if graph[node]:
            height[node] = 1 + max(height[target] for target in graph[node])
    return max(height.values(), default=0)

