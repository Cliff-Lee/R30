"""Finite alternating-centre completion maps and spatial pair grouping."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypeAlias

from .finite_cone_reconstruction import (
    alternating_centre,
    completion_prefix,
    completion_prefix_bitparallel,
)
from .rule30_literal import Bit, checked_bit, rule30_formula

BitPair: TypeAlias = tuple[Bit, Bit]


def finite_alternating_completion(
    epsilon: int | bool, right_positive: Sequence[int | bool]
) -> tuple[Bit, ...]:
    """Return ``(y_1,...,y_n)`` for one alternating centre phase.

    ``epsilon=0`` prescribes ``0101...`` and ``epsilon=1`` prescribes
    ``1010...``.  The input order is ``(q_1,...,q_n)`` and the output order is
    ``(x[-1],...,x[-n])``.
    """

    phase = checked_bit(epsilon)
    right = tuple(checked_bit(value) for value in right_positive)
    return completion_prefix(alternating_centre(phase, len(right)), right)


def finite_alternating_completion_bitparallel(
    epsilon: int | bool, right_positive: Sequence[int | bool]
) -> tuple[Bit, ...]:
    """Independent-storage exact completion for long deterministic probes."""

    phase = checked_bit(epsilon)
    right = tuple(checked_bit(value) for value in right_positive)
    return completion_prefix_bitparallel(
        alternating_centre(phase, len(right)), right
    )


def pair_word(word: Sequence[int | bool]) -> tuple[BitPair, ...]:
    """Group a bit word as ``(word[0:2], word[2:4], ...)``."""

    if len(word) % 2:
        raise ValueError("paired words must have even length")
    bits = tuple(checked_bit(value) for value in word)
    return tuple(
        (bits[index], bits[index + 1])
        for index in range(0, len(bits), 2)
    )


def paired_completion(
    epsilon: int | bool, right_positive: Sequence[int | bool]
) -> tuple[BitPair, ...]:
    """Map input pairs ``Q_m`` to the emitted output pairs ``Y_m``."""

    if len(right_positive) % 2:
        raise ValueError("paired completion requires an even right prefix")
    return pair_word(finite_alternating_completion(epsilon, right_positive))


def future_output(
    epsilon: int | bool,
    prefix: Sequence[int | bool],
    continuation: Sequence[int | bool],
) -> tuple[Bit, ...]:
    """Return only the output coordinates aligned with ``continuation``."""

    prefix_bits = tuple(checked_bit(value) for value in prefix)
    continuation_bits = tuple(checked_bit(value) for value in continuation)
    whole = finite_alternating_completion(
        epsilon, prefix_bits + continuation_bits
    )
    return whole[len(prefix_bits) :]


def finite_completion_row(
    epsilon: int | bool, right_positive: Sequence[int | bool]
) -> dict[int, Bit]:
    """Return the completed initial interval ``[-n,n]`` in sparse form."""

    phase = checked_bit(epsilon)
    right = tuple(checked_bit(value) for value in right_positive)
    left = finite_alternating_completion(phase, right)
    row = {0: phase}
    row.update(
        {
            position: value
            for position, value in enumerate(right, start=1)
            if value
        }
    )
    row.update(
        {
            -distance: value
            for distance, value in enumerate(left, start=1)
            if value
        }
    )
    return row


def phase_shift_right_prefix(
    epsilon: int | bool, right_positive: Sequence[int | bool]
) -> tuple[Bit, ...]:
    """Evolve the supplied right prefix by one time step.

    An input of length ``n+1`` determines the first ``n`` positive cells after
    one step.  This is the finite-prefix form of the exact map
    ``R_epsilon`` appearing in the two-phase relation.
    """

    phase = checked_bit(epsilon)
    right = tuple(checked_bit(value) for value in right_positive)
    if len(right) < 2:
        return ()
    result = [rule30_formula(phase, right[0], right[1])]
    result.extend(
        rule30_formula(right[index - 1], right[index], right[index + 1])
        for index in range(1, len(right) - 1)
    )
    assert len(result) == len(right) - 1
    return tuple(result)
