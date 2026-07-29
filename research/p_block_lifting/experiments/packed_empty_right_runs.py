#!/usr/bin/env python3
"""Exact bit-packed finite-prefix zero runs for the empty right half.

This is an OBSERVATION generator.  A finite prefix never decides eventual
zero or unbounded zero runs.
"""

from __future__ import annotations

import argparse
import json


def reconstructed_prefix(pattern: str, horizon: int) -> tuple[int, ...]:
    if pattern not in {"01", "10"}:
        raise ValueError("pattern must be 01 or 10")
    mask = (1 << (horizon + 1)) - 1
    centre = sum(int(pattern[t & 1]) << t for t in range(horizon + 1))

    # U_t bit i is spatial site i+1 at time t.  The initial right half is 0.
    spatial = 0
    right_trace = 0
    for time in range(horizon + 1):
        right_trace |= (spatial & 1) << time
        if time < horizon:
            boundary = int(pattern[time & 1])
            spatial = (
                ((spatial << 1) | boundary) ^ (spatial | (spatial >> 1))
            ) & mask

    older, current = right_trace, centre
    word = []
    for distance in range(1, horizon + 1):
        height_mask = (1 << (horizon + 1 - distance)) - 1
        new = ((current >> 1) ^ (current | older)) & height_mask
        word.append(new & 1)
        older, current = current, new
    return tuple(word)


def record_runs(word: tuple[int, ...]) -> list[dict[str, int]]:
    records: list[dict[str, int]] = []
    best = 0
    index = 0
    while index < len(word):
        if word[index]:
            index += 1
            continue
        end = index
        while end < len(word) and not word[end]:
            end += 1
        length = end - index
        if length > best:
            best = length
            records.append(
                {"length": length, "start_left_distance": index + 1}
            )
        index = end
    return records


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pattern", choices=("01", "10"), required=True)
    parser.add_argument("--horizon", type=int, default=500_000)
    args = parser.parse_args()
    word = reconstructed_prefix(args.pattern, args.horizon)
    print(
        json.dumps(
            {
                "label": "OBSERVED_FINITE_PREFIX",
                "pattern": args.pattern,
                "horizon": args.horizon,
                "records": record_runs(word),
                "scope": (
                    "Exact finite prefix only; no eventual-tail or "
                    "unbounded-run conclusion."
                ),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
