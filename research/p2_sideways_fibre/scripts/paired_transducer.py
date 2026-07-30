"""Exact paired-prefix emissions for the alternating completion map."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from itertools import product
from typing import TypeAlias

from .alternating_completion import BitPair, finite_alternating_completion
from .rule30_literal import Bit, checked_bit

PairWord: TypeAlias = tuple[BitPair, ...]

INPUT_PAIRS: tuple[BitPair, ...] = ((0, 0), (0, 1), (1, 0), (1, 1))


def flatten_pairs(pairs: Iterable[BitPair]) -> tuple[Bit, ...]:
    """Flatten near-to-far pairs without changing either bit order."""

    result: list[Bit] = []
    for first, second in pairs:
        result.extend((checked_bit(first), checked_bit(second)))
    return tuple(result)


def all_even_prefixes(pair_count: int) -> tuple[tuple[Bit, ...], ...]:
    """Enumerate all right prefixes of exactly ``pair_count`` pairs."""

    if pair_count < 0:
        raise ValueError("pair_count must be nonnegative")
    return tuple(
        flatten_pairs(pairs)
        for pairs in product(INPUT_PAIRS, repeat=pair_count)
    )


def emitted_pair(
    epsilon: int | bool,
    prefix: Sequence[int | bool],
    input_pair: BitPair,
) -> BitPair:
    """Append one input pair and return exactly its aligned output pair."""

    if len(prefix) % 2:
        raise ValueError("prefix must contain complete spatial pairs")
    prefix_bits = tuple(checked_bit(value) for value in prefix)
    next_bits = (checked_bit(input_pair[0]), checked_bit(input_pair[1]))
    completed = finite_alternating_completion(
        epsilon, prefix_bits + next_bits
    )
    start = len(prefix_bits)
    return (completed[start], completed[start + 1])


def transition(
    epsilon: int | bool,
    prefix: Sequence[int | bool],
    input_pair: BitPair,
) -> tuple[tuple[Bit, ...], BitPair]:
    """Return the extended semantic prefix and its emitted output pair."""

    prefix_bits = tuple(checked_bit(value) for value in prefix)
    next_bits = (checked_bit(input_pair[0]), checked_bit(input_pair[1]))
    return (
        prefix_bits + next_bits,
        emitted_pair(epsilon, prefix_bits, next_bits),
    )
