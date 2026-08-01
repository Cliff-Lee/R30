"""Canonical conventions and independent exact evaluators.

Coordinates increase to the right.  A neighbourhood is ``(i-1,i,i+1)`` and
has Wolfram bit index ``4*left + 2*centre + right``.  Trace time zero is the
initial row.  A horizon ``H`` contains the ``H+1`` comparisons at times
``0,...,H`` and therefore uses trace values through time ``H+1``.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Sequence
from functools import lru_cache

Config = frozenset[int]
Bit = int

WOLFRAM_ORDER = (
    (1, 1, 1),
    (1, 1, 0),
    (1, 0, 1),
    (1, 0, 0),
    (0, 1, 1),
    (0, 1, 0),
    (0, 0, 1),
    (0, 0, 0),
)


def _bit(value: int | bool) -> Bit:
    return int(bool(value))


def wolfram_output(rule: int, left: int | bool, centre: int | bool, right: int | bool) -> Bit:
    """Evaluate an ECA directly from the Wolfram integer."""

    if not 0 <= rule <= 255:
        raise ValueError("an elementary rule number must lie in [0,255]")
    index = 4 * _bit(left) + 2 * _bit(centre) + _bit(right)
    return (rule >> index) & 1


def wolfram_word(rule: int) -> tuple[Bit, ...]:
    """Return outputs in neighbourhood order 111,110,...,000."""

    return tuple(wolfram_output(rule, *neighbourhood) for neighbourhood in WOLFRAM_ORDER)


def left_permutive_g(rule: int) -> tuple[Bit, Bit, Bit, Bit]:
    """Return ``g(00),g(01),g(10),g(11)`` or reject the rule."""

    g = tuple(wolfram_output(rule, 0, b, c) for b in (0, 1) for c in (0, 1))
    if any(
        wolfram_output(rule, 1, b, c) != (1 ^ g[2 * b + c])
        for b in (0, 1)
        for c in (0, 1)
    ):
        raise ValueError(f"Rule {rule} is not left-permutive")
    return g  # type: ignore[return-value]


def family_rules() -> tuple[int, ...]:
    """Derive the zero-quiescent left-permutive elementary family."""

    result = []
    for rule in range(256):
        try:
            g = left_permutive_g(rule)
        except ValueError:
            continue
        if g[0] == 0:
            result.append(rule)
    return tuple(result)


def g_output(g: Sequence[int | bool], centre: int | bool, right: int | bool) -> Bit:
    """Evaluate a four-entry ``g`` table independently of a rule integer."""

    if len(g) != 4:
        raise ValueError("g must contain four truth-table entries")
    return _bit(g[2 * _bit(centre) + _bit(right)])


def left_permutive_output(
    g: Sequence[int | bool], left: int | bool, centre: int | bool, right: int | bool
) -> Bit:
    return _bit(left) ^ g_output(g, centre, right)


def g_anf_coefficients(g: Sequence[int | bool]) -> tuple[Bit, Bit, Bit, Bit]:
    """Return coefficients of ``1,b,c,bc`` in the ANF of ``g``."""

    if len(g) != 4:
        raise ValueError("g must contain four truth-table entries")
    q00, q01, q10, q11 = map(_bit, g)
    constant = q00
    b_coefficient = q10 ^ q00
    c_coefficient = q01 ^ q00
    product_coefficient = q11 ^ q10 ^ q01 ^ q00
    return constant, b_coefficient, c_coefficient, product_coefficient


def anf_output(
    coefficients: Sequence[int | bool],
    left: int | bool,
    centre: int | bool,
    right: int | bool,
) -> Bit:
    """Evaluate ``a + q0 + qb*b + qc*c + qbc*b*c``."""

    if len(coefficients) != 4:
        raise ValueError("the ANF needs four g coefficients")
    q0, qb, qc, qbc = map(_bit, coefficients)
    a, b, c = map(_bit, (left, centre, right))
    return a ^ q0 ^ (qb & b) ^ (qc & c) ^ (qbc & b & c)


def reflected_rule(rule: int) -> int:
    return sum(
        wolfram_output(rule, c, b, a) << (4 * a + 2 * b + c)
        for a in (0, 1)
        for b in (0, 1)
        for c in (0, 1)
    )


def output_complement_rule(rule: int) -> int:
    if not 0 <= rule <= 255:
        raise ValueError("an elementary rule number must lie in [0,255]")
    return 255 - rule


def state_conjugate_rule(rule: int) -> int:
    return sum(
        (1 ^ wolfram_output(rule, 1 - a, 1 - b, 1 - c)) << (4 * a + 2 * b + c)
        for a in (0, 1)
        for b in (0, 1)
        for c in (0, 1)
    )


def step_set(rule: int, config: Iterable[int]) -> Config:
    """One direct sparse-row step, with implicit zero padding."""

    row = frozenset(config)
    if not row:
        return frozenset()
    return frozenset(
        i
        for i in range(min(row) - 1, max(row) + 2)
        if wolfram_output(rule, i - 1 in row, i in row, i + 1 in row)
    )


def rows_set(rule: int, initial: Iterable[int], last_time: int) -> Iterator[Config]:
    """Yield rows at the inclusive times ``0,...,last_time``."""

    if last_time < 0:
        raise ValueError("last_time must be nonnegative")
    row = frozenset(initial)
    yield row
    for _ in range(last_time):
        row = step_set(rule, row)
        yield row


def trace_direct(rule: int, initial: Iterable[int], last_time: int) -> tuple[Bit, ...]:
    """Compute the centre trace by explicit sparse spacetime evolution."""

    return tuple(int(0 in row) for row in rows_set(rule, initial, last_time))


def trace_recursive(rule: int, initial: Iterable[int], last_time: int) -> tuple[Bit, ...]:
    """Compute the same trace by recursive light-cone evaluation.

    This evaluator never constructs a spacetime row.  It uses the independently
    recovered ``g`` table rather than querying Wolfram bits after initialization.
    """

    if last_time < 0:
        raise ValueError("last_time must be nonnegative")
    initial_row = frozenset(initial)
    g = left_permutive_g(rule)

    @lru_cache(maxsize=None)
    def cell(position: int, time: int) -> Bit:
        if time == 0:
            return int(position in initial_row)
        return left_permutive_output(
            g,
            cell(position - 1, time - 1),
            cell(position, time - 1),
            cell(position + 1, time - 1),
        )

    return tuple(cell(0, time) for time in range(last_time + 1))


def replay_witness(rule: int, initial: Iterable[int], last_time: int) -> tuple[Bit, ...]:
    """Independently replay a witness and fail on any evaluator mismatch."""

    direct = trace_direct(rule, initial, last_time)
    recursive = trace_recursive(rule, initial, last_time)
    if direct != recursive:
        raise AssertionError(
            f"independent trace mismatch for Rule {rule}: {direct} != {recursive}"
        )
    return direct


def first_disagreement(trace: Sequence[int | bool]) -> int | None:
    """Return the first ``t`` with ``c(t)!=c(t+1)``, or ``None``."""

    return next(
        (time for time in range(len(trace) - 1) if _bit(trace[time]) != _bit(trace[time + 1])),
        None,
    )


def observed_agreement_horizon(trace: Sequence[int | bool]) -> int | None:
    """Return ``first_disagreement-1``; ``None`` means right-censored.

    The value ``-1`` is meaningful: the very first comparison fails.  A
    ``None`` result is never promoted to infinity by this function.
    """

    failure = first_disagreement(trace)
    return None if failure is None else failure - 1


def finite_window_constant_preperiod(
    trace: Sequence[int | bool], minimum_tail: int = 2
) -> int | None:
    """Return the earliest constant suffix in this finite window.

    This is only a bounded candidate for an eventual preperiod.  It is not an
    unbounded detector, and callers must retain that status explicitly.
    """

    if minimum_tail < 2:
        raise ValueError("minimum_tail must be at least two")
    bits = tuple(map(_bit, trace))
    for start in range(max(0, len(bits) - minimum_tail + 1)):
        if len(bits) - start >= minimum_tail and len(set(bits[start:])) == 1:
            return start
    return None


def configurations(ell: int, r: int) -> Iterator[Config]:
    """Enumerate all nonzero configurations supported within ``[-ell,r]``."""

    if ell < 0 or r < 0:
        raise ValueError("support parameters must be nonnegative")
    coordinates = tuple(range(-ell, r + 1))
    for mask in range(1, 1 << len(coordinates)):
        yield frozenset(
            coordinate
            for offset, coordinate in enumerate(coordinates)
            if (mask >> offset) & 1
        )


def dense_word(config: Iterable[int], ell: int, r: int) -> str:
    """Render coordinates ``-ell,...,r`` from left to right."""

    if ell < 0 or r < 0:
        raise ValueError("support parameters must be nonnegative")
    row = frozenset(config)
    if any(position < -ell or position > r for position in row):
        raise ValueError("configuration lies outside the requested box")
    return "".join("1" if position in row else "0" for position in range(-ell, r + 1))
