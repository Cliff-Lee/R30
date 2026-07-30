from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import phase1


def test_table_structure_and_statistics() -> None:
    result = phase1.validate_table_structure(
        ROOT / "results" / "exact_transitions.csv",
        ROOT / "results" / "certificate_manifest.csv",
    )
    assert result["table_rows"] == 240
    assert result["manifest_rows"] == 240
    assert result["missing_table_keys"] == []
    assert result["all_first_unsat_equal_max_plus_one"]
    assert result["all_manifest_horizons_match_table"]
    with (ROOT / "results" / "exact_transitions.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        rows = list(csv.DictReader(handle))
    values = {
        (int(row["p"]), int(row["W"])): int(
            row["exact_maximum_agreement_horizon"]
        )
        for row in rows
    }
    statistics = phase1.table_statistics(values)
    assert statistics["1"]["tight_c_for_2W_plus_c"] == -1
    assert statistics["5"]["twoW_plus_3_attainments"] == [1]


def test_exhaustive_small_symmetric_matches_inherited() -> None:
    _, values = phase1.load_table(ROOT / "results" / "exact_transitions.csv")
    result = phase1.enumerate_symmetric(
        values, periods=(1, 2, 3), maximum_width=3, causal_width=3
    )
    assert result["all_cases_match_inherited"]
    assert all(case["unresolved_at_bound"] == 0 for case in result["cases"])
    assert all(
        period["violations_cost_gt_W"] == 0
        for period in result["causal_path_test"].values()
    )


def test_asymmetric_exhaustive_is_uncensored_on_tiny_intervals() -> None:
    cases = phase1.enumerate_interval(-2, 1, periods=(1, 2, 3), cap=20)
    assert all(case["unresolved_at_cap"] == 0 for case in cases)
    assert all(case["claim_status"] == "PROVED_BOUNDED" for case in cases)


def test_extremizer_description_replays_failure() -> None:
    # Singleton at -1 has p=2 trace prefix 01010100 and first failure t=5
    # under the inclusive comparison convention M=4.
    detail = phase1.describe_extremizer(1, -1, -1, 2, 4)
    assert detail["ones"] == [-1]
    assert detail["first_failure_time"] == 5
    assert detail["minimum_noninward_path"] is not None

