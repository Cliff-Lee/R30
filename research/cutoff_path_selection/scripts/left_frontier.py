#!/usr/bin/env python3
"""Exact local and orbit checks for the left-defect frontier lemmas."""

from __future__ import annotations

import itertools
import sys
from pathlib import Path
from typing import Iterable, Sequence

ROOT = Path(__file__).resolve().parents[3]
CAMPAIGN_SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
INHERITED_SCRIPTS = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(CAMPAIGN_SCRIPTS))
sys.path.insert(0, str(INHERITED_SCRIPTS))

import audit_inherited as literal


def output_pair(
    a_neighbourhood: Sequence[int], b_neighbourhood: Sequence[int]
) -> tuple[int, int]:
    return (
        literal.rule30(*a_neighbourhood),
        literal.rule30(*b_neighbourhood),
    )


def rightmost_negative_defect(layer: Iterable[int]) -> int | None:
    return max((coordinate for coordinate in layer if coordinate < 0), default=None)


def closest_positive_defect(layer: Iterable[int]) -> int | None:
    return min((coordinate for coordinate in layer if coordinate > 0), default=None)


def verify_left_permutive_front_truth_table() -> int:
    """Count all premise cases and assert output disagreement."""

    cases = 0
    for a in itertools.product((0, 1), repeat=3):
        b = (a[0] ^ 1, a[1], a[2])
        out_a, out_b = output_pair(a, b)
        if out_a == out_b:
            raise AssertionError((a, b, out_a, out_b))
        cases += 1
    return cases


def verify_gate_truth_table() -> int:
    """Prove the exact -1 gate condition by exhaustive local evaluation."""

    cases = 0
    for a in itertools.product((0, 1), repeat=3):
        for b in itertools.product((0, 1), repeat=3):
            d_left = a[0] ^ b[0]
            d_centre = a[1] ^ b[1]
            d_right = a[2] ^ b[2]
            out_a, out_b = output_pair(a, b)
            if d_left == 1 and d_centre == 0 and out_a == out_b:
                if not (a[1] == b[1] == 0 and d_right == 1):
                    raise AssertionError((a, b, out_a, out_b))
                cases += 1
    return cases


def right_front_counterexample() -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return equal-output rows differing only in the right input."""

    a = (0, 1, 0)
    b = (0, 1, 1)
    if output_pair(a, b)[0] != output_pair(a, b)[1]:
        raise AssertionError("stored counterexample is no longer equal-output")
    return a, b


def verify_frontier_flights(defects: Sequence[Iterable[int]]) -> int:
    """Check the symbolic left-frontier conclusion on supplied real layers."""

    frozen = [frozenset(layer) for layer in defects]
    checked = 0
    for current, following in zip(frozen, frozen[1:]):
        left = rightmost_negative_defect(current)
        if left is None:
            continue
        if left <= -2 and 0 not in current:
            if rightmost_negative_defect(following) != left + 1:
                raise AssertionError((left, current, following))
            checked += 1
    return checked


def verify_gates(
    rows: Sequence[Iterable[int]],
    defects: Sequence[Iterable[int]],
) -> int:
    """Check the -1 gate conclusion on supplied real product layers."""

    frozen_rows = [frozenset(row) for row in rows]
    frozen_defects = [frozenset(layer) for layer in defects]
    checked = 0
    for time_index in range(len(frozen_defects) - 1):
        current = frozen_defects[time_index]
        following = frozen_defects[time_index + 1]
        if (
            rightmost_negative_defect(current) == -1
            and 0 not in current
            and 0 not in following
        ):
            if 0 in frozen_rows[time_index] or 1 not in current:
                raise AssertionError(
                    (time_index, frozen_rows[time_index], current, following)
                )
            checked += 1
    return checked


def local_audit() -> dict[str, object]:
    a, b = right_front_counterexample()
    return {
        "claim_status": "PROVED",
        "left_permutive_front_truth_table_cases": (
            verify_left_permutive_front_truth_table()
        ),
        "minus_one_gate_truth_table_cases": verify_gate_truth_table(),
        "right_front_symmetric_statement": "REFUTED",
        "right_front_counterexample": {
            "A_neighbourhood": a,
            "B_neighbourhood": b,
            "outputs": output_pair(a, b),
        },
    }


if __name__ == "__main__":
    print(local_audit())
