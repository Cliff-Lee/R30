from __future__ import annotations

import unittest

from research.p1_left_permutive_family.experiments.rule120_fibre import (
    forced_initial_left_bit,
    literal_triangle_columns,
    ordered_reconstruction_orbit,
    reconstruct_left_column,
)


EXPECTED_COLUMNS = (
    (1, 1, 1, 1, 1),
    (1, 0, 0, 1, 0),
    (1, 0, 1, 1, 1),
    (1, 1, 1, 0, 1),
    (0, 1, 1, 1, 0),
    (1, 0, 0, 0, 0),
    (0, 0, 0, 0, 1),
    (0, 0, 0, 1, 0),
    (0, 0, 1, 0, 0),
    (0, 1, 0, 0, 0),
    (1, 0, 0, 0, 0),
)


class Rule120FibreTests(unittest.TestCase):
    def test_exact_ordered_pair_orbit_and_first_repeat(self) -> None:
        orbit = ordered_reconstruction_orbit()
        self.assertEqual(orbit.columns, EXPECTED_COLUMNS)
        self.assertEqual(orbit.repeat_step, 11)
        self.assertEqual(orbit.first_occurrence, 6)
        self.assertEqual(orbit.state_period, 5)
        self.assertEqual(orbit.repeated_state, orbit.states[6])
        self.assertEqual(len(set(orbit.states)), len(orbit.states))

    def test_every_displayed_column_satisfies_literal_inverse(self) -> None:
        orbit = ordered_reconstruction_orbit()
        for state, next_state in zip(orbit.states, orbit.states[1:]):
            self.assertEqual(reconstruct_left_column(*state), next_state[0])
            self.assertEqual(next_state[1], state[0])
        self.assertEqual(reconstruct_left_column(*orbit.states[-1]), orbit.repeated_state[0])

    def test_independent_literal_triangle_matches_phase_columns(self) -> None:
        literal = literal_triangle_columns(depth=40)
        orbit = ordered_reconstruction_orbit()
        predicted = list(orbit.columns[:6])
        cycle = orbit.columns[6:11]
        while len(predicted) < len(literal):
            predicted.extend(cycle)
        self.assertEqual(literal, tuple(predicted[: len(literal)]))

    def test_initial_left_tail_formula_and_nontermination(self) -> None:
        literal = literal_triangle_columns(depth=80, phase_count=1)
        self.assertEqual(
            tuple(column[0] for column in literal),
            tuple(forced_initial_left_bit(distance) for distance in range(81)),
        )
        for cutoff in range(81):
            next_multiple = 5 * (cutoff // 5 + 1)
            self.assertGreater(next_multiple, cutoff)
            self.assertEqual(forced_initial_left_bit(next_multiple), 1)


if __name__ == "__main__":
    unittest.main()
