from __future__ import annotations

import unittest

from research.p1_left_permutive_family.experiments.ca import (
    replay_witness,
    wolfram_output,
)


class ForcedBoundaryReductionAuditTests(unittest.TestCase):
    def test_additive_constant_families(self) -> None:
        for radius in range(7):
            for mask in range(1 << radius):
                pairs = {k + 1 for k in range(radius) if (mask >> k) & 1}
                symmetric = frozenset(pairs | {-k for k in pairs})
                self.assertEqual(replay_witness(90, symmetric, 64), (0,) * 65)
                self.assertEqual(replay_witness(150, symmetric, 64), (0,) * 65)
                with_centre = symmetric | frozenset({0})
                self.assertEqual(replay_witness(150, with_centre, 64), (1,) * 65)

    def test_rule60_positive_data_are_invisible(self) -> None:
        for mask in range(1, 1 << 7):
            positive = frozenset(k + 1 for k in range(7) if (mask >> k) & 1)
            self.assertEqual(replay_witness(60, positive, 64), (0,) * 65)
            self.assertEqual(replay_witness(60, positive | frozenset({0}), 64), (1,) * 65)

    def test_stable_left_edge_local_contradictions(self) -> None:
        for right in (0, 1):
            self.assertEqual(wolfram_output(120, 1, 0, right), 1)
            self.assertEqual(wolfram_output(180, 1, 0, right), 1)
        self.assertEqual(wolfram_output(120, 0, 1, 0), 0)
        self.assertEqual(wolfram_output(120, 0, 1, 1), 1)
        self.assertEqual(wolfram_output(120, 1, 1, 0), 1)
        self.assertEqual(wolfram_output(120, 1, 1, 1), 0)
        self.assertEqual(wolfram_output(180, 0, 1, 0), 1)
        self.assertEqual(wolfram_output(180, 0, 1, 1), 0)

    def test_rule210_one_column_reconstruction_identity(self) -> None:
        for left in (0, 1):
            for right in (0, 1):
                self.assertEqual(wolfram_output(210, left, 1, right), left)


if __name__ == "__main__":
    unittest.main()
