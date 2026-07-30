from __future__ import annotations

import importlib.util
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "experiments"
    / "verify_lifting_boundary.py"
)
SPEC = importlib.util.spec_from_file_location("verify_lifting_boundary", SCRIPT)
assert SPEC and SPEC.loader
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


def test_rule30_implementations_agree() -> None:
    for left in (0, 1):
        for centre in (0, 1):
            for right in (0, 1):
                assert module.rule_table(left, centre, right) == module.rule_boolean(
                    left, centre, right
                )


def test_seven_is_minimal_ring_size_for_stated_obstruction() -> None:
    report = module.build_report(7)
    assert report["minimum_counterexample_ring_size"] == 7
    witness = report["first_counterexample"]
    assert witness["cycle"] == ["1111101", "0000001", "1000011", "0100110"]
    assert witness["centre_trace"] == "1010"
    assert witness["right_trace"] == "1001"


def test_ring_cycle_lifts_to_full_line() -> None:
    cycle = [
        tuple(map(int, row))
        for row in ("1111101", "0000001", "1000011", "0100110")
    ]
    assert module.verify_periodic_line_lift(cycle) == 172


def test_trace_inverse_is_unique_exhaustively() -> None:
    assert module.verify_trace_inverse(5) == 12744
