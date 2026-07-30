from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_final_closure" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import verify_artifacts


def test_all_stored_json_artifacts() -> None:
    result = verify_artifacts.verify_all()
    assert result["claim_status"] == "PROVED_BOUNDED"
    assert result["verified_artifacts"] == 3
