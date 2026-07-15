"""Independent exploratory tools for the p=1 exact-horizon theorem.

This module deliberately does not read or write the certified result tree.  It
uses finite sets of occupied integer coordinates and implicit zero padding.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Sequence

Config = frozenset[int]


def rule30(left: int | bool, centre: int | bool, right: int | bool) -> int:
    """Return ``left XOR (centre OR right)`` in the project orientation."""

    return int(bool(left)) ^ (int(bool(centre)) | int(bool(right)))


def step(config: Iterable[int]) -> Config:
    """Apply one Rule 30 step to a finite-support configuration."""

    row = frozenset(config)
    if not row:
        return frozenset()
    return frozenset(
        j
        for j in range(min(row) - 1, max(row) + 2)
        if rule30(j - 1 in row, j in row, j + 1 in row)
    )


def rows(initial: Iterable[int], steps: int) -> Iterator[Config]:
    """Yield rows at times ``0, ..., steps`` (both endpoints included)."""

    if steps < 0:
        raise ValueError("steps must be nonnegative")
    row = frozenset(initial)
    yield row
    for _ in range(steps):
        row = step(row)
        yield row


def centre_trace(initial: Iterable[int], steps: int) -> tuple[int, ...]:
    """Return centre values at times ``0, ..., steps`` inclusive."""

    return tuple(int(0 in row) for row in rows(initial, steps))


def agreement_holds(initial: Iterable[int], horizon: int) -> bool:
    """Test all ``H+1`` equalities c(s)=c(s+1), ``0 <= s <= H``."""

    if horizon < 0:
        raise ValueError("horizon must be nonnegative")
    trace = centre_trace(initial, horizon + 1)
    return len(set(trace)) == 1


def first_disagreement(initial: Iterable[int], search_through: int) -> int | None:
    """Return the first ``s`` with c(s) != c(s+1), if searched that far."""

    trace = centre_trace(initial, search_through + 1)
    return next((s for s in range(search_through + 1) if trace[s] != trace[s + 1]), None)


def constructive_witness(width: int) -> Config:
    """Closed-form witness: -W, -W+2, ..., ending at 0 or 1."""

    if width < 0:
        raise ValueError("width must be nonnegative")
    return frozenset(range(-width, 2, 2))


def dense_pattern(config: Iterable[int], width: int) -> str:
    """Print coordinates ``-W, ..., W`` from left to right."""

    row = frozenset(config)
    return "".join("1" if j in row else "0" for j in range(-width, width + 1))


def compact_triangle(initial: Iterable[int], steps: int, margin: int = 0) -> tuple[str, ...]:
    """Return a fixed-coordinate spacetime display using ``#`` and ``.``."""

    initial_row = frozenset(initial)
    radius = max((abs(j) for j in initial_row), default=0) + steps + margin
    return tuple(
        "".join("#" if j in row else "." for j in range(-radius, radius + 1))
        for row in rows(initial_row, steps)
    )


def local_agreement_rows() -> tuple[tuple[int, int, int, int, int], ...]:
    """Return (left, centre, right, output, output XOR centre)."""

    return tuple(
        (left, centre, right, rule30(left, centre, right), rule30(left, centre, right) ^ centre)
        for left in (0, 1)
        for centre in (0, 1)
        for right in (0, 1)
    )


def zero_trace_function(right: Sequence[int | bool], k: int | None = None) -> int:
    """The forced value at -k when the centre trace is zero.

    ``right[i-1]`` is the value at coordinate i.  For odd k the value is the
    OR of coordinates 1..k.  For positive even k it is one exactly when the
    first one in that block is at coordinate k.
    """

    k = len(right) if k is None else k
    if k < 0 or k > len(right):
        raise ValueError("k must index an available right prefix")
    if k == 0:
        return 0
    prefix = tuple(int(bool(bit)) for bit in right[:k])
    if k % 2:
        return int(any(prefix))
    return int(prefix[-1] == 1 and not any(prefix[:-1]))


def classified_extremal(width: int, right_mask: int) -> Config:
    """Construct the classified H=W solutions from their positive half-row.

    For even W the centre is one and the W right bits are arbitrary.  For odd
    W the centre is zero and the right word must be nonzero.
    """

    if width < 0 or right_mask < 0 or right_mask >= (1 << width):
        raise ValueError("invalid width or right mask")
    right = tuple((right_mask >> (j - 1)) & 1 for j in range(1, width + 1))
    if width % 2 == 0:
        left_and_centre = {j for j in range(-width, 1) if j % 2 == 0}
    else:
        if right_mask == 0:
            raise ValueError("the odd-width zero right word gives the excluded all-zero row")
        left_and_centre = {
            -k for k in range(1, width + 1) if zero_trace_function(right, k)
        }
    return frozenset(left_and_centre | {j for j, bit in enumerate(right, 1) if bit})


def classified_extremals(width: int) -> tuple[Config, ...]:
    """Return every configuration in the proved H=W classification."""

    first = 0 if width % 2 == 0 else 1
    return tuple(classified_extremal(width, mask) for mask in range(first, 1 << width))


def extremal_count(width: int) -> int:
    """Return the classification count: 2^W (even) or 2^W-1 (odd)."""

    if width < 0:
        raise ValueError("width must be nonnegative")
    return (1 << width) - (width % 2)


def enumerate_agreeing(width: int, horizon: int) -> tuple[Config, ...]:
    """Exhaustively enumerate nonzero rows supported on [-W,W]."""

    if width < 0 or horizon < 0:
        raise ValueError("width and horizon must be nonnegative")
    result: list[Config] = []
    size = 2 * width + 1
    for mask in range(1, 1 << size):
        bits = mask
        centre = (bits >> width) & 1
        agrees = True
        for time in range(1, horizon + 2):
            # Old left/centre/right inputs align at shifts 2/1/0 in the
            # expanded row; its left coordinate decreases by one.
            bits = (bits << 2) ^ ((bits << 1) | bits)
            if ((bits >> (width + time)) & 1) != centre:
                agrees = False
                break
        if agrees:
            result.append(frozenset(j - width for j in range(size) if (mask >> j) & 1))
    return tuple(result)


def nonerasing_prefix(inputs: Sequence[int | bool]) -> bool:
    """Test the prefix lemma on inputs r_1,...,r_{n+1}, with r_0=0."""

    bits = tuple(int(bool(bit)) for bit in inputs)
    if len(bits) < 2:
        raise ValueError("at least r_1 and r_2 are required")
    outputs = tuple(
        rule30(0 if i == 0 else bits[i - 1], bits[i], bits[i + 1])
        for i in range(len(bits) - 1)
    )
    return any(outputs) == any(bits)
