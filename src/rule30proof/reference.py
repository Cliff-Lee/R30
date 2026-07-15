"""Clear cell-array implementation of Rule 30.

Configurations are represented by the finite set of coordinates whose cells
are one.  Zero is implicit everywhere else.  This module deliberately uses
per-cell neighbourhood lookup and does not share stepping code with the
bit-parallel implementation.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Sequence

Config = frozenset[int]


def normalize_config(ones: Iterable[int]) -> Config:
    """Return an immutable finite-support configuration."""

    return frozenset(int(i) for i in ones)


def rule30(left: int | bool, centre: int | bool, right: int | bool) -> int:
    """Evaluate the Rule 30 local map on one three-cell neighbourhood."""

    index = (int(bool(left)) << 2) | (int(bool(centre)) << 1) | int(bool(right))
    # Bit n of 30 is the output for neighbourhood n (000 is bit zero).
    return (30 >> index) & 1


def step_reference(config: Config) -> Config:
    """Advance a finite configuration by one time step."""

    if not config:
        return frozenset()
    lo = min(config) - 1
    hi = max(config) + 1
    return frozenset(
        i
        for i in range(lo, hi + 1)
        if rule30(i - 1 in config, i in config, i + 1 in config)
    )


def rows_reference(initial: Iterable[int], steps: int) -> Iterator[Config]:
    """Yield rows F^0(initial), ..., F^steps(initial)."""

    if steps < 0:
        raise ValueError("steps must be nonnegative")
    row = normalize_config(initial)
    yield row
    for _ in range(steps):
        row = step_reference(row)
        yield row


def trace_reference(initial: Iterable[int], steps: int, coordinate: int = 0) -> list[int]:
    """Return the selected cell through time 0..steps inclusive."""

    return [int(coordinate in row) for row in rows_reference(initial, steps)]


def config_from_dense(values: Sequence[int | bool], origin: int = 0) -> Config:
    """Convert values[j] at coordinate j-origin into a sparse configuration."""

    return frozenset(j - origin for j, value in enumerate(values) if value)


def dense_from_config(config: Iterable[int], lo: int, hi: int) -> list[int]:
    """Read a finite interval from a sparse configuration."""

    if hi < lo:
        return []
    ones = frozenset(config)
    return [int(i in ones) for i in range(lo, hi + 1)]

