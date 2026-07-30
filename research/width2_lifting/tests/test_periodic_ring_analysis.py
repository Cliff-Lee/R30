from __future__ import annotations

import importlib.util
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "periodic_ring_analysis.py"
)
SPEC = importlib.util.spec_from_file_location("periodic_ring_analysis", SCRIPT)
assert SPEC and SPEC.loader
ring = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ring)


def independent_rule(left: int, centre: int, right: int) -> int:
    outputs = (0, 1, 1, 1, 1, 0, 0, 0)
    return outputs[4 * left + 2 * centre + right]


def independent_ring_step(state: int, size: int) -> int:
    result = 0
    for position in range(size):
        left = (state >> ((position - 1) % size)) & 1
        centre = (state >> position) & 1
        right = (state >> ((position + 1) % size)) & 1
        result |= independent_rule(left, centre, right) << position
    return result


def test_truth_table_and_unique_left_inverse() -> None:
    assert ring.verify_rule_and_inverse() == 8
    outputs = [
        ring.rule30_literal(left, centre, right)
        for left in (1, 0)
        for centre in (1, 0)
        for right in (1, 0)
    ]
    assert outputs == [0, 0, 0, 1, 1, 1, 1, 0]


def test_word_coordinate_convention() -> None:
    state = ring.word_state("1001000")
    assert ring.state_word(state, 7) == "1001000"
    assert ring.bit(state, 0, 7) == 1
    assert ring.bit(state, 1, 7) == 0
    assert ring.bit(state, -1, 7) == 0


def test_ring_steps_match_separate_literal_implementation_exhaustively() -> None:
    for size in range(1, 7):
        for state in range(1 << size):
            assert ring.ring_step(state, size) == independent_ring_step(state, size)


def test_known_cycle_and_exact_periods() -> None:
    cycle = ring.known_cycle()
    assert [ring.state_word(state, 7) for state in cycle] == list(
        ring.KNOWN_CYCLE_WORDS
    )
    record = ring.mapping_record(7, cycle, 0)
    assert record["centre_trace"] == "1010"
    assert record["right_trace"] == "1001"
    assert record["left_trace"] == "1110"
    assert record["centre_period"] == 2
    assert record["right_period"] == 4
    assert record["left_period"] == 4
    assert record["right_pair_period"] == 4
    assert record["left_pair_period"] == 4
    assert ring.verify_periodic_line_lift(cycle, 7) == 172


def test_least_cyclic_period_is_exact() -> None:
    assert ring.least_cyclic_period((0, 0, 0, 0)) == 1
    assert ring.least_cyclic_period((0, 1, 0, 1)) == 2
    assert ring.least_cyclic_period((1, 0, 0, 1)) == 4
    assert ring.least_cyclic_period(((0, 0), (1, 0), (0, 0), (1, 0))) == 2


def test_seven_is_minimal_for_right_same_period_obstruction() -> None:
    rows, _cycles = ring.enumerate_mappings(7)
    witness = ring.first_obstruction(rows, "right")
    assert witness is not None
    assert witness["ring_size"] == 7
    assert witness["centre_period"] == 2
    assert witness["right_period"] == 4


def test_sparse_line_orientation() -> None:
    # A singleton at zero creates ones at -1, 0, and 1 after one step.
    assert ring.line_step({0: 1}) == {-1: 1, 0: 1, 1: 1}

