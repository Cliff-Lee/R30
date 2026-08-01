"""The parity filter classifying finite Rule 210 constant-zero fibres."""

from __future__ import annotations

from collections.abc import Sequence

from .ca import wolfram_output


def parity_filter(word: Sequence[int]) -> tuple[int, ...]:
    """Return D(word), with ``word[i-1]`` representing positive site i.

    A one is retained exactly when no earlier occupied site has the opposite
    parity.  Thus the output is supported on at most one parity class.
    """

    bits = tuple(int(bool(bit)) for bit in word)
    return tuple(
        bit
        & int(
            not any(
                bits[earlier]
                for earlier in range(index)
                if (index - earlier) % 2 == 1
            )
        )
        for index, bit in enumerate(bits)
    )


def half_line_step(rule: int, word: Sequence[int]) -> tuple[int, ...]:
    """Step positive sites with zero at site 0 and zero beyond the word."""

    bits = (0,) + tuple(int(bool(bit)) for bit in word) + (0,)
    return tuple(
        wolfram_output(rule, bits[i], bits[i + 1], bits[i + 2])
        for i in range(len(word))
    )


def constant_zero_configuration(positive_word: Sequence[int]) -> frozenset[int]:
    """Return the finite Rule 210 zero-trace row associated with a positive word."""

    bits = tuple(int(bool(bit)) for bit in positive_word)
    filtered = parity_filter(bits)
    positive = {i for i, bit in enumerate(bits, start=1) if bit}
    negative = {-i for i, bit in enumerate(filtered, start=1) if bit}
    return frozenset(positive | negative)
