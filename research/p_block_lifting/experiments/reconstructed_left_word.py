#!/usr/bin/env python3
"""Exact constructions for the Rule 30 reconstructed initial left word."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

from p2_common import alternating, reconstruct_left_triangle, rule30

Bit = int


def boundary_right_half(
    centre: Sequence[Bit], right_initial: Sequence[Bit]
) -> list[tuple[Bit, ...]]:
    """Evolve a shrinking right half with ``centre`` as an external boundary.

    ``right_initial[0]`` is site +1.  To obtain times 0 through T,
    ``centre`` needs length T+1 and ``right_initial`` needs length at least
    T+1.  One additional right bit is convenient but not required by the
    final recorded trace.
    """

    if not centre:
        return []
    horizon = len(centre) - 1
    if len(right_initial) < horizon + 1:
        raise ValueError("right_initial must cover the dependency triangle")
    row = tuple(map(int, right_initial))
    rows = [row]
    for time_index in range(horizon):
        row = tuple(
            rule30(
                centre[time_index] if offset == 0 else row[offset - 1],
                row[offset],
                row[offset + 1],
            )
            for offset in range(len(row) - 1)
        )
        rows.append(row)
    return rows


def complete_finite_patch(
    pattern: str, right_initial: Sequence[Bit], horizon: int
) -> dict[int, tuple[Bit, ...]]:
    """Construct columns -T,...,1 of the exact shrinking spacetime patch."""

    if len(right_initial) < horizon + 1:
        raise ValueError("right_initial is too short")
    centre = tuple(alternating(pattern, time) for time in range(horizon + 1))
    rows = boundary_right_half(centre, right_initial)
    right_trace = tuple(row[0] for row in rows)
    return reconstruct_left_triangle(centre, right_trace, horizon)


def reconstructed_left_word(
    pattern: str, right_initial: Sequence[Bit], horizon: int
) -> tuple[Bit, ...]:
    columns = complete_finite_patch(pattern, right_initial, horizon)
    return tuple(columns[-distance][0] for distance in range(1, horizon + 1))


def audit_patch(columns: dict[int, tuple[Bit, ...]]) -> int:
    """Check every Rule 30 equation whose four cells occur in ``columns``."""

    checked = 0
    for position in range(min(columns) + 1, 1):
        left = columns[position - 1]
        centre = columns[position]
        right = columns[position + 1]
        for time_index in range(
            min(len(left), len(centre) - 1, len(right))
        ):
            assert centre[time_index + 1] == rule30(
                left[time_index], centre[time_index], right[time_index]
            )
            checked += 1
    return checked


def audit_boundary_right_half(
    centre: Sequence[Bit], rows: Sequence[Sequence[Bit]]
) -> int:
    """Recheck every local equation in a shrinking boundary-driven right half."""

    if len(rows) != len(centre):
        raise ValueError("one right-half row is required at every centre time")
    checked = 0
    for time_index, (row, next_row) in enumerate(zip(rows, rows[1:])):
        for offset, output in enumerate(next_row):
            assert output == rule30(
                centre[time_index] if offset == 0 else row[offset - 1],
                row[offset],
                row[offset + 1],
            )
            checked += 1
    return checked


def active_trace_triangle(
    pattern: str, active_samples: Sequence[Bit], depth: int
) -> dict[int, tuple[Bit, ...]]:
    """Reconstruct using only the phase-active samples of the +1 trace.

    In phase 01 the even samples are active and all odd samples are erased by
    the first inverse step.  In phase 10 the odd samples are active.
    Inactive samples are set to zero, without loss for left reconstruction.
    """

    centre = tuple(alternating(pattern, time) for time in range(depth + 1))
    right = [0] * (depth + 1)
    parity = 0 if pattern == "01" else 1
    for index, value in enumerate(active_samples):
        time_index = 2 * index + parity
        if time_index <= depth:
            right[time_index] = int(value)
    return reconstruct_left_triangle(centre, right, depth)


def one_column_extendible(pattern: str, active_samples: Sequence[Bit]) -> bool:
    """Whether centre/+1 data can extend through column +2 indefinitely.

    With inactive +1 samples chosen appropriately, the exact criterion for
    either alternating phase is the golden-mean constraint: no adjacent 1s
    in the active sample word.
    """

    if pattern not in {"01", "10"}:
        raise ValueError("pattern must be 01 or 10")
    return all(
        not (int(left) and int(right))
        for left, right in zip(active_samples, active_samples[1:])
    )


def temporal_pair_has_successor(
    left: Sequence[Bit], centre: Sequence[Bit]
) -> bool:
    """Whether a temporal pair has some next column over its finite height."""

    if len(left) != len(centre):
        raise ValueError("temporal columns must have equal lengths")
    return all(
        not centre[time_index]
        or centre[time_index + 1] == (1 ^ int(left[time_index]))
        for time_index in range(len(centre) - 1)
    )


def right_initial_from_sites(horizon: int, one_sites: Iterable[int]) -> tuple[Bit, ...]:
    sites = set(one_sites)
    if any(site < 1 for site in sites):
        raise ValueError("right-half sites are numbered from +1")
    return tuple(int(offset + 1 in sites) for offset in range(horizon + 1))


def flanked_zero_run(
    word: Sequence[Bit], start_distance: int, length: int
) -> bool:
    """Check 1 0^length 1 at left distances start-1,...,start+length."""

    if start_distance < 2 or start_distance + length > len(word):
        return False
    return (
        word[start_distance - 2] == 1
        and all(
            bit == 0
            for bit in word[start_distance - 1 : start_distance - 1 + length]
        )
        and word[start_distance - 1 + length] == 1
    )


def literal_centre_trace(
    initial: dict[int, Bit], horizon: int
) -> tuple[Bit, ...]:
    """Independently evolve the full finite dependency interval."""

    row = dict(initial)
    trace = [row.get(0, 0)]
    for time_index in range(horizon):
        radius = horizon - time_index - 1
        row = {
            position: rule30(
                row.get(position - 1, 0),
                row.get(position, 0),
                row.get(position + 1, 0),
            )
            for position in range(-radius, radius + 1)
        }
        trace.append(row[0])
    return tuple(trace)


def verify_literal_completion(
    pattern: str, right_initial: Sequence[Bit], horizon: int
) -> dict[str, Any]:
    word = reconstructed_left_word(pattern, right_initial, horizon)
    initial = {0: alternating(pattern, 0)}
    initial.update(
        {-distance: bit for distance, bit in enumerate(word, start=1)}
    )
    initial.update(
        {
            position: int(right_initial[position - 1])
            for position in range(1, horizon + 1)
        }
    )
    trace = literal_centre_trace(initial, horizon)
    expected = tuple(alternating(pattern, time) for time in range(horizon + 1))
    assert trace == expected
    return {
        "status": "VERIFIED",
        "inclusive_horizon": horizon,
        "centre_trace_sha256": hashlib.sha256(
            "".join(map(str, trace)).encode("ascii")
        ).hexdigest(),
    }


def counterexample_report() -> dict[str, Any]:
    examples = [
        {
            "pattern": "01",
            "right_initial_one_sites": [18],
            "inclusive_horizon": 1434,
            "zero_run_start_distance": 1419,
            "zero_run_length": 15,
        },
        {
            "pattern": "10",
            "right_initial_one_sites": [16, 28, 42, 43, 56, 79, 80],
            "inclusive_horizon": 821,
            "zero_run_start_distance": 804,
            "zero_run_length": 17,
        },
    ]
    for example in examples:
        horizon = example["inclusive_horizon"]
        right = right_initial_from_sites(
            horizon, example["right_initial_one_sites"]
        )
        columns = complete_finite_patch(example["pattern"], right, horizon)
        centre = tuple(
            alternating(example["pattern"], time)
            for time in range(horizon + 1)
        )
        right_rows = boundary_right_half(centre, right)
        word = tuple(
            columns[-distance][0] for distance in range(1, horizon + 1)
        )
        assert flanked_zero_run(
            word,
            example["zero_run_start_distance"],
            example["zero_run_length"],
        )
        example["local_equations_checked"] = audit_patch(columns)
        example["right_half_equations_checked"] = audit_boundary_right_half(
            centre, right_rows
        )
        example["left_word_sha256"] = hashlib.sha256(
            "".join(map(str, word)).encode("ascii")
        ).hexdigest()
        example["status"] = "LOWER_BOUND_ON_ANY_UNIVERSAL_MAXIMUM"
    return {
        "scope": (
            "Exact infinite-line configurations via the completion lemma; "
            "the finite computation verifies the displayed factors."
        ),
        "examples": examples,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--counterexamples", action="store_true")
    parser.add_argument("--emit", type=Path)
    args = parser.parse_args()
    if not args.counterexamples:
        parser.error("use --counterexamples")
    rendered = json.dumps(counterexample_report(), indent=2, sort_keys=True) + "\n"
    if args.emit:
        args.emit.parent.mkdir(parents=True, exist_ok=True)
        args.emit.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
