from __future__ import annotations

import itertools
import sys
from pathlib import Path

EXPERIMENTS = Path(__file__).resolve().parents[1] / "experiments"
sys.path.insert(0, str(EXPERIMENTS))

from p2_common import alternating, reconstruct_left_triangle  # noqa: E402
from reconstructed_left_word import (  # noqa: E402
    active_trace_triangle,
    audit_boundary_right_half,
    audit_patch,
    boundary_right_half,
    complete_finite_patch,
    counterexample_report,
    one_column_extendible,
    temporal_pair_has_successor,
    verify_literal_completion,
)


def test_completion_patch_and_literal_simulator_agree_exhaustively() -> None:
    horizon = 5
    for pattern in ("01", "10"):
        for right in itertools.product((0, 1), repeat=horizon + 1):
            columns = complete_finite_patch(pattern, right, horizon)
            assert audit_patch(columns) == 15
            centre = tuple(
                alternating(pattern, time) for time in range(horizon + 1)
            )
            assert audit_boundary_right_half(
                centre, boundary_right_half(centre, right)
            ) == 15
            assert verify_literal_completion(pattern, right, horizon)["status"] == (
                "VERIFIED"
            )


def test_inactive_trace_parity_is_erased() -> None:
    depth = 9
    centre = tuple(alternating("01", time) for time in range(depth + 1))
    for active in itertools.product((0, 1), repeat=5):
        reference = active_trace_triangle("01", active, depth)
        for inactive in itertools.product((0, 1), repeat=5):
            right = tuple(
                active[time // 2] if time % 2 == 0 else inactive[time // 2]
                for time in range(depth + 1)
            )
            candidate = reconstruct_left_triangle(centre, right, depth)
            assert {
                position: column
                for position, column in candidate.items()
                if position <= 0
            } == {
                position: column
                for position, column in reference.items()
                if position <= 0
            }

    centre = tuple(alternating("10", time) for time in range(depth + 1))
    for active in itertools.product((0, 1), repeat=5):
        reference = active_trace_triangle("10", active, depth)
        for inactive in itertools.product((0, 1), repeat=5):
            right = tuple(
                inactive[time // 2] if time % 2 == 0 else active[time // 2]
                for time in range(depth + 1)
            )
            candidate = reconstruct_left_triangle(centre, right, depth)
            assert {
                position: column
                for position, column in candidate.items()
                if position <= 0
            } == {
                position: column
                for position, column in reference.items()
                if position <= 0
            }


def test_triangular_frontier_bijections() -> None:
    for sample_count in range(1, 6):
        phase01_outputs = set()
        phase10_outputs = set()
        for active in itertools.product((0, 1), repeat=sample_count):
            depth = 2 * sample_count
            cols01 = active_trace_triangle("01", active, depth)
            cols10 = active_trace_triangle("10", active, depth)
            phase01_outputs.add(
                tuple(cols01[-(2 * index + 1)][0] for index in range(sample_count))
            )
            phase10_outputs.add(
                tuple(cols10[-(2 * index + 2)][0] for index in range(sample_count))
            )
        assert len(phase01_outputs) == 1 << sample_count
        assert len(phase10_outputs) == 1 << sample_count


def test_one_column_extension_is_golden_mean() -> None:
    for pattern in ("01", "10"):
        for length in range(1, 9):
            for active in itertools.product((0, 1), repeat=length):
                expected = "11" not in "".join(map(str, active))
                centre = tuple(
                    alternating(pattern, time) for time in range(2 * length)
                )
                parity = 0 if pattern == "01" else 1
                independently_extendible = False
                for inactive in itertools.product((0, 1), repeat=length):
                    right = tuple(
                        active[time // 2]
                        if time % 2 == parity
                        else inactive[time // 2]
                        for time in range(2 * length)
                    )
                    independently_extendible |= temporal_pair_has_successor(
                        centre, right
                    )
                assert independently_extendible == expected
                assert one_column_extendible(pattern, active) == expected


def test_exact_infinite_configuration_zero_run_obstructions() -> None:
    report = counterexample_report()
    lengths = {
        example["pattern"]: example["zero_run_length"]
        for example in report["examples"]
    }
    assert lengths == {"01": 15, "10": 17}
