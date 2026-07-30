from __future__ import annotations

import itertools
import sys
from pathlib import Path

EXPERIMENTS = Path(__file__).resolve().parents[1] / "experiments"
sys.path.insert(0, str(EXPERIMENTS))

from p2_common import alternating, reconstruct_left_triangle  # noqa: E402
from independent_completion_check import (  # noqa: E402
    literal_reconstructed_word,
    literal_temporal_pair_has_successor,
    word_sha256,
)
from moving_right_edge import (  # noqa: E402
    generate_initial_frame,
    moving_orbit,
    moving_step,
)
from packed_empty_right_runs import reconstructed_prefix  # noqa: E402
from finite_support_equivalence import (  # noqa: E402
    direct_trace,
    direct_solutions,
    triangular_left,
    triangular_solutions,
)
from check_asymmetric_p1 import (  # noqa: E402
    exhaustive_result,
    exhaustive_horizon,
    predicted_extremizer_count,
    predicted_horizon,
)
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

TEST_RULE30_TABLE = (0, 1, 1, 1, 1, 0, 0, 0)


def _test_local_rule30(left: int, centre: int, right: int) -> int:
    return TEST_RULE30_TABLE[4 * left + 2 * centre + right]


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


def test_independent_literal_table_reproduces_saved_factors() -> None:
    cases = [
        (
            "01",
            1434,
            {18},
            1419,
            15,
            "0a5615406a1e15901989d0bdf5e16ad019ac2d0002c8c1e8a3b5f3b37b4a2f4c",
        ),
        (
            "10",
            821,
            {16, 28, 42, 43, 56, 79, 80},
            804,
            17,
            "101879a3c1bdc8b0da5184e7e2cb71f0f30a0b0081045012c10c01774894fc3b",
        ),
    ]
    for pattern, horizon, sites, start, length, expected_hash in cases:
        word = literal_reconstructed_word(pattern, horizon, sites)
        assert word[start - 2] == 1
        assert word[start - 1 : start - 1 + length] == (0,) * length
        assert word[start - 1 + length] == 1
        assert word_sha256(word) == expected_hash


def test_fully_prescribed_pair_can_fail_golden_projection() -> None:
    # Phase 01, c=0101 and r=1000.  The active even projection 10 avoids
    # 11, but this particular full pair has no successor: r_0=1 would force
    # r_1=not(c_0)=1.
    assert not literal_temporal_pair_has_successor((0, 1, 0, 1), (1, 0, 0, 0))


def test_moving_right_edge_recurrence_and_period_bound() -> None:
    for width in range(1, 9):
        for tail in itertools.product((0, 1), repeat=width - 1):
            initial = (1,) + tail
            period_bound = 1 << (width - 1)
            rows = moving_orbit(initial, period_bound)
            for before, after in zip(rows, rows[1:]):
                literal = tuple(
                    _test_local_rule30(
                        before[j],
                        before[j - 1] if j >= 1 else 0,
                        before[j - 2] if j >= 2 else 0,
                    )
                    for j in range(width)
                )
                assert after == literal == moving_step(before)
            assert rows[0] == rows[period_bound]


def test_moving_frame_triangular_generation() -> None:
    for rightmost in range(1, 6):
        for interior in itertools.product((0, 1), repeat=rightmost - 1):
            prefix = (1,) + interior
            for centre in itertools.product((0, 1), repeat=7):
                frame = generate_initial_frame(rightmost, prefix, centre)
                rows = moving_orbit(frame, len(centre) - 1)
                assert tuple(
                    rows[time][rightmost + time]
                    for time in range(len(centre))
                ) == centre


def test_no_nonnegative_supported_alternating_centre_small_audit() -> None:
    # The proof uses only times 0,1 for phase 10 and 0,1,2 for phase 01.
    # This exhaustive audit deliberately uses the local truth table only.
    for phase in ("01", "10"):
        wanted = tuple(int(phase[t % 2]) for t in range(3))
        for right in itertools.product((0, 1), repeat=4):
            initial = {0: wanted[0]}
            initial.update({i + 1: bit for i, bit in enumerate(right)})
            row = initial
            got = [row.get(0, 0)]
            for _ in range(2):
                row = {
                    i: _test_local_rule30(
                        row.get(i - 1, 0), row.get(i, 0), row.get(i + 1, 0)
                    )
                    for i in range(-2, 5)
                }
                got.append(row[0])
            assert tuple(got) != wanted


def test_packed_empty_right_recurrence_is_independent() -> None:
    for pattern in ("01", "10"):
        for horizon in range(1, 40):
            assert reconstructed_prefix(
                pattern, horizon
            ) == literal_reconstructed_word(pattern, horizon, set())


def test_direct_and_triangular_finite_support_formulations_agree() -> None:
    for phase in ("01", "10"):
        for right_radius in range(0, 4):
            for left_radius in range(0, 4):
                for horizon in range(left_radius, 6):
                    assert direct_solutions(
                        phase, right_radius, left_radius, horizon
                    ) == triangular_solutions(
                        phase, right_radius, left_radius, horizon
                    )


def test_triangular_left_matches_independent_completion_checker() -> None:
    for phase in ("01", "10"):
        for horizon in range(1, 8):
            for seed in itertools.product((0, 1), repeat=horizon + 1):
                sites = {i + 1 for i, bit in enumerate(seed) if bit}
                assert triangular_left(
                    seed, phase, horizon
                ) == literal_reconstructed_word(phase, horizon, sites)


def test_apparent_termination_counterexamples_revive() -> None:
    assert direct_trace({-1}, "01", 7) == tuple(map(int, "01010100"))
    cases = [
        (2, "11", 257, 253, 256, 257),
        (9, "111001111", 258, 245, 257, 258),
        (10, "1110000111", 259, 243, 258, 259),
    ]
    for rightmost, moving_prefix, horizon, start, end, revival in cases:
        # y_j^0=x_{N-j}^0, so ordinary sites +1,...,+N reverse the prefix.
        right = tuple(map(int, reversed(moving_prefix))) + (0,) * (
            horizon + 1 - rightmost
        )
        word = triangular_left(right, "10", horizon)
        assert word[start - 1 : end] == (0,) * (end - start + 1)
        assert word[revival - 1] == 1


def test_asymmetric_period_one_formula_exhaustively() -> None:
    for left_radius in range(6):
        for right_radius in range(6):
            assert exhaustive_horizon(
                left_radius, right_radius
            ) == predicted_horizon(left_radius, right_radius)
            assert exhaustive_result(left_radius, right_radius)[1] == (
                predicted_extremizer_count(left_radius, right_radius)
            )


def test_left_permutivity_alone_does_not_imply_rule30_formula() -> None:
    # Elementary rule 60: output = left XOR centre.  It is permutive in
    # left, but the singleton at the centre has constant trace 1 forever.
    row = {0: 1}
    for _ in range(32):
        assert row.get(0, 0) == 1
        row = {
            i: row.get(i - 1, 0) ^ row.get(i, 0)
            for i in range(-33, 34)
        }
