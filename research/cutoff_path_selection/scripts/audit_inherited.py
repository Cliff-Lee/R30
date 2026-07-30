#!/usr/bin/env python3
"""Independent audit of the inherited finite-horizon cutoff theorem.

This script owns its literal Rule 30 simulator, charge dynamic program, cone
calculation, and brute layered-path enumerator.  It imports the inherited
Phase-2 graph routines only to compare their outputs against brute results.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import platform
import shlex
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[3]
INHERITED_SCRIPTS = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(INHERITED_SCRIPTS))

import finite_horizon_paths as inherited

DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "cutoff_path_selection"
    / "data"
    / "inherited-theorem-audit.json"
)


def rule30(left: int, centre: int, right: int) -> int:
    return left ^ (centre | right)


def step(row: Iterable[int]) -> frozenset[int]:
    current = frozenset(row)
    if not current:
        return frozenset()
    return frozenset(
        coordinate
        for coordinate in range(min(current) - 1, max(current) + 2)
        if rule30(
            int(coordinate - 1 in current),
            int(coordinate in current),
            int(coordinate + 1 in current),
        )
    )


def evolution(initial: Iterable[int], steps: int) -> list[frozenset[int]]:
    rows = [frozenset(initial)]
    for _ in range(steps):
        rows.append(step(rows[-1]))
    return rows


def decode(word: int, width: int) -> frozenset[int]:
    return frozenset(
        coordinate
        for coordinate in range(-width, width + 1)
        if word & (1 << (coordinate + width))
    )


def cone(
    coordinate: int, time_index: int, width: int
) -> tuple[int, int] | None:
    left = max(-width, coordinate - time_index)
    right = min(width, coordinate + time_index)
    return None if left > right else (left, right)


def cone_set(value: tuple[int, int] | None) -> frozenset[int]:
    if value is None:
        return frozenset()
    return frozenset(range(value[0], value[1] + 1))


def charge(parent: int, child: int) -> int:
    return int(abs(child) >= abs(parent))


def minimum_charge_costs(
    layers: Sequence[Iterable[int]],
) -> list[dict[int, int]]:
    """Minimum charge from any time-zero defect to each layer vertex."""

    if not layers:
        raise ValueError("layers must be nonempty")
    costs = [{coordinate: 0 for coordinate in layers[0]}]
    for layer in layers[1:]:
        next_costs: dict[int, int] = {}
        for child in layer:
            candidates = [
                costs[-1][parent] + charge(parent, child)
                for parent in (child - 1, child, child + 1)
                if parent in costs[-1]
            ]
            if candidates:
                next_costs[child] = min(candidates)
        costs.append(next_costs)
    return costs


def enumerate_paths(
    layers: Sequence[Iterable[int]], target: int
) -> tuple[tuple[int, ...], ...]:
    """Brute enumerate every layered nearest-neighbour path to target."""

    ordered = [tuple(sorted(layer)) for layer in layers]
    if not ordered or target not in ordered[-1]:
        return ()
    paths = [(coordinate,) for coordinate in ordered[0]]
    for layer in ordered[1:]:
        paths = [
            path + (child,)
            for path in paths
            for child in layer
            if abs(child - path[-1]) <= 1
        ]
    return tuple(path for path in paths if path[-1] == target)


def path_charge(path: Sequence[int]) -> int:
    return sum(
        charge(parent, child)
        for parent, child in zip(path, path[1:])
    )


def labels(
    path: Sequence[int], period: int, width: int
) -> tuple[tuple[tuple[int, int] | None, int], ...]:
    return tuple(
        (cone(child, time_index, width), time_index % period)
        for time_index, (parent, child) in enumerate(
            zip(path, path[1:]), start=1
        )
        if charge(parent, child)
    )


def paths_from_dag(
    starts: Iterable[int],
    edges: dict[tuple[int, int], tuple[int, ...]],
    final_time: int,
) -> set[tuple[int, ...]]:
    paths = {(start,) for start in starts}
    for time_index in range(final_time):
        paths = {
            path + (child,)
            for path in paths
            for child in edges.get((time_index, path[-1]), ())
        }
    return paths


def audit_rule30(
    maximum_width: int, maximum_period: int, horizon_cap: int
) -> dict[str, Any]:
    configurations = 0
    configuration_periods = 0
    agreement_cutoffs = 0
    child_vertices = 0
    positive_charge_bounds = 0
    failures: list[dict[str, Any]] = []
    for width in range(maximum_width + 1):
        for word in range(1, 1 << (2 * width + 1)):
            initial = decode(word, width)
            configurations += 1
            for period in range(1, maximum_period + 1):
                configuration_periods += 1
                rows = evolution(initial, horizon_cap + period)
                defects = [
                    rows[time_index] ^ rows[time_index + period]
                    for time_index in range(horizon_cap + 1)
                ]
                for horizon in range(horizon_cap + 1):
                    if 0 in defects[horizon]:
                        break
                    agreement_cutoffs += 1
                    if not defects[horizon]:
                        failures.append(
                            {
                                "kind": "empty_cutoff_layer",
                                "p": period,
                                "W": width,
                                "word": word,
                                "H": horizon,
                            }
                        )
                        continue
                    for time_index in range(1, horizon + 1):
                        for child in defects[time_index]:
                            child_vertices += 1
                            if not any(
                                parent in defects[time_index - 1]
                                for parent in (child - 1, child, child + 1)
                            ):
                                failures.append(
                                    {
                                        "kind": "child_without_defect_parent",
                                        "p": period,
                                        "W": width,
                                        "word": word,
                                        "H": horizon,
                                        "time": time_index,
                                        "child": child,
                                    }
                                )
                    costs = minimum_charge_costs(defects[: horizon + 1])
                    if not costs[-1]:
                        failures.append(
                            {
                                "kind": "no_cutoff_path",
                                "p": period,
                                "W": width,
                                "word": word,
                                "H": horizon,
                            }
                        )
                        continue
                    lower = max(
                        0, (horizon - width - period + 1) // 2
                    )
                    if lower:
                        positive_charge_bounds += 1
                    minimum = min(costs[-1].values())
                    if minimum < lower:
                        failures.append(
                            {
                                "kind": "charge_bound",
                                "p": period,
                                "W": width,
                                "word": word,
                                "H": horizon,
                                "minimum": minimum,
                                "lower": lower,
                            }
                        )
    return {
        "claim_status": "PROVED_BOUNDED",
        "maximum_width": maximum_width,
        "maximum_period": maximum_period,
        "inclusive_horizon_cap": horizon_cap,
        "nonzero_configurations": configurations,
        "configuration_periods": configuration_periods,
        "agreement_cutoffs": agreement_cutoffs,
        "child_vertices_checked": child_vertices,
        "cutoffs_with_positive_charge_lower_bound": positive_charge_bounds,
        "failure_count": len(failures),
        "first_failures": failures[:10],
    }


def nonempty_subsets(coordinates: Sequence[int]) -> tuple[frozenset[int], ...]:
    return tuple(
        frozenset(
            coordinate
            for index, coordinate in enumerate(coordinates)
            if mask & (1 << index)
        )
        for mask in range(1, 1 << len(coordinates))
    )


def audit_synthetic_family(
    coordinates: Sequence[int], final_time: int, periods: Sequence[int]
) -> dict[str, Any]:
    subsets = nonempty_subsets(coordinates)
    layered_graphs = 0
    reachable_targets = 0
    paths_compared = 0
    injectivity_comparisons = 0
    failures: list[dict[str, Any]] = []
    for layers in itertools.product(subsets, repeat=final_time + 1):
        layered_graphs += 1
        for target in layers[-1]:
            brute = enumerate_paths(layers, target)
            if not brute:
                continue
            reachable_targets += 1
            costs = {path: path_charge(path) for path in brute}
            minimum = min(costs.values())
            minimizers = {
                path for path, value in costs.items() if value == minimum
            }
            paths_compared += len(brute)
            inherited_minimum, starts, edges = inherited.minimum_path_dag(
                layers, target
            )
            inherited_paths = paths_from_dag(starts, edges, final_time)
            if inherited_minimum != minimum or inherited_paths != minimizers:
                failures.append(
                    {
                        "kind": "minimum_path_dag",
                        "coordinates": list(coordinates),
                        "final_time": final_time,
                        "layers": [sorted(layer) for layer in layers],
                        "target": target,
                        "brute_minimum": minimum,
                        "inherited_minimum": inherited_minimum,
                    }
                )
                continue
            for period in periods:
                injectivity_comparisons += 1
                brute_exists = any(
                    len(path_labels := labels(path, period, width=2))
                    == len(set(path_labels))
                    for path in minimizers
                )
                inherited_path = inherited.injective_minimum_path(
                    layers, target, period, width=2
                )
                if (inherited_path is not None) != brute_exists:
                    failures.append(
                        {
                            "kind": "injective_minimum_path",
                            "coordinates": list(coordinates),
                            "final_time": final_time,
                            "layers": [sorted(layer) for layer in layers],
                            "target": target,
                            "period": period,
                            "brute_exists": brute_exists,
                        }
                    )
    return {
        "claim_status": "PROVED_BOUNDED",
        "coordinates": list(coordinates),
        "final_time": final_time,
        "periods": list(periods),
        "layered_graphs": layered_graphs,
        "reachable_targets": reachable_targets,
        "paths_compared": paths_compared,
        "injectivity_comparisons": injectivity_comparisons,
        "failure_count": len(failures),
        "first_failures": failures[:10],
    }


def audit_synthetic_graphs(level: str) -> dict[str, Any]:
    families = [
        ((-1, 0, 1), 3, (1, 2)),
    ]
    if level == "standard":
        families.append(((-2, -1, 0, 1, 2), 2, (1, 2)))
    results = [
        audit_synthetic_family(coordinates, final_time, periods)
        for coordinates, final_time, periods in families
    ]
    return {
        "claim_status": "PROVED_BOUNDED",
        "level": level,
        "families": results,
        "layered_graphs": sum(result["layered_graphs"] for result in results),
        "reachable_targets": sum(
            result["reachable_targets"] for result in results
        ),
        "paths_compared": sum(result["paths_compared"] for result in results),
        "injectivity_comparisons": sum(
            result["injectivity_comparisons"] for result in results
        ),
        "failure_count": sum(result["failure_count"] for result in results),
    }


def audit_nested_cones(
    maximum_width: int, maximum_period: int, maximum_horizon: int
) -> dict[str, Any]:
    paths_checked = 0
    charged_arrivals = 0
    failures: list[dict[str, Any]] = []
    for width in range(maximum_width + 1):
        starts = range(-width - 2, width + 3)
        for horizon in range(maximum_horizon + 1):
            for start in starts:
                for steps in itertools.product((-1, 0, 1), repeat=horizon):
                    path = [start]
                    for delta in steps:
                        path.append(path[-1] + delta)
                    paths_checked += 1
                    cones = [
                        cone(coordinate, time_index, width)
                        for time_index, coordinate in enumerate(path)
                    ]
                    sets = [cone_set(value) for value in cones]
                    if any(
                        not left <= right
                        for left, right in zip(sets, sets[1:])
                    ):
                        failures.append(
                            {
                                "kind": "non_nested_cone",
                                "W": width,
                                "path": path,
                                "cones": cones,
                            }
                        )
                    if len(set(cones)) > 2 * width + 2:
                        failures.append(
                            {
                                "kind": "cone_count",
                                "W": width,
                                "path": path,
                                "cones": cones,
                            }
                        )
                    for period in range(1, maximum_period + 1):
                        path_labels = labels(path, period, width)
                        charged_arrivals += len(path_labels)
                        if len(set(path_labels)) > period * (2 * width + 2):
                            failures.append(
                                {
                                    "kind": "label_count",
                                    "p": period,
                                    "W": width,
                                    "path": path,
                                    "labels": path_labels,
                                }
                            )
    return {
        "claim_status": "PROVED_BOUNDED",
        "maximum_width": maximum_width,
        "maximum_period": maximum_period,
        "maximum_horizon": maximum_horizon,
        "nearest_neighbour_paths": paths_checked,
        "charged_label_occurrences": charged_arrivals,
        "failure_count": len(failures),
        "first_failures": failures[:10],
    }


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_head() -> str:
    return subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--maximum-width", type=int, default=4)
    parser.add_argument("--maximum-period", type=int, default=4)
    parser.add_argument("--horizon-cap", type=int, default=12)
    parser.add_argument(
        "--synthetic-level", choices=("tiny", "standard"), default="standard"
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    started = time.monotonic()
    rule30_result = audit_rule30(
        args.maximum_width, args.maximum_period, args.horizon_cap
    )
    synthetic_result = audit_synthetic_graphs(args.synthetic_level)
    cone_result = audit_nested_cones(
        maximum_width=min(args.maximum_width, 3),
        maximum_period=args.maximum_period,
        maximum_horizon=6,
    )
    inherited_artifact = (
        ROOT
        / "research"
        / "fixed_width_rigidity"
        / "data"
        / "finite-horizon-path-audit.json"
    )
    payload = {
        "schema_version": 1,
        "claim_status": "PROVED_BOUNDED",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python_version": platform.python_version(),
        "source_commit": git_head(),
        "source_script": str(Path(__file__).relative_to(ROOT)),
        "source_script_sha256": sha256(Path(__file__)),
        "inherited_script_sha256": sha256(Path(inherited.__file__)),
        "inherited_artifact_sha256": sha256(inherited_artifact),
        "command": shlex.join([sys.executable, *sys.argv]),
        "conventions": {
            "finite_support": "nonzero row identically zero outside [-W,W]",
            "inclusive_horizon": "d_0(t)=0 for every integer 0<=t<=H",
            "defect_parent": (
                "(j,t-1) with d_j(t-1)=1 and |i-j|<=1; no active-derivative "
                "condition is imposed"
            ),
            "off_centre_path": "d_{i_t}(t)=1, i_t!=0, |i_t-i_{t-1}|<=1",
            "charged_arrival": "|i_t|>=|i_{t-1}| for t>=1",
            "minimum_charge": "minimum number of charged arrivals",
            "nearest_target": (
                "minimum |i| among layer-H defects, positive coordinate tie"
            ),
            "cone_phase_label": (
                "([i_t-t,i_t+t] intersect [-W,W], t mod p), charged arrivals only"
            ),
        },
        "parameter_range": {
            "rule30": {
                "W": [0, args.maximum_width],
                "p": [1, args.maximum_period],
                "H": [0, args.horizon_cap],
            },
            "synthetic_level": args.synthetic_level,
            "nested_cones": {
                "W": [0, min(args.maximum_width, 3)],
                "p": [1, args.maximum_period],
                "H": [0, 6],
            },
        },
        "rule30_audit": rule30_result,
        "synthetic_dag_audit": synthetic_result,
        "nested_cone_audit": cone_result,
        "result_counts": {
            "total_failures": (
                rule30_result["failure_count"]
                + synthetic_result["failure_count"]
                + cone_result["failure_count"]
            ),
            "agreement_cutoffs": rule30_result["agreement_cutoffs"],
            "synthetic_paths_compared": synthetic_result["paths_compared"],
            "geometric_paths_checked": cone_result["nearest_neighbour_paths"],
        },
        "witness_hashes": [],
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
                "result_counts": payload["result_counts"],
                "elapsed_seconds": payload["elapsed_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
