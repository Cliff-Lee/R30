from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
INHERITED = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(INHERITED))

import audit_inherited as literal
import left_frontier as frontier


def test_local_truth_tables() -> None:
    audit = frontier.local_audit()
    assert audit["left_permutive_front_truth_table_cases"] == 8
    assert audit["minus_one_gate_truth_table_cases"] == 4
    assert audit["right_front_symmetric_statement"] == "REFUTED"


def test_frontier_flight_and_gate_on_small_real_orbits() -> None:
    flights = 0
    gates = 0
    for width in range(0, 3):
        for period in range(1, 4):
            for word in range(1, 1 << (2 * width + 1)):
                initial = literal.decode(word, width)
                rows = literal.evolution(initial, 8 + period)
                defects = [
                    rows[time_index] ^ rows[time_index + period]
                    for time_index in range(9)
                ]
                flights += frontier.verify_frontier_flights(defects)
                gates += frontier.verify_gates(rows, defects)
    assert flights > 0
    assert gates > 0


def test_hostile_orbit_has_sawtooth_frontier_flights() -> None:
    initial = {-9, -7, -5, -3, -2, 1, 2, 3, 6}
    period = 2
    rows = literal.evolution(initial, 14)
    defects = [
        rows[time_index] ^ rows[time_index + period]
        for time_index in range(13)
    ]
    assert frontier.verify_frontier_flights(defects) == 9
    assert frontier.verify_gates(rows, defects) >= 1
