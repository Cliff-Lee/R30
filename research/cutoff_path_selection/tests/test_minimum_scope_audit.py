from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
INHERITED = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(INHERITED))

import exchange_analysis as exchange
import finite_horizon_paths as inherited
import minimum_scope_audit as audit
import optimal_multiplicity as optimal


def brute_some_path_collides(
    layers, period: int, width: int, starts, edges, target: int
) -> bool:
    paths = [(start,) for start in starts]
    for time_index in range(len(layers) - 1):
        paths = [
            path + (child,)
            for path in paths
            for child in edges.get((time_index, path[-1]), ())
        ]
    return any(
        inherited.maximum_multiplicity(
            inherited.charged_labels(path, period, width)
        )
        > 1
        for path in paths
        if path[-1] == target
    )


def test_collision_existence_dp_matches_brute_on_small_real_cases() -> None:
    for width in range(0, 3):
        for period in range(1, 4):
            maximum = optimal.maximum_for(
                optimal.load_maxima(optimal.DEFAULT_TABLE), period, width
            )
            for word in range(1, 1 << (2 * width + 1)):
                _trace, defects, _failure = optimal.packed_instance(
                    word, width, period, maximum
                )
                for horizon in range(len(defects)):
                    layers = defects[: horizon + 1]
                    target = inherited.nearest_defect(layers[-1])
                    _minimum, starts, edges = inherited.minimum_path_dag(
                        layers, target
                    )
                    assert audit.some_path_collides(
                        layers, period, width, starts, edges, target
                    ) == brute_some_path_collides(
                        layers, period, width, starts, edges, target
                    )


def test_known_rule30_case_has_good_and_bad_minimum_paths() -> None:
    payload = exchange.known_exchange_payload()
    import path_dag

    dag = path_dag.build_path_dag(
        payload["initial"],
        payload["p"],
        payload["W"],
        payload["H"],
        target=payload["target"],
    )
    minimum, starts, edges = inherited.minimum_path_dag(
        dag.layers, payload["target"]
    )
    assert minimum == payload["minimum_target_charge"]
    assert audit.some_path_collides(
        dag.layers,
        payload["p"],
        payload["W"],
        starts,
        edges,
        payload["target"],
    )
    assert (
        optimal.path_with_multiplicity_bound(
            dag.layers,
            payload["p"],
            payload["W"],
            1,
            targets=(payload["target"],),
            starts=starts,
            allowed_edges=edges,
        )
        is not None
    )


def test_outer_ray_has_no_injective_path_after_phase_repeats() -> None:
    period, width, horizon = 2, 1, 5
    layers = exchange.ray_layers(period, width, horizon)
    target = next(iter(layers[-1]))
    starts = (next(iter(layers[0])),)
    edges = {
        (time_index, next(iter(layers[time_index]))): (
            next(iter(layers[time_index + 1])),
        )
        for time_index in range(horizon)
    }
    assert audit.some_path_collides(
        layers, period, width, starts, edges, target
    )
    assert (
        optimal.path_with_multiplicity_bound(
            layers,
            period,
            width,
            1,
            targets=(target,),
            starts=starts,
            allowed_edges=edges,
        )
        is None
    )


def test_targeted_run_records_exact_parameter_lists() -> None:
    result = audit.run_audit((2,), (1,), witness_cap=1)
    assert result["parameter_range"]["p_values"] == [2]
    assert result["parameter_range"]["W_values"] == [1]


def test_word_payload_uses_left_to_right_coordinate_convention() -> None:
    payload = audit.word_payload(
        16645,
        9,
        2,
        13,
        {
            "target": -1,
            "minimum_charge": 3,
            "canonical_multiplicity": 1,
            "canonical_path": (),
            "minimum_injective": (),
            "target_injective": (),
            "unrestricted_injective": (),
        },
    )
    assert payload["ones"] == [-9, -7, -1, 5]
    assert payload["word_left_to_right"] == "1010000010000010000"
