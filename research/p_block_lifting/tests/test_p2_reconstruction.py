from __future__ import annotations

import sys
from pathlib import Path

EXPERIMENTS = Path(__file__).resolve().parents[1] / "experiments"
sys.path.insert(0, str(EXPERIMENTS))

from p2_reconstruction_check import (  # noqa: E402
    check_left_inverse_truth_table,
    check_literal_simulator,
    check_symbolic_formulas,
)


def test_left_inverse_truth_table() -> None:
    assert check_left_inverse_truth_table() == 8


def test_reconstruction_formulas_exhaustively() -> None:
    assert check_symbolic_formulas() == {"01": 128, "10": 128}


def test_reconstruction_against_literal_simulator() -> None:
    matches = check_literal_simulator(radius=5, horizon=5)
    assert matches["01"] > 0
    assert matches["10"] > 0
