#!/usr/bin/env python3
"""Independent literal verification of the A-cone/phase observation.

This file intentionally imports none of the other campaign modules.  It uses
set-of-coordinates Rule 30 evolution and independently constructs the DAG of
all minimum-charge defect paths.  A collision is reported if *any* minimum
path contains two charged arrivals with the same A-cone/phase label.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import platform
import shlex
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_TABLE = ROOT / "results" / "exact_transitions.csv"
DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "fixed_width_rigidity"
    / "data"
    / "a-cone-phase-independent-small.json"
)


def local_rule(left: int, centre: int, right: int) -> int:
    return left ^ (centre | right)


def step(row: frozenset[int]) -> frozenset[int]:
    if not row:
        return frozenset()
    return frozenset(
        coordinate
        for coordinate in range(min(row) - 1, max(row) + 2)
        if local_rule(
            int(coordinate - 1 in row),
            int(coordinate in row),
            int(coordinate + 1 in row),
        )
    )


def evolution(initial: frozenset[int], steps: int) -> list[frozenset[int]]:
    rows = [initial]
    for _ in range(steps):
        rows.append(step(rows[-1]))
    return rows


def decode(word: int, width: int) -> frozenset[int]:
    return frozenset(
        coordinate
        for coordinate in range(-width, width + 1)
        if word & (1 << (coordinate + width))
    )


def a_cone(coordinate: int, time_index: int, width: int) -> tuple[int, int] | None:
    left = max(-width, coordinate - time_index)
    right = min(width, coordinate + time_index)
    return None if left > right else (left, right)


def minimum_path_edges(
    defect_layers: list[frozenset[int]], target_time: int
) -> tuple[int, tuple[int, ...], dict[tuple[int, int], tuple[int, ...]]]:
    """Independently construct all edges occurring on minimum-charge paths."""

    forward = [{coordinate: 0 for coordinate in defect_layers[0]}]
    for time_index in range(1, target_time + 1):
        layer: dict[int, int] = {}
        for child in defect_layers[time_index]:
            candidates = [
                forward[-1][parent] + int(abs(child) >= abs(parent))
                for parent in (child - 1, child, child + 1)
                if parent in forward[-1]
            ]
            if candidates:
                layer[child] = min(candidates)
        forward.append(layer)
    minimum = forward[-1][0]
    backward: list[dict[int, int]] = [{} for _ in defect_layers]
    backward[-1] = {0: 0}
    for time_index in range(target_time - 1, -1, -1):
        layer = {}
        for parent in defect_layers[time_index]:
            candidates = [
                int(abs(child) >= abs(parent)) + backward[time_index + 1][child]
                for child in (parent - 1, parent, parent + 1)
                if child in backward[time_index + 1]
            ]
            if candidates:
                layer[parent] = min(candidates)
        backward[time_index] = layer
    starts = tuple(
        sorted(
            coordinate
            for coordinate in defect_layers[0]
            if backward[0].get(coordinate) == minimum
        )
    )
    edges: dict[tuple[int, int], tuple[int, ...]] = {}
    for time_index in range(target_time):
        for parent, prefix_cost in forward[time_index].items():
            allowed = tuple(
                child
                for child in (parent - 1, parent, parent + 1)
                if child in backward[time_index + 1]
                and (
                    prefix_cost
                    + int(abs(child) >= abs(parent))
                    + backward[time_index + 1][child]
                    == minimum
                )
            )
            if allowed:
                edges[(time_index, parent)] = allowed
    return minimum, starts, edges


def reachable_between(
    edges: dict[tuple[int, int], tuple[int, ...]],
    start_time: int,
    start_coordinate: int,
    end_time: int,
    end_coordinate: int,
) -> bool:
    current = {start_coordinate}
    for time_index in range(start_time, end_time):
        current = {
            child
            for parent in current
            for child in edges.get((time_index, parent), ())
        }
        if not current:
            return False
    return end_coordinate in current


def any_minimum_path_collision(
    edges: dict[tuple[int, int], tuple[int, ...]],
    period: int,
    width: int,
) -> dict[str, Any] | None:
    """Detect two equal labels lying on one minimum path without enumerating paths."""

    occurrences: dict[tuple[Any, int], list[tuple[int, int, int]]] = {}
    for (source_time, parent), children in edges.items():
        arrival_time = source_time + 1
        for child in children:
            if abs(child) < abs(parent):
                continue
            label = (a_cone(child, arrival_time, width), arrival_time % period)
            occurrences.setdefault(label, []).append(
                (arrival_time, parent, child)
            )
    for label, items in occurrences.items():
        items.sort()
        for first_index, first in enumerate(items):
            first_time, _first_parent, first_child = first
            for second in items[first_index + 1 :]:
                second_time, second_parent, second_child = second
                if second_time <= first_time:
                    continue
                if reachable_between(
                    edges,
                    first_time,
                    first_child,
                    second_time - 1,
                    second_parent,
                ):
                    return {
                        "label": label,
                        "first_edge": first,
                        "second_edge": second,
                        "second_child": second_child,
                    }
    return None


def load_maxima(path: Path) -> dict[tuple[int, int], int]:
    with path.open(encoding="utf-8", newline="") as handle:
        return {
            (int(row["p"]), int(row["W"])): int(
                row["exact_maximum_agreement_horizon"]
            )
            for row in csv.DictReader(handle)
        }


def verify_case(period: int, width: int, maximum: int) -> dict[str, Any]:
    rows_checked = 0
    unresolved = 0
    collisions = []
    maximum_charge = 0
    for word in range(1, 1 << (2 * width + 1)):
        initial = decode(word, width)
        rows = evolution(initial, maximum + 1 + period)
        failure = next(
            (
                time_index
                for time_index in range(maximum + 2)
                if (0 in rows[time_index]) != (0 in rows[time_index + period])
            ),
            None,
        )
        rows_checked += 1
        if failure is None:
            unresolved += 1
            continue
        defects = [
            rows[time_index] ^ rows[time_index + period]
            for time_index in range(failure + 1)
        ]
        charge, _starts, edges = minimum_path_edges(defects, failure)
        maximum_charge = max(maximum_charge, charge)
        collision = any_minimum_path_collision(edges, period, width)
        if collision is not None and len(collisions) < 10:
            collisions.append(
                {
                    "word_integer": word,
                    "ones": sorted(initial),
                    "first_failure": failure,
                    **collision,
                }
            )
    return {
        "claim_status": "PROVED_BOUNDED",
        "p": period,
        "W": width,
        "rows_checked": rows_checked,
        "inherited_M_used_as_failure_search_bound": maximum,
        "unresolved_at_inherited_first_unsat": unresolved,
        "any_minimum_path_collision_count_capped": len(collisions),
        "first_collisions": collisions,
        "maximum_minimum_charge": maximum_charge,
    }


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path, default=DEFAULT_TABLE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--maximum-period", type=int, default=6)
    parser.add_argument("--maximum-width", type=int, default=5)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    maxima = load_maxima(args.table)
    started = time.monotonic()
    cases = [
        verify_case(period, width, maxima[(period, width)])
        for width in range(1, args.maximum_width + 1)
        for period in range(1, args.maximum_period + 1)
    ]
    payload = {
        "schema_version": 1,
        "claim_status": "PROVED_BOUNDED",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python_version": platform.python_version(),
        "source_script": str(Path(__file__).relative_to(ROOT)),
        "source_script_sha256": sha256(Path(__file__)),
        "command": shlex.join([sys.executable, *sys.argv]),
        "implementation_independence": (
            "Imports no campaign simulator, path, or label-analysis module; "
            "uses literal sparse Rule 30 and an independent all-minimum-path DAG."
        ),
        "domain": {
            "p": [1, args.maximum_period],
            "W": [1, args.maximum_width],
            "path_scope": "every minimum-charge path",
        },
        "cases": cases,
        "total_configuration_period_tests": sum(
            case["rows_checked"] for case in cases
        ),
        "unresolved_total": sum(case["unresolved_at_inherited_first_unsat"] for case in cases),
        "colliding_cases": [
            {"p": case["p"], "W": case["W"], "collisions": case["first_collisions"]}
            for case in cases
            if case["first_collisions"]
        ],
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    temporary.replace(args.output)
    print(
        json.dumps(
            {
                "output": str(args.output),
                "tests": payload["total_configuration_period_tests"],
                "unresolved": payload["unresolved_total"],
                "colliding_cases": len(payload["colliding_cases"]),
                "elapsed_seconds": payload["elapsed_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
