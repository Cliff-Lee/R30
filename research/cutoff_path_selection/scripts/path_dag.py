#!/usr/bin/env python3
"""Exact finite-horizon Rule 30 defect-path DAG.

Vertices are actual product disagreements.  Edges join adjacent disagreement
sites in consecutive layers; they are not Boolean-derivative influence edges.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Iterable, Sequence

import audit_inherited as literal

VertexKey = tuple[int, int]  # (time, coordinate)


@dataclass(frozen=True)
class EdgeRecord:
    source: VertexKey
    target: VertexKey
    charged: bool
    parent_offset_from_child: int
    parent_product_state: str
    child_product_state: str


@dataclass(frozen=True)
class VertexRecord:
    key: VertexKey
    time: int
    coordinate: int
    phase: int
    A_cone: tuple[int, int] | None
    product_state: str
    A_neighbourhood: str | None
    B_neighbourhood: str | None
    valid_parent_coordinates: tuple[int, ...]
    valid_child_coordinates: tuple[int, ...]
    incoming_charged_by_parent: tuple[tuple[int, bool], ...]
    distance_from_centre: int
    declared_left_edge_distance: int
    declared_right_edge_distance: int
    actual_left_edge_distance: int
    actual_right_edge_distance: int
    minimum_charge_to_reach: int
    minimum_remaining_charge_to_target: int | None
    on_minimum_charge_route_to_target: bool


@dataclass(frozen=True)
class PathDAG:
    period: int
    width: int
    horizon: int
    initial: tuple[int, ...]
    actual_support: tuple[int, int]
    target: int
    minimum_target_charge: int
    layers: tuple[tuple[int, ...], ...]
    vertices: tuple[VertexRecord, ...]
    edges: tuple[EdgeRecord, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def bit(row: Iterable[int], coordinate: int) -> int:
    return int(coordinate in row)


def product_state(
    rows: Sequence[Iterable[int]], period: int, time_index: int, coordinate: int
) -> str:
    return (
        f"{bit(rows[time_index], coordinate)}"
        f"{bit(rows[time_index + period], coordinate)}"
    )


def neighbourhood(row: Iterable[int], coordinate: int) -> str:
    return "".join(
        str(bit(row, location))
        for location in (coordinate - 1, coordinate, coordinate + 1)
    )


def nearest_target(layer: Iterable[int]) -> int:
    current = tuple(layer)
    if not current:
        raise ValueError("cutoff layer has no defect")
    return min(current, key=lambda coordinate: (abs(coordinate), -coordinate))


def forward_charge_costs(
    layers: Sequence[Iterable[int]],
) -> list[dict[int, int]]:
    costs = [{coordinate: 0 for coordinate in layers[0]}]
    for layer in layers[1:]:
        next_costs: dict[int, int] = {}
        for child in layer:
            candidates = [
                costs[-1][parent] + literal.charge(parent, child)
                for parent in (child - 1, child, child + 1)
                if parent in costs[-1]
            ]
            if candidates:
                next_costs[child] = min(candidates)
        costs.append(next_costs)
    return costs


def backward_charge_costs(
    layers: Sequence[Iterable[int]], target: int
) -> list[dict[int, int]]:
    costs: list[dict[int, int]] = [{} for _ in layers]
    if target not in layers[-1]:
        raise ValueError("target is not a cutoff-layer defect")
    costs[-1] = {target: 0}
    for time_index in range(len(layers) - 2, -1, -1):
        current: dict[int, int] = {}
        for parent in layers[time_index]:
            candidates = [
                literal.charge(parent, child) + costs[time_index + 1][child]
                for child in (parent - 1, parent, parent + 1)
                if child in costs[time_index + 1]
            ]
            if candidates:
                current[parent] = min(candidates)
        costs[time_index] = current
    return costs


def build_path_dag(
    initial: Iterable[int],
    period: int,
    width: int,
    horizon: int,
    target: int | None = None,
) -> PathDAG:
    """Construct the complete defect DAG and nearest-target cost metadata."""

    current = frozenset(initial)
    if not current:
        raise ValueError("initial configuration must be nonzero")
    if any(abs(coordinate) > width for coordinate in current):
        raise ValueError("initial configuration lies outside [-W,W]")
    if period <= 0 or horizon < 0:
        raise ValueError("period must be positive and horizon nonnegative")
    rows = literal.evolution(current, horizon + period)
    defects = [
        rows[time_index] ^ rows[time_index + period]
        for time_index in range(horizon + 1)
    ]
    if any(0 in layer for layer in defects):
        raise ValueError("centre agreement does not hold through H")
    if any(not layer for layer in defects):
        raise AssertionError("nonzero finite support produced an empty defect layer")
    chosen_target = nearest_target(defects[-1]) if target is None else target
    if chosen_target not in defects[-1]:
        raise ValueError("selected target is not a cutoff-layer defect")

    forward = forward_charge_costs(defects)
    backward = backward_charge_costs(defects, chosen_target)
    minimum = forward[-1][chosen_target]
    left, right = min(current), max(current)
    edge_records: list[EdgeRecord] = []
    vertex_records: list[VertexRecord] = []
    for time_index, layer in enumerate(defects):
        for coordinate in sorted(layer):
            parents = (
                ()
                if time_index == 0
                else tuple(
                    parent
                    for parent in (coordinate - 1, coordinate, coordinate + 1)
                    if parent in defects[time_index - 1]
                )
            )
            children = (
                ()
                if time_index == horizon
                else tuple(
                    child
                    for child in (coordinate - 1, coordinate, coordinate + 1)
                    if child in defects[time_index + 1]
                )
            )
            if time_index > 0 and not parents:
                raise AssertionError("child defect has no defect parent")
            remaining = backward[time_index].get(coordinate)
            prefix = forward[time_index][coordinate]
            on_minimum = (
                remaining is not None and prefix + remaining == minimum
            )
            vertex_records.append(
                VertexRecord(
                    key=(time_index, coordinate),
                    time=time_index,
                    coordinate=coordinate,
                    phase=time_index % period,
                    A_cone=literal.cone(coordinate, time_index, width),
                    product_state=product_state(
                        rows, period, time_index, coordinate
                    ),
                    A_neighbourhood=(
                        None
                        if time_index == 0
                        else neighbourhood(rows[time_index - 1], coordinate)
                    ),
                    B_neighbourhood=(
                        None
                        if time_index == 0
                        else neighbourhood(
                            rows[time_index - 1 + period], coordinate
                        )
                    ),
                    valid_parent_coordinates=parents,
                    valid_child_coordinates=children,
                    incoming_charged_by_parent=tuple(
                        (
                            parent,
                            bool(literal.charge(parent, coordinate)),
                        )
                        for parent in parents
                    ),
                    distance_from_centre=abs(coordinate),
                    declared_left_edge_distance=coordinate + width,
                    declared_right_edge_distance=width - coordinate,
                    actual_left_edge_distance=coordinate - left,
                    actual_right_edge_distance=right - coordinate,
                    minimum_charge_to_reach=prefix,
                    minimum_remaining_charge_to_target=remaining,
                    on_minimum_charge_route_to_target=on_minimum,
                )
            )
            for child in children:
                edge_records.append(
                    EdgeRecord(
                        source=(time_index, coordinate),
                        target=(time_index + 1, child),
                        charged=bool(literal.charge(coordinate, child)),
                        parent_offset_from_child=coordinate - child,
                        parent_product_state=product_state(
                            rows, period, time_index, coordinate
                        ),
                        child_product_state=product_state(
                            rows, period, time_index + 1, child
                        ),
                    )
                )
    return PathDAG(
        period=period,
        width=width,
        horizon=horizon,
        initial=tuple(sorted(current)),
        actual_support=(left, right),
        target=chosen_target,
        minimum_target_charge=minimum,
        layers=tuple(tuple(sorted(layer)) for layer in defects),
        vertices=tuple(vertex_records),
        edges=tuple(edge_records),
    )


def enumerate_dag_paths(
    dag: PathDAG, minimum_only: bool = False
) -> tuple[tuple[int, ...], ...]:
    """Enumerate all target paths; intended only for small validation cases."""

    allowed_vertices = {
        record.key
        for record in dag.vertices
        if not minimum_only or record.on_minimum_charge_route_to_target
    }
    children: dict[VertexKey, tuple[int, ...]] = {}
    for record in dag.vertices:
        options = tuple(
            child
            for child in record.valid_child_coordinates
            if (record.time + 1, child) in allowed_vertices
        )
        children[record.key] = options
    starts = [
        (coordinate,)
        for coordinate in dag.layers[0]
        if (0, coordinate) in allowed_vertices
    ]
    paths = starts
    for time_index in range(dag.horizon):
        paths = [
            path + (child,)
            for path in paths
            for child in children[(time_index, path[-1])]
        ]
    return tuple(path for path in paths if path[-1] == dag.target)
