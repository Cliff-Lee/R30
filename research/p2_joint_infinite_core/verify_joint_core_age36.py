#!/usr/bin/env python3
"""Audit what can be inferred exactly from the preserved W_36(10) packet.

The packet is an exact projection.  This script intentionally refuses to
invent joint-state counts after the projection has discarded witness data.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
W36 = ROOT / "data" / "W_d36_L10.txt"
SUMMARY = ROOT / "data" / "campaign1_summary.json"
FORWARD = ROOT / "campaign2_joint_infinite_core" / "data" / "joint_tree_to36.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_report() -> dict[str, object]:
    words = W36.read_text().split()
    summary = json.loads(SUMMARY.read_text())
    assert len(words) == 44
    assert words == sorted(set(words))
    assert sha256(W36) == summary["W10_hashes"]["36"]

    alternating = [word for word in words if all(word[j] != word[j + 1] for j in range(9))]
    nonalternating = sorted(set(words) - set(alternating))
    assert alternating == ["0101010101", "1010101010"]

    forward = json.loads(FORWARD.read_text())
    k36 = next(level for level in forward["levels"] if level["K"] == 36)
    max_survival = max(map(int, k36["hist"]))
    assert k36["R_count"] == 7747
    assert max_survival == 4

    return {
        "status": "UNKNOWN",
        "right_projection_status": "FINITE-EXHAUSTIVE",
        "age": 36,
        "window_length": 10,
        "total_right_words": 44,
        "right_projection_sha256": sha256(W36),
        "alternating_projection_words": alternating,
        "nonalternating_projection_word_count": len(nonalternating),
        "nonalternating_projection_words": nonalternating,
        "total_joint_states": None,
        "states_dying_on_left": None,
        "states_dying_on_right": None,
        "states_entering_certified_polarity_classes": None,
        "remaining_cycles": None,
        "remaining_nonalternating_paths": None,
        "alternating_components": None,
        "complete_representative_witnesses": [],
        "missing_data_for_exact_joint_lift": [
            "fixed right support bound",
            "labelled initial right word",
            "complete ordered right staircase",
            "nested predecessor identity across ages",
            "complete left anti-diagonal and its support boundary",
        ],
        "preserved_K36_forward_check": {
            "status": "FINITE-EXHAUSTIVE",
            "R36_count": k36["R_count"],
            "zero_tail_survival_histogram": k36["hist"],
            "maximum_forced_survival": max_survival,
            "warning": (
                "This starts with length-36 words in R_36 and follows a newly "
                "imposed left zero tail.  It is not a lift of W_36(10)."
            ),
        },
        "conclusion": (
            "The 44-word file is insufficient to construct the exact joint "
            "graph.  Assigning joint counts would merge incompatible or "
            "unnested staircase witnesses."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(build_report(), indent=2, sort_keys=True) + "\n"
    if args.emit:
        args.emit.parent.mkdir(parents=True, exist_ok=True)
        args.emit.write_text(rendered)
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
