from __future__ import annotations

import importlib.util
import json
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "verify_periodic_core_orbits.py"
SPEC = importlib.util.spec_from_file_location("verify_periodic_core_orbits", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_period_seven_component() -> None:
    report = MODULE.build_report()
    assert report["central_blocks"] == ["11", "11"]
    assert report["interface_period"] == "10"
    assert report["left_completion_eventually_zero"] is False
    generated = json.loads((SCRIPT.parent / "periodic_core_orbits.json").read_text())
    assert generated == report
