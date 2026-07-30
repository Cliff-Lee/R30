"""Independent checks for claims displayed in the final Pierre manuscript."""

from __future__ import annotations

import sys
from pathlib import Path


CAMPAIGN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CAMPAIGN))

import verify_asymmetric_period_one as period_one  # noqa: E402


RULE30 = {
    (1, 1, 1): 0,
    (1, 1, 0): 0,
    (1, 0, 1): 0,
    (1, 0, 0): 1,
    (0, 1, 1): 1,
    (0, 1, 0): 1,
    (0, 0, 1): 1,
    (0, 0, 0): 0,
}


def ring_step(word: str) -> str:
    bits = tuple(map(int, word))
    width = len(bits)
    return "".join(
        str(RULE30[(bits[(i - 1) % width], bits[i], bits[(i + 1) % width])])
        for i in range(width)
    )


def least_period(word: str) -> int:
    for period in range(1, len(word) + 1):
        if all(word[i] == word[(i + period) % len(word)] for i in range(len(word))):
            return period
    raise AssertionError("a cyclic word has a period")


def test_rule_table_matches_boolean_formula_and_left_inverse() -> None:
    for (left, centre, right), output in RULE30.items():
        assert output == left ^ (centre | right)
        assert left == output ^ (centre | right)


def test_period_seven_obstruction_and_exact_periods() -> None:
    cycle = ("1111101", "0000001", "1000011", "0100110")
    assert tuple(ring_step(row) for row in cycle) == cycle[1:] + cycle[:1]
    centre = "".join(row[0] for row in cycle)
    neighbour = "".join(row[1] for row in cycle)
    assert centre == "1010"
    assert neighbour == "1001"
    assert least_period(centre) == 2
    assert least_period(neighbour) == 4


def test_asymmetric_formula_and_count_on_small_boxes() -> None:
    audit = period_one.audit(maximum_parameter=3)
    assert audit["case_count"] == 16
    assert audit["configuration_count"] == sum(
        2 ** (ell + r + 1) - 1
        for ell in range(4)
        for r in range(4)
    )
    assert audit["status"] == "PROVED_BOUNDED"
