"""Direct finite-support cross-checks for alternating completion fibres."""

from __future__ import annotations

from collections.abc import Iterator
from itertools import product

from .alternating_completion import finite_alternating_completion
from .finite_cone_reconstruction import alternating_centre
from .rule30_literal import SparseRow, centre_trace


def finite_box_configurations(ell: int, r: int) -> Iterator[SparseRow]:
    """Enumerate every row supported within the inclusive box ``[-ell,r]``."""

    if ell < 0 or r < 0:
        raise ValueError("support parameters must be nonnegative")
    positions = tuple(range(-ell, r + 1))
    for values in product((0, 1), repeat=len(positions)):
        yield {
            position: 1
            for position, value in zip(positions, values)
            if value
        }


def alternating_fibre_rows(
    ell: int, r: int, inclusive_depth: int, epsilon: int
) -> tuple[tuple[int, ...], ...]:
    """Return exact complete initial words having the prescribed finite trace."""

    expected = alternating_centre(epsilon, inclusive_depth)
    positions = tuple(range(-ell, r + 1))
    words: list[tuple[int, ...]] = []
    for initial in finite_box_configurations(ell, r):
        if centre_trace(initial, inclusive_depth) == expected:
            words.append(tuple(initial.get(position, 0) for position in positions))
    return tuple(words)


def reconstructed_fibre_rows(
    ell: int, r: int, inclusive_depth: int, epsilon: int
) -> tuple[tuple[int, ...], ...]:
    """Filter the same finite box using the exact completion condition."""

    if inclusive_depth > ell or inclusive_depth > r:
        raise ValueError("cross-check depth must fit on both sides of the box")
    positions = tuple(range(-ell, r + 1))
    expected = alternating_centre(epsilon, inclusive_depth)
    words: list[tuple[int, ...]] = []
    for initial in finite_box_configurations(ell, r):
        if initial.get(0, 0) != epsilon:
            continue
        right = tuple(
            initial.get(position, 0)
            for position in range(1, inclusive_depth + 1)
        )
        left = finite_alternating_completion(epsilon, right)
        if all(
            initial.get(-distance, 0) == left[distance - 1]
            for distance in range(1, inclusive_depth + 1)
        ):
            # Literal replay is retained as an assertion independent of the
            # reconstruction filter.
            assert centre_trace(initial, inclusive_depth) == expected
            words.append(tuple(initial.get(position, 0) for position in positions))
    return tuple(words)
