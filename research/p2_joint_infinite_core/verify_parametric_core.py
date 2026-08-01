#!/usr/bin/env python3
"""Finite hostile tests for proposed joint-core compressions.

No output of this script is an unbounded classification theorem.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RDIR = ROOT / "campaign2_joint_infinite_core" / "data" / "R_to36"
JOINT = ROOT / "campaign2_joint_infinite_core" / "data" / "joint_tree_to36.json"


def bits(z: int) -> tuple[int, int]:
    return z >> 1, z & 1


def lam(centre: int, right: int, output: int) -> int:
    c, d = bits(centre)
    e, g = bits(right)
    u, v = bits(output)
    b = v ^ ((e | g) & (c == d))
    a = u ^ ((d | e) & (b == c))
    return (a << 1) | b


def interface_block(symbol: str) -> int:
    return 1 if symbol == "0" else 2


def replay(word: str) -> tuple[tuple[int, ...], tuple[int, ...]]:
    previous: tuple[int, ...] = ()
    current = (3,)
    for symbol in word:
        new = [3, interface_block(symbol)]
        for j in range(2, len(current) + 1):
            new.append(lam(current[j - 1], previous[j - 2], new[j - 1]))
        previous, current = current, tuple(new)
    return previous, current


def zero_tail_options(
    state: tuple[tuple[int, ...], tuple[int, ...]]
) -> tuple[str, ...]:
    previous, current = state
    result: list[str] = []
    for symbol in "01":
        new = [3, interface_block(symbol)]
        for j in range(2, len(current) + 1):
            new.append(lam(current[j - 1], previous[j - 2], new[j - 1]))
        if new[-1] == 0:
            result.append(symbol)
    return tuple(result)


def suffix_hostile_pairs(max_suffix: int = 10) -> list[dict[str, object]]:
    records: list[dict[str, object]] = []
    for suffix_length in range(1, max_suffix + 1):
        found = None
        for length in range(suffix_length + 1, 37):
            seen: dict[str, tuple[tuple[str, ...], str]] = {}
            for word in (RDIR / f"R{length}.txt").read_text().split():
                options = zero_tail_options(replay(word))
                suffix = word[-suffix_length:]
                previous = seen.get(suffix)
                if previous is not None and previous[0] != options:
                    found = {
                        "suffix_length": suffix_length,
                        "prefix_length": length,
                        "common_suffix": suffix,
                        "prefix_a": previous[1],
                        "next_options_a": list(previous[0]),
                        "prefix_b": word,
                        "next_options_b": list(options),
                    }
                    break
                seen[suffix] = (options, word)
            if found is not None:
                break
        assert found is not None
        records.append(found)
    return records


def build_reports() -> tuple[dict[str, object], dict[str, object]]:
    hostile = suffix_hostile_pairs()
    joint = json.loads(JOINT.read_text())
    support_survival = {
        str(level["K"]): max(map(int, level["hist"]))
        for level in joint["levels"]
    }
    assert max(support_survival.values()) == 8
    assert all(len(zero_tail_options(replay(word))) <= 1 for n in range(1, 15)
               for word in (RDIR / f"R{n}.txt").read_text().split())

    parametric = {
        "status": "UNKNOWN",
        "parametric_families": [],
        "fixed_suffix_hostile_pairs": hostile,
        "proved_coverage": None,
        "unbounded_parameter_identified": (
            "complete pair of growing left anti-diagonals plus complete ordered "
            "right staircase"
        ),
        "strict_rank_function": None,
        "conclusion": (
            "No finite or parametric joint-core family with proved coverage was found."
        ),
    }
    invariants = {
        "status": "UNKNOWN",
        "candidate_tests": [
            {
                "candidate": "last-m interface symbols determine the next left-tail action",
                "status": "REFUTED",
                "tested_suffix_widths": [1, 10],
                "witnesses": hostile,
            },
            {
                "candidate": "a uniform survival bound inferred from K<=36",
                "status": "REFUTED",
                "bounded_maximum": 8,
                "reason": (
                    "The finite maximum has no completeness theorem; the supplied "
                    "campaign brief records a hostile counterexample to the old "
                    "uniform ten-step lemma."
                ),
            },
            {
                "candidate": "support radius versus reverse rank",
                "status": "UNKNOWN",
                "bounded_support_to_max_survival": support_survival,
            },
        ],
    }
    return parametric, invariants


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-parametric", type=Path)
    parser.add_argument("--emit-invariants", type=Path)
    args = parser.parse_args()
    parametric, invariants = build_reports()
    for path, data in (
        (args.emit_parametric, parametric),
        (args.emit_invariants, invariants),
    ):
        if path:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    if not args.emit_parametric and not args.emit_invariants:
        print(json.dumps({"parametric": parametric, "invariants": invariants}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
