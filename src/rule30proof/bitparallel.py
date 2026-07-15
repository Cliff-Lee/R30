"""Independent bit-parallel Rule 30 simulator based on Python integers."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class BitRow:
    """A compact row with bit 0 located at integer coordinate ``lo``."""

    bits: int
    lo: int
    width: int

    def __post_init__(self) -> None:
        if self.bits < 0:
            raise ValueError("bits must be nonnegative")
        if self.width < 0:
            raise ValueError("width must be nonnegative")
        if self.bits >> self.width:
            raise ValueError("bits do not fit in width")

    @classmethod
    def from_config(cls, ones: Iterable[int]) -> "BitRow":
        coordinates = sorted(set(int(i) for i in ones))
        if not coordinates:
            return cls(0, 0, 0)
        lo = coordinates[0]
        hi = coordinates[-1]
        bits = 0
        for i in coordinates:
            bits |= 1 << (i - lo)
        return cls(bits, lo, hi - lo + 1)

    def at(self, coordinate: int) -> int:
        j = coordinate - self.lo
        if j < 0 or j >= self.width:
            return 0
        return (self.bits >> j) & 1

    def ones(self) -> frozenset[int]:
        bits = self.bits
        result: set[int] = set()
        while bits:
            low_bit = bits & -bits
            j = low_bit.bit_length() - 1
            result.add(self.lo + j)
            bits ^= low_bit
        return frozenset(result)


def step_bitparallel(row: BitRow) -> BitRow:
    """Advance all cells using shifts and whole-integer Boolean operations."""

    if row.width == 0:
        return row
    new_width = row.width + 2
    mask = (1 << new_width) - 1
    # In the expanded row, old left/centre/right inputs align at shifts 2/1/0.
    left = row.bits << 2
    centre = row.bits << 1
    right = row.bits
    output = (left ^ (centre | right)) & mask
    return BitRow(output, row.lo - 1, new_width)


def rows_bitparallel(initial: Iterable[int], steps: int) -> Iterator[BitRow]:
    """Yield compact rows F^0(initial), ..., F^steps(initial)."""

    if steps < 0:
        raise ValueError("steps must be nonnegative")
    row = BitRow.from_config(initial)
    yield row
    for _ in range(steps):
        row = step_bitparallel(row)
        yield row


def trace_bitparallel(initial: Iterable[int], steps: int, coordinate: int = 0) -> list[int]:
    """Return the selected cell through time 0..steps inclusive."""

    return [row.at(coordinate) for row in rows_bitparallel(initial, steps)]

