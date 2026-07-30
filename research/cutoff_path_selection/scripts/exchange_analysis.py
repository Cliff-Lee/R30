#!/usr/bin/env python3
"""Dependency-free exchange and obstruction analysis for cutoff paths.

The module separates three facts which are easy to conflate:

* equal colours imply a geometric cone plateau;
* paths may be spliced only at a common spacetime vertex (or by a separately
  checked crossing exchange);
* a different path can repair a collision even when the collision interval
  itself is the unique nearest-neighbour segment between its endpoints.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import shlex
import subprocess
import sys
from collections import Counter
from dataclasses import asdict
from pathlib import Path
from typing import Any, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[3]
CAMPAIGN_SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
INHERITED_SCRIPTS = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(CAMPAIGN_SCRIPTS))
sys.path.insert(0, str(INHERITED_SCRIPTS))

import audit_inherited as literal
import path_dag

DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "cutoff_path_selection"
    / "data"
    / "exchange-audit.json"
)

Colour = tuple[tuple[int, int] | None, int]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def source_commit() -> str:
    return subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def edge_colour(
    child: int, time_index: int, period: int, width: int
) -> Colour:
    return (literal.cone(child, time_index, width), time_index % period)


def charged_events(
    path: Sequence[int], period: int, width: int
) -> tuple[dict[str, Any], ...]:
    events = []
    for time_index, (parent, child) in enumerate(
        zip(path, path[1:]), start=1
    ):
        if literal.charge(parent, child):
            events.append(
                {
                    "time": time_index,
                    "parent": parent,
                    "child": child,
                    "colour": edge_colour(
                        child, time_index, period, width
                    ),
                }
            )
    return tuple(events)


def repeated_event_pairs(
    path: Sequence[int], period: int, width: int
) -> tuple[tuple[dict[str, Any], dict[str, Any]], ...]:
    by_colour: dict[Colour, list[dict[str, Any]]] = {}
    for event in charged_events(path, period, width):
        by_colour.setdefault(event["colour"], []).append(event)
    result = []
    for events in by_colour.values():
        result.extend(zip(events, events[1:]))
    return tuple(result)


def cone_kind(
    cone: tuple[int, int] | None, width: int
) -> str:
    if cone is None:
        return "empty"
    left, right = cone
    if (left, right) == (-width, width):
        return "full"
    if left == -width:
        return "left_clipped"
    if right == width:
        return "right_clipped"
    return "strict_interior"


def repeated_pair_geometry(
    path: Sequence[int],
    period: int,
    width: int,
    earlier: dict[str, Any],
    later: dict[str, Any],
) -> dict[str, Any]:
    """Classify one consecutive pair of equal charged colours."""

    s = int(earlier["time"])
    t = int(later["time"])
    if earlier["colour"] != later["colour"] or not (0 < s < t):
        raise ValueError("events must be an ordered equal-colour pair")
    cones = tuple(literal.cone(path[u], u, width) for u in range(s, t + 1))
    if len(set(cones)) != 1:
        raise AssertionError("nested equal endpoint cones did not plateau")
    coordinates = tuple(path[s : t + 1])
    side = "right" if path[s] > 0 else "left"
    kind = cone_kind(cones[0], width)
    outward_step = 1 if side == "right" else -1
    forced_outward = (
        (side == "right" and kind == "right_clipped")
        or (side == "left" and kind == "left_clipped")
    )
    if forced_outward and any(
        child - parent != outward_step
        for parent, child in zip(coordinates, coordinates[1:])
    ):
        raise AssertionError("same-side clipped plateau was not ballistic")
    if kind == "strict_interior":
        raise AssertionError("a strict interior cone cannot repeat in time")
    return {
        "earlier_time": s,
        "later_time": t,
        "gap": t - s,
        "phase_gap_multiple": (t - s) // period,
        "cone": cones[0],
        "cone_kind": kind,
        "side": side,
        "coordinates": coordinates,
        "same_side_clipped_ballistic": forced_outward,
        "collision_interval_unique_geodesic": (
            forced_outward and abs(path[t] - path[s]) == t - s
        ),
    }


def is_valid_path(
    path: Sequence[int], layers: Sequence[Iterable[int]]
) -> bool:
    return (
        len(path) == len(layers)
        and all(
            coordinate in frozenset(layer)
            for coordinate, layer in zip(path, layers)
        )
        and all(
            abs(child - parent) <= 1
            for parent, child in zip(path, path[1:])
        )
    )


def splice_at_common_vertex(
    prefix_path: Sequence[int],
    suffix_path: Sequence[int],
    time_index: int,
) -> tuple[int, ...]:
    """Exchange paths at a verified common spacetime vertex."""

    if len(prefix_path) != len(suffix_path):
        raise ValueError("paths must span the same layers")
    if prefix_path[time_index] != suffix_path[time_index]:
        raise ValueError("splice point is not a common spacetime vertex")
    return tuple(prefix_path[:time_index]) + tuple(suffix_path[time_index:])


def collision_excess(
    path: Sequence[int], period: int, width: int
) -> int:
    counts = Counter(
        event["colour"] for event in charged_events(path, period, width)
    )
    return sum(max(0, count - 1) for count in counts.values())


def exchange_objective(
    path: Sequence[int], period: int, width: int
) -> tuple[int, int, int, int, tuple[int, ...]]:
    events = charged_events(path, period, width)
    counts = Counter(event["colour"] for event in events)
    separations = sum(
        later["time"] - earlier["time"]
        for earlier, later in repeated_event_pairs(path, period, width)
    )
    return (
        sum(max(0, count - 1) for count in counts.values()),
        sum(count > 1 for count in counts.values()),
        separations,
        len(events),
        tuple(path),
    )


def enumerate_segments(
    layers: Sequence[Iterable[int]],
    start_time: int,
    end_time: int,
    start_coordinate: int,
    end_coordinate: int,
) -> tuple[tuple[int, ...], ...]:
    """Enumerate all real DAG segments between two spacetime vertices."""

    if not (0 <= start_time <= end_time < len(layers)):
        raise ValueError("invalid segment times")
    frozen = [frozenset(layer) for layer in layers]
    if (
        start_coordinate not in frozen[start_time]
        or end_coordinate not in frozen[end_time]
    ):
        return ()
    paths = [(start_coordinate,)]
    for time_index in range(start_time + 1, end_time + 1):
        paths = [
            path + (child,)
            for path in paths
            for child in (path[-1] - 1, path[-1], path[-1] + 1)
            if child in frozen[time_index]
        ]
    return tuple(path for path in paths if path[-1] == end_coordinate)


def ray_layers(period: int, width: int, horizon: int) -> tuple[frozenset[int], ...]:
    """A synthetic outer-ray DAG satisfying the basic geometric axioms."""

    start = width + period
    return tuple(frozenset((start + time_index,)) for time_index in range(horizon + 1))


def ray_multiplicity(period: int, width: int, horizon: int) -> int:
    path = tuple(width + period + t for t in range(horizon + 1))
    counts = Counter(
        event["colour"] for event in charged_events(path, period, width)
    )
    return max(counts.values(), default=0)


def known_exchange_payload() -> dict[str, Any]:
    """The smallest inherited every-minimum-path counterexample's cutoff."""

    initial = {-9, -7, -1, 5}
    period = 2
    width = 9
    horizon = 13
    target = -1
    colliding = (
        -9,
        -8,
        -7,
        -6,
        -5,
        -4,
        -3,
        -2,
        -2,
        -3,
        -4,
        -3,
        -2,
        -1,
    )
    repairing = (
        -9,
        -8,
        -7,
        -6,
        -5,
        -4,
        -3,
        -4,
        -3,
        -3,
        -4,
        -3,
        -2,
        -1,
    )
    dag = path_dag.build_path_dag(
        initial, period, width, horizon, target=target
    )
    if not is_valid_path(colliding, dag.layers):
        raise AssertionError("stored colliding path is invalid")
    if not is_valid_path(repairing, dag.layers):
        raise AssertionError("stored repairing path is invalid")
    collisions = repeated_event_pairs(colliding, period, width)
    if len(collisions) != 1:
        raise AssertionError("known path no longer has exactly one collision")
    geometry = repeated_pair_geometry(
        colliding, period, width, *collisions[0]
    )
    common_times = tuple(
        t for t, pair in enumerate(zip(colliding, repairing)) if pair[0] == pair[1]
    )
    leave_time = max(t for t in common_times if t < geometry["earlier_time"])
    rejoin_time = min(t for t in common_times if t > geometry["later_time"])
    segments = enumerate_segments(
        dag.layers,
        leave_time,
        rejoin_time,
        colliding[leave_time],
        colliding[rejoin_time],
    )
    minimum_paths = path_dag.enumerate_dag_paths(dag, minimum_only=True)
    vertices = {(record.time, record.coordinate): record for record in dag.vertices}
    collision_vertices = [
        asdict(vertices[(event["time"], event["child"])])
        for pair in collisions
        for event in pair
    ]
    return {
        "p": period,
        "W": width,
        "H": horizon,
        "initial": sorted(initial),
        "initial_word_left_to_right": "1010000010000010000",
        "target": target,
        "minimum_target_charge": dag.minimum_target_charge,
        "minimum_path_count": len(minimum_paths),
        "colliding_minimum_path_count": sum(
            collision_excess(path, period, width) > 0
            for path in minimum_paths
        ),
        "colliding_path": colliding,
        "repairing_path": repairing,
        "colliding_objective": exchange_objective(
            colliding, period, width
        ),
        "repairing_objective": exchange_objective(
            repairing, period, width
        ),
        "collision_geometry": geometry,
        "collision_vertex_records": collision_vertices,
        "first_common_time_before_collision": leave_time,
        "first_common_time_after_collision": rejoin_time,
        "replacement_segment_count": len(segments),
        "colliding_segment": colliding[leave_time : rejoin_time + 1],
        "repairing_segment": repairing[leave_time : rejoin_time + 1],
        "all_replacement_segments": segments,
    }


def build_payload(command: Sequence[str]) -> dict[str, Any]:
    script = Path(__file__).resolve()
    known = known_exchange_payload()
    ray_period = 2
    ray_width = 1
    ray_horizon = 5
    return {
        "schema_version": 1,
        "claim_status": "PROVED_BOUNDED",
        "source_commit": source_commit(),
        "source_script": str(script.relative_to(ROOT)),
        "source_script_sha256": sha256_file(script),
        "python_version": platform.python_version(),
        "command": shlex.join(command),
        "conventions": {
            "path_scope": "real adjacent defect vertices in every layer",
            "charged": "arrival child satisfies abs(child) >= abs(parent)",
            "colour": "(A-cone intersected with [-W,W], arrival time mod p)",
        },
        "known_rule30_exchange": known,
        "synthetic_outer_ray_obstruction": {
            "claim_status": "REFUTED",
            "refuted_statement": (
                "the Phase-2 geometric/path-DAG axioms alone imply S1"
            ),
            "p": ray_period,
            "W": ray_width,
            "H": ray_horizon,
            "layers": tuple(
                tuple(sorted(layer))
                for layer in ray_layers(
                    ray_period, ray_width, ray_horizon
                )
            ),
            "unique_path_multiplicity": ray_multiplicity(
                ray_period, ray_width, ray_horizon
            ),
            "explanation": (
                "the unique path is the outward ray; every A-cone is empty "
                "and each phase repeats"
            ),
        },
        "result_counts": {
            "rule30_minimum_paths": known["minimum_path_count"],
            "rule30_colliding_minimum_paths": known[
                "colliding_minimum_path_count"
            ],
            "replacement_segments": known["replacement_segment_count"],
            "synthetic_obstructions": 1,
        },
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)
    command = [sys.executable, str(Path(__file__).resolve())]
    if args.output != DEFAULT_OUTPUT:
        command.extend(("--output", str(args.output)))
    payload = build_payload(command)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "output": str(args.output),
                "result_counts": payload["result_counts"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
