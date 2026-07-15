"""The four-state product cellular automaton for two Rule 30 evolutions."""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Mapping
from enum import IntEnum

from .reference import Config, rows_reference, rule30


class ProductState(IntEnum):
    """A pair (A[i], B[i]); 00/11 agree and 01/10 are defects."""

    AGREE_00 = 0
    DEFECT_01 = 1
    DEFECT_10 = 2
    AGREE_11 = 3

    @property
    def a(self) -> int:
        return (int(self) >> 1) & 1

    @property
    def b(self) -> int:
        return int(self) & 1

    @property
    def is_defect(self) -> bool:
        return self in (ProductState.DEFECT_01, ProductState.DEFECT_10)

    @property
    def label(self) -> str:
        return f"{self.a}{self.b}"

    @classmethod
    def pair(cls, a: int | bool, b: int | bool) -> "ProductState":
        return cls((int(bool(a)) << 1) | int(bool(b)))


ProductRow = dict[int, ProductState]


def product_local(left: ProductState, centre: ProductState, right: ProductState) -> ProductState:
    """Apply Rule 30 independently to the A and B components."""

    return ProductState.pair(
        rule30(left.a, centre.a, right.a),
        rule30(left.b, centre.b, right.b),
    )


def pair_rows(a: Iterable[int], b: Iterable[int]) -> ProductRow:
    """Pair two finite configurations, omitting the implicit 00 background."""

    a_set = frozenset(a)
    b_set = frozenset(b)
    return {
        i: ProductState.pair(i in a_set, i in b_set)
        for i in a_set | b_set
    }


def product_step(row: Mapping[int, ProductState]) -> ProductRow:
    """Advance a product row by the local four-state transition."""

    if not row:
        return {}
    zero = ProductState.AGREE_00
    lo = min(row) - 1
    hi = max(row) + 1
    result: ProductRow = {}
    for i in range(lo, hi + 1):
        value = product_local(
            row.get(i - 1, zero), row.get(i, zero), row.get(i + 1, zero)
        )
        if value != zero:
            result[i] = value
    return result


def product_rows(initial: Iterable[int], shift: int, steps: int) -> Iterator[ProductRow]:
    """Yield product rows comparing F^s(x) and F^(s+shift)(x)."""

    if shift < 0 or steps < 0:
        raise ValueError("shift and steps must be nonnegative")
    all_rows = list(rows_reference(initial, shift))
    row = pair_rows(all_rows[0], all_rows[-1])
    yield row
    for _ in range(steps):
        row = product_step(row)
        yield row


def defect_positions(row: Mapping[int, ProductState]) -> tuple[int, ...]:
    """Return all coordinates at which the two components differ."""

    return tuple(sorted(i for i, state in row.items() if state.is_defect))


def split_product_row(row: Mapping[int, ProductState]) -> tuple[Config, Config]:
    """Recover the A and B configurations from a product row."""

    return (
        frozenset(i for i, state in row.items() if state.a),
        frozenset(i for i, state in row.items() if state.b),
    )

