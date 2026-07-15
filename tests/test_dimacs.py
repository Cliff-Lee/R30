from __future__ import annotations

from itertools import product

from rule30proof.dimacs import assignment_satisfies, build_bounded_cnf
from rule30proof.reference import rows_reference


def _true_variables_for_initial(cnf, initial: set[int], last_time: int) -> set[int]:
    rows = list(rows_reference(initial, last_time))
    return {
        variable
        for (time, coordinate), variable in cnf.names.items()
        if coordinate in rows[time]
    }


def test_dimacs_matches_exhaustive_initial_configurations() -> None:
    for p in (1, 2, 3):
        for width in (0, 1, 2):
            for horizon in (0, 1, 3):
                cnf = build_bounded_cnf(p, width, horizon)
                coordinates = list(range(-width, width + 1))
                for bits in product((0, 1), repeat=len(coordinates)):
                    initial = {i for i, bit in zip(coordinates, bits, strict=True) if bit}
                    trace_rows = list(rows_reference(initial, horizon + p))
                    expected = bool(initial) and all(
                        (0 in trace_rows[s]) == (0 in trace_rows[s + p])
                        for s in range(horizon + 1)
                    )
                    assignment = _true_variables_for_initial(cnf, initial, horizon + p)
                    assert assignment_satisfies(cnf, assignment) == expected


def test_dimacs_has_header_and_initial_mapping() -> None:
    cnf = build_bounded_cnf(2, 1, 4)
    text = cnf.to_dimacs(p=2, width=1, horizon=4)
    assert f"p cnf {cnf.variable_count} {len(cnf.clauses)}" in text
    assert "c init -1 " in text
    assert text.endswith("\n")


def test_invalid_parameters() -> None:
    import pytest

    with pytest.raises(ValueError):
        build_bounded_cnf(0, 1, 1)
    with pytest.raises(ValueError):
        build_bounded_cnf(1, -1, 1)

