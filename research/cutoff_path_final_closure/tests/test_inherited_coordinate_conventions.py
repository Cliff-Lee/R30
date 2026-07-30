"""Independent coordinate and selector convention audit.

This file deliberately owns its Rule 30 simulator, packed encoding, cone
calculation, target rule, and parent rule.  Inherited functions are imported
only for equality comparisons.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OLD_SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
sys.path.insert(0, str(OLD_SCRIPTS))

import audit_inherited as inherited_literal
import outward_selector as inherited_selector


def local_rule(left: int, centre: int, right: int) -> int:
    return left ^ (centre | right)


def literal_step(row: frozenset[int]) -> frozenset[int]:
    if not row:
        return frozenset()
    return frozenset(
        coordinate
        for coordinate in range(min(row) - 1, max(row) + 2)
        if local_rule(
            int(coordinate - 1 in row),
            int(coordinate in row),
            int(coordinate + 1 in row),
        )
    )


def decode_low_to_high(word: int, width: int) -> frozenset[int]:
    return frozenset(
        coordinate
        for coordinate in range(-width, width + 1)
        if word & (1 << (coordinate + width))
    )


def encode_low_to_high(row: frozenset[int], width: int) -> int:
    return sum(
        1 << (coordinate + width)
        for coordinate in row
        if -width <= coordinate <= width
    )


def independent_target(layer: frozenset[int]) -> int:
    negative = [coordinate for coordinate in layer if coordinate < 0]
    if negative:
        return max(negative)
    return min(coordinate for coordinate in layer if coordinate > 0)


def independent_selector(
    layers: tuple[frozenset[int], ...],
) -> tuple[int, ...]:
    target = independent_target(layers[-1])
    choose = min if target < 0 else max
    reverse_path = [target]
    for time_index in range(len(layers) - 1, 0, -1):
        child = reverse_path[-1]
        parents = [
            parent
            for parent in (child - 1, child, child + 1)
            if parent in layers[time_index - 1]
        ]
        reverse_path.append(choose(parents))
    return tuple(reversed(reverse_path))


def clipped_cone(
    coordinate: int, time_index: int, width: int
) -> tuple[int, int] | None:
    left = max(-width, coordinate - time_index)
    right = min(width, coordinate + time_index)
    return None if left > right else (left, right)


def test_rule30_truth_table_and_reflection_asymmetry() -> None:
    outputs = {
        (left, centre, right): local_rule(left, centre, right)
        for left in (0, 1)
        for centre in (0, 1)
        for right in (0, 1)
    }
    assert outputs == {
        (0, 0, 0): 0,
        (0, 0, 1): 1,
        (0, 1, 0): 1,
        (0, 1, 1): 1,
        (1, 0, 0): 1,
        (1, 0, 1): 0,
        (1, 1, 0): 0,
        (1, 1, 1): 0,
    }
    assert local_rule(1, 1, 0) != local_rule(0, 1, 1)


def test_word_order_centre_and_round_trip() -> None:
    width = 3
    row = frozenset((-3, -1, 0, 3))
    word = encode_low_to_high(row, width)
    assert word == 1 + 4 + 8 + 64
    assert decode_low_to_high(word, width) == row
    assert bool(word & (1 << width)) is True  # coordinate zero
    assert inherited_literal.decode(word, width) == row


def test_literal_and_independent_packed_evolution() -> None:
    for width in range(0, 4):
        for word in range(1 << (2 * width + 1)):
            sparse = decode_low_to_high(word, width)
            for _time_index in range(5):
                packed_width = width + 6
                packed = encode_low_to_high(sparse, packed_width)
                packed_next = (packed << 1) ^ (packed | (packed >> 1))
                sparse = literal_step(sparse)
                assert decode_low_to_high(
                    packed_next, packed_width
                ) == sparse


def test_parent_child_charge_phase_and_cones() -> None:
    parent, child, time_index, period, width = -4, -5, 7, 3, 4
    assert abs(child - parent) == 1
    assert abs(child) >= abs(parent)  # charged outward arrival
    assert time_index % period == 1
    assert clipped_cone(child, time_index, width) == (-4, 2)
    assert inherited_literal.charge(parent, child) == 1
    assert inherited_literal.cone(child, time_index, width) == (-4, 2)


def test_target_parent_ties_and_selector_match() -> None:
    layers = (
        frozenset((-6, -4, 2)),
        frozenset((-5, -4, 1)),
        frozenset((-4, -3, 2)),
        frozenset((-3, 1)),
    )
    assert independent_target(layers[-1]) == -3
    expected = independent_selector(layers)
    assert expected == (-6, -5, -4, -3)
    assert inherited_selector.left_preferred_target(layers[-1]) == -3
    assert inherited_selector.outward_parent_path(layers) == expected


def test_reflecting_a_row_is_not_rule30_conjugacy() -> None:
    row = frozenset((-1, 0))
    reflected = frozenset(-coordinate for coordinate in row)
    reflected_after_step = frozenset(
        -coordinate for coordinate in literal_step(row)
    )
    assert literal_step(reflected) != reflected_after_step
