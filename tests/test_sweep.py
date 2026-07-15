from __future__ import annotations

from rule30proof.sweep import deterministic_seed, parse_int_set


def test_parse_int_set() -> None:
    assert parse_int_set("1-3, 3, 7") == [1, 2, 3, 7]


def test_deterministic_seed() -> None:
    first = deterministic_seed(30, 1, 2, 3)
    assert first == deterministic_seed(30, 1, 2, 3)
    assert first != deterministic_seed(30, 1, 2, 4)
