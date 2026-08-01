from __future__ import annotations

import importlib.util
import json
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "verify_parametric_core.py"
SPEC = importlib.util.spec_from_file_location("verify_parametric_core", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_fixed_suffixes_are_not_complete_left_states() -> None:
    records = MODULE.suffix_hostile_pairs(10)
    assert [record["suffix_length"] for record in records] == list(range(1, 11))
    for record in records:
        assert record["prefix_a"].endswith(record["common_suffix"])
        assert record["prefix_b"].endswith(record["common_suffix"])
        assert record["next_options_a"] != record["next_options_b"]


def test_no_claimed_parametric_cover() -> None:
    parametric, invariants = MODULE.build_reports()
    assert parametric["status"] == "UNKNOWN"
    assert parametric["parametric_families"] == []
    assert invariants["status"] == "UNKNOWN"
    assert json.loads((SCRIPT.parent / "parametric_joint_core.json").read_text()) == parametric
    assert json.loads((SCRIPT.parent / "invariant_candidates.json").read_text()) == invariants
