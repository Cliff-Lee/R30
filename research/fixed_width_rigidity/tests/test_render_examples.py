from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research" / "fixed_width_rigidity" / "scripts"))

import render_examples


def test_selected_diagrams_render_with_exact_failure_rows() -> None:
    text = render_examples.build_text(
        ROOT / "research" / "fixed_width_rigidity" / "data" / "phase1-results.json"
    )
    for period, width in render_examples.SELECTIONS:
        assert f"p={period} W={width}" in text
    assert "p=2 W=8 M=12 first_failure=13" in text
    assert "Legend: .=00, #=11, A=10 defect, B=01 defect" in text
