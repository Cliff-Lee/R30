from __future__ import annotations

import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "fixed_width_rigidity" / "scripts"))

import core
import finite_horizon_paths as finite


def test_single_seed_refutes_virtual_and_boundary_cutoff_paths() -> None:
    period, horizon = 2, 3
    width = horizon + period + 2
    initial = frozenset({width})
    rows, defects = finite.defect_layers(initial, period, horizon)
    assert finite.centre_agrees(defects)
    assert not finite.virtual_target_has_real_parent(defects, horizon)
    assert finite.occupied_boundary_influence_path(rows, horizon) is None


def test_active_parent_rule_by_literal_flips() -> None:
    for mask in range(8):
        row = frozenset(
            coordinate - 1 for coordinate in range(3) if mask & (1 << coordinate)
        )
        baseline = core.rule30(-1 in row, 0 in row, 1 in row)
        expected = set()
        for parent in (-1, 0, 1):
            changed = row ^ {parent}
            value = core.rule30(-1 in changed, 0 in changed, 1 in changed)
            if value != baseline:
                expected.add(parent)
        assert set(finite.active_parents(row, 0)) == expected


def test_real_cutoff_path_and_charge_bound_exhaustively_small() -> None:
    for period in (1, 2, 3):
        for width in (1, 2):
            for word in range(1, 1 << (2 * width + 1)):
                initial = core.word_to_sparse(word, -width, width)
                rows = core.sparse_rows(initial, 8 + period)
                defects = [
                    rows[t] ^ rows[t + period] for t in range(9)
                ]
                for horizon in range(1, 8):
                    if 0 in defects[horizon]:
                        break
                    target = finite.nearest_defect(defects[horizon])
                    path = finite.minimum_charge_path(
                        defects[: horizon + 1], target
                    )
                    assert path is not None
                    assert len(path.coordinates) == horizon + 1
                    assert all(
                        coordinate in defects[t]
                        for t, coordinate in enumerate(path.coordinates)
                    )
                    assert path.noninward_steps >= finite.charge_lower_bound(
                        width, period, horizon
                    )


def test_minimum_path_dag_and_injective_search() -> None:
    layers = [
        {-3, 2},
        {-2, 2, 1},
        {-1, 1},
        {0},
    ]
    minimum, starts, edges = finite.minimum_path_dag(layers, target=0)
    assert minimum == 0
    assert starts == (-3,)
    assert edges[(0, -3)] == (-2,)
    assert finite.injective_minimum_path(layers, 0, period=2, width=3) == (
        -3,
        -2,
        -1,
        0,
    )


def test_minimum_path_dag_against_brute_path_enumeration() -> None:
    layers = [
        {-2, 1},
        {-2, -1, 1, 2},
        {-1, 0, 1},
        {1},
    ]
    target = 1
    brute_paths = [
        path
        for path in itertools.product(*[sorted(layer) for layer in layers])
        if path[-1] == target
        and all(abs(child - parent) <= 1 for parent, child in zip(path, path[1:]))
    ]
    costs = {
        path: sum(
            abs(child) >= abs(parent)
            for parent, child in zip(path, path[1:])
        )
        for path in brute_paths
    }
    brute_minimum = min(costs.values())
    brute_minimizers = {
        path for path, cost in costs.items() if cost == brute_minimum
    }

    minimum, starts, edges = finite.minimum_path_dag(layers, target)
    assert minimum == brute_minimum
    dag_paths = {(start,) for start in starts}
    for time_index in range(len(layers) - 1):
        dag_paths = {
            path + (child,)
            for path in dag_paths
            for child in edges.get((time_index, path[-1]), ())
        }
    assert dag_paths == brute_minimizers

    brute_has_injective = any(
        len(labels := finite.charged_labels(path, period=2, width=2))
        == len(set(labels))
        for path in brute_minimizers
    )
    found = finite.injective_minimum_path(layers, target, period=2, width=2)
    assert (found is not None) == brute_has_injective


def test_outer_ray_has_growing_repeated_labels() -> None:
    period, horizon = 2, 10
    width = horizon + period + 2
    initial = frozenset({width})
    _rows, defects = finite.defect_layers(initial, period, horizon)
    assert finite.centre_agrees(defects)
    path = finite.outer_right_path(initial, period=period, horizon=horizon)
    assert path == tuple(range(width + period, width + period + horizon + 1))
    labels = finite.charged_labels(path, period=period, width=width)
    assert len(labels) == 10
    assert finite.maximum_multiplicity(labels) == 5


def test_nested_cones_and_path_label_bound() -> None:
    path = (-4, -3, -3, -2, -1, -2, -1, 0)
    cones = [
        finite.a_cone(coordinate, time_index, width=3)
        for time_index, coordinate in enumerate(path)
    ]
    as_sets = [
        set() if cone is None else set(range(cone[0], cone[1] + 1))
        for cone in cones
    ]
    assert all(left <= right for left, right in zip(as_sets, as_sets[1:]))
    labels = finite.charged_labels(path, period=3, width=3)
    assert len(set(labels)) <= 3 * (2 * 3 + 2)


def test_narrow_domain_audit_compares_all_three_constructions() -> None:
    result = finite.audit_domain(period=1, width=1, maximum=1)
    assert result["rows_checked"] == 7
    assert not result["charge_bound_violations"]
    assert result["first_canonical_collision"] is None
    assert result["first_no_injective_minimum_path"] is None
    assert "first_canonical_nesting_failure" in result
    assert "failure_count" in result["virtual_target"]
    assert "failure_count" in result["occupied_boundary_influence"]
