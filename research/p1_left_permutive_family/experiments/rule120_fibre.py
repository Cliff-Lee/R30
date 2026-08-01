"""Exact Rule 120 constant-one left-fibre reconstruction.

Each five-bit temporal column is indexed by the labelled phase ``t mod 5``.
The ordered-pair orbit is finite and deterministic; no support enumeration is
performed here.
"""

from __future__ import annotations

from dataclasses import dataclass

from .ca import wolfram_output
from .c1_periodicity import RULE120_WORD

PERIOD = 5
Column = tuple[int, int, int, int, int]
PairState = tuple[Column, Column]


def _column(bits: tuple[int, ...]) -> Column:
    if len(bits) != PERIOD or any(bit not in (0, 1) for bit in bits):
        raise ValueError("a Rule 120 phase column must contain five binary bits")
    return bits  # type: ignore[return-value]


def time_shift(column: Column) -> Column:
    """Return the column ``t -> column(t+1)`` with phases modulo five."""

    return _column(column[1:] + column[:1])


def reconstruct_left_column(current: Column, right: Column) -> Column:
    """Apply ``C_(j-1)=shift(C_j) XOR (C_j AND C_(j+1))``."""

    shifted = time_shift(current)
    return _column(
        tuple(
            shifted[phase] ^ (current[phase] & right[phase])
            for phase in range(PERIOD)
        )
    )


@dataclass(frozen=True)
class ReconstructionOrbit:
    states: tuple[PairState, ...]
    repeated_state: PairState
    repeat_step: int
    first_occurrence: int

    @property
    def state_period(self) -> int:
        return self.repeat_step - self.first_occurrence

    @property
    def columns(self) -> tuple[Column, ...]:
        return tuple(state[0] for state in self.states)


def ordered_reconstruction_orbit() -> ReconstructionOrbit:
    """Run from ``(C_0,C_1)`` until the first repeated phase-labelled pair."""

    current: Column = (1, 1, 1, 1, 1)
    right: Column = _column(tuple(RULE120_WORD))
    states: list[PairState] = []
    seen: dict[PairState, int] = {}
    state = (current, right)
    while state not in seen:
        seen[state] = len(states)
        states.append(state)
        current, right = reconstruct_left_column(*state), state[0]
        state = (current, right)
    return ReconstructionOrbit(
        states=tuple(states),
        repeated_state=state,
        repeat_step=len(states),
        first_occurrence=seen[state],
    )


def forced_initial_left_bit(distance: int) -> int:
    """Closed form for the forced initial value at coordinate ``-distance``."""

    if distance < 0:
        raise ValueError("distance must be nonnegative")
    if distance <= 3:
        return 1
    if distance == 4:
        return 0
    return int(distance % 5 == 0)


def literal_triangle_columns(depth: int, phase_count: int = PERIOD) -> tuple[tuple[int, ...], ...]:
    """Independently reconstruct columns cell-by-cell in a finite triangle.

    This implementation does not use periodic wraparound or the ordered-pair
    map.  Its horizon is chosen so columns 0 through ``-depth`` are available
    for the requested initial temporal phases.
    """

    if depth < 0 or phase_count < 1:
        raise ValueError("depth must be nonnegative and phase_count positive")
    horizon = depth + phase_count - 1
    cells: dict[tuple[int, int], int] = {}

    for time in range(horizon + 1):
        cells[time, 0] = 1
    for position in range(1, horizon + 1):
        cells[0, position] = 0

    # Determine the right half of the shrinking cone from the fixed boundary.
    for time in range(horizon):
        for position in range(1, horizon - time):
            cells[time + 1, position] = wolfram_output(
                120,
                cells[time, position - 1],
                cells[time, position],
                cells[time, position + 1],
            )

    # Literal left-permutive inversion, one column at a time.
    for distance in range(1, depth + 1):
        position = -(distance - 1)
        for time in range(horizon - distance + 1):
            cells[time, position - 1] = cells[time + 1, position] ^ (
                cells[time, position] & cells[time, position + 1]
            )

    return tuple(
        tuple(cells[time, -distance] for time in range(phase_count))
        for distance in range(depth + 1)
    )
