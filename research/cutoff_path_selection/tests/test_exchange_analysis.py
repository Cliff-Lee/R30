from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
INHERITED = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(INHERITED))

import audit_inherited as literal
import exchange_analysis as exchange


def test_plateau_classification_exhaustively_on_small_geometric_paths() -> None:
    for period in range(1, 4):
        for width in range(0, 4):
            for horizon in range(1, 8):
                for start in range(-width - period, width + period + 1):
                    if start == 0:
                        continue
                    paths = [(start,)]
                    for _time_index in range(1, horizon + 1):
                        paths = [
                            path + (child,)
                            for path in paths
                            for child in (
                                path[-1] - 1,
                                path[-1],
                                path[-1] + 1,
                            )
                            if child != 0
                            and (child > 0) == (path[0] > 0)
                        ]
                    for path in paths:
                        for pair in exchange.repeated_event_pairs(
                            path, period, width
                        ):
                            result = exchange.repeated_pair_geometry(
                                path, period, width, *pair
                            )
                            assert result["phase_gap_multiple"] >= 1
                            assert result["cone_kind"] != "strict_interior"


def test_same_side_clipped_collision_interval_is_unique_geodesic() -> None:
    payload = exchange.known_exchange_payload()
    geometry = payload["collision_geometry"]
    assert geometry["cone_kind"] == "left_clipped"
    assert geometry["side"] == "left"
    assert geometry["same_side_clipped_ballistic"]
    assert geometry["collision_interval_unique_geodesic"]
    assert tuple(geometry["coordinates"]) == (-2, -3, -4)


def test_common_vertex_splice_preserves_real_path() -> None:
    payload = exchange.known_exchange_payload()
    left = tuple(payload["colliding_path"])
    right = tuple(payload["repairing_path"])
    initial = set(payload["initial"])
    import path_dag

    dag = path_dag.build_path_dag(
        initial,
        payload["p"],
        payload["W"],
        payload["H"],
        target=payload["target"],
    )
    for time_index, (a, b) in enumerate(zip(left, right)):
        if a != b:
            continue
        spliced = exchange.splice_at_common_vertex(left, right, time_index)
        assert exchange.is_valid_path(spliced, dag.layers)


def test_known_detour_improves_collision_objective_at_equal_charge() -> None:
    payload = exchange.known_exchange_payload()
    assert payload["minimum_target_charge"] == 3
    assert payload["minimum_path_count"] == 16
    assert payload["colliding_minimum_path_count"] == 1
    assert payload["colliding_objective"][0] == 1
    assert payload["repairing_objective"][0] == 0
    assert payload["colliding_objective"][3] == 3
    assert payload["repairing_objective"][3] == 3
    assert payload["first_common_time_before_collision"] == 6
    assert payload["first_common_time_after_collision"] == 11
    assert payload["replacement_segment_count"] > 1


def test_equal_colour_does_not_imply_equal_local_rule30_slab() -> None:
    payload = exchange.known_exchange_payload()
    first, second = payload["collision_vertex_records"]
    assert first["A_cone"] == second["A_cone"]
    assert first["phase"] == second["phase"]
    assert first["product_state"] == second["product_state"] == "01"
    assert (
        first["A_neighbourhood"],
        first["B_neighbourhood"],
    ) != (
        second["A_neighbourhood"],
        second["B_neighbourhood"],
    )


def test_synthetic_outer_ray_refutes_abstract_selection() -> None:
    for period, width, horizon in itertools.product(
        range(1, 4), range(0, 3), range(1, 8)
    ):
        layers = exchange.ray_layers(period, width, horizon)
        path = tuple(next(iter(layer)) for layer in layers)
        assert exchange.is_valid_path(path, layers)
        assert all(0 not in layer for layer in layers)
        expected = (horizon + period - 1) // period
        assert exchange.ray_multiplicity(period, width, horizon) == expected


def test_complete_payload_is_json_serializable() -> None:
    json.dumps(exchange.build_payload(("exchange_analysis.py",)))
