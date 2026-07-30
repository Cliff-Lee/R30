#!/usr/bin/env python3
"""Dependency-free Rule 30 and fixed-width analysis primitives.

This module is intentionally independent of ``src/rule30proof``.  The tests
compare the implementations exhaustively; campaign scripts import only this
module so that inherited code is not silently used as its own validator.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass

SparseRow = frozenset[int]


def rule30(left: int | bool, centre: int | bool, right: int | bool) -> int:
    """Return x_left XOR (x_centre OR x_right)."""

    return int(bool(left)) ^ (int(bool(centre)) | int(bool(right)))


def sparse_step(row: Iterable[int]) -> SparseRow:
    """Advance a finite-support row using literal neighbourhood evaluation."""

    current = frozenset(row)
    if not current:
        return frozenset()
    return frozenset(
        i
        for i in range(min(current) - 1, max(current) + 2)
        if rule30(i - 1 in current, i in current, i + 1 in current)
    )


def sparse_rows(initial: Iterable[int], steps: int) -> list[SparseRow]:
    """Return F^0(initial), ..., F^steps(initial)."""

    if steps < 0:
        raise ValueError("steps must be nonnegative")
    result = [frozenset(initial)]
    for _ in range(steps):
        result.append(sparse_step(result[-1]))
    return result


def word_to_sparse(word: int, left: int, right: int) -> SparseRow:
    """Decode low-to-high bits as coordinates left,...,right."""

    if left > right:
        raise ValueError("left must not exceed right")
    width = right - left + 1
    if word < 0 or word >= 1 << width:
        raise ValueError("word does not fit the requested interval")
    return frozenset(left + j for j in range(width) if word & (1 << j))


def sparse_to_word(row: Iterable[int], left: int, right: int) -> int:
    """Encode a row restricted to [left,right] into low-to-high bits."""

    current = frozenset(row)
    return sum(1 << (i - left) for i in current if left <= i <= right)


def packed_step(row: int) -> int:
    """Advance a padded packed row.

    Bit ``offset+i`` represents coordinate i.  Callers must leave enough
    zero padding below bit zero for the requested number of steps.
    """

    if row < 0:
        raise ValueError("packed rows must be nonnegative")
    return (row << 1) ^ (row | (row >> 1))


def packed_rows(
    word: int, left: int, right: int, steps: int
) -> tuple[list[int], int]:
    """Return packed rows and the bit offset representing coordinate zero."""

    if steps < 0:
        raise ValueError("steps must be nonnegative")
    width = right - left + 1
    if width <= 0 or word < 0 or word >= 1 << width:
        raise ValueError("invalid interval or word")
    # The leftmost initial bit remains at packed index >=2 after all steps.
    offset = steps - left + 2
    initial_shift = offset + left
    rows = [word << initial_shift]
    for _ in range(steps):
        rows.append(packed_step(rows[-1]))
    return rows, offset


def packed_trace(
    word: int, left: int, right: int, steps: int, coordinate: int = 0
) -> list[int]:
    """Return a temporal trace from the packed implementation."""

    rows, offset = packed_rows(word, left, right, steps)
    return [(row >> (offset + coordinate)) & 1 for row in rows]


def first_period_failure(trace: Sequence[int], period: int) -> int | None:
    """Return the least t with trace[t] != trace[t+period].

    ``None`` means no failure is visible in the supplied trace.
    """

    if period <= 0:
        raise ValueError("period must be positive")
    for t in range(len(trace) - period):
        if trace[t] != trace[t + period]:
            return t
    return None


def divisors(n: int) -> tuple[int, ...]:
    """Return positive divisors in increasing order."""

    if n <= 0:
        raise ValueError("n must be positive")
    return tuple(k for k in range(1, n + 1) if n % k == 0)


def least_valid_divisor_period(
    trace: Sequence[int], period: int, inclusive_horizon: int
) -> int | None:
    """Least q|period satisfying all comparisons through the horizon."""

    if inclusive_horizon < 0:
        return 1
    for q in divisors(period):
        if inclusive_horizon + q >= len(trace):
            raise ValueError("trace is too short for requested comparison")
        if all(trace[t] == trace[t + q] for t in range(inclusive_horizon + 1)):
            return q
    return None


def product_label(a: int | bool, b: int | bool) -> str:
    """Human-readable state of the two-component product automaton."""

    return f"{int(bool(a))}{int(bool(b))}"


def disagreement_formula(
    x_left: int,
    x_centre: int,
    x_right: int,
    d_left: int,
    d_centre: int,
    d_right: int,
) -> int:
    """Exact ANF rule for d when the second row is x XOR d."""

    return (
        d_left
        ^ d_centre
        ^ d_right
        ^ (x_centre & d_right)
        ^ (x_right & d_centre)
        ^ (d_centre & d_right)
    )


def disagreement_rows(rows: Sequence[int], period: int) -> list[int]:
    """Packed disagreement rows F^t(x) XOR F^(t+p)(x)."""

    if period <= 0 or len(rows) <= period:
        raise ValueError("rows must include at least period+1 entries")
    return [rows[t] ^ rows[t + period] for t in range(len(rows) - period)]


def set_bit_positions(value: int, offset: int) -> tuple[int, ...]:
    """Decode set-bit indices as spatial coordinates."""

    result: list[int] = []
    while value:
        low = value & -value
        result.append(low.bit_length() - 1 - offset)
        value ^= low
    return tuple(result)


@dataclass(frozen=True)
class DefectPath:
    """A minimum-cost path in the layered disagreement graph."""

    coordinates: tuple[int, ...]
    noninward_steps: int
    initial_coordinate: int


def minimum_noninward_path(
    defect_rows: Sequence[Iterable[int]], target_time: int
) -> DefectPath | None:
    """Find a cheapest defect path ending at (0,target_time).

    Vertices are defect cells.  A directed edge joins coordinate i at time t
    to coordinate j at time t+1 when |i-j|<=1.  Its cost is one exactly when
    ``|j| >= |i|``.  This is a shortest-path computation in a layered DAG.
    """

    if target_time < 0 or target_time >= len(defect_rows):
        raise ValueError("target time outside supplied rows")
    layers = [frozenset(layer) for layer in defect_rows[: target_time + 1]]
    if 0 not in layers[target_time]:
        return None
    infinity = target_time + 2
    costs: dict[int, int] = {i: 0 for i in layers[0]}
    parents: list[dict[int, int]] = [{}]
    for t in range(1, target_time + 1):
        next_costs: dict[int, int] = {}
        next_parents: dict[int, int] = {}
        for child in layers[t]:
            best = infinity
            best_parent: int | None = None
            for parent in (child - 1, child, child + 1):
                if parent not in costs:
                    continue
                candidate = costs[parent] + int(abs(child) >= abs(parent))
                if candidate < best or (
                    candidate == best
                    and best_parent is not None
                    and (abs(parent), parent) > (abs(best_parent), best_parent)
                ):
                    best = candidate
                    best_parent = parent
            if best_parent is not None:
                next_costs[child] = best
                next_parents[child] = best_parent
        costs = next_costs
        parents.append(next_parents)
    if 0 not in costs:
        return None
    path = [0]
    child = 0
    for t in range(target_time, 0, -1):
        child = parents[t][child]
        path.append(child)
    path.reverse()
    return DefectPath(tuple(path), costs[0], path[0])


def product_triple(
    rows: Sequence[int], offset: int, period: int, time: int, centre: int = 0
) -> tuple[str, str, str]:
    """Product labels at centre-1, centre, centre+1 for a given time."""

    if time < 0 or time + period >= len(rows):
        raise ValueError("product time outside supplied rows")
    labels: list[str] = []
    for coordinate in range(centre - 1, centre + 2):
        bit = offset + coordinate
        labels.append(
            product_label((rows[time] >> bit) & 1, (rows[time + period] >> bit) & 1)
        )
    return tuple(labels)  # type: ignore[return-value]


def local_sensitivity(
    word: int, left: int, right: int, period: int, comparison_time: int
) -> tuple[int, ...]:
    """Initial coordinates whose flip changes the equality defect at one time."""

    steps = comparison_time + period
    trace = packed_trace(word, left, right, steps)
    baseline = trace[comparison_time] ^ trace[comparison_time + period]
    sensitive: list[int] = []
    for coordinate in range(left, right + 1):
        changed = word ^ (1 << (coordinate - left))
        changed_trace = packed_trace(changed, left, right, steps)
        value = (
            changed_trace[comparison_time]
            ^ changed_trace[comparison_time + period]
        )
        if value != baseline:
            sensitive.append(coordinate)
    return tuple(sensitive)


def render_spacetime(
    initial: Iterable[int], steps: int, left: int, right: int
) -> str:
    """Render a fixed spatial window with # for one and . for zero."""

    rows = sparse_rows(initial, steps)
    return "\n".join(
        f"{t:>3} " + "".join("#" if i in row else "." for i in range(left, right + 1))
        for t, row in enumerate(rows)
    )

