from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "fixed_width_rigidity" / "scripts"))

import search_a_cone_phase as search


def test_canonical_collision_detector() -> None:
    assert search.canonical_collision((2, 1, 1, 0), 2, 3) is None
    collision = search.canonical_collision((3, 4, 5, 6, 7, 8), 2, 3)
    assert collision is not None


def test_tiny_scan_replays_all_rows() -> None:
    result = search.scan_words(
        range(1, 8),
        period=2,
        width=1,
        maximum=4,
        claim_status="PROVED_BOUNDED",
        sample_kind="test",
    )
    assert result["words_checked"] == 7
    assert result["unresolved"] == 0
    assert result["first_any_minimum_path_collisions"] == []


def test_find_injective_minimum_path_can_avoid_a_coloured_branch() -> None:
    # Both paths are minimum. The stationary branch repeats its p=2 label,
    # while the other branch changes its cone.
    edges = {
        (0, 1): (1, 2),
        (1, 1): (1,),
        (1, 2): (1,),
        (2, 1): (0,),
    }
    path = search.find_injective_minimum_path(
        (1,), edges, target_time=3, period=2, width=2
    )
    assert path is not None
