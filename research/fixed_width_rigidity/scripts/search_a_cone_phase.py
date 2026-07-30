#!/usr/bin/env python3
"""Hostile targeted search for A-cone/phase collisions beyond the core grid."""

from __future__ import annotations

import argparse
import json
import platform
import random
import shlex
import sys
import time
from pathlib import Path
from typing import Any, Iterable

import core
import phase1
import verify_a_cone_phase as independent

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_PHASE1 = (
    ROOT / "research" / "fixed_width_rigidity" / "data" / "phase1-results.json"
)
DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "fixed_width_rigidity"
    / "data"
    / "a-cone-phase-hostile-search.json"
)


def canonical_collision(
    path: tuple[int, ...], period: int, width: int
) -> dict[str, Any] | None:
    seen: dict[tuple[Any, int], int] = {}
    for time_index in range(1, len(path)):
        parent, child = path[time_index - 1], path[time_index]
        if abs(child) < abs(parent):
            continue
        label = (
            independent.a_cone(child, time_index, width),
            time_index % period,
        )
        if label in seen:
            return {
                "label": label,
                "first_time": seen[label],
                "second_time": time_index,
                "path": path,
            }
        seen[label] = time_index
    return None


def find_injective_minimum_path(
    starts: tuple[int, ...],
    edges: dict[tuple[int, int], tuple[int, ...]],
    target_time: int,
    period: int,
    width: int,
) -> tuple[int, ...] | None:
    """Return one collision-free minimum path, if one exists."""

    failed: set[tuple[int, int, frozenset[tuple[Any, int]]]] = set()

    def visit(
        time_index: int,
        coordinate: int,
        labels: frozenset[tuple[Any, int]],
        path: tuple[int, ...],
    ) -> tuple[int, ...] | None:
        state = (time_index, coordinate, labels)
        if state in failed:
            return None
        if time_index == target_time:
            return path if coordinate == 0 else None
        for child in edges.get((time_index, coordinate), ()):
            next_time = time_index + 1
            next_labels = labels
            if abs(child) >= abs(coordinate):
                label = (
                    independent.a_cone(child, next_time, width),
                    next_time % period,
                )
                if label in labels:
                    continue
                next_labels = labels | {label}
            result = visit(
                next_time,
                child,
                next_labels,
                path + (child,),
            )
            if result is not None:
                return result
        failed.add(state)
        return None

    for start in starts:
        result = visit(0, start, frozenset(), (start,))
        if result is not None:
            return result
    return None


def analyze_word(
    word: int,
    period: int,
    width: int,
    maximum: int,
) -> dict[str, Any]:
    first_unsat = maximum + 1
    rows, offset = core.packed_rows(
        word, -width, width, first_unsat + period
    )
    trace = [(row >> offset) & 1 for row in rows]
    failure = next(
        (
            time_index
            for time_index in range(first_unsat + 1)
            if trace[time_index] != trace[time_index + period]
        ),
        None,
    )
    if failure is None:
        return {"unresolved": True}
    defect_words = core.disagreement_rows(rows, period)
    layers = [
        frozenset(core.set_bit_positions(defect_words[t], offset))
        for t in range(failure + 1)
    ]
    minimum_charge, starts, edges = independent.minimum_path_edges(
        layers, failure
    )
    any_path = independent.any_minimum_path_collision(
        edges, period, width
    )
    canonical = core.minimum_noninward_path(layers, failure)
    if canonical is None:
        raise AssertionError("first centre defect has no path")
    injective_path = (
        None
        if any_path is None
        else find_injective_minimum_path(
            starts, edges, failure, period, width
        )
    )
    return {
        "unresolved": False,
        "first_failure": failure,
        "minimum_charge": minimum_charge,
        "any_minimum_path_collision": any_path,
        "injective_minimum_path_when_collision_exists": injective_path,
        "all_minimum_paths_collide": (
            any_path is not None and injective_path is None
        ),
        "canonical_collision": canonical_collision(
            canonical.coordinates, period, width
        ),
    }


def scan_words(
    words: Iterable[int],
    period: int,
    width: int,
    maximum: int,
    claim_status: str,
    sample_kind: str,
) -> dict[str, Any]:
    checked = 0
    unresolved = 0
    any_path_collisions = []
    canonical_collisions = []
    all_minimum_paths_collision_obstructions = []
    cases_with_some_colliding_path = 0
    maximum_charge = -1
    for word in words:
        result = analyze_word(word, period, width, maximum)
        checked += 1
        if result["unresolved"]:
            unresolved += 1
            continue
        maximum_charge = max(maximum_charge, result["minimum_charge"])
        if (
            result["any_minimum_path_collision"] is not None
        ):
            cases_with_some_colliding_path += 1
            if len(any_path_collisions) < 10:
                any_path_collisions.append(
                    {
                        "word_integer": word,
                        "word_left_to_right": phase1.bitstring(
                            word, -width, width
                        ),
                        **result["any_minimum_path_collision"],
                        "injective_alternative": result[
                            "injective_minimum_path_when_collision_exists"
                        ],
                    }
                )
        if (
            result["all_minimum_paths_collide"]
            and len(all_minimum_paths_collision_obstructions) < 10
        ):
            all_minimum_paths_collision_obstructions.append(
                {
                    "word_integer": word,
                    "word_left_to_right": phase1.bitstring(
                        word, -width, width
                    ),
                    "first_failure": result["first_failure"],
                    "minimum_charge": result["minimum_charge"],
                }
            )
        if (
            result["canonical_collision"] is not None
            and len(canonical_collisions) < 10
        ):
            canonical_collisions.append(
                {
                    "word_integer": word,
                    "word_left_to_right": phase1.bitstring(
                        word, -width, width
                    ),
                    **result["canonical_collision"],
                }
            )
    return {
        "claim_status": claim_status,
        "sample_kind": sample_kind,
        "p": period,
        "W": width,
        "inherited_M": maximum,
        "words_checked": checked,
        "unresolved": unresolved,
        "maximum_minimum_charge": maximum_charge,
        "any_minimum_path_collision_count_capped": len(any_path_collisions),
        "words_with_some_colliding_minimum_path": cases_with_some_colliding_path,
        "all_minimum_paths_collision_count_capped": len(
            all_minimum_paths_collision_obstructions
        ),
        "canonical_collision_count_capped": len(canonical_collisions),
        "first_any_minimum_path_collisions": any_path_collisions,
        "first_all_minimum_paths_collision_obstructions": (
            all_minimum_paths_collision_obstructions
        ),
        "first_canonical_collisions": canonical_collisions,
    }


def build_payload(args: argparse.Namespace) -> dict[str, Any]:
    _, maxima = phase1.load_table(args.table)
    phase1_payload = json.loads(args.phase1.read_text(encoding="utf-8"))
    generator = random.Random(args.seed)
    started = time.monotonic()
    cases = []

    # A full next-width test for the period whose multiplicity grew most
    # clearly on the original grid.
    cases.append(
        scan_words(
            range(1, 1 << 19),
            period=2,
            width=9,
            maximum=maxima[(2, 9)],
            claim_status="PROVED_BOUNDED",
            sample_kind="all nonzero configurations",
        )
    )

    # Larger periods, still exhaustive at moderate support.
    for width in range(1, 7):
        for period in range(7, 13):
            cases.append(
                scan_words(
                    range(1, 1 << (2 * width + 1)),
                    period,
                    width,
                    maxima[(period, width)],
                    "PROVED_BOUNDED",
                    "all nonzero configurations",
                )
            )

    # Every stored W=9 extremizer for p<=6.
    for period in range(1, 7):
        case = next(
            item
            for item in phase1_payload["symmetric_exhaustive"]["cases"]
            if item["p"] == period and item["W"] == 9
        )
        cases.append(
            scan_words(
                (
                    extremizer["word_integer"]
                    for extremizer in case["extremizers"]
                ),
                period,
                9,
                maxima[(period, 9)],
                "PROVED_BOUNDED",
                "all stored exhaustive extremizers",
            )
        )

    # Reproducible sparse probes at substantially larger W and p.
    for width in (10, 12, 16, 20):
        population = (1 << (2 * width + 1)) - 1
        for period in range(1, 13):
            words = generator.sample(
                range(1, population + 1),
                min(args.samples, population),
            )
            cases.append(
                scan_words(
                    words,
                    period,
                    width,
                    maxima[(period, width)],
                    "OBSERVED_RANDOM_SAMPLE",
                    "uniform sample of nonzero packed rows",
                )
            )
    return {
        "schema_version": 1,
        "claim_status": "PROVED_BOUNDED_AND_OBSERVED",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python_version": platform.python_version(),
        "source_script": str(Path(__file__).relative_to(ROOT)),
        "source_script_sha256": phase1.sha256(Path(__file__)),
        "core_script_sha256": phase1.sha256(Path(core.__file__)),
        "independent_path_script_sha256": phase1.sha256(
            Path(independent.__file__)
        ),
        "command": shlex.join([sys.executable, *sys.argv]),
        "random_seed": args.seed,
        "random_samples_per_case": args.samples,
        "cases": cases,
        "total_word_period_tests": sum(case["words_checked"] for case in cases),
        "total_unresolved": sum(case["unresolved"] for case in cases),
        "cases_with_any_minimum_path_collision": [
            {
                "p": case["p"],
                "W": case["W"],
                "sample_kind": case["sample_kind"],
                "collisions": case["first_any_minimum_path_collisions"],
            }
            for case in cases
            if case["first_any_minimum_path_collisions"]
        ],
        "cases_with_canonical_collision": [
            {
                "p": case["p"],
                "W": case["W"],
                "sample_kind": case["sample_kind"],
                "collisions": case["first_canonical_collisions"],
            }
            for case in cases
            if case["first_canonical_collisions"]
        ],
        "cases_with_no_injective_minimum_path": [
            {
                "p": case["p"],
                "W": case["W"],
                "sample_kind": case["sample_kind"],
                "obstructions": case[
                    "first_all_minimum_paths_collision_obstructions"
                ],
            }
            for case in cases
            if case["first_all_minimum_paths_collision_obstructions"]
        ],
        "elapsed_seconds": time.monotonic() - started,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path, default=phase1.DEFAULT_TABLE)
    parser.add_argument("--phase1", type=Path, default=DEFAULT_PHASE1)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--samples", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=20260730)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    payload = build_payload(args)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    temporary.replace(args.output)
    print(
        json.dumps(
            {
                "output": str(args.output),
                "tests": payload["total_word_period_tests"],
                "unresolved": payload["total_unresolved"],
                "any_min_path_collision_cases": len(
                    payload["cases_with_any_minimum_path_collision"]
                ),
                "canonical_collision_cases": len(
                    payload["cases_with_canonical_collision"]
                ),
                "no_injective_minimum_path_cases": len(
                    payload["cases_with_no_injective_minimum_path"]
                ),
                "elapsed_seconds": payload["elapsed_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
