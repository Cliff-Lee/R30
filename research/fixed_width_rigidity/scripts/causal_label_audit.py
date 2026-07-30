#!/usr/bin/env python3
"""Audit labels and multiplicities on minimum-cost disagreement paths."""

from __future__ import annotations

import argparse
import json
import platform
import shlex
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import core
import defect_analysis
import graph
import phase1

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_PHASE1 = (
    ROOT / "research" / "fixed_width_rigidity" / "data" / "phase1-results.json"
)
DEFAULT_OUTPUT = (
    ROOT / "research" / "fixed_width_rigidity" / "data" / "causal-label-audit.json"
)

LABEL_ORDER = (
    "coordinate",
    "coordinate_phase",
    "coordinate_product_state",
    "coordinate_phase_product_state",
    "edge_distance_phase",
    "associated_initial_support_cell",
    "directed_local_transition",
    "coordinate_phase_state_transition",
    "coordinate_phase_state_A_cone",
    "coordinate_phase_state_B_cone",
    "coordinate_phase_state_both_cones",
    "phase_state_both_cones",
    "directed_transition_A_cone",
    "directed_transition_B_cone",
    "directed_transition_both_cones",
    "A_cone",
    "B_cone",
    "A_cone_phase",
    "A_cone_state",
    "A_cone_phase_state",
    "B_cone_phase",
    "B_cone_state",
    "B_cone_phase_state",
    "both_cones",
    "both_cones_phase",
    "both_cones_state",
    "complete_fixed_boundary_label",
)


def product_state(rows: list[int], offset: int, period: int, time_index: int, coordinate: int) -> str:
    bit = offset + coordinate
    return core.product_label(
        (rows[time_index] >> bit) & 1,
        (rows[time_index + period] >> bit) & 1,
    )


def product_neighbourhood(
    rows: list[int],
    offset: int,
    period: int,
    source_time: int,
    target_coordinate: int,
) -> tuple[tuple[int, int, int], tuple[int, int, int], tuple[str, str, str]]:
    a = tuple(
        (rows[source_time] >> (offset + coordinate)) & 1
        for coordinate in range(target_coordinate - 1, target_coordinate + 2)
    )
    b = tuple(
        (rows[source_time + period] >> (offset + coordinate)) & 1
        for coordinate in range(target_coordinate - 1, target_coordinate + 2)
    )
    product = tuple(
        core.product_label(left, right)
        for left, right in zip(a, b, strict=True)
    )
    return a, b, product  # type: ignore[return-value]


def cone_intersection(
    coordinate: int, depth: int, width: int
) -> tuple[int, int] | None:
    left = max(-width, coordinate - depth)
    right = min(width, coordinate + depth)
    return None if left > right else (left, right)


def direction(parent: int, child: int) -> str:
    if abs(child) < abs(parent):
        return "inward"
    if abs(child) > abs(parent):
        return "outward"
    return "stationary"


def associated_support_cell(
    coordinate: int, time_index: int, period: int, width: int
) -> int:
    """Outward endpoint of the B-component backward cone, clipped to support."""

    if coordinate > 0:
        return min(width, coordinate + time_index + period)
    if coordinate < 0:
        return max(-width, coordinate - time_index - period)
    raise ValueError("a charged arrival cannot be at the centre")


def step_records(
    rows: list[int],
    offset: int,
    period: int,
    width: int,
    path: tuple[int, ...],
) -> list[dict[str, Any]]:
    records = []
    for time_index, coordinate in enumerate(path):
        state = product_state(rows, offset, period, time_index, coordinate)
        record: dict[str, Any] = {
            "time": time_index,
            "coordinate": coordinate,
            "phase_mod_p": time_index % period,
            "product_state": state,
            "left_edge_distance": coordinate + width,
            "right_edge_distance": width - coordinate,
            "A_backward_cone_intersection": cone_intersection(
                coordinate, time_index, width
            ),
            "B_backward_cone_intersection": cone_intersection(
                coordinate, time_index + period, width
            ),
        }
        if time_index == 0:
            record.update(
                {
                    "parent_coordinate": None,
                    "direction": "start",
                    "charged": False,
                    "A_rule30_neighbourhood": None,
                    "B_rule30_neighbourhood": None,
                    "product_neighbourhood": None,
                    "chosen_parent_offset_from_target": None,
                    "labels": None,
                }
            )
        else:
            parent = path[time_index - 1]
            step_direction = direction(parent, coordinate)
            charged = step_direction != "inward"
            a_neighbourhood, b_neighbourhood, product_input = product_neighbourhood(
                rows, offset, period, time_index - 1, coordinate
            )
            parent_offset = parent - coordinate
            directed_transition = (
                "positive" if coordinate > 0 else "negative" if coordinate < 0 else "centre",
                parent_offset,
                product_input,
                state,
            )
            labels = None
            if charged:
                edge_distance = width - abs(coordinate)
                a_cone = cone_intersection(coordinate, time_index, width)
                b_cone = cone_intersection(
                    coordinate, time_index + period, width
                )
                support_cell = associated_support_cell(
                    coordinate, time_index, period, width
                )
                labels = {
                    "coordinate": coordinate,
                    "coordinate_phase": (coordinate, time_index % period),
                    "coordinate_product_state": (coordinate, state),
                    "coordinate_phase_product_state": (
                        coordinate,
                        time_index % period,
                        state,
                    ),
                    "edge_distance_phase": (
                        edge_distance,
                        time_index % period,
                    ),
                    "associated_initial_support_cell": support_cell,
                    "directed_local_transition": directed_transition,
                    "coordinate_phase_state_transition": (
                        coordinate,
                        time_index % period,
                        state,
                        directed_transition,
                    ),
                    "coordinate_phase_state_A_cone": (
                        coordinate,
                        time_index % period,
                        state,
                        a_cone,
                    ),
                    "coordinate_phase_state_B_cone": (
                        coordinate,
                        time_index % period,
                        state,
                        b_cone,
                    ),
                    "coordinate_phase_state_both_cones": (
                        coordinate,
                        time_index % period,
                        state,
                        a_cone,
                        b_cone,
                    ),
                    "phase_state_both_cones": (
                        time_index % period,
                        state,
                        a_cone,
                        b_cone,
                    ),
                    "directed_transition_A_cone": (
                        directed_transition,
                        a_cone,
                    ),
                    "directed_transition_B_cone": (
                        directed_transition,
                        b_cone,
                    ),
                    "directed_transition_both_cones": (
                        directed_transition,
                        a_cone,
                        b_cone,
                    ),
                    "A_cone": a_cone,
                    "B_cone": b_cone,
                    "A_cone_phase": (a_cone, time_index % period),
                    "A_cone_state": (a_cone, state),
                    "A_cone_phase_state": (
                        a_cone,
                        time_index % period,
                        state,
                    ),
                    "B_cone_phase": (b_cone, time_index % period),
                    "B_cone_state": (b_cone, state),
                    "B_cone_phase_state": (
                        b_cone,
                        time_index % period,
                        state,
                    ),
                    "both_cones": (a_cone, b_cone),
                    "both_cones_phase": (
                        a_cone,
                        b_cone,
                        time_index % period,
                    ),
                    "both_cones_state": (a_cone, b_cone, state),
                    "complete_fixed_boundary_label": (
                        coordinate,
                        time_index % period,
                        state,
                        edge_distance,
                        support_cell,
                        a_cone,
                        b_cone,
                        directed_transition,
                    ),
                }
            record.update(
                {
                    "parent_coordinate": parent,
                    "direction": step_direction,
                    "charged": charged,
                    "A_rule30_neighbourhood": a_neighbourhood,
                    "B_rule30_neighbourhood": b_neighbourhood,
                    "product_neighbourhood": product_input,
                    "chosen_parent_offset_from_target": parent_offset,
                    "labels": labels,
                }
            )
        records.append(record)
    return records


def hashable_label(value: Any) -> Any:
    if isinstance(value, list):
        return tuple(hashable_label(item) for item in value)
    if isinstance(value, tuple):
        return tuple(hashable_label(item) for item in value)
    return value


def trajectory_label_summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    charged = [record for record in records if record["charged"]]
    result: dict[str, Any] = {"charged_steps": len(charged), "labels": {}}
    for label_name in LABEL_ORDER:
        values = [
            hashable_label(record["labels"][label_name]) for record in charged
        ]
        counts = Counter(values)
        maximum = max(counts.values(), default=0)
        repetitions = [
            {"label": repr(label), "times": [
                record["time"]
                for record in charged
                if hashable_label(record["labels"][label_name]) == label
            ]}
            for label, count in counts.items()
            if count > 1
        ]
        result["labels"][label_name] = {
            "distinct": maximum <= 1,
            "maximum_multiplicity": maximum,
            "repetitions": repetitions,
        }
    return result


def empty_aggregate() -> dict[str, Any]:
    return {
        label: {
            "trajectories_with_repetition": 0,
            "maximum_multiplicity": 0,
            "smallest_obstruction": None,
            "multiplicity_histogram": Counter(),
        }
        for label in LABEL_ORDER
    }


def update_aggregate(
    aggregate: dict[str, Any],
    summary: dict[str, Any],
    identity: dict[str, Any],
) -> None:
    for label_name in LABEL_ORDER:
        label = summary["labels"][label_name]
        multiplicity = label["maximum_multiplicity"]
        record = aggregate[label_name]
        record["maximum_multiplicity"] = max(
            record["maximum_multiplicity"], multiplicity
        )
        record["multiplicity_histogram"][str(multiplicity)] += 1
        if not label["distinct"]:
            record["trajectories_with_repetition"] += 1
            candidate = {
                **identity,
                "maximum_multiplicity": multiplicity,
                "repetitions": label["repetitions"],
            }
            old = record["smallest_obstruction"]
            key = (
                candidate["W"],
                candidate["p"],
                candidate["word_integer"],
            )
            if old is None or key < (old["W"], old["p"], old["word_integer"]):
                record["smallest_obstruction"] = candidate


def json_aggregate(aggregate: dict[str, Any]) -> dict[str, Any]:
    return {
        label: {
            **record,
            "multiplicity_histogram": dict(record["multiplicity_histogram"]),
        }
        for label, record in aggregate.items()
    }


def audit_all_configurations(
    values: dict[tuple[int, int], int],
    maximum_period: int,
    maximum_width: int,
) -> dict[str, Any]:
    aggregate = empty_aggregate()
    by_case = []
    observed_transition_edges: dict[int, set[tuple[str, str]]] = defaultdict(set)
    observed_transition_nodes: dict[int, set[str]] = defaultdict(set)
    repeated_transition_distance_changes = Counter()
    repeated_transition_phase_gaps = Counter()
    started = time.monotonic()
    for width in range(1, maximum_width + 1):
        periods = range(1, maximum_period + 1)
        steps = max(values[(period, width)] + 1 + period for period in periods)
        case_aggregates = {period: empty_aggregate() for period in periods}
        for word in range(1, 1 << (2 * width + 1)):
            rows, offset = core.packed_rows(word, -width, width, steps)
            trace = [(row >> offset) & 1 for row in rows]
            for period in periods:
                first_failure = next(
                    t
                    for t in range(values[(period, width)] + 2)
                    if trace[t] != trace[t + period]
                )
                path_result = phase1.path_for_rows(
                    rows, offset, period, first_failure
                )
                if path_result is None:
                    raise AssertionError("defect target has no ancestry path")
                records = step_records(
                    rows, offset, period, width, path_result.coordinates
                )
                summary = trajectory_label_summary(records)
                identity = {
                    "p": period,
                    "W": width,
                    "word_integer": word,
                    "word_left_to_right": phase1.bitstring(word, -width, width),
                    "first_failure": first_failure,
                    "path": path_result.coordinates,
                }
                update_aggregate(aggregate, summary, identity)
                update_aggregate(
                    case_aggregates[period], summary, identity
                )
                transitions = [
                    repr(record["labels"]["directed_local_transition"])
                    for record in records
                    if record["charged"]
                ]
                observed_transition_nodes[period].update(transitions)
                observed_transition_edges[period].update(
                    zip(transitions, transitions[1:])
                )
                by_transition: dict[Any, list[dict[str, Any]]] = defaultdict(list)
                for record in records:
                    if record["charged"]:
                        by_transition[
                            hashable_label(
                                record["labels"]["directed_local_transition"]
                            )
                        ].append(record)
                for occurrences in by_transition.values():
                    for earlier, later in zip(
                        occurrences, occurrences[1:]
                    ):
                        old_distance = width - abs(earlier["coordinate"])
                        new_distance = width - abs(later["coordinate"])
                        change = new_distance - old_distance
                        repeated_transition_distance_changes[
                            "decreases"
                            if change < 0
                            else "increases"
                            if change > 0
                            else "equal"
                        ] += 1
                        repeated_transition_phase_gaps[
                            str(
                                (later["phase_mod_p"] - earlier["phase_mod_p"])
                                % period
                            )
                        ] += 1
        for period in periods:
            by_case.append(
                {
                    "p": period,
                    "W": width,
                    "nonzero_rows": (1 << (2 * width + 1)) - 1,
                    "labels": json_aggregate(case_aggregates[period]),
                }
            )
    observed_graphs = {}
    for period in range(1, maximum_period + 1):
        edges: dict[str, set[str]] = {
            node: set() for node in observed_transition_nodes[period]
        }
        for source, target in observed_transition_edges[period]:
            edges[source].add(target)
        components = graph.strongly_connected_components(edges)
        observed_graphs[str(period)] = {
            "nodes": len(edges),
            "edges": sum(len(targets) for targets in edges.values()),
            "strongly_connected_components": len(components),
            "cyclic_components": [
                component
                for component in components
                if len(component) > 1
                or (
                    len(component) == 1
                    and component[0] in edges.get(component[0], set())
                )
            ],
        }
    return {
        "claim_status": "PROVED_BOUNDED",
        "domain": {"p": [1, maximum_period], "W": [1, maximum_width]},
        "configuration_period_tests": sum(
            ((1 << (2 * width + 1)) - 1) * maximum_period
            for width in range(1, maximum_width + 1)
        ),
        "labels": json_aggregate(aggregate),
        "by_case": by_case,
        "observed_charged_transition_graphs": observed_graphs,
        "repeated_directed_transition_audit": {
            "edge_distance_change_counts": dict(
                repeated_transition_distance_changes
            ),
            "phase_gap_mod_p_counts": dict(
                repeated_transition_phase_gaps
            ),
            "strictly_decreasing_edge_distance": (
                sum(repeated_transition_distance_changes.values())
                == repeated_transition_distance_changes["decreases"]
            ),
        },
        "elapsed_seconds": time.monotonic() - started,
    }


def audit_extremizers(
    phase1_payload: dict[str, Any], maximum_period: int, maximum_width: int
) -> dict[str, Any]:
    aggregate = empty_aggregate()
    by_case_aggregates: dict[tuple[int, int], dict[str, Any]] = {}
    count = 0
    for case in phase1_payload["symmetric_exhaustive"]["cases"]:
        period = case["p"]
        width = case["W"]
        if period > maximum_period or width > maximum_width:
            continue
        for extremizer in case["extremizers"]:
            word = extremizer["word_integer"]
            first_failure = case["computed_M"] + 1
            rows, offset = core.packed_rows(
                word, -width, width, first_failure + period
            )
            path = tuple(
                extremizer["minimum_noninward_path"]["coordinates"]
            )
            records = step_records(rows, offset, period, width, path)
            summary = trajectory_label_summary(records)
            identity = {
                "p": period,
                "W": width,
                "word_integer": word,
                "word_left_to_right": extremizer["word_left_to_right"],
                "first_failure": first_failure,
                "path": path,
            }
            update_aggregate(aggregate, summary, identity)
            case_aggregate = by_case_aggregates.setdefault(
                (period, width), empty_aggregate()
            )
            update_aggregate(case_aggregate, summary, identity)
            count += 1
    return {
        "claim_status": "PROVED_BOUNDED",
        "extremizers_checked": count,
        "labels": json_aggregate(aggregate),
        "by_case": [
            {
                "p": period,
                "W": width,
                "labels": json_aggregate(case_aggregate),
            }
            for (period, width), case_aggregate in sorted(
                by_case_aggregates.items()
            )
        ],
    }


def minimum_path_dag(
    layers: list[frozenset[int]], target_time: int
) -> tuple[int, dict[int, tuple[int, ...]], dict[int, tuple[int, ...]]]:
    """Return minimum charge and allowed starts/successors for all min paths."""

    forward: list[dict[int, int]] = [{coordinate: 0 for coordinate in layers[0]}]
    for time_index in range(1, target_time + 1):
        costs: dict[int, int] = {}
        for child in layers[time_index]:
            candidates = [
                forward[-1][parent] + int(abs(child) >= abs(parent))
                for parent in (child - 1, child, child + 1)
                if parent in forward[-1]
            ]
            if candidates:
                costs[child] = min(candidates)
        forward.append(costs)
    minimum = forward[target_time][0]
    backward: list[dict[int, int]] = [{} for _ in layers]
    backward[target_time] = {0: 0}
    for time_index in range(target_time - 1, -1, -1):
        costs = {}
        for parent in layers[time_index]:
            candidates = [
                int(abs(child) >= abs(parent)) + backward[time_index + 1][child]
                for child in (parent - 1, parent, parent + 1)
                if child in backward[time_index + 1]
            ]
            if candidates:
                costs[parent] = min(candidates)
        backward[time_index] = costs
    starts = tuple(
        sorted(
            coordinate
            for coordinate in layers[0]
            if backward[0].get(coordinate) == minimum
        )
    )
    successors: dict[int, tuple[int, ...]] = {}
    # Keys are packed as time*(large stride)+coordinate only for a compact
    # JSON-free internal mapping; coordinates may be negative.
    stride = 4 * target_time + 100
    shift = 2 * target_time + 40
    for time_index in range(target_time):
        for parent in layers[time_index]:
            if parent not in forward[time_index]:
                continue
            allowed = tuple(
                child
                for child in (parent - 1, parent, parent + 1)
                if child in backward[time_index + 1]
                and (
                    forward[time_index][parent]
                    + int(abs(child) >= abs(parent))
                    + backward[time_index + 1][child]
                    == minimum
                )
            )
            if allowed:
                successors[time_index * stride + parent + shift] = allowed
    metadata = {
        -1: starts,
        -2: (stride, shift),
    }
    return minimum, metadata, successors


def enumerate_minimum_paths(
    layers: list[frozenset[int]], target_time: int, cap: int = 100_000
) -> tuple[list[tuple[int, ...]], bool]:
    """Enumerate all minimum paths up to a safety cap."""

    _minimum, metadata, successors = minimum_path_dag(layers, target_time)
    starts = metadata[-1]
    stride, shift = metadata[-2]
    paths: list[tuple[int, ...]] = []
    truncated = False

    def visit(time_index: int, path: tuple[int, ...]) -> None:
        nonlocal truncated
        if len(paths) >= cap:
            truncated = True
            return
        if time_index == target_time:
            paths.append(path)
            return
        key = time_index * stride + path[-1] + shift
        for child in successors.get(key, ()):
            visit(time_index + 1, path + (child,))

    for start in starts:
        visit(0, (start,))
    return paths, truncated


def layers_for_case(
    rows: list[int], offset: int, period: int, target_time: int
) -> list[frozenset[int]]:
    defects = core.disagreement_rows(rows, period)
    return [
        frozenset(core.set_bit_positions(defects[time_index], offset))
        for time_index in range(target_time + 1)
    ]


def all_path_label_verification(
    identity: dict[str, Any], label_name: str
) -> dict[str, Any]:
    """Check a canonical obstruction on every minimum path."""

    period = identity["p"]
    width = identity["W"]
    word = identity["word_integer"]
    target_time = identity["first_failure"]
    rows, offset = core.packed_rows(
        word, -width, width, target_time + period
    )
    layers = layers_for_case(rows, offset, period, target_time)
    paths, truncated = enumerate_minimum_paths(layers, target_time)
    multiplicities = []
    injective_paths = []
    for path in paths:
        summary = trajectory_label_summary(
            step_records(rows, offset, period, width, path)
        )
        multiplicity = summary["labels"][label_name]["maximum_multiplicity"]
        multiplicities.append(multiplicity)
        if multiplicity <= 1:
            injective_paths.append(path)
    return {
        "p": period,
        "W": width,
        "word_integer": word,
        "label": label_name,
        "minimum_path_count": len(paths),
        "enumeration_truncated": truncated,
        "minimum_multiplicity_over_minimum_paths": min(
            multiplicities, default=0
        ),
        "maximum_multiplicity_over_minimum_paths": max(
            multiplicities, default=0
        ),
        "injective_minimum_path_count": len(injective_paths),
        "all_minimum_paths_repeat": bool(paths) and not injective_paths,
        "paths": paths if len(paths) <= 32 else None,
    }


def segment_charge(path: tuple[int, ...], start: int, end: int) -> int:
    return sum(
        abs(path[time_index]) >= abs(path[time_index - 1])
        for time_index in range(start + 1, end + 1)
    )


def minimum_segment_charge(
    layers: list[frozenset[int]],
    path: tuple[int, ...],
    start: int,
    end: int,
) -> tuple[int, int]:
    """Minimum charge and number of minimizers between fixed layered endpoints."""

    costs = {path[start]: (0, 1)}
    for time_index in range(start + 1, end + 1):
        next_costs: dict[int, tuple[int, int]] = {}
        for child in layers[time_index]:
            candidates = [
                (
                    cost + int(abs(child) >= abs(parent)),
                    count,
                )
                for parent, (cost, count) in costs.items()
                if abs(child - parent) <= 1
            ]
            if not candidates:
                continue
            best = min(cost for cost, _count in candidates)
            next_costs[child] = (
                best,
                sum(count for cost, count in candidates if cost == best),
            )
        costs = next_costs
    return costs[path[end]]


def cycle_deletion_attempts(
    rows: list[int],
    offset: int,
    period: int,
    width: int,
    path: tuple[int, ...],
    label_name: str,
) -> list[dict[str, Any]]:
    """Try to splice out repeated labelled charged arrivals."""

    records = step_records(rows, offset, period, width, path)
    layers = layers_for_case(rows, offset, period, len(path) - 1)
    occurrences: dict[Any, list[int]] = defaultdict(list)
    for record in records:
        if record["charged"]:
            occurrences[
                hashable_label(record["labels"][label_name])
            ].append(record["time"])
    attempts = []
    for label, times in occurrences.items():
        for start, end in zip(times, times[1:]):
            shortened = path[: start + 1] + path[end + 1 :]
            invalid = []
            for new_time, coordinate in enumerate(shortened):
                if coordinate not in layers[new_time]:
                    invalid.append(
                        {
                            "time": new_time,
                            "coordinate": coordinate,
                            "reason": "not a defect in the shifted earlier layer",
                        }
                    )
                    break
                if new_time and abs(
                    coordinate - shortened[new_time - 1]
                ) > 1:
                    invalid.append(
                        {
                            "time": new_time,
                            "coordinate": coordinate,
                            "reason": "splice is not nearest-neighbour",
                        }
                    )
                    break
            original_charge = segment_charge(path, start, end)
            minimum_charge, minimizer_count = minimum_segment_charge(
                layers, path, start, end
            )
            attempts.append(
                {
                    "label": repr(label),
                    "repeat_times": [start, end],
                    "removed_length": end - start,
                    "phase_aligned": (end - start) % period == 0,
                    "shortened_path": shortened,
                    "splice_is_causal": not invalid,
                    "first_splice_failure": invalid[0] if invalid else None,
                    "original_segment_charge": original_charge,
                    "minimum_same_duration_same_endpoints_charge": minimum_charge,
                    "minimum_segment_path_count": minimizer_count,
                    "strict_charge_reduction_available": (
                        minimum_charge < original_charge
                    ),
                }
            )
    return attempts


def exact_local_path_transition_graph(period: int, side: str) -> dict[str, Any]:
    """Necessary state-continuation graph of all directed defect edges.

    Nodes are phase-tagged local transitions and remember which defect input
    is the chosen path parent.  Edges require the current output product state
    to equal the next chosen-parent input state.  This graph is a local
    over-approximation: overlapping Rule 30 neighbourhood consistency is not
    sufficient to realize every graph path globally.
    """

    if side not in ("positive", "negative"):
        raise ValueError("side must be positive or negative")
    nodes = []
    for phase in range(period):
        for triple in __import__("itertools").product(range(4), repeat=3):
            output = defect_analysis.product_output(triple)
            if not defect_analysis.state_is_defect(output):
                continue
            for index, parent_state in enumerate(triple):
                if not defect_analysis.state_is_defect(parent_state):
                    continue
                offset = index - 1
                charged = (
                    offset in (-1, 0) if side == "positive" else offset in (0, 1)
                )
                nodes.append((phase, triple, offset, output, charged))
    edges: dict[tuple[Any, ...], list[tuple[Any, ...]]] = {
        node: [] for node in nodes
    }
    for node in nodes:
        phase, _triple, _offset, output, _charged = node
        for target in nodes:
            next_phase, next_triple, next_offset, _next_output, _next_charged = target
            if next_phase != (phase + 1) % period:
                continue
            if next_triple[next_offset + 1] == output:
                edges[node].append(target)
    components = graph.strongly_connected_components(edges)
    charged_nodes = {node for node in nodes if node[4]}
    cyclic_charged = []
    for component in components:
        is_cycle = len(component) > 1 or (
            len(component) == 1 and component[0] in edges[component[0]]
        )
        if is_cycle and charged_nodes.intersection(component):
            cyclic_charged.append(component)
    return {
        "side": side,
        "period": period,
        "nodes": len(nodes),
        "charged_nodes": len(charged_nodes),
        "edges": sum(len(targets) for targets in edges.values()),
        "strongly_connected_components": len(components),
        "cyclic_components_containing_charged_node": len(cyclic_charged),
        "largest_such_component": max(map(len, cyclic_charged), default=0),
        "interpretation": (
            "A charged cycle in this necessary local over-approximation rules "
            "out an acyclic potential depending only on this node label; it "
            "does not prove the cycle is globally realizable."
        ),
    }


def directed_transition_type_catalogue(side: str) -> dict[str, Any]:
    """Every phase-free directed local edge type, with charge classification."""

    if side not in ("positive", "negative"):
        raise ValueError("side must be positive or negative")
    records = []
    for triple in __import__("itertools").product(range(4), repeat=3):
        output = defect_analysis.product_output(triple)
        if not defect_analysis.state_is_defect(output):
            continue
        for index, parent_state in enumerate(triple):
            if not defect_analysis.state_is_defect(parent_state):
                continue
            offset = index - 1
            charged = (
                offset in (-1, 0) if side == "positive" else offset in (0, 1)
            )
            records.append(
                {
                    "side": side,
                    "product_input": tuple(
                        defect_analysis.state_label(state)
                        for state in triple
                    ),
                    "chosen_parent_offset_from_target": offset,
                    "chosen_parent_state": defect_analysis.state_label(
                        parent_state
                    ),
                    "product_output": defect_analysis.state_label(output),
                    "charged": charged,
                }
            )
    return {
        "side": side,
        "directed_types": len(records),
        "charged_types": sum(record["charged"] for record in records),
        "noncharged_types": sum(not record["charged"] for record in records),
        "records": records,
    }


def tight_case(
    phase1_payload: dict[str, Any],
) -> dict[str, Any]:
    case = next(
        case
        for case in phase1_payload["symmetric_exhaustive"]["cases"]
        if case["p"] == 4 and case["W"] == 5
    )
    extremizer = next(
        item for item in case["extremizers"] if item["word_integer"] == 527
    )
    period, width = 4, 5
    failure = case["computed_M"] + 1
    rows, offset = core.packed_rows(
        extremizer["word_integer"], -width, width, failure + period
    )
    path = tuple(extremizer["minimum_noninward_path"]["coordinates"])
    records = step_records(rows, offset, period, width, path)
    layers = layers_for_case(rows, offset, period, failure)
    all_paths, truncated = enumerate_minimum_paths(layers, failure)
    all_path_summaries = [
        {
            "path": candidate_path,
            "label_summary": trajectory_label_summary(
                step_records(
                    rows,
                    offset,
                    period,
                    width,
                    candidate_path,
                )
            ),
        }
        for candidate_path in all_paths
    ]
    return {
        "claim_status": "PROVED_BOUNDED",
        "p": period,
        "W": width,
        "M": case["computed_M"],
        "word_integer": extremizer["word_integer"],
        "word_left_to_right": extremizer["word_left_to_right"],
        "ones": extremizer["ones"],
        "path": path,
        "minimum_noninward_steps": extremizer["minimum_noninward_path"][
            "noninward_steps"
        ],
        "step_records": records,
        "label_summary": trajectory_label_summary(records),
        "all_minimum_paths": {
            "count": len(all_paths),
            "enumeration_truncated": truncated,
            "paths": all_path_summaries,
        },
        "cycle_deletion_attempts": {
            label: cycle_deletion_attempts(
                rows, offset, period, width, path, label
            )
            for label in (
                "coordinate",
                "coordinate_phase",
                "directed_local_transition",
            )
        },
    }


def build_payload(args: argparse.Namespace) -> dict[str, Any]:
    phase1_payload = json.loads(args.phase1.read_text(encoding="utf-8"))
    _, values = phase1.load_table(args.table)
    exhaustive = audit_all_configurations(
        values, args.maximum_period, args.maximum_width
    )
    all_path_verifications = {}
    for label_name, result in exhaustive["labels"].items():
        obstruction = result["smallest_obstruction"]
        if obstruction is not None:
            all_path_verifications[label_name] = all_path_label_verification(
                obstruction, label_name
            )
    return {
        "schema_version": 1,
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python_version": platform.python_version(),
        "source_script": str(Path(__file__).relative_to(ROOT)),
        "source_script_sha256": phase1.sha256(Path(__file__)),
        "core_script_sha256": phase1.sha256(Path(core.__file__)),
        "command": shlex.join([sys.executable, *sys.argv]),
        "label_definitions": {
            "charged_arrival": (
                "An arrival i_t is charged when |i_t|>=|i_(t-1)|."
            ),
            "edge_distance": (
                "W-|i_t|, the distance to the original support edge on the "
                "side occupied by the path."
            ),
            "associated_initial_support_cell": (
                "The outward endpoint of the B=F^(t+p)(x) backward cone "
                "intersected with [-W,W]. This is a support coordinate, not "
                "a claim of unique Boolean influence."
            ),
            "directed_local_transition": (
                "(side, chosen-parent offset from target, three product "
                "inputs at time t-1, product output at time t)."
            ),
            "complete_fixed_boundary_label": (
                "The tuple of every tested non-time label, plus both clipped "
                "backward-cone intersections. Its range is finite for fixed "
                "W and p; unlike an explicit time or block counter, it does "
                "not grow merely because the requested horizon grows."
            ),
        },
        "tight_p4_W5": tight_case(phase1_payload),
        "all_configurations": exhaustive,
        "all_minimum_path_checks_for_smallest_obstructions": (
            all_path_verifications
        ),
        "extremal_witnesses": audit_extremizers(
            phase1_payload, args.maximum_period, args.maximum_width
        ),
        "local_transition_graphs": [
            exact_local_path_transition_graph(period, side)
            for period in range(1, args.maximum_period + 1)
            for side in ("positive", "negative")
        ],
        "directed_local_transition_catalogues": [
            directed_transition_type_catalogue(side)
            for side in ("positive", "negative")
        ],
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path, default=phase1.DEFAULT_TABLE)
    parser.add_argument("--phase1", type=Path, default=DEFAULT_PHASE1)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--maximum-period", type=int, default=6)
    parser.add_argument("--maximum-width", type=int, default=8)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    payload = build_payload(args)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    temporary.replace(args.output)
    print(
        json.dumps(
            {
                "output": str(args.output),
                "configuration_period_tests": payload["all_configurations"][
                    "configuration_period_tests"
                ],
                "label_maxima": {
                    label: data["maximum_multiplicity"]
                    for label, data in payload["all_configurations"]["labels"].items()
                },
                "elapsed_seconds": payload["all_configurations"]["elapsed_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
