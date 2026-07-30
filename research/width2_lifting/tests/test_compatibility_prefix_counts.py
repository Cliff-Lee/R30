from __future__ import annotations

import importlib.util
from itertools import product
from pathlib import Path

from rule30proof.reference import rows_reference

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "compatibility_prefix_counts.py"
)
SPEC = importlib.util.spec_from_file_location(
    "compatibility_prefix_counts", SCRIPT
)
assert SPEC and SPEC.loader
counts = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(counts)


def test_line_evolution_matches_reference() -> None:
    positions = range(-2, 3)
    for values in product((0, 1), repeat=5):
        initial = {
            position
            for position, value in zip(positions, values, strict=True)
            if value
        }
        assert counts.evolve(initial, 6) == [
            set(row) for row in rows_reference(initial, 6)
        ]


def test_period_helpers() -> None:
    assert counts.least_cyclic_period((0, 1, 0, 1)) == 2
    assert counts.least_cyclic_period((1, 0, 0, 1)) == 4
    assert counts.matches_period((1, 0, 1, 0, 1), (1, 0), 5)


def test_small_count_table_is_nonempty_and_directional() -> None:
    rows = counts.count_prefixes(
        periods=(2,), maximum_length=4, fixed_radius=1, ring_size=3
    )
    assert rows
    assert {row["pair_side"] for row in rows} == {"left", "right"}
    assert all(int(row["N"]) >= 1 for row in rows)
    assert all(row["exact_centre_word"] in ("01", "10") for row in rows)
