from __future__ import annotations

from itertools import product

from research.p2_sideways_fibre.scripts.alternating_completion import (
    finite_alternating_completion,
)


def test_every_short_extension_preserves_existing_output_prefix() -> None:
    for epsilon in (0, 1):
        for prefix_length in range(7):
            for extension_length in range(4):
                for prefix in product((0, 1), repeat=prefix_length):
                    original = finite_alternating_completion(epsilon, prefix)
                    for extension in product((0, 1), repeat=extension_length):
                        extended = finite_alternating_completion(
                            epsilon, prefix + extension
                        )
                        assert extended[:prefix_length] == original
