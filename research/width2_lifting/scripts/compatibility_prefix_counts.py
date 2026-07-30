#!/usr/bin/env python3
"""Exhaustive small neighbour-prefix counts under several boundary models."""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import platform
from collections import defaultdict
from pathlib import Path
from typing import Iterable, Sequence

Bit = int
RULE30_TABLE = (0, 1, 1, 1, 1, 0, 0, 0)


def rule30(left: Bit, centre: Bit, right: Bit) -> Bit:
    return RULE30_TABLE[4 * left + 2 * centre + right]


def evolve(initial: set[int], horizon: int) -> list[set[int]]:
    rows = [set(initial)]
    for _time in range(horizon):
        row = rows[-1]
        if not row:
            rows.append(set())
            continue
        rows.append(
            {
                position
                for position in range(min(row) - 1, max(row) + 2)
                if rule30(
                    int(position - 1 in row),
                    int(position in row),
                    int(position + 1 in row),
                )
            }
        )
    return rows


def ring_step(word: tuple[Bit, ...]) -> tuple[Bit, ...]:
    size = len(word)
    return tuple(
        rule30(
            word[(position - 1) % size],
            word[position],
            word[(position + 1) % size],
        )
        for position in range(size)
    )


def least_cyclic_period(word: Sequence[Bit]) -> int:
    for period in range(1, len(word) + 1):
        if len(word) % period == 0 and all(
            word[index] == word[(index + period) % len(word)]
            for index in range(len(word))
        ):
            return period
    raise AssertionError


def matches_period(
    sequence: Sequence[Bit], word: Sequence[Bit], length: int
) -> bool:
    return all(
        sequence[time] == word[time % len(word)]
        for time in range(length)
    )


def line_trace_pair(
    initial: set[int], side: str, maximum_length: int
) -> tuple[tuple[Bit, ...], tuple[Bit, ...]]:
    neighbour = -1 if side == "left" else 1
    rows = evolve(initial, maximum_length - 1)
    centre = tuple(int(0 in row) for row in rows)
    adjacent = tuple(int(neighbour in row) for row in rows)
    return centre, adjacent


def free_positions(
    category: str, side: str, maximum_length: int, fixed_radius: int
) -> tuple[int, ...]:
    if side == "left":
        lo, hi = -maximum_length, maximum_length - 1
    else:
        lo, hi = -maximum_length + 1, maximum_length
    positions = range(lo, hi + 1)
    if category == "full_cone_finite_support":
        return tuple(positions)
    if category == "left_zero_tail_at_origin":
        return tuple(position for position in positions if position >= 0)
    if category == "right_zero_tail_at_origin":
        return tuple(position for position in positions if position <= 0)
    if category == "fixed_support_radius":
        return tuple(
            position
            for position in positions
            if -fixed_radius <= position <= fixed_radius
        )
    raise ValueError(category)


def line_samples(
    category: str,
    side: str,
    maximum_length: int,
    fixed_radius: int,
) -> Iterable[tuple[tuple[Bit, ...], tuple[Bit, ...]]]:
    positions = free_positions(
        category, side, maximum_length, fixed_radius
    )
    for values in itertools.product((0, 1), repeat=len(positions)):
        initial = {
            position
            for position, value in zip(positions, values, strict=True)
            if value
        }
        yield line_trace_pair(initial, side, maximum_length)


def ring_samples(
    side: str, maximum_length: int, ring_size: int
) -> Iterable[tuple[tuple[Bit, ...], tuple[Bit, ...]]]:
    neighbour = -1 if side == "left" else 1
    for initial in itertools.product((0, 1), repeat=ring_size):
        row = tuple(initial)
        centre: list[Bit] = []
        adjacent: list[Bit] = []
        for _time in range(maximum_length):
            centre.append(row[0])
            adjacent.append(row[neighbour % ring_size])
            row = ring_step(row)
        yield tuple(centre), tuple(adjacent)


def count_prefixes(
    periods: Sequence[int],
    maximum_length: int,
    fixed_radius: int,
    ring_size: int,
) -> list[dict[str, object]]:
    categories = (
        "full_cone_finite_support",
        "left_zero_tail_at_origin",
        "right_zero_tail_at_origin",
        "fixed_support_radius",
        f"ring_size_{ring_size}",
    )
    words: dict[
        tuple[str, str, int, str, int], set[tuple[Bit, ...]]
    ] = defaultdict(set)
    for category in categories:
        for side in ("left", "right"):
            samples = (
                ring_samples(side, maximum_length, ring_size)
                if category.startswith("ring_size_")
                else line_samples(
                    category, side, maximum_length, fixed_radius
                )
            )
            for centre, adjacent in samples:
                for period in periods:
                    centre_word = centre[:period]
                    if least_cyclic_period(centre_word) != period:
                        continue
                    word_text = "".join(map(str, centre_word))
                    for length in range(2 * period, maximum_length + 1):
                        if matches_period(centre, centre_word, length):
                            words[
                                category,
                                side,
                                period,
                                word_text,
                                length,
                            ].add(adjacent[:length])
    rows = [
        {
            "claim_status": "OBSERVED_EXHAUSTIVE_FINITE_ENUMERATION",
            "category": category,
            "pair_side": side,
            "p": period,
            "exact_centre_word": centre_word,
            "prefix_length": length,
            "N": len(prefixes),
        }
        for (
            category,
            side,
            period,
            centre_word,
            length,
        ), prefixes in sorted(words.items())
    ]
    return rows


def build_report(
    periods: Sequence[int],
    maximum_length: int,
    fixed_radius: int,
    ring_size: int,
    source_commit: str,
    command: str,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    rows = count_prefixes(
        periods, maximum_length, fixed_radius, ring_size
    )
    category_counts: dict[str, int] = {}
    for row in rows:
        category = str(row["category"])
        category_counts[category] = category_counts.get(category, 0) + 1
    report: dict[str, object] = {
        "claim_status": "OBSERVED_EXHAUSTIVE_FINITE_ENUMERATION",
        "model_comparison": {
            "full_cone_finite_support": (
                "all assignments in the exact dependency interval; by the "
                "light-cone truncation lemma this is also the arbitrary "
                "full-shift finite-prefix language"
            ),
            "left_zero_tail_at_origin": (
                "initial sites i<0 fixed zero; right dependency cells free"
            ),
            "right_zero_tail_at_origin": (
                "initial sites i>0 fixed zero; left dependency cells free"
            ),
            "fixed_support_radius": (
                f"initial support contained in [-{fixed_radius},{fixed_radius}]"
            ),
            f"ring_size_{ring_size}": "periodic spatial boundary",
        },
        "scope_warning": (
            "These are finite-prefix counts N_A,side(n), not counts of "
            "infinite traces and not evidence that one configuration "
            "continues for all n."
        ),
        "parameter_ranges": {
            "exact_centre_periods": list(periods),
            "prefix_length": [
                2 * min(periods),
                maximum_length,
            ],
            "pair_sides": ["left", "right"],
            "fixed_support_radius": fixed_radius,
            "ring_size": ring_size,
        },
        "row_counts_by_category": category_counts,
        "source_commit": source_commit,
        "python": platform.python_version(),
        "random_seed": None,
        "command": command,
        "independent_validation": (
            "literal Rule 30 line and ring implementations; tests compare "
            "line evolution against the repository reference simulator and "
            "cross-check selected counts by direct enumeration"
        ),
        "rows": rows,
    }
    encoded = json.dumps(
        report, sort_keys=True, separators=(",", ":")
    ).encode()
    report["content_sha256_without_hash_field"] = hashlib.sha256(
        encoded
    ).hexdigest()
    return report, rows


def parse_periods(text: str) -> list[int]:
    lo, hi = map(int, text.split("-", 1))
    return list(range(lo, hi + 1))


def write_csv(path: Path, rows: Sequence[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--periods", default="2-4")
    parser.add_argument("--maximum-length", type=int, default=8)
    parser.add_argument("--fixed-radius", type=int, default=3)
    parser.add_argument("--ring-size", type=int, default=7)
    parser.add_argument("--source-commit", default="WORKTREE")
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--csv", type=Path, required=True)
    args = parser.parse_args()
    periods = parse_periods(args.periods)
    command = (
        "python3 "
        "research/width2_lifting/scripts/compatibility_prefix_counts.py "
        f"--periods {args.periods} --maximum-length {args.maximum_length} "
        f"--fixed-radius {args.fixed_radius} --ring-size {args.ring_size} "
        f"--source-commit {args.source_commit} "
        f"--json {args.json} --csv {args.csv}"
    )
    report, rows = build_report(
        periods,
        args.maximum_length,
        args.fixed_radius,
        args.ring_size,
        args.source_commit,
        command,
    )
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    write_csv(args.csv, rows)


if __name__ == "__main__":
    main()
