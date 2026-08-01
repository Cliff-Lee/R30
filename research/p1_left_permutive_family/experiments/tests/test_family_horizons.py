from __future__ import annotations

import unittest

from research.p1_left_permutive_family.experiments.ca import trace_direct
from research.p1_left_permutive_family.experiments.family_horizons import family_horizon


class FamilyHorizonTests(unittest.TestCase):
    def test_rule30_formula_is_preserved_exactly(self) -> None:
        for ell in range(32):
            self.assertEqual(family_horizon(30, ell, 0), ell if ell % 2 == 0 else ell - 1)
            for r in range(1, 32):
                self.assertEqual(family_horizon(30, ell, r), max(ell, r - 2))

    def test_rule210_right_axis_extremizer(self) -> None:
        for r in range(1, 32):
            trace = trace_direct(210, frozenset({r}), r + 2)
            self.assertEqual(trace[:r], (0,) * r)
            self.assertEqual(trace[r], 1)
            self.assertEqual(family_horizon(210, 0, r), r - 2)

    def test_infinite_regions_have_the_recorded_eternal_witness(self) -> None:
        cases = (
            (60, 0, 0, frozenset({0})),
            (90, 1, 1, frozenset({-1, 1})),
            (120, 0, 1, frozenset({1})),
            (150, 0, 0, frozenset({0})),
            (180, 0, 1, frozenset({1})),
            (210, 1, 1, frozenset({-1, 1})),
            (240, 0, 1, frozenset({1})),
        )
        for rule, ell, r, witness in cases:
            self.assertIsNone(family_horizon(rule, ell, r))
            self.assertEqual(len(set(trace_direct(rule, witness, 64))), 1)


if __name__ == "__main__":
    unittest.main()
