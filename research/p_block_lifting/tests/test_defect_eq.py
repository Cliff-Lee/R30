from __future__ import annotations

import sys
from pathlib import Path

EXPERIMENTS = Path(__file__).resolve().parents[1] / "experiments"
sys.path.insert(0, str(EXPERIMENTS))

from derive_defect_eq import (  # noqa: E402
    defect_rhs_anf,
    verify_centre_phase_split,
    verify_defect_equation,
)


def test_all_neighbourhood_pairs() -> None:
    assert verify_defect_equation() == 64


def test_centre_phase_split() -> None:
    assert verify_centre_phase_split() == 8


def test_zero_defect_is_fixed() -> None:
    assert defect_rhs_anf(0, 0, 0, 0, 0) == 0
    assert defect_rhs_anf(0, 0, 0, 1, 1) == 0
