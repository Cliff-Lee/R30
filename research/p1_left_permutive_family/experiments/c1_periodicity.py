"""Finite local certificates for the forced constant-one boundary column.

Set site 0 equal to one at every time and initialize every site i>=1 to zero.
The resulting right-half spacetime is unique.  ``C1_F(t)`` is its value at
site 1.  This is the right-half problem induced by a hypothetical constant-one
centre trace when the initial right tail is zero.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from itertools import product

from .ca import wolfram_output

FAMILY = (30, 60, 90, 120, 150, 180, 210, 240)
RULE120_WORD = (0, 1, 1, 0, 1)


def boundary_c1(rule: int, last_time: int) -> tuple[int, ...]:
    """Directly evolve a causally sufficient finite prefix of the half-line."""

    if rule not in FAMILY:
        raise ValueError("rule is not in the campaign family")
    if last_time < 0:
        raise ValueError("last_time must be nonnegative")
    width = last_time + 2
    row = [1] + [0] * width
    result = []
    for _ in range(last_time + 1):
        result.append(row[1])
        row = [1] + [
            wolfram_output(
                rule,
                row[position - 1],
                row[position],
                row[position + 1] if position < width else 0,
            )
            for position in range(1, width + 1)
        ]
    return tuple(result)


def _valuation_two(n: int) -> int:
    if n <= 0:
        raise ValueError("the 2-adic valuation needs a positive integer")
    return (n & -n).bit_length() - 1


def predicted_c1(rule: int, time: int) -> int:
    """Evaluate the proved/conjectured closed form recorded by the note."""

    if time < 0:
        raise ValueError("time must be nonnegative")
    if rule == 30:
        return int(time == 1)
    if rule == 60:
        return time & 1
    if rule == 90:
        return ((time + 1).bit_length() - 1) & 1
    if rule == 120:
        return RULE120_WORD[time % 5]
    if rule == 150:
        return _valuation_two(time + 1) & 1
    if rule == 180:
        shifted = time + 2
        return int(shifted & (shifted - 1) != 0)
    if rule in (210, 240):
        return int(time >= 1)
    raise ValueError("rule is not in the campaign family")


def prefix_step(rule: int, state: int, width: int, tail_bit: int) -> int:
    """Advance sites 1..width with an arbitrary bit at site width+1.

    Bit zero of ``state`` is site 1.  The fixed site-zero boundary is one.
    """

    if width < 1 or state < 0 or state >= 1 << width:
        raise ValueError("invalid prefix state")
    if tail_bit not in (0, 1):
        raise ValueError("tail_bit must be binary")
    bits = [(state >> offset) & 1 for offset in range(width)]
    padded = [1] + bits + [tail_bit]
    return sum(
        wolfram_output(rule, padded[i], padded[i + 1], padded[i + 2]) << i
        for i in range(width)
    )


@dataclass(frozen=True)
class PhaseCertificate:
    width: int
    period_word: tuple[int, ...]
    states: frozenset[tuple[int, int]]
    edges: frozenset[tuple[int, int, int, int]]
    bad_states: frozenset[tuple[int, int]]

    def states_at_phase(self, phase: int) -> tuple[int, ...]:
        return tuple(sorted(state for item_phase, state in self.states if item_phase == phase))


def phase_certificate(rule: int, width: int, period_word: tuple[int, ...]) -> PhaseCertificate:
    """Build the complete arbitrary-tail reachability graph from the zero prefix."""

    if not period_word or any(bit not in (0, 1) for bit in period_word):
        raise ValueError("period_word must be a nonempty binary word")
    start = (0, 0)
    queue = deque([start])
    states = {start}
    edges: set[tuple[int, int, int, int]] = set()
    while queue:
        phase, state = queue.popleft()
        next_phase = (phase + 1) % len(period_word)
        for tail_bit in (0, 1):
            target = prefix_step(rule, state, width, tail_bit)
            edges.add((phase, state, tail_bit, target))
            item = (next_phase, target)
            if item not in states:
                states.add(item)
                queue.append(item)
    bad = {
        (phase, state)
        for phase, state in states
        if (state & 1) != period_word[phase]
    }
    return PhaseCertificate(
        width=width,
        period_word=period_word,
        states=frozenset(states),
        edges=frozenset(edges),
        bad_states=frozenset(bad),
    )


def rule120_certificate(width: int = 6) -> PhaseCertificate:
    return phase_certificate(120, width, RULE120_WORD)


def no_adjacent_zeroes(word: tuple[int, ...]) -> bool:
    return all(left or right for left, right in zip(word, word[1:]))


def rule180_boundary_step_word(word: tuple[int, ...]) -> tuple[int, ...]:
    """Advance a finite Rule 180 word with fixed left boundary and zero padding.

    ``word`` represents sites 0..R, begins and ends in one, and is followed by
    zeroes.  The new right edge is R+1.
    """

    if not word or word[0] != 1 or word[-1] != 1 or any(bit not in (0, 1) for bit in word):
        raise ValueError("word must be a nonempty binary word beginning and ending in one")
    interior = tuple(
        wolfram_output(
            180,
            word[position - 1],
            word[position],
            word[position + 1] if position + 1 < len(word) else 0,
        )
        for position in range(1, len(word))
    )
    return (1,) + interior + (1,)


def rule180_doubling_morphism(word: tuple[int, ...]) -> tuple[int, ...]:
    """The morphism phi(0)=01, phi(1)=11, i.e. phi(x_i)=(x_i,1)."""

    if any(bit not in (0, 1) for bit in word):
        raise ValueError("word must be binary")
    return tuple(output for bit in word for output in (bit, 1))


def rule180_local_words(maximum_length: int) -> tuple[tuple[int, ...], ...]:
    """Enumerate finite start/end-one words in the invariant no-00 language."""

    if maximum_length < 1:
        raise ValueError("maximum_length must be positive")
    result = []
    for length in range(1, maximum_length + 1):
        if length == 1:
            candidates = ((1,),)
        else:
            candidates = (
                (1,) + middle + (1,)
                for middle in product((0, 1), repeat=length - 2)
            )
        result.extend(word for word in candidates if no_adjacent_zeroes(word))
    return tuple(result)


def rule180_orbit_word(time: int) -> tuple[int, ...]:
    if time < 0:
        raise ValueError("time must be nonnegative")
    word = (1,)
    for _ in range(time):
        word = rule180_boundary_step_word(word)
    return word
