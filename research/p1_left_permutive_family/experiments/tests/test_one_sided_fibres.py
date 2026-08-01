from __future__ import annotations

import unittest

from research.p1_left_permutive_family.experiments.ca import (
    configurations,
    observed_agreement_horizon,
    trace_direct,
    wolfram_output,
)
from research.p1_left_permutive_family.experiments.c1_periodicity import (
    FAMILY,
    rule180_boundary_step_word,
    rule180_orbit_word,
)
from research.p1_left_permutive_family.experiments.one_sided_fibres import (
    fibre_by_column_inverse,
    fibre_by_triangular_trace,
    predicted_fibre_bit,
    proved_left_axis_horizon,
)


class OneSidedFibreTests(unittest.TestCase):
    def test_two_reconstructions_and_closed_forms(self) -> None:
        for rule in FAMILY:
            inverse = fibre_by_column_inverse(rule, 48)
            triangular = fibre_by_triangular_trace(rule, 48)
            predicted = tuple(predicted_fibre_bit(rule, k) for k in range(49))
            self.assertEqual(inverse, triangular, rule)
            self.assertEqual(inverse, predicted, rule)

    def test_axis_formula_against_exhaustive_small_boxes(self) -> None:
        for rule in FAMILY:
            for ell in range(8):
                expected = proved_left_axis_horizon(rule, ell)
                if expected is None:
                    witness = frozenset({0})
                    self.assertEqual(len(set(trace_direct(rule, witness, 32))), 1)
                    continue
                observed = max(
                    observed_agreement_horizon(trace_direct(rule, row, 40))
                    for row in configurations(ell, 0)
                )
                self.assertEqual(observed, expected, (rule, ell))

    def test_rule180_symmetrized_boundary_identity(self) -> None:
        word = (1,)
        for _ in range(32):
            symmetric = word[:0:-1] + word
            padded = (0,) + symmetric + (0,)
            updated = tuple(
                wolfram_output(180, padded[i], padded[i + 1], padded[i + 2])
                for i in range(len(symmetric))
            )
            next_word = rule180_boundary_step_word(word)
            next_symmetric = next_word[:0:-1] + next_word
            self.assertEqual((1,) + updated + (1,), next_symmetric)
            self.assertEqual(word, rule180_orbit_word(len(word) - 1))
            word = next_word


if __name__ == "__main__":
    unittest.main()
