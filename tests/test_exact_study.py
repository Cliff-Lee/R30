from __future__ import annotations

from rule30proof.exact_study import candidate_linear_bounds


def test_candidate_bound_constants_are_tight() -> None:
    rows = [
        {"p": 1, "W": 1, "exact_maximum_agreement_horizon": 3, "exact_search_complete": True},
        {"p": 1, "W": 2, "exact_maximum_agreement_horizon": 6, "exact_search_complete": True},
        {"p": 2, "W": 1, "exact_maximum_agreement_horizon": 4, "exact_search_complete": True},
    ]
    bounds = candidate_linear_bounds(rows)
    assert bounds["uniform"]["2"]["c"] == 2
    assert [2, 1] in bounds["uniform"]["2"]["tight_pairs"]
