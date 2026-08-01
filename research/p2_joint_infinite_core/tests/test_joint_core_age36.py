from __future__ import annotations

import importlib.util
import json
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "verify_joint_core_age36.py"
SPEC = importlib.util.spec_from_file_location("verify_joint_core_age36", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_age36_projection_audit() -> None:
    report = MODULE.build_report()
    assert report["total_right_words"] == 44
    assert report["alternating_projection_words"] == [
        "0101010101",
        "1010101010",
    ]
    assert report["total_joint_states"] is None
    assert report["preserved_K36_forward_check"]["maximum_forced_survival"] == 4
    generated = json.loads((SCRIPT.parent / "joint_core_age36.json").read_text())
    assert generated == report
