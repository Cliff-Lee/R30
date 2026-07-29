#!/usr/bin/env python3
"""Independent literal-table audit of the completion-map artifacts.

This module deliberately imports no production Rule 30 or reconstruction
helper.  It is small enough to audit directly and is used only as an
independent verifier.
"""

from __future__ import annotations

import hashlib
import itertools
from collections.abc import Iterable, Sequence

# Index is the binary neighborhood 4*left + 2*centre + right.
RULE30_TABLE = (0, 1, 1, 1, 1, 0, 0, 0)


def literal_rule30(left: int, centre: int, right: int) -> int:
    return RULE30_TABLE[4 * int(left) + 2 * int(centre) + int(right)]


def literal_left_inverse(output: int, centre: int, right: int) -> int:
    candidates = [
        left
        for left in (0, 1)
        if literal_rule30(left, centre, right) == output
    ]
    if len(candidates) != 1:
        raise AssertionError("Rule 30 is not uniquely left-permutive")
    return candidates[0]


def literal_boundary_trace(
    pattern: str, horizon: int, one_sites: Iterable[int]
) -> tuple[int, ...]:
    sites = set(one_sites)
    centre = [int(pattern[time & 1]) for time in range(horizon + 1)]
    row = [int(position + 1 in sites) for position in range(horizon + 1)]
    trace: list[int] = []
    for time_index in range(horizon + 1):
        trace.append(row[0])
        if time_index < horizon:
            row = [
                literal_rule30(
                    centre[time_index] if offset == 0 else row[offset - 1],
                    row[offset],
                    row[offset + 1],
                )
                for offset in range(len(row) - 1)
            ]
    return tuple(trace)


def literal_reconstructed_word(
    pattern: str, horizon: int, one_sites: Iterable[int]
) -> tuple[int, ...]:
    centre = tuple(int(pattern[time & 1]) for time in range(horizon + 1))
    right = literal_boundary_trace(pattern, horizon, one_sites)
    columns: dict[int, tuple[int, ...]] = {0: centre, 1: right}
    word: list[int] = []
    for distance in range(1, horizon + 1):
        current = columns[1 - distance]
        current_right = columns[2 - distance]
        left = tuple(
            literal_left_inverse(
                current[time_index + 1],
                current[time_index],
                current_right[time_index],
            )
            for time_index in range(len(current) - 1)
        )
        columns[-distance] = left
        word.append(left[0])
    return tuple(word)


def literal_temporal_pair_has_successor(
    left: Sequence[int], centre: Sequence[int]
) -> bool:
    if len(left) != len(centre):
        raise ValueError("columns must have equal lengths")
    for right in itertools.product((0, 1), repeat=max(0, len(centre) - 1)):
        if all(
            centre[time_index + 1]
            == literal_rule30(
                left[time_index], centre[time_index], right[time_index]
            )
            for time_index in range(len(centre) - 1)
        ):
            return True
    return False


def word_sha256(word: Sequence[int]) -> str:
    return hashlib.sha256("".join(map(str, word)).encode("ascii")).hexdigest()
