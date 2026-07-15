from __future__ import annotations

import json

import pytest

pytest.importorskip("z3")

from rule30proof.artifacts import solve_run, write_json_atomic


def test_sat_artifact_contains_replay_and_analysis(tmp_path) -> None:
    record, smt2 = solve_run(p=3, width=3, horizon=4, seed=30)
    assert record["status"] == "sat"
    assert record["model"]["ones"]
    assert record["verification"]["verified"] is True
    assert record["verification"]["rows_cross_checked"] == 8
    assert "runtime_seconds" in record["solver"]
    assert "log" in record["solver"]
    assert record["analysis"]["first_centre_disagreement_search_limit"] == 8
    assert smt2 and "check-sat" in smt2
    path = tmp_path / "record.json"
    write_json_atomic(path, record)
    assert json.loads(path.read_text())["run_id"] == record["run_id"]


def test_unsat_artifact_never_claims_a_model() -> None:
    record, _ = solve_run(p=1, width=0, horizon=1, seed=30)
    assert record["status"] == "unsat"
    assert record["model"] is None
    assert record["verification"] is None
    assert record["analysis"] is None
