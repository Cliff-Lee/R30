from __future__ import annotations

from rule30proof.dimacs import build_bounded_cnf
from rule30proof.pilot import analyze_pilot_model, exact_cnf_size


def test_exact_pilot_cnf_counts_match_builder() -> None:
    for p in (1, 3, 7):
        for width in (1, 2, 5):
            for horizon in (0, 4, 16):
                cnf = build_bounded_cnf(p, width, horizon)
                assert exact_cnf_size(p, width, horizon) == (
                    cnf.variable_count,
                    len(cnf.clauses),
                )


def test_pilot_analysis_crosschecks_extended_rows() -> None:
    analysis = analyze_pilot_model((0,), p=1, horizon=0, motif_radius=2)
    assert analysis["centre_trace_offset_0"][0] == 1
    assert analysis["centre_trace_offset_p"][0] == 1
    assert analysis["first_later_centre_disagreement"] == 1
    assert analysis["survives_2H"] is True
    assert analysis["survives_4H"] is True
    assert analysis["extended_rows_cross_checked"] == analysis["analysis_limit"] + 2
