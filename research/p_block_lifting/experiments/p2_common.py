"""Small, dependency-free Rule 30 primitives for the p=2 research stage."""

from __future__ import annotations

from collections.abc import Iterable, Sequence

Bit = int
Block = tuple[Bit, Bit]
Column = tuple[Bit, ...]


def bit(value: int | bool) -> Bit:
    return int(bool(value))


def rule30(left: int | bool, centre: int | bool, right: int | bool) -> Bit:
    """Rule 30 in the repository orientation: left xor (centre or right)."""

    return bit(left) ^ (bit(centre) | bit(right))


def alternating(pattern: str, time: int) -> Bit:
    if pattern not in {"01", "10"}:
        raise ValueError("pattern must be '01' or '10'")
    return int(pattern[time & 1])


def step_finite(configuration: dict[int, Bit]) -> dict[int, Bit]:
    """Advance a finite-support row, omitting zero cells from the result."""

    if not configuration:
        return {}
    lo = min(configuration) - 1
    hi = max(configuration) + 1
    result: dict[int, Bit] = {}
    for position in range(lo, hi + 1):
        value = rule30(
            configuration.get(position - 1, 0),
            configuration.get(position, 0),
            configuration.get(position + 1, 0),
        )
        if value:
            result[position] = value
    return result


def simulate_finite(configuration: dict[int, Bit], steps: int) -> list[dict[int, Bit]]:
    rows = [dict(configuration)]
    for _ in range(steps):
        rows.append(step_finite(rows[-1]))
    return rows


def reconstruct_left_column(centre: Sequence[Bit], right: Sequence[Bit]) -> Column:
    """Reconstruct the next column to the left for all available transitions.

    If ``centre`` and ``right`` contain times 0 through T, the result contains
    times 0 through T-1.  This is the left-permutive inverse

        left[t] = centre[t+1] xor (centre[t] or right[t]).
    """

    if len(right) < len(centre):
        raise ValueError("right column must be at least as long as centre")
    if len(centre) < 2:
        return ()
    return tuple(
        bit(centre[t + 1]) ^ (bit(centre[t]) | bit(right[t]))
        for t in range(len(centre) - 1)
    )


def reconstruct_left_triangle(
    centre: Sequence[Bit], right: Sequence[Bit], spatial_depth: int
) -> dict[int, Column]:
    """Return columns 1, 0, -1, ..., -spatial_depth in a shrinking patch."""

    if spatial_depth < 0:
        raise ValueError("spatial_depth must be nonnegative")
    columns: dict[int, Column] = {0: tuple(centre), 1: tuple(right)}
    for depth in range(1, spatial_depth + 1):
        position = -depth
        columns[position] = reconstruct_left_column(
            columns[position + 1], columns[position + 2]
        )
    return columns


def triple_is_legal(left: Block, centre: Block, right: Block) -> bool:
    """Legality for a spacetime that is globally period two in time."""

    return (
        centre[1] == rule30(left[0], centre[0], right[0])
        and centre[0] == rule30(left[1], centre[1], right[1])
    )


def finite_height_triple_is_legal(
    left: Sequence[Bit], centre: Sequence[Bit], right: Sequence[Bit]
) -> bool:
    """Legality of three temporal columns on a finite time interval."""

    if not (len(left) == len(centre) == len(right)):
        raise ValueError("all temporal columns must have equal lengths")
    return all(
        centre[t + 1] == rule30(left[t], centre[t], right[t])
        for t in range(len(centre) - 1)
    )


def bits_from_int(value: int, width: int) -> Column:
    return tuple((value >> index) & 1 for index in range(width))


def configuration_from_word(word: Iterable[Bit], left: int) -> dict[int, Bit]:
    return {
        left + offset: bit(value)
        for offset, value in enumerate(word)
        if bit(value)
    }
