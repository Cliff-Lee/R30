#!/usr/bin/env python3
"""Phase-2 finite-horizon causal-path constructions.

The central construction backtracks from a real off-centre disagreement at a
cutoff layer H.  It never assumes that a centre disagreement later occurs.
The executable audit is deliberately narrow: it compares concrete path
selections, rather than extending the general M(p,W) grid.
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
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Sequence

import core

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_TABLE = ROOT / "results" / "exact_transitions.csv"
DEFAULT_PHASE1 = (
    ROOT
    / "research"
    / "fixed_width_rigidity"
    / "data"
    / "phase1-results.json"
)
DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "fixed_width_rigidity"
    / "data"
    / "finite-horizon-path-audit.json"
)
DEFAULT_DOMAINS = ((1, 3), (2, 3), (4, 5), (2, 6))


def defect_layers(
    initial: Iterable[int], period: int, horizon: int
) -> tuple[list[core.SparseRow], list[core.SparseRow]]:
    """Return orbit rows and product-disagreement layers through H."""

    if period <= 0 or horizon < 0:
        raise ValueError("period must be positive and horizon nonnegative")
    rows = core.sparse_rows(initial, horizon + period)
    defects = [rows[t] ^ rows[t + period] for t in range(horizon + 1)]
    return rows, defects


def centre_agrees(defects: Sequence[Iterable[int]]) -> bool:
    """Whether the supplied product layers have no centre defect."""

    return all(0 not in layer for layer in defects)


def nearest_defect(layer: Iterable[int]) -> int:
    """Choose minimum radius, breaking a sign tie toward the right."""

    current = tuple(layer)
    if not current:
        raise ValueError("a target layer must contain a defect")
    return min(current, key=lambda coordinate: (abs(coordinate), -coordinate))


def a_cone(
    coordinate: int, time_index: int, width: int
) -> tuple[int, int] | None:
    """Earlier-component backward cone intersected with [-W,W]."""

    left = max(-width, coordinate - time_index)
    right = min(width, coordinate + time_index)
    return None if left > right else (left, right)


def charged_labels(
    coordinates: Sequence[int], period: int, width: int
) -> tuple[tuple[tuple[int, int] | None, int], ...]:
    """A-cone/phase labels on stationary or outward arrivals."""

    return tuple(
        (a_cone(child, time_index, width), time_index % period)
        for time_index, (parent, child) in enumerate(
            zip(coordinates, coordinates[1:]), start=1
        )
        if abs(child) >= abs(parent)
    )


def maximum_multiplicity(labels: Iterable[Any]) -> int:
    counts = Counter(labels)
    return max(counts.values(), default=0)


def minimum_charge_path(
    layers: Sequence[Iterable[int]], target: int
) -> core.DefectPath | None:
    """Canonical minimum-charge path to an arbitrary final-layer target."""

    if not layers:
        raise ValueError("at least one layer is required")
    frozen = [frozenset(layer) for layer in layers]
    if target not in frozen[-1]:
        return None
    infinity = len(frozen) + 1
    costs: dict[int, int] = {coordinate: 0 for coordinate in frozen[0]}
    parents: list[dict[int, int]] = [{}]
    for layer in frozen[1:]:
        next_costs: dict[int, int] = {}
        next_parents: dict[int, int] = {}
        for child in layer:
            best = infinity
            best_parent: int | None = None
            for parent in (child - 1, child, child + 1):
                if parent not in costs:
                    continue
                candidate = costs[parent] + int(abs(child) >= abs(parent))
                if candidate < best or (
                    candidate == best
                    and best_parent is not None
                    and (abs(parent), parent) > (abs(best_parent), best_parent)
                ):
                    best = candidate
                    best_parent = parent
            if best_parent is not None:
                next_costs[child] = best
                next_parents[child] = best_parent
        costs = next_costs
        parents.append(next_parents)
    if target not in costs:
        return None
    path = [target]
    child = target
    for time_index in range(len(frozen) - 1, 0, -1):
        child = parents[time_index][child]
        path.append(child)
    path.reverse()
    return core.DefectPath(tuple(path), costs[target], path[0])


def minimum_path_dag(
    layers: Sequence[Iterable[int]], target: int
) -> tuple[int, tuple[int, ...], dict[tuple[int, int], tuple[int, ...]]]:
    """All edges on minimum-charge paths to one cutoff target."""

    frozen = [frozenset(layer) for layer in layers]
    if not frozen or target not in frozen[-1]:
        raise ValueError("target must be a defect in the final layer")
    forward = [{coordinate: 0 for coordinate in frozen[0]}]
    for layer in frozen[1:]:
        costs: dict[int, int] = {}
        for child in layer:
            candidates = [
                forward[-1][parent] + int(abs(child) >= abs(parent))
                for parent in (child - 1, child, child + 1)
                if parent in forward[-1]
            ]
            if candidates:
                costs[child] = min(candidates)
        forward.append(costs)
    if target not in forward[-1]:
        raise AssertionError("child-defect parent property was violated")
    minimum = forward[-1][target]
    backward: list[dict[int, int]] = [{} for _ in frozen]
    backward[-1] = {target: 0}
    for time_index in range(len(frozen) - 2, -1, -1):
        costs = {}
        for parent in frozen[time_index]:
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
            for coordinate in frozen[0]
            if backward[0].get(coordinate) == minimum
        )
    )
    edges: dict[tuple[int, int], tuple[int, ...]] = {}
    for time_index in range(len(frozen) - 1):
        for parent, prefix_cost in forward[time_index].items():
            children = tuple(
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
            if children:
                edges[(time_index, parent)] = children
    return minimum, starts, edges


def injective_minimum_path(
    layers: Sequence[Iterable[int]], target: int, period: int, width: int
) -> tuple[int, ...] | None:
    """Find a minimum path with distinct charged labels, if one exists."""

    _minimum, starts, edges = minimum_path_dag(layers, target)
    final_time = len(layers) - 1
    states: list[tuple[int, tuple[int, ...], frozenset[Any]]] = [
        (start, (start,), frozenset()) for start in starts
    ]
    for source_time in range(final_time):
        next_states: list[tuple[int, tuple[int, ...], frozenset[Any]]] = []
        seen: set[tuple[int, frozenset[Any]]] = set()
        arrival_time = source_time + 1
        for parent, path, used in states:
            for child in edges.get((source_time, parent), ()):
                next_used = used
                if abs(child) >= abs(parent):
                    label = (
                        a_cone(child, arrival_time, width),
                        arrival_time % period,
                    )
                    if label in used:
                        continue
                    next_used = used | {label}
                key = (child, next_used)
                if key not in seen:
                    seen.add(key)
                    next_states.append((child, path + (child,), next_used))
        states = next_states
        if not states:
            return None
    return states[0][1] if states else None


def virtual_target_has_real_parent(
    defects: Sequence[Iterable[int]], horizon: int
) -> bool:
    """Whether a virtual centre defect at H+1 has an actual defect parent."""

    layer = frozenset(defects[horizon])
    return any(coordinate in layer for coordinate in (-1, 0, 1))


def active_parents(row: Iterable[int], child: int) -> tuple[int, ...]:
    """Locally active Rule-30 parents for one earlier-component child."""

    current = frozenset(row)
    result = [child - 1]  # Rule 30 is left permutive.
    if child + 1 not in current:
        result.append(child)
    if child not in current:
        result.append(child + 1)
    return tuple(result)


def occupied_boundary_influence_path(
    rows: Sequence[Iterable[int]], horizon: int
) -> tuple[int, ...] | None:
    """An active local-dependency path from an occupied hull edge to (0,H)."""

    if horizon < 0 or horizon >= len(rows):
        raise ValueError("horizon outside supplied rows")
    initial = frozenset(rows[0])
    if not initial:
        return None
    boundaries = {min(initial), max(initial)}
    reachable: dict[int, tuple[int, ...]] = {0: (0,)}
    for time_index in range(horizon - 1, -1, -1):
        predecessors: dict[int, tuple[int, ...]] = {}
        for child, reverse_path in reachable.items():
            for parent in active_parents(rows[time_index], child):
                predecessors.setdefault(parent, (parent,) + reverse_path)
        reachable = predecessors
    candidates = [
        path for coordinate, path in reachable.items() if coordinate in boundaries
    ]
    return min(candidates, key=lambda path: (abs(path[0]), -path[0], path)) if candidates else None


def outer_right_path(initial: Iterable[int], period: int, horizon: int) -> tuple[int, ...]:
    """Permanent right outer-defect ray of the product orbit."""

    current = frozenset(initial)
    if not current:
        raise ValueError("initial configuration must be nonzero")
    right = max(current)
    return tuple(right + period + time_index for time_index in range(horizon + 1))


def charge_lower_bound(width: int, period: int, horizon: int) -> int:
    """Ceiling of max(0,(H-W-p)/2)."""

    excess = horizon - width - period
    return max(0, (excess + 1) // 2)


def load_maxima(path: Path) -> dict[tuple[int, int], int]:
    with path.open(encoding="utf-8", newline="") as handle:
        return {
            (int(row["p"]), int(row["W"])): int(
                row["exact_maximum_agreement_horizon"]
            )
            for row in csv.DictReader(handle)
        }


def audit_domain(period: int, width: int, maximum: int) -> dict[str, Any]:
    """Audit nearest-target cutoff paths on one discriminating domain."""

    word_count = 0
    cutoff_count = 0
    maximum_canonical_multiplicity = 0
    first_canonical_collision = None
    first_no_injective_minimum_path = None
    charge_bound_violations = []
    virtual_parent_failures = 0
    boundary_influence_failures = 0
    largest_virtual_failure_horizon = None
    largest_boundary_failure_horizon = None
    largest_virtual_failure_witness = None
    largest_boundary_failure_witness = None
    first_virtual_parent_failure = None
    first_boundary_influence_failure = None
    first_canonical_nesting_failure = None
    for word in range(1, 1 << (2 * width + 1)):
        initial = core.word_to_sparse(word, -width, width)
        rows = core.sparse_rows(initial, maximum + period + 1)
        defects = [
            rows[time_index] ^ rows[time_index + period]
            for time_index in range(maximum + 2)
        ]
        failure = next(
            time_index
            for time_index, layer in enumerate(defects)
            if 0 in layer
        )
        word_count += 1
        previous_canonical: tuple[int, ...] | None = None
        for horizon in range(1, failure):
            cutoff_count += 1
            if not virtual_target_has_real_parent(defects, horizon):
                virtual_parent_failures += 1
                largest_virtual_failure_horizon = max(
                    largest_virtual_failure_horizon or horizon, horizon
                )
                if (
                    largest_virtual_failure_witness is None
                    or horizon > largest_virtual_failure_witness["H"]
                ):
                    largest_virtual_failure_witness = {
                        "word_integer": word,
                        "ones": sorted(initial),
                        "H": horizon,
                    }
                if first_virtual_parent_failure is None:
                    first_virtual_parent_failure = {
                        "word_integer": word,
                        "ones": sorted(initial),
                        "H": horizon,
                    }
            if occupied_boundary_influence_path(rows, horizon) is None:
                boundary_influence_failures += 1
                largest_boundary_failure_horizon = max(
                    largest_boundary_failure_horizon or horizon, horizon
                )
                if (
                    largest_boundary_failure_witness is None
                    or horizon > largest_boundary_failure_witness["H"]
                ):
                    largest_boundary_failure_witness = {
                        "word_integer": word,
                        "ones": sorted(initial),
                        "H": horizon,
                    }
                if first_boundary_influence_failure is None:
                    first_boundary_influence_failure = {
                        "word_integer": word,
                        "ones": sorted(initial),
                        "H": horizon,
                    }
            target = nearest_defect(defects[horizon])
            path = minimum_charge_path(defects[: horizon + 1], target)
            if path is None:
                raise AssertionError("real cutoff defect has no parent path")
            if (
                previous_canonical is not None
                and path.coordinates[:-1] != previous_canonical
                and first_canonical_nesting_failure is None
            ):
                first_canonical_nesting_failure = {
                    "word_integer": word,
                    "ones": sorted(initial),
                    "earlier_H": horizon - 1,
                    "earlier_path": previous_canonical,
                    "later_H": horizon,
                    "later_path": path.coordinates,
                }
            previous_canonical = path.coordinates
            lower = charge_lower_bound(width, period, horizon)
            if path.noninward_steps < lower:
                charge_bound_violations.append(
                    {
                        "word_integer": word,
                        "H": horizon,
                        "charge": path.noninward_steps,
                        "lower_bound": lower,
                    }
                )
            labels = charged_labels(path.coordinates, period, width)
            multiplicity = maximum_multiplicity(labels)
            maximum_canonical_multiplicity = max(
                maximum_canonical_multiplicity, multiplicity
            )
            if multiplicity > 1 and first_canonical_collision is None:
                first_canonical_collision = {
                    "word_integer": word,
                    "word_left_to_right": "".join(
                        "1" if coordinate in initial else "0"
                        for coordinate in range(-width, width + 1)
                    ),
                    "ones": sorted(initial),
                    "H": horizon,
                    "target": target,
                    "charge": path.noninward_steps,
                    "path": path.coordinates,
                    "labels": labels,
                    "maximum_multiplicity": multiplicity,
                }
            if first_no_injective_minimum_path is None:
                alternative = injective_minimum_path(
                    defects[: horizon + 1], target, period, width
                )
                if alternative is None:
                    first_no_injective_minimum_path = {
                        "word_integer": word,
                        "ones": sorted(initial),
                        "H": horizon,
                        "target": target,
                        "minimum_charge": path.noninward_steps,
                        "canonical_path": path.coordinates,
                    }
    return {
        "claim_status": "PROVED_BOUNDED",
        "p": period,
        "W": width,
        "configuration_class": "every nonzero row supported in [-W,W]",
        "path_selection": (
            "nearest layer-H defect, positive sign tie; canonical minimum-charge "
            "path with the Phase-1 parent tie rule"
        ),
        "rows_checked": word_count,
        "agreement_cutoffs_checked": cutoff_count,
        "maximum_canonical_A_cone_phase_multiplicity": (
            maximum_canonical_multiplicity
        ),
        "first_canonical_collision": first_canonical_collision,
        "first_no_injective_minimum_path": first_no_injective_minimum_path,
        "first_canonical_nesting_failure": first_canonical_nesting_failure,
        "charge_bound_violations": charge_bound_violations,
        "virtual_target": {
            "failure_count": virtual_parent_failures,
            "largest_failure_H": largest_virtual_failure_horizon,
            "largest_failure_witness": largest_virtual_failure_witness,
            "first_failure": first_virtual_parent_failure,
        },
        "occupied_boundary_influence": {
            "failure_count": boundary_influence_failures,
            "largest_failure_H": largest_boundary_failure_horizon,
            "largest_failure_witness": largest_boundary_failure_witness,
            "first_failure": first_boundary_influence_failure,
        },
    }


def selected_extremizer_audit(path: Path) -> list[dict[str, Any]]:
    """Audit all stored extremizers at two larger discriminating domains."""

    payload = json.loads(path.read_text(encoding="utf-8"))
    selected = {(2, 8), (4, 5)}
    results = []
    for case in payload["symmetric_exhaustive"]["cases"]:
        key = (case["p"], case["W"])
        if key not in selected:
            continue
        for witness in case["extremizers"]:
            word = witness["word_integer"]
            period, width = key
            failure = witness["first_failure_time"]
            initial = core.word_to_sparse(word, -width, width)
            _rows, defects = defect_layers(initial, period, failure - 1)
            maximum = 0
            no_injective = None
            for horizon in range(1, failure):
                target = nearest_defect(defects[horizon])
                canonical = minimum_charge_path(defects[: horizon + 1], target)
                if canonical is None:
                    raise AssertionError("missing extremizer cutoff path")
                maximum = max(
                    maximum,
                    maximum_multiplicity(
                        charged_labels(canonical.coordinates, period, width)
                    ),
                )
                if (
                    injective_minimum_path(
                        defects[: horizon + 1], target, period, width
                    )
                    is None
                ):
                    no_injective = horizon
                    break
            results.append(
                {
                    "p": period,
                    "W": width,
                    "word_integer": word,
                    "first_failure": failure,
                    "maximum_canonical_A_cone_phase_multiplicity": maximum,
                    "first_cutoff_without_injective_minimum_path": no_injective,
                }
            )
    return results


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path, default=DEFAULT_TABLE)
    parser.add_argument("--phase1-data", type=Path, default=DEFAULT_PHASE1)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    maxima = load_maxima(args.table)
    started = time.monotonic()
    domains = [
        audit_domain(period, width, maxima[(period, width)])
        for period, width in DEFAULT_DOMAINS
    ]
    family_period, family_horizon = 3, 5
    family_width = family_horizon + family_period + 2
    family_initial = frozenset({family_width})
    family_rows, family_defects = defect_layers(
        family_initial, family_period, family_horizon
    )
    family = {
        "p": family_period,
        "H": family_horizon,
        "W": family_width,
        "initial_ones": sorted(family_initial),
        "centre_agrees_through_H": centre_agrees(family_defects),
        "virtual_target_has_real_parent": virtual_target_has_real_parent(
            family_defects, family_horizon
        ),
        "occupied_boundary_influence_path_to_cutoff": (
            occupied_boundary_influence_path(family_rows, family_horizon)
        ),
    }
    outer_period, outer_horizon = 2, 10
    outer_width = outer_horizon + outer_period + 2
    outer_initial = frozenset({outer_width})
    _outer_rows, outer_defects = defect_layers(
        outer_initial, outer_period, outer_horizon
    )
    outer = outer_right_path(
        outer_initial, period=outer_period, horizon=outer_horizon
    )
    outer_labels = charged_labels(
        outer, period=outer_period, width=outer_width
    )
    payload = {
        "schema_version": 1,
        "claim_discipline": "SOURCE/OBSERVED/CONJECTURED/PROVED/PROVED_BOUNDED/REFUTED/UNKNOWN",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python_version": platform.python_version(),
        "source_script": str(Path(__file__).relative_to(ROOT)),
        "source_script_sha256": sha256(Path(__file__)),
        "core_script_sha256": sha256(Path(core.__file__)),
        "command": shlex.join([sys.executable, *sys.argv]),
        "objective": (
            "finite-horizon causal paths under centre agreement through H, "
            "without assuming any later centre defect"
        ),
        "single_seed_family_counterexample": family,
        "nearest_defect_domains": domains,
        "selected_extremizers": selected_extremizer_audit(args.phase1_data),
        "outer_ray_example": {
            "p": outer_period,
            "W": outer_width,
            "H": outer_horizon,
            "initial_ones": sorted(outer_initial),
            "centre_agrees_through_H": centre_agrees(outer_defects),
            "path": outer,
            "charged_label_count": len(outer_labels),
            "maximum_A_cone_phase_multiplicity": maximum_multiplicity(
                outer_labels
            ),
            "labels": outer_labels,
        },
        "totals": {
            "rows_checked": sum(case["rows_checked"] for case in domains),
            "agreement_cutoffs_checked": sum(
                case["agreement_cutoffs_checked"] for case in domains
            ),
            "charge_bound_violations": sum(
                len(case["charge_bound_violations"]) for case in domains
            ),
            "canonical_collision_domains": sum(
                case["first_canonical_collision"] is not None for case in domains
            ),
            "no_injective_path_domains": sum(
                case["first_no_injective_minimum_path"] is not None
                for case in domains
            ),
        },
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
                "totals": payload["totals"],
                "family": family,
                "outer_ray_maximum_multiplicity": (
                    payload["outer_ray_example"][
                        "maximum_A_cone_phase_multiplicity"
                    ]
                ),
                "elapsed_seconds": payload["elapsed_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
