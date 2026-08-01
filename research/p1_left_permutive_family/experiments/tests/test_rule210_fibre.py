from __future__ import annotations

import unittest
from itertools import product

from research.p1_left_permutive_family.experiments.ca import replay_witness
from research.p1_left_permutive_family.experiments.rule210_fibre import (
    constant_zero_configuration,
    half_line_step,
    parity_filter,
)


class Rule210FibreTests(unittest.TestCase):
    def test_filter_has_one_parity_and_intertwines(self) -> None:
        for length in range(1, 13):
            for word in product((0, 1), repeat=length):
                filtered = parity_filter(word)
                occupied_parities = {
                    index % 2 for index, bit in enumerate(filtered, start=1) if bit
                }
                self.assertLessEqual(len(occupied_parities), 1)
                self.assertEqual(
                    parity_filter(half_line_step(210, word)),
                    half_line_step(90, filtered),
                )

    def test_constructed_rows_have_eternal_zero_trace(self) -> None:
        for length in range(1, 9):
            for word in product((0, 1), repeat=length):
                row = constant_zero_configuration(word)
                self.assertEqual(replay_witness(210, row, 64), (0,) * 65)


if __name__ == "__main__":
    unittest.main()
