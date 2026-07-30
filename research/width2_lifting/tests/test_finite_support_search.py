from __future__ import annotations

import importlib.util
from itertools import product
from pathlib import Path
import sys

from rule30proof.reference import rows_reference

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "finite_support_search.py"
)
SPEC = importlib.util.spec_from_file_location("finite_support_search", SCRIPT)
assert SPEC and SPEC.loader
search = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = search
SPEC.loader.exec_module(search)


def all_initial_rows(left_support: int, right_support: int):
    positions = list(range(-left_support, right_support + 1))
    for values in product((0, 1), repeat=len(positions)):
        yield {
            position
            for position, value in zip(positions, values, strict=True)
            if value
        }


def test_rule_truth_table_and_inverse() -> None:
    outputs = []
    for left, centre, right in product((0, 1), repeat=3):
        table = search.rule30_table(left, centre, right)
        assert table == search.rule30_boolean(left, centre, right)
        assert search.inverse_left(table, centre, right) == left
        outputs.append(table)
    assert outputs == list(search.RULE30_TABLE)


def test_literal_evolution_matches_repository_reference_exhaustively() -> None:
    for initial in all_initial_rows(2, 2):
        actual = search.evolve(initial, 6)
        expected = [set(row) for row in rows_reference(initial, 6)]
        assert actual == expected


def test_cnf_truth_matches_direct_predicate_for_all_small_configurations() -> None:
    for exact in (False, True):
        for side in ("left", "right"):
            query = search.encode_query(
                left_support=2,
                right_support=1,
                centre_period=2,
                transient=0,
                horizon=5,
                exact_centre_period=exact,
                side=side,
                avoid_pair_periods_through=2,
            )
            for initial in all_initial_rows(2, 1):
                rows = search.evolve(initial, 5)
                assignment = search.assignment_for_rows(query, rows)
                cnf_result = search.assignment_satisfies(query.cnf, assignment)
                direct_result = search.direct_predicate(
                    rows,
                    centre_period=2,
                    transient=0,
                    horizon=5,
                    exact_centre_period=exact,
                    side=side,
                    avoid_pair_periods_through=2,
                )
                assert cnf_result == direct_result


def test_transient_and_asymmetric_support_cnf_exhaustively() -> None:
    query = search.encode_query(
        left_support=0,
        right_support=3,
        centre_period=3,
        transient=2,
        horizon=8,
        exact_centre_period=True,
        side="left",
        avoid_pair_periods_through=3,
    )
    for initial in all_initial_rows(0, 3):
        rows = search.evolve(initial, 8)
        assignment = search.assignment_for_rows(query, rows)
        assert search.assignment_satisfies(
            query.cnf, assignment
        ) == search.direct_predicate(
            rows,
            centre_period=3,
            transient=2,
            horizon=8,
            exact_centre_period=True,
            side="left",
            avoid_pair_periods_through=3,
        )


def test_left_and_right_pair_coordinates_are_distinct() -> None:
    assert search.pair_positions("left") == (-1, 0)
    assert search.pair_positions("right") == (0, 1)
