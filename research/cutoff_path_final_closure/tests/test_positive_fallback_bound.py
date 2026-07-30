from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_final_closure" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import replay_local_collision_cycles as literal


def decode(word: int, width: int) -> frozenset[int]:
    return frozenset(
        coordinate
        for coordinate in range(-width, width + 1)
        if word & (1 << (coordinate + width))
    )


def test_left_extreme_advances_exactly_at_unit_speed() -> None:
    for width in range(0, 4):
        for word in range(1, 1 << (2 * width + 1)):
            initial = decode(word, width)
            leftmost = min(initial)
            orbit = literal.rows(initial, 8)
            for time_index, row in enumerate(orbit):
                assert min(row) == leftmost - time_index
                assert leftmost - time_index in row


def test_positive_fallback_bound_exhaustively_small() -> None:
    for width in range(0, 5):
        for period in range(1, 6):
            for word in range(1, 1 << (2 * width + 1)):
                initial = decode(word, width)
                leftmost = min(initial)
                orbit = literal.rows(initial, period + 8)
                for horizon in range(0, 9):
                    defects = (
                        orbit[horizon] ^ orbit[horizon + period]
                    )
                    if 0 in defects:
                        continue
                    if any(coordinate < 0 for coordinate in defects):
                        continue
                    assert horizon <= leftmost - period - 1
                    assert horizon <= width - period - 1
