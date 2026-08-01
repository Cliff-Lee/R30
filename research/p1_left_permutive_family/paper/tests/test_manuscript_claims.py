from __future__ import annotations

import unittest
from pathlib import Path

from research.p1_left_permutive_family.experiments.c1_periodicity import (
    rule120_certificate,
)
from research.p1_left_permutive_family.experiments.family_horizons import (
    family_horizon,
)
from research.p1_left_permutive_family.experiments.rule120_fibre import (
    ordered_reconstruction_orbit,
)


PAPER = Path(__file__).resolve().parents[1]


class ManuscriptClaimTests(unittest.TestCase):
    def test_all_included_sources_exist(self) -> None:
        main = (PAPER / "main.tex").read_text()
        for line in main.splitlines():
            if line.startswith("\\input{"):
                relative = line.removeprefix("\\input{").removesuffix("}") + ".tex"
                self.assertTrue((PAPER / relative).is_file(), relative)

    def test_rule120_published_counts_and_cycle(self) -> None:
        certificate = rule120_certificate(6)
        self.assertEqual((len(certificate.states), len(certificate.edges)), (26, 52))
        orbit = ordered_reconstruction_orbit()
        self.assertEqual((orbit.first_occurrence, orbit.repeat_step, orbit.state_period), (6, 11, 5))

    def test_published_horizon_spot_values(self) -> None:
        expected = {
            (30, 4, 0): 4,
            (30, 3, 5): 3,
            (60, 0, 0): None,
            (90, 2, 0): 2,
            (90, 5, 0): 5,
            (90, 1, 1): None,
            (120, 3, 0): 3,
            (120, 4, 0): 3,
            (120, 5, 0): 8,
            (180, 0, 0): 0,
            (210, 0, 7): 5,
            (240, 6, 0): 5,
        }
        for key, value in expected.items():
            self.assertEqual(family_horizon(*key), value, key)

    def test_referee_repairs_are_present(self) -> None:
        sources = "\n".join(
            path.read_text()
            for path in (PAPER / "main.tex", *PAPER.rglob("*.tex"))
        )
        bibliography = (PAPER / "references.bib").read_text()
        self.assertNotIn(",qquad", sources)
        self.assertNotIn("Equation \\cref", sources)
        self.assertNotIn("zero shield", sources)
        self.assertIn("one-step rigid", sources)
        self.assertIn("periods \\(p\\geq2\\) remain open", sources)
        self.assertIn(
            "Rapid Left Expansivity, a Commonality Between Wolfram's Rule 30 and Powers of p/q",
            bibliography,
        )


if __name__ == "__main__":
    unittest.main()
