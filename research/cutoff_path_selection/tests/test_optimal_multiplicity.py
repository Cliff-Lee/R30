from __future__ import annotations

import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "cutoff_path_selection" / "scripts"))

import audit_inherited as brute
import optimal_multiplicity as optimal


def brute_optimum(
    layers: list[set[int]],
    period: int,
    width: int,
    targets: set[int] | None = None,
) -> tuple[int, set[tuple[int, ...]]]:
    terminal = layers[-1] if targets is None else targets
    paths = {
        path
        for target in terminal
        for path in brute.enumerate_paths(layers, target)
    }
    values = {
        path: optimal.path_multiplicity(path, period, width)
        for path in paths
    }
    minimum = min(values.values())
    return minimum, {
        path for path, value in values.items() if value == minimum
    }


def test_mask_antichain_subset_dominance() -> None:
    bucket = {0b0011, 0b0101}
    assert not optimal.insert_mask_antichain(bucket, 0b0111)
    assert optimal.insert_mask_antichain(bucket, 0b0001)
    assert bucket == {0b0001}


def test_usage_antichain_componentwise_dominance() -> None:
    bucket = {
        (1, 0, 1): (2, 1),
        (0, 2, 0): (3, 2),
    }
    assert not optimal.insert_usage_antichain(
        bucket, (1, 1, 1), (4, 3)
    )
    assert optimal.insert_usage_antichain(
        bucket, (0, 1, 0), (1, 1)
    )
    assert bucket == {(1, 0, 1): (2, 1), (0, 1, 0): (1, 1)}


def test_exact_optimum_against_all_small_synthetic_dags() -> None:
    coordinates = (-1, 0, 1)
    subsets = brute.nonempty_subsets(coordinates)
    for layers_tuple in itertools.product(subsets, repeat=3):
        layers = [set(layer) for layer in layers_tuple]
        if not any(
            brute.enumerate_paths(layers, target)
            for target in layers[-1]
        ):
            continue
        for period in (1, 2):
            expected, _paths = brute_optimum(
                layers, period=period, width=2
            )
            actual, path = optimal.optimal_path(
                layers, period=period, width=2
            )
            assert actual == expected
            assert path[-1] in layers[-1]
            assert optimal.path_multiplicity(path, period, 2) == actual


def test_injective_profiles_match_brute_by_layer() -> None:
    layers = [
        {-2, 1},
        {-1, 1, 2},
        {-1, 1},
        {-1, 1, 2},
    ]
    profiles = optimal.injective_profiles(layers, period=2, width=2)
    for horizon, profile in enumerate(profiles):
        prefix = layers[: horizon + 1]
        expected, _paths = brute_optimum(prefix, period=2, width=2)
        assert bool(profile["multiplicity_zero_exists"]) == (expected == 0)
        assert bool(profile["injective_exists"]) == (expected <= 1)


def test_nearest_minimum_and_charge_overhead_against_brute() -> None:
    initial = {-1}
    period, width, horizon = 2, 1, 4
    rows = brute.evolution(initial, horizon + period)
    layers = [
        rows[time_index] ^ rows[time_index + period]
        for time_index in range(horizon + 1)
    ]
    target = optimal.inherited.nearest_defect(layers[-1])
    all_target_paths = brute.enumerate_paths(layers, target)
    minimum_charge = min(brute.path_charge(path) for path in all_target_paths)
    minimum_paths = {
        path
        for path in all_target_paths
        if brute.path_charge(path) == minimum_charge
    }
    expected_minimum = min(
        optimal.path_multiplicity(path, period, width)
        for path in minimum_paths
    )
    actual_minimum, minimum_path = optimal.nearest_minimum_optimum(
        layers, period, width
    )
    assert actual_minimum == expected_minimum
    assert minimum_path in minimum_paths

    for overhead in (0, 1, period):
        allowed = {
            path
            for path in all_target_paths
            if brute.path_charge(path) <= minimum_charge + overhead
        }
        expected = min(
            optimal.path_multiplicity(path, period, width)
            for path in allowed
        )
        actual, path = optimal.nearest_charge_overhead_optimum(
            layers, period, width, overhead
        )
        assert actual == expected
        assert path in allowed


def test_small_real_grid_audit() -> None:
    maxima = optimal.load_maxima(ROOT / "results" / "exact_transitions.csv")
    result = optimal.audit_grid(
        maximum_width=2, maximum_period=3, maxima=maxima
    )
    assert result["configuration_periods"] == (1 + 7 + 31) * 3
    assert result["admissible_instances"] > 0
    assert result["injective_failure_count"] == 0
    assert all(record["K"] <= 1 for record in result["records"])
