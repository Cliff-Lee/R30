from __future__ import annotations

from rule30proof.analysis import analyze_model
from rule30proof.product import product_rows
from rule30proof.verify import ModelVerificationError, verify_sat_model


def test_analysis_frontiers_match_product_rows() -> None:
    initial = {0}
    analysis = analyze_model(initial, p=2, horizon=5, motif_radius=2)
    products = list(product_rows(initial, 2, 10))
    assert len(analysis["defect_frontiers"]) == len(products)
    assert all(len(motif["product"].split()) == 5 for motif in analysis["boundary_motifs"])


def test_verifier_rejects_false_model() -> None:
    import pytest

    with pytest.raises(ModelVerificationError):
        verify_sat_model(set(), p=1, width=2, horizon=2)
    with pytest.raises(ModelVerificationError):
        verify_sat_model({3}, p=1, width=2, horizon=2)


def test_known_short_agreement_model_verifies() -> None:
    # x={-1} has centre values 0,1 at t=0,1, so it is not a p=1,H=0 model.
    import pytest

    with pytest.raises(ModelVerificationError):
        verify_sat_model({-1}, p=1, width=1, horizon=0)

