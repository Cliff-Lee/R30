"""Defect-frontier diagnostics for a verified bounded model."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .product import ProductState, defect_positions, product_rows
from .reference import trace_reference


def motif_at(
    row: Mapping[int, ProductState], coordinate: int, *, radius: int
) -> dict[str, Any]:
    """Encode a product-state neighbourhood around a frontier coordinate."""

    states = [
        row.get(i, ProductState.AGREE_00)
        for i in range(coordinate - radius, coordinate + radius + 1)
    ]
    return {
        "radius": radius,
        "product": " ".join(state.label for state in states),
        "a": "".join(str(state.a) for state in states),
        "b": "".join(str(state.b) for state in states),
    }


def analyze_model(
    initial: set[int] | frozenset[int] | tuple[int, ...],
    *,
    p: int,
    horizon: int,
    motif_radius: int = 3,
) -> dict[str, Any]:
    """Analyze defects through 2H, including whether this exact x extends."""

    if motif_radius < 0:
        raise ValueError("motif radius must be nonnegative")
    comparison_horizon = max(1, 2 * horizon)
    products = list(product_rows(initial, p, comparison_horizon))
    trace = trace_reference(initial, comparison_horizon + p)
    first_disagreement = next(
        (s for s in range(comparison_horizon + 1) if trace[s] != trace[s + p]), None
    )
    frontiers: list[dict[str, Any]] = []
    motifs: list[dict[str, Any]] = []
    for time, row in enumerate(products):
        defects = defect_positions(row)
        left = defects[0] if defects else None
        right = defects[-1] if defects else None
        frontiers.append(
            {
                "time": time,
                "leftmost": left,
                "rightmost": right,
                "defect_count": len(defects),
                "centre_state": row.get(0, ProductState.AGREE_00).label,
            }
        )
        if left is not None:
            motifs.append(
                {
                    "time": time,
                    "side": "left",
                    "coordinate": left,
                    **motif_at(row, left, radius=motif_radius),
                }
            )
            motifs.append(
                {
                    "time": time,
                    "side": "right",
                    "coordinate": right,
                    **motif_at(row, right, radius=motif_radius),
                }
            )
    unique_motifs = sorted({(item["side"], item["product"]) for item in motifs})
    extends_doubled = all(trace[s] == trace[s + p] for s in range(2 * horizon + 1))
    return {
        "analysis_comparison_horizon": comparison_horizon,
        "first_centre_disagreement": first_disagreement,
        "first_centre_disagreement_search_limit": comparison_horizon,
        "extends_to_doubled_horizon": extends_doubled,
        "defect_frontiers": frontiers,
        "boundary_motifs": motifs,
        "unique_boundary_motifs": [
            {"side": side, "product": product} for side, product in unique_motifs
        ],
    }
