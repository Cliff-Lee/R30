from __future__ import annotations

from itertools import product

from research.p2_sideways_fibre.scripts.alternating_completion import (
    finite_alternating_completion,
    finite_completion_row,
    phase_shift_right_prefix,
)
from research.p2_sideways_fibre.scripts.finite_cone_reconstruction import (
    alternating_centre,
)
from research.p2_sideways_fibre.scripts.rule30_literal import (
    centre_trace,
    step_finite,
)


def test_both_phases_replay_literal_centre_trace() -> None:
    for epsilon in (0, 1):
        for depth in range(7):
            for right in product((0, 1), repeat=depth):
                row = finite_completion_row(epsilon, right)
                assert centre_trace(row, depth) == alternating_centre(
                    epsilon, depth
                )


def test_first_four_exact_phase_formulas() -> None:
    for q1, q2, q3, q4 in product((0, 1), repeat=4):
        phase_zero = finite_alternating_completion(0, (q1, q2, q3, q4))
        assert phase_zero == (
            1 ^ q1,
            q1,
            int(bool(q1 or q2 or q3)),
            0,
        )
        phase_one = finite_alternating_completion(1, (q1, q2, q3, q4))
        assert phase_one == (
            1,
            int(not (q1 or q2)),
            int(bool(q1 or q2)),
            int(bool(q1 and q2 and (q3 or q4))),
        )


def test_exact_phase_shift_transforms_the_right_half() -> None:
    for epsilon in (0, 1):
        for depth in range(1, 7):
            for right in product((0, 1), repeat=depth + 1):
                initial = finite_completion_row(epsilon, right)
                evolved = step_finite(initial)
                shifted_right = phase_shift_right_prefix(epsilon, right)
                assert tuple(
                    evolved.get(position, 0)
                    for position in range(1, depth + 1)
                ) == shifted_right
                assert tuple(
                    evolved.get(-distance, 0)
                    for distance in range(1, depth + 1)
                ) == finite_alternating_completion(
                    1 - epsilon, shifted_right
                )
