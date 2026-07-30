from __future__ import annotations

import importlib.util
import json
from pathlib import Path


CHECKER = Path(__file__).resolve().parents[1] / "verify_period_two_obstruction.py"
SPEC = importlib.util.spec_from_file_location("period_two_obstruction", CHECKER)
assert SPEC and SPEC.loader
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)


def test_explicit_witness_transitions() -> None:
    successors = tuple(checker.update_ring(row) for row in checker.WITNESS)
    assert successors == checker.WITNESS[1:] + checker.WITNESS[:1]


def test_centre_has_exact_period_two() -> None:
    centre = "".join(row[0] for row in checker.WITNESS)
    assert centre == "1010"
    assert checker.least_period(centre) == 2


def test_right_neighbour_has_exact_period_four() -> None:
    right = "".join(row[1] for row in checker.WITNESS)
    assert right == "1001"
    assert checker.least_period(right) == 4


def test_stated_property_is_absent_below_ring_size_seven() -> None:
    assert {
        width: checker.obstruction_count(width) for width in range(1, 7)
    } == {width: 0 for width in range(1, 7)}
    assert checker.has_stated_property(checker.WITNESS)


def test_literal_inverse_reconstructs_the_left_input() -> None:
    assert checker.verify_left_inverse() == 8


def test_archived_report_values() -> None:
    report = checker.build_report()
    assert report["minimum_ring_size"] == 7
    assert report["counts_by_ring_size"] == {
        "1": 0,
        "2": 0,
        "3": 0,
        "4": 0,
        "5": 0,
        "6": 0,
        "7": 7,
    }
    archived = json.loads(
        (CHECKER.parent / "period_two_obstruction_report.json").read_text(
            encoding="utf-8"
        )
    )
    assert archived == report
