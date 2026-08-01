from __future__ import annotations

import unittest
from itertools import product

from research.p1_left_permutive_family.experiments.c1_periodicity import (
    FAMILY,
    RULE120_WORD,
    boundary_c1,
    no_adjacent_zeroes,
    predicted_c1,
    rule120_certificate,
    rule180_boundary_step_word,
    rule180_doubling_morphism,
    rule180_local_words,
    rule180_orbit_word,
)


class BoundaryColumnClassificationTests(unittest.TestCase):
    def test_closed_forms_against_literal_boundary_dynamics(self) -> None:
        for rule in FAMILY:
            expected = tuple(predicted_c1(rule, time) for time in range(257))
            self.assertEqual(boundary_c1(rule, 256), expected)

    def test_rule120_six_cell_certificate(self) -> None:
        certificate = rule120_certificate(6)
        self.assertEqual(certificate.period_word, RULE120_WORD)
        self.assertFalse(certificate.bad_states)
        self.assertEqual(len(certificate.states), 26)
        self.assertEqual(len(certificate.edges), 52)
        self.assertEqual(
            tuple(len(certificate.states_at_phase(phase)) for phase in range(5)),
            (5, 7, 6, 4, 4),
        )

    def test_rule120_width_six_is_minimal_for_arbitrary_tail_certificate(self) -> None:
        for width in range(1, 6):
            self.assertTrue(rule120_certificate(width).bad_states)

    def test_rule180_doubled_words_enter_the_no_zero_pair_language(self) -> None:
        for length in range(1, 11):
            candidates = ((1,),) if length == 1 else (
                (1,) + middle + (1,)
                for middle in product((0, 1), repeat=length - 2)
            )
            for word in candidates:
                doubled = rule180_doubling_morphism(word)
                self.assertTrue(no_adjacent_zeroes(doubled))
                self.assertTrue(
                    no_adjacent_zeroes(rule180_boundary_step_word(doubled))
                )

    def test_rule180_two_step_intertwining_identity(self) -> None:
        for word in rule180_local_words(10):
            left = rule180_boundary_step_word(
                rule180_boundary_step_word(rule180_doubling_morphism(word))
            )
            right = rule180_doubling_morphism(rule180_boundary_step_word(word))
            self.assertEqual(left, right)

    def test_rule180_orbit_doubling_and_column_recurrence(self) -> None:
        for time in range(64):
            self.assertEqual(
                rule180_orbit_word(2 * time + 1),
                rule180_doubling_morphism(rule180_orbit_word(time)),
            )
            word = rule180_orbit_word(time)
            c1 = word[1] if len(word) > 1 else 0
            later = rule180_orbit_word(2 * time + 2)
            self.assertEqual(later[1], c1)


if __name__ == "__main__":
    unittest.main()
