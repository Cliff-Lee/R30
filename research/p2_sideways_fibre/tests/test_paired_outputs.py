from __future__ import annotations

from itertools import product

from research.p2_sideways_fibre.scripts.alternating_completion import (
    finite_alternating_completion,
    pair_word,
    paired_completion,
)


def test_input_and_output_pair_order_is_near_to_far() -> None:
    assert pair_word((0, 1, 1, 0)) == ((0, 1), (1, 0))
    for epsilon in (0, 1):
        for pair_count in range(5):
            for right in product((0, 1), repeat=2 * pair_count):
                assert paired_completion(epsilon, right) == pair_word(
                    finite_alternating_completion(epsilon, right)
                )
