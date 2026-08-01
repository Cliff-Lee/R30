from __future__ import annotations

import unittest
from itertools import product

from research.p1_left_permutive_family.experiments.ca import (
    replay_witness,
    rows_set,
    wolfram_output,
)


class EternalWitnessIdentityTests(unittest.TestCase):
    def test_zero_halfline_local_identities(self) -> None:
        for rule in (120, 180):
            for right in (0, 1):
                self.assertEqual(wolfram_output(rule, 0, 0, right), 0)

    def test_rule60_centre_recurrence_is_right_independent(self) -> None:
        for right in (0, 1):
            self.assertEqual(wolfram_output(60, 0, 1, right), 1)
            self.assertEqual(wolfram_output(60, 0, 0, right), 0)

    def test_reflection_and_centre_cancellation_identities(self) -> None:
        for left, centre, right in product((0, 1), repeat=3):
            self.assertEqual(
                wolfram_output(90, left, centre, right),
                wolfram_output(90, right, centre, left),
            )
            self.assertEqual(
                wolfram_output(150, left, centre, right),
                wolfram_output(150, right, centre, left),
            )
        for neighbour in (0, 1):
            self.assertEqual(wolfram_output(90, neighbour, 0, neighbour), 0)
            self.assertEqual(wolfram_output(150, neighbour, 1, neighbour), 1)

    def test_rule210_equals_rule90_without_adjacent_ones(self) -> None:
        for left, centre, right in product((0, 1), repeat=3):
            if not (centre and right):
                self.assertEqual(
                    wolfram_output(210, left, centre, right),
                    wolfram_output(90, left, centre, right),
                )

    def test_translation_identities(self) -> None:
        for left, centre, right in product((0, 1), repeat=3):
            self.assertEqual(wolfram_output(240, left, centre, right), left)
            if not (centre and right):
                self.assertEqual(wolfram_output(120, left, centre, right), left)
        self.assertEqual(
            tuple(rows_set(180, {0}, 2)),
            (frozenset({0}), frozenset({0, 1}), frozenset({2})),
        )

    def test_witnesses_against_both_trace_engines(self) -> None:
        cases = {
            60: ({0}, 1),
            90: ({-1, 1}, 0),
            120: ({1}, 0),
            150: ({0}, 1),
            180: ({1}, 0),
            210: ({-1, 1}, 0),
            240: ({1}, 0),
        }
        for rule, (initial, value) in cases.items():
            self.assertEqual(replay_witness(rule, initial, 64), (value,) * 65)

    def test_support_behaviour_audit(self) -> None:
        expected_hulls = {
            60: lambda t: (0, t),
            90: lambda t: (-1 - t, 1 + t),
            120: lambda t: (1 + t, 1 + t),
            150: lambda t: (-t, t),
            180: lambda t: ((t + 1, t + 1) if t % 2 == 0 else (t, t + 1)),
            210: lambda t: (-1 - t, 1 + t),
            240: lambda t: (1 + t, 1 + t),
        }
        initials = {
            60: {0}, 90: {-1, 1}, 120: {1}, 150: {0},
            180: {1}, 210: {-1, 1}, 240: {1},
        }
        for rule, initial in initials.items():
            for time, row in enumerate(rows_set(rule, initial, 24)):
                self.assertTrue(row)
                self.assertEqual((min(row), max(row)), expected_hulls[rule](time))


if __name__ == "__main__":
    unittest.main()
