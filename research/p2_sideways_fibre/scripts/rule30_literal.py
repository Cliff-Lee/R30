"""Independent literal and Boolean implementations of Wolfram Rule 30.

Coordinates increase to the right.  A finite-support row is represented by a
mapping from integer spatial indices to bits; zero entries are discarded.
An inclusive evolution depth ``T`` returns rows at times ``0,...,T``.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import TypeAlias

Bit: TypeAlias = int
Position: TypeAlias = int
SparseRow: TypeAlias = dict[Position, Bit]
ProductCell: TypeAlias = tuple[Bit, Bit]
ProductRow: TypeAlias = dict[Position, ProductCell]

# Index is 4*left + 2*centre + right.  This tuple is written literally from
# the eight Rule 30 rows rather than derived from the Boolean formula.
RULE30_TRUTH_TABLE: tuple[Bit, ...] = (0, 1, 1, 1, 1, 0, 0, 0)


def checked_bit(value: int | bool) -> Bit:
    """Return a bit and reject integers outside ``{0,1}``."""

    integer = int(value)
    if integer not in (0, 1):
        raise ValueError(f"expected a bit, received {value!r}")
    return integer


def rule30_table(left: int | bool, centre: int | bool, right: int | bool) -> Bit:
    """Evaluate Rule 30 by the literal eight-row lookup table."""

    l_bit = checked_bit(left)
    c_bit = checked_bit(centre)
    r_bit = checked_bit(right)
    return RULE30_TRUTH_TABLE[4 * l_bit + 2 * c_bit + r_bit]


def rule30_formula(
    left: int | bool, centre: int | bool, right: int | bool
) -> Bit:
    """Evaluate Rule 30 as ``left XOR (centre OR right)``."""

    l_bit = checked_bit(left)
    c_bit = checked_bit(centre)
    r_bit = checked_bit(right)
    return l_bit ^ (c_bit | r_bit)


def inverse_left(
    output: int | bool, centre: int | bool, right: int | bool
) -> Bit:
    """Recover the unique left input from output, centre, and right."""

    out_bit = checked_bit(output)
    c_bit = checked_bit(centre)
    r_bit = checked_bit(right)
    return out_bit ^ (c_bit | r_bit)


def sparse_row(
    occupied_or_mapping: Iterable[Position] | Mapping[Position, int | bool],
) -> SparseRow:
    """Normalize occupied sites or an explicit bit mapping to sparse form."""

    if isinstance(occupied_or_mapping, Mapping):
        normalized: SparseRow = {}
        for position, value in occupied_or_mapping.items():
            if not isinstance(position, int):
                raise TypeError("spatial positions must be integers")
            bit = checked_bit(value)
            if bit:
                normalized[position] = 1
        return normalized
    return {position: 1 for position in occupied_or_mapping}


def step_finite(
    initial: Mapping[Position, int | bool],
    *,
    use_formula: bool = False,
) -> SparseRow:
    """Advance one exact step from a finite-support row."""

    row = sparse_row(initial)
    if not row:
        return {}
    rule = rule30_formula if use_formula else rule30_table
    lower = min(row) - 1
    upper = max(row) + 1
    result: SparseRow = {}
    for position in range(lower, upper + 1):
        value = rule(
            row.get(position - 1, 0),
            row.get(position, 0),
            row.get(position + 1, 0),
        )
        if value:
            result[position] = 1
    return result


def evolve_finite(
    initial: Mapping[Position, int | bool],
    inclusive_depth: int,
    *,
    use_formula: bool = False,
) -> tuple[SparseRow, ...]:
    """Return finite-support rows at times ``0,...,inclusive_depth``."""

    if inclusive_depth < 0:
        raise ValueError("inclusive_depth must be nonnegative")
    rows = [sparse_row(initial)]
    for _ in range(inclusive_depth):
        rows.append(step_finite(rows[-1], use_formula=use_formula))
    assert len(rows) == inclusive_depth + 1
    return tuple(rows)


def centre_trace(
    initial: Mapping[Position, int | bool],
    inclusive_depth: int,
    *,
    use_formula: bool = False,
) -> tuple[Bit, ...]:
    """Return centre values at times ``0,...,inclusive_depth``."""

    return tuple(
        row.get(0, 0)
        for row in evolve_finite(
            initial, inclusive_depth, use_formula=use_formula
        )
    )


def product_state_rows(
    initial: Mapping[Position, int | bool],
    time_shift: int,
    inclusive_depth: int,
) -> tuple[ProductRow, ...]:
    """Return exact product rows ``(F^t(x)_j,F^(t+p)(x)_j)``.

    The literal truth table drives the full evolution.  Positions absent from
    both component rows are omitted.
    """

    if time_shift < 0:
        raise ValueError("time_shift must be nonnegative")
    if inclusive_depth < 0:
        raise ValueError("inclusive_depth must be nonnegative")
    rows = evolve_finite(initial, inclusive_depth + time_shift)
    product_rows: list[ProductRow] = []
    for time in range(inclusive_depth + 1):
        first = rows[time]
        second = rows[time + time_shift]
        positions = set(first) | set(second)
        product_rows.append(
            {
                position: (
                    first.get(position, 0),
                    second.get(position, 0),
                )
                for position in positions
            }
        )
    return tuple(product_rows)
