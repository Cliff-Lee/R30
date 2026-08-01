from __future__ import annotations

import unittest

from research.p1_left_permutive_family.experiments.ca import (
    WOLFRAM_ORDER,
    anf_output,
    configurations,
    family_rules,
    first_disagreement,
    g_anf_coefficients,
    left_permutive_g,
    left_permutive_output,
    observed_agreement_horizon,
    output_complement_rule,
    reflected_rule,
    replay_witness,
    state_conjugate_rule,
    trace_direct,
    trace_recursive,
    wolfram_output,
    wolfram_word,
)
from research.p1_left_permutive_family.experiments.classify import search_box


RULES = (30, 60, 90, 120, 150, 180, 210, 240)


class TruthTableTests(unittest.TestCase):
    def test_family_is_derived_not_hard_coded(self) -> None:
        self.assertEqual(family_rules(), RULES)

    def test_three_evaluators_agree_on_every_neighbourhood(self) -> None:
        for rule in RULES:
            g = left_permutive_g(rule)
            coefficients = g_anf_coefficients(g)
            for neighbourhood in WOLFRAM_ORDER:
                expected = wolfram_output(rule, *neighbourhood)
                self.assertEqual(expected, left_permutive_output(g, *neighbourhood))
                self.assertEqual(expected, anf_output(coefficients, *neighbourhood))

    def test_full_words(self) -> None:
        expected = {
            30: (0, 0, 0, 1, 1, 1, 1, 0),
            60: (0, 0, 1, 1, 1, 1, 0, 0),
            90: (0, 1, 0, 1, 1, 0, 1, 0),
            120: (0, 1, 1, 1, 1, 0, 0, 0),
            150: (1, 0, 0, 1, 0, 1, 1, 0),
            180: (1, 0, 1, 1, 0, 1, 0, 0),
            210: (1, 1, 0, 1, 0, 0, 1, 0),
            240: (1, 1, 1, 1, 0, 0, 0, 0),
        }
        self.assertEqual({rule: wolfram_word(rule) for rule in RULES}, expected)

    def test_transformations(self) -> None:
        self.assertEqual(
            {rule: reflected_rule(rule) for rule in RULES},
            {30: 86, 60: 102, 90: 90, 120: 106, 150: 150, 180: 166, 210: 154, 240: 170},
        )
        self.assertEqual(
            {rule: output_complement_rule(rule) for rule in RULES},
            {30: 225, 60: 195, 90: 165, 120: 135, 150: 105, 180: 75, 210: 45, 240: 15},
        )
        self.assertEqual(
            {rule: state_conjugate_rule(rule) for rule in RULES},
            {30: 135, 60: 195, 90: 165, 120: 225, 150: 150, 180: 210, 210: 180, 240: 240},
        )


class IndexingAndTraceTests(unittest.TestCase):
    def test_support_boxes_are_enclosing_not_exact(self) -> None:
        for ell, r in ((0, 0), (0, 2), (2, 0), (1, 3)):
            rows = tuple(configurations(ell, r))
            self.assertEqual(len(rows), (1 << (ell + r + 1)) - 1)
            self.assertIn(frozenset({0}), rows)

    def test_empty_and_singleton_time_indexing(self) -> None:
        self.assertEqual(trace_direct(30, frozenset(), 3), (0, 0, 0, 0))
        self.assertEqual(trace_direct(240, {-1}, 3), (0, 1, 0, 0))
        self.assertEqual(trace_direct(240, {1}, 3), (0, 0, 0, 0))
        self.assertEqual(first_disagreement((1, 0)), 0)
        self.assertEqual(observed_agreement_horizon((1, 0)), -1)
        self.assertIsNone(observed_agreement_horizon((0, 0, 0)))

    def test_recursive_cone_matches_direct_spacetime(self) -> None:
        for rule in RULES:
            for ell in range(3):
                for r in range(3):
                    for initial in configurations(ell, r):
                        self.assertEqual(
                            trace_direct(rule, initial, 6),
                            trace_recursive(rule, initial, 6),
                        )

    def test_constant_witness_replay(self) -> None:
        witnesses = {
            60: {0},
            90: {-1, 1},
            120: {1},
            150: {0},
            180: {1},
            210: {-1, 1},
            240: {1},
        }
        expected_value = {60: 1, 150: 1}
        for rule, witness in witnesses.items():
            trace = replay_witness(rule, witness, 14)
            self.assertEqual(trace, (expected_value.get(rule, 0),) * 15)

    def test_rule30_asymmetric_extrema_small(self) -> None:
        def formula(ell: int, r: int) -> int:
            if r == 0:
                return ell if ell % 2 == 0 else ell - 1
            return max(ell, r - 2)

        for ell in range(4):
            for r in range(4):
                result = search_box(30, ell, r, comparison_limit=10)
                self.assertEqual(result.status, "FINITE_IN_WINDOW")
                self.assertEqual(result.maximum_horizon, formula(ell, r))

    def test_infinite_status_uses_structural_witness_only(self) -> None:
        self.assertEqual(search_box(60, 0, 0, 8).status, "INFINITY_PROVED")
        self.assertEqual(search_box(150, 0, 0, 8).status, "INFINITY_PROVED")
        self.assertEqual(search_box(90, 1, 1, 8).status, "INFINITY_PROVED")
        self.assertNotEqual(search_box(90, 0, 1, 8).status, "INFINITY_PROVED")


if __name__ == "__main__":
    unittest.main()
