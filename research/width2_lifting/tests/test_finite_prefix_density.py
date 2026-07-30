from __future__ import annotations

import importlib.util
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "finite_prefix_density.py"
)
SPEC = importlib.util.spec_from_file_location("finite_prefix_density", SCRIPT)
assert SPEC and SPEC.loader
density = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(density)


def binary_word(state: int, size: int) -> str:
    return "".join(str((state >> position) & 1) for position in range(size))


def test_truth_table_inverse_and_known_cycle() -> None:
    assert density.verify_truth_table() == 8
    assert density.verify_known_cycle() == 28


def test_dependency_interval() -> None:
    assert density.dependency_interval((-1, 0, 1), 4) == (-5, 5)
    assert density.dependency_interval((0, 1), 0) == (0, 1)


def test_truncation_matches_every_small_ring_state_exhaustively() -> None:
    horizon = 4
    observed = (-1, 0, 1)
    for size in range(1, 6):
        for state in range(1 << size):
            word = binary_word(state, size)
            cycle = [word]
            for _time in range(horizon):
                cycle.append(density.ring_step(cycle[-1]))
            initial = density.truncate_periodic_word(
                word, observed, horizon
            )
            rows = density.line_evolution(initial, horizon)
            for time in range(horizon + 1):
                for position in observed:
                    assert int(position in rows[time]) == int(
                        cycle[time][position % size]
                    )


def test_known_obstruction_finite_prefixes() -> None:
    record = density.truncation_record(8)
    assert record["dependency_interval"] == [-9, 9]
    traces = record["column_traces"]
    assert traces["0"] == "101010101"
    assert traces["-1"] == "111011101"
    assert traces["1"] == "100110011"
    assert record["all_comparisons_agree"] is True


def test_zero_background_is_literal() -> None:
    initial = density.truncate_periodic_word("1111101", (-1, 0, 1), 3)
    lo, hi = density.dependency_interval((-1, 0, 1), 3)
    assert all(lo <= position <= hi for position in initial)
    assert lo - 1 not in initial
    assert hi + 1 not in initial
