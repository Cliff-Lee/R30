from __future__ import annotations

import importlib.util
import sys
from itertools import product
from pathlib import Path

from rule30proof.reference import rows_reference

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "audit_m_grid.py"
)
SPEC = importlib.util.spec_from_file_location("audit_m_grid", SCRIPT)
assert SPEC and SPEC.loader
audit = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = audit
SPEC.loader.exec_module(audit)


def test_literal_evolution_matches_reference_exhaustively() -> None:
    positions = range(-2, 3)
    for values in product((0, 1), repeat=5):
        initial = {
            position
            for position, value in zip(positions, values, strict=True)
            if value
        }
        assert audit.evolve(initial, 7) == [
            set(row) for row in rows_reference(initial, 7)
        ]


def test_known_exact_small_values() -> None:
    rows = audit.exact_small_widths((1, 2), 2)
    values = {
        (row["p"], row["W"]): row[
            "exact_maximum_agreement_horizon"
        ]
        for row in rows
    }
    assert values == {(1, 1): 1, (1, 2): 2, (2, 1): 4, (2, 2): 4}
    assert all(row["unresolved_configurations"] == 0 for row in rows)


def test_first_disagreement_horizon_convention() -> None:
    rows = audit.evolve({0}, 6)
    assert audit.first_disagreement(rows, period=1, search_limit=5) == 1
