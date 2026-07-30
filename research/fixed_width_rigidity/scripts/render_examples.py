#!/usr/bin/env python3
"""Render selected maximal product/disagreement trajectories as plain text."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import core

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_INPUT = (
    ROOT / "research" / "fixed_width_rigidity" / "data" / "phase1-results.json"
)
DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "fixed_width_rigidity"
    / "data"
    / "selected-defect-diagrams.txt"
)
SELECTIONS = ((2, 8), (3, 8), (4, 5), (5, 1), (6, 8))


def product_character(a: int, b: int) -> str:
    return {(0, 0): ".", (1, 1): "#", (1, 0): "A", (0, 1): "B"}[(a, b)]


def render_case(case: dict[str, object]) -> str:
    period = int(case["p"])
    width = int(case["W"])
    maximum = int(case["computed_M"])
    extremizer = case["extremizers"][0]  # type: ignore[index]
    word = int(extremizer["word_integer"])  # type: ignore[index]
    failure = maximum + 1
    rows, offset = core.packed_rows(word, -width, width, failure + period)
    path = extremizer["minimum_noninward_path"]["coordinates"]  # type: ignore[index]
    window = max(width + 2, max(abs(coordinate) for coordinate in path) + 2)
    trace = "".join(str((row >> offset) & 1) for row in rows)
    lines = [
        f"p={period} W={width} M={maximum} first_failure={failure}",
        f"initial={extremizer['word_left_to_right']}",  # type: ignore[index]
        f"ones={extremizer['ones']}",  # type: ignore[index]
        f"centre_trace_0..{failure + period}={trace}",
        f"minimum_noninward_path={path}",
        f"window=[{-window},{window}]",
    ]
    for time_index in range(failure + 1):
        characters = []
        for coordinate in range(-window, window + 1):
            bit = offset + coordinate
            a = (rows[time_index] >> bit) & 1
            b = (rows[time_index + period] >> bit) & 1
            character = product_character(a, b)
            if coordinate == path[time_index]:
                character = character.lower() if character in "AB" else "@"
            characters.append(character)
        lines.append(
            f"{time_index:>3} {''.join(characters)} path={path[time_index]:>3}"
        )
    return "\n".join(lines)


def build_text(input_path: Path) -> str:
    payload = json.loads(input_path.read_text(encoding="utf-8"))
    cases = payload["symmetric_exhaustive"]["cases"]
    rendered = [
        "Selected fixed-width product diagrams",
        "Legend: .=00, #=11, A=10 defect, B=01 defect; lowercase marks the path.",
        "@ marks a selected path cell if its product state agrees (not expected).",
        "Initial words are printed from coordinate -W to W.",
        "",
    ]
    for period, width in SELECTIONS:
        case = next(
            candidate
            for candidate in cases
            if candidate["p"] == period and candidate["W"] == width
        )
        rendered.extend([render_case(case), ""])
    return "\n".join(rendered)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary.write_text(build_text(args.input), encoding="utf-8")
    temporary.replace(args.output)
    print(args.output)


if __name__ == "__main__":
    main()
