"""Dependency-free CNF/DIMACS encoding of the bounded Rule 30 problem."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(slots=True)
class CNF:
    """A small deterministic CNF builder."""

    clauses: list[list[int]] = field(default_factory=list)
    names: dict[tuple[int, int], int] = field(default_factory=dict)
    _next_variable: int = 1

    def variable(self, time: int, coordinate: int) -> int:
        key = (time, coordinate)
        if key not in self.names:
            self.names[key] = self._next_variable
            self._next_variable += 1
        return self.names[key]

    @property
    def variable_count(self) -> int:
        return self._next_variable - 1

    def add(self, *literals: int) -> None:
        self.clauses.append(list(literals))

    def to_dimacs(self, *, p: int, width: int, horizon: int) -> str:
        lines = [
            "c rule30-proof exact bounded centre-agreement encoding",
            f"c parameters p={p} W={width} H={horizon}",
        ]
        for (time, coordinate), variable in sorted(self.names.items()):
            if time == 0:
                lines.append(f"c init {coordinate} {variable}")
        lines.append(f"p cnf {self.variable_count} {len(self.clauses)}")
        lines.extend(" ".join(map(str, clause)) + " 0" for clause in self.clauses)
        return "\n".join(lines) + "\n"


def _forbid_assignment(
    cnf: CNF, variables: tuple[int | None, ...], assignment: tuple[int, ...]
) -> None:
    """Forbid one tuple, treating None as a constant zero input."""

    literals: list[int] = []
    for variable, value in zip(variables, assignment, strict=True):
        if variable is None:
            if value != 0:
                return  # The tuple is already impossible because this input is zero.
            continue
        literals.append(-variable if value else variable)
    cnf.add(*literals)


def _add_rule30_relation(
    cnf: CNF, left: int | None, centre: int | None, right: int | None, output: int
) -> None:
    """Encode output = left XOR (centre OR right) by its exact truth table."""

    for l in (0, 1):
        for c in (0, 1):
            for r in (0, 1):
                expected = l ^ (c | r)
                _forbid_assignment(cnf, (left, centre, right, output), (l, c, r, 1 - expected))


def build_bounded_cnf(p: int, width: int, horizon: int) -> CNF:
    """Build the exact finite cone for agreement at centre times 0..H."""

    if p < 1:
        raise ValueError("p must be at least one")
    if width < 0 or horizon < 0:
        raise ValueError("W and H must be nonnegative")
    cnf = CNF()
    rows: list[dict[int, int]] = []
    initial = {i: cnf.variable(0, i) for i in range(-width, width + 1)}
    rows.append(initial)
    cnf.add(*initial.values())  # x is nonzero.

    for time in range(1, horizon + p + 1):
        previous = rows[-1]
        current: dict[int, int] = {}
        for coordinate in range(-width - time, width + time + 1):
            output = cnf.variable(time, coordinate)
            current[coordinate] = output
            _add_rule30_relation(
                cnf,
                previous.get(coordinate - 1),
                previous.get(coordinate),
                previous.get(coordinate + 1),
                output,
            )
        rows.append(current)

    for s in range(horizon + 1):
        a = rows[s][0]
        b = rows[s + p][0]
        cnf.add(-a, b)
        cnf.add(a, -b)
    return cnf


def write_dimacs(path: str | Path, *, p: int, width: int, horizon: int) -> CNF:
    """Write a CaDiCaL-compatible DIMACS instance and return its CNF object."""

    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    cnf = build_bounded_cnf(p, width, horizon)
    target.write_text(cnf.to_dimacs(p=p, width=width, horizon=horizon), encoding="ascii")
    return cnf


def assignment_satisfies(cnf: CNF, true_variables: set[int]) -> bool:
    """Evaluate a complete Boolean assignment; primarily useful in tests."""

    return all(
        any((literal > 0) == (abs(literal) in true_variables) for literal in clause)
        for clause in cnf.clauses
    )

