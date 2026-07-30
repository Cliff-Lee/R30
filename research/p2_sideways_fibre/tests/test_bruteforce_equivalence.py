from __future__ import annotations

from research.p2_sideways_fibre.scripts.bruteforce_crosscheck import (
    alternating_fibre_rows,
    reconstructed_fibre_rows,
)


def test_direct_and_reconstructed_finite_fibres_agree_exactly() -> None:
    for ell in range(1, 4):
        for r in range(1, 4):
            for depth in range(1, min(ell, r) + 1):
                for epsilon in (0, 1):
                    assert reconstructed_fibre_rows(
                        ell, r, depth, epsilon
                    ) == alternating_fibre_rows(ell, r, depth, epsilon)
