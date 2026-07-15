from __future__ import annotations

import random

from rule30proof.bitparallel import rows_bitparallel, trace_bitparallel
from rule30proof.crosscheck import assert_simulators_agree, randomized_crosscheck
from rule30proof.reference import rows_reference, rule30, trace_reference


def test_rule_table_is_30() -> None:
    outputs = [rule30((n >> 2) & 1, (n >> 1) & 1, n & 1) for n in range(8)]
    assert sum(bit << n for n, bit in enumerate(outputs)) == 30


def test_single_seed_known_rows() -> None:
    rows = list(rows_reference({0}, 3))
    assert rows == [
        frozenset({0}),
        frozenset({-1, 0, 1}),
        frozenset({-2, -1, 2}),
        frozenset({-3, -2, 0, 1, 2, 3}),
    ]


def test_random_rows_and_traces_crosscheck() -> None:
    randomized_crosscheck(trials=200, half_width=12, steps=30, seed=3001)


def test_arbitrary_coordinate_traces() -> None:
    rng = random.Random(8)
    initial = {i for i in range(-10, 11) if rng.getrandbits(1)}
    for coordinate in range(-6, 7):
        assert trace_reference(initial, 25, coordinate) == trace_bitparallel(
            initial, 25, coordinate
        )


def test_empty_configuration() -> None:
    assert_simulators_agree(set(), 10)
    assert [row.ones() for row in rows_bitparallel(set(), 3)] == [
        frozenset(),
        frozenset(),
        frozenset(),
        frozenset(),
    ]
