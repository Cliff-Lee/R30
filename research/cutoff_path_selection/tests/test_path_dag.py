from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "cutoff_path_selection" / "scripts"))
sys.path.insert(0, str(ROOT / "research" / "fixed_width_rigidity" / "scripts"))

import audit_inherited as brute
import finite_horizon_paths as inherited
import path_dag


def test_real_path_dag_bijection_and_metadata() -> None:
    dag = path_dag.build_path_dag(
        initial={-1}, period=2, width=1, horizon=4
    )
    paths = path_dag.enumerate_dag_paths(dag)
    expected = brute.enumerate_paths(dag.layers, dag.target)
    assert set(paths) == set(expected)
    assert paths
    assert all(path[-1] == dag.target for path in paths)
    assert all(
        all(
            coordinate in dag.layers[time_index]
            for time_index, coordinate in enumerate(path)
        )
        for path in paths
    )
    minimum = min(brute.path_charge(path) for path in paths)
    assert dag.minimum_target_charge == minimum
    assert all(record.product_state in {"10", "01"} for record in dag.vertices)
    assert all(record.coordinate != 0 for record in dag.vertices)


def test_minimum_route_projection_equals_brute_minimizers() -> None:
    dag = path_dag.build_path_dag(
        initial={-1}, period=2, width=1, horizon=4
    )
    all_paths = path_dag.enumerate_dag_paths(dag)
    expected = {
        path
        for path in all_paths
        if brute.path_charge(path) == dag.minimum_target_charge
    }
    actual = set(path_dag.enumerate_dag_paths(dag, minimum_only=True))
    assert actual == expected


def test_path_dag_costs_match_inherited_implementation_small() -> None:
    for period in (1, 2, 3):
        for width in (0, 1, 2):
            for word in range(1, 1 << (2 * width + 1)):
                initial = brute.decode(word, width)
                rows = brute.evolution(initial, 8 + period)
                defects = [
                    rows[time_index] ^ rows[time_index + period]
                    for time_index in range(9)
                ]
                for horizon in range(5):
                    if 0 in defects[horizon]:
                        break
                    dag = path_dag.build_path_dag(
                        initial, period, width, horizon
                    )
                    inherited_minimum, _starts, _edges = (
                        inherited.minimum_path_dag(
                            defects[: horizon + 1], dag.target
                        )
                    )
                    assert dag.minimum_target_charge == inherited_minimum


def test_edge_charge_and_local_neighbourhood_outputs() -> None:
    period, width, horizon = 2, 1, 4
    initial = {-1}
    dag = path_dag.build_path_dag(initial, period, width, horizon)
    records = {record.key: record for record in dag.vertices}
    for edge in dag.edges:
        assert edge.charged == (
            abs(edge.target[1]) >= abs(edge.source[1])
        )
        child = records[edge.target]
        assert child.A_neighbourhood is not None
        assert child.B_neighbourhood is not None
        assert brute.rule30(
            *(int(value) for value in child.A_neighbourhood)
        ) == int(child.product_state[0])
        assert brute.rule30(
            *(int(value) for value in child.B_neighbourhood)
        ) == int(child.product_state[1])


def test_to_dict_is_json_serializable() -> None:
    import json

    dag = path_dag.build_path_dag({-1}, period=2, width=1, horizon=3)
    encoded = json.dumps(dag.to_dict(), sort_keys=True)
    assert '"minimum_target_charge"' in encoded
