#!/usr/bin/env python3
"""Local transition catalogue and global defect-path falsification tests."""

from __future__ import annotations

import argparse
import itertools
import json
import platform
import shlex
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Any

import core
import phase1

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT = (
    ROOT / "research" / "fixed_width_rigidity" / "data" / "defect-analysis.json"
)


def state_label(state: int) -> str:
    return f"{(state >> 1) & 1}{state & 1}"


def state_is_defect(state: int) -> bool:
    return state in (1, 2)


def product_output(triple: tuple[int, int, int]) -> int:
    return (
        core.rule30(*(state >> 1 for state in triple)) << 1
    ) | core.rule30(*(state & 1 for state in triple))


def local_transition_catalogue() -> dict[str, Any]:
    records = []
    for triple in itertools.product(range(4), repeat=3):
        output = product_output(triple)
        defect_parents = tuple(
            index - 1 for index, state in enumerate(triple) if state_is_defect(state)
        )
        records.append(
            {
                "input": tuple(map(state_label, triple)),
                "output": state_label(output),
                "output_is_defect": state_is_defect(output),
                "defect_parent_offsets": defect_parents,
            }
        )
    defect_outputs = [record for record in records if record["output_is_defect"]]
    positive_charge = [
        record for record in defect_outputs if 1 not in record["defect_parent_offsets"]
    ]
    negative_charge = [
        record for record in defect_outputs if -1 not in record["defect_parent_offsets"]
    ]
    return {
        "all_64_transitions": records,
        "defect_output_count": len(defect_outputs),
        "defect_output_without_any_defect_parent": sum(
            not record["defect_parent_offsets"] for record in defect_outputs
        ),
        "positive_side_forced_charge_count": len(positive_charge),
        "negative_side_forced_charge_count": len(negative_charge),
        "positive_side_forced_charge_transitions": positive_charge,
        "negative_side_forced_charge_transitions": negative_charge,
    }


def minimum_path_charge_diversity(
    layers: list[frozenset[int]], target_time: int
) -> dict[str, Any]:
    """Enumerate small path states to maximize distinct charged locations.

    This routine is used only on a short recorded counterexample.  A charged
    location is ``abs(parent)`` for a non-inward edge.
    """

    states: set[tuple[int, int, int, tuple[int, ...]]] = {
        (coordinate, 0, 0, (coordinate,)) for coordinate in layers[0]
    }
    for time_index in range(1, target_time + 1):
        next_states: set[tuple[int, int, int, tuple[int, ...]]] = set()
        for parent, cost, charged_mask, path in states:
            for child in (parent - 1, parent, parent + 1):
                if child not in layers[time_index]:
                    continue
                charged = abs(child) >= abs(parent)
                mask = charged_mask | ((1 << abs(parent)) if charged else 0)
                next_states.add(
                    (child, cost + int(charged), mask, path + (child,))
                )
        states = next_states
    targets = [state for state in states if state[0] == 0]
    if not targets:
        raise ValueError("target is unreachable")
    minimum_cost = min(state[1] for state in targets)
    minimum_paths = [state for state in targets if state[1] == minimum_cost]
    best = max(minimum_paths, key=lambda state: state[2].bit_count())
    return {
        "minimum_cost": minimum_cost,
        "minimum_path_count_after_state_deduplication": len(minimum_paths),
        "maximum_distinct_charged_absolute_locations": best[2].bit_count(),
        "best_path": best[3],
        "charged_absolute_locations": [
            bit for bit in range(best[2].bit_length()) if best[2] & (1 << bit)
        ],
    }


def exhaustive_global_tests(
    values: dict[tuple[int, int], int],
    maximum_period: int,
    maximum_width: int,
) -> dict[str, Any]:
    started = time.monotonic()
    records = []
    smallest_weight_counterexample = None
    smallest_initial_path_radius_counterexample = None
    for width in range(1, maximum_width + 1):
        periods = range(1, maximum_period + 1)
        steps = max(values[(period, width)] + 1 + period for period in periods)
        per_case = {
            period: {
                "rows_checked": 0,
                "no_path": 0,
                "cost_gt_W": 0,
                "cost_gt_actual_radius": 0,
                "cost_gt_weight": 0,
                "cost_gt_abs_initial_path_coordinate": 0,
                "maximum_cost": -1,
                "maximum_cost_minus_W": -10**9,
                "maximum_cost_minus_actual_radius": -10**9,
                "maximum_cost_minus_weight": -10**9,
                "cost_histogram": Counter(),
                "argmax_cost": None,
            }
            for period in periods
        }
        for word in range(1, 1 << (2 * width + 1)):
            rows, offset = core.packed_rows(word, -width, width, steps)
            trace = [(row >> offset) & 1 for row in rows]
            initial = core.word_to_sparse(word, -width, width)
            radius = max(abs(coordinate) for coordinate in initial)
            weight = word.bit_count()
            for period in periods:
                failure = next(
                    t
                    for t in range(values[(period, width)] + 2)
                    if trace[t] != trace[t + period]
                )
                path = phase1.path_for_rows(rows, offset, period, failure)
                record = per_case[period]
                record["rows_checked"] += 1
                if path is None:
                    record["no_path"] += 1
                    continue
                cost = path.noninward_steps
                record["cost_histogram"][str(cost)] += 1
                record["maximum_cost_minus_W"] = max(
                    record["maximum_cost_minus_W"], cost - width
                )
                record["maximum_cost_minus_actual_radius"] = max(
                    record["maximum_cost_minus_actual_radius"], cost - radius
                )
                record["maximum_cost_minus_weight"] = max(
                    record["maximum_cost_minus_weight"], cost - weight
                )
                if cost > width:
                    record["cost_gt_W"] += 1
                if cost > radius:
                    record["cost_gt_actual_radius"] += 1
                if cost > weight:
                    record["cost_gt_weight"] += 1
                    candidate = {
                        "p": period,
                        "W": width,
                        "word_integer": word,
                        "word_left_to_right": phase1.bitstring(word, -width, width),
                        "ones": sorted(initial),
                        "weight": weight,
                        "actual_radius": radius,
                        "first_failure": failure,
                        "minimum_cost": cost,
                        "path": path.coordinates,
                    }
                    if smallest_weight_counterexample is None:
                        smallest_weight_counterexample = candidate
                if cost > abs(path.initial_coordinate):
                    record["cost_gt_abs_initial_path_coordinate"] += 1
                    if smallest_initial_path_radius_counterexample is None:
                        smallest_initial_path_radius_counterexample = {
                            "p": period,
                            "W": width,
                            "word_integer": word,
                            "ones": sorted(initial),
                            "first_failure": failure,
                            "minimum_cost": cost,
                            "path": path.coordinates,
                        }
                if cost > record["maximum_cost"]:
                    record["maximum_cost"] = cost
                    record["argmax_cost"] = {
                        "word_integer": word,
                        "word_left_to_right": phase1.bitstring(
                            word, -width, width
                        ),
                        "ones": sorted(initial),
                        "weight": weight,
                        "actual_radius": radius,
                        "first_failure": failure,
                        "path": path.coordinates,
                    }
        for period, record in per_case.items():
            records.append(
                {
                    "claim_status": "PROVED_BOUNDED",
                    "p": period,
                    "W": width,
                    **record,
                    "cost_histogram": dict(record["cost_histogram"]),
                }
            )
    # This exact example is the smallest observed obstruction to charging each
    # minimum-path cost step to a distinct absolute path coordinate.
    example = {"p": 4, "W": 5, "word_integer": 527, "first_failure": 9}
    rows, offset = core.packed_rows(
        example["word_integer"],
        -example["W"],
        example["W"],
        example["first_failure"] + example["p"],
    )
    defects = core.disagreement_rows(rows, example["p"])
    layers = [
        frozenset(core.set_bit_positions(defects[t], offset))
        for t in range(example["first_failure"] + 1)
    ]
    example.update(
        minimum_path_charge_diversity(layers, example["first_failure"])
    )
    return {
        "claim_status": "PROVED_BOUNDED",
        "domain": {
            "p": [1, maximum_period],
            "W": [1, maximum_width],
        },
        "records": records,
        "all_paths_exist": all(record["no_path"] == 0 for record in records),
        "actual_radius_bound_violations": sum(
            record["cost_gt_actual_radius"] for record in records
        ),
        "W_bound_violations": sum(record["cost_gt_W"] for record in records),
        "weight_bound_violations": sum(
            record["cost_gt_weight"] for record in records
        ),
        "smallest_weight_bound_counterexample": smallest_weight_counterexample,
        "smallest_initial_path_radius_counterexample": (
            smallest_initial_path_radius_counterexample
        ),
        "distinct_spatial_charge_counterexample": example,
        "elapsed_seconds": time.monotonic() - started,
    }


def build_payload(args: argparse.Namespace) -> dict[str, Any]:
    _, values = phase1.load_table(args.table)
    return {
        "schema_version": 1,
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python_version": platform.python_version(),
        "source_script": str(Path(__file__).relative_to(ROOT)),
        "source_script_sha256": phase1.sha256(Path(__file__)),
        "core_script_sha256": phase1.sha256(Path(core.__file__)),
        "command": shlex.join([sys.executable, *sys.argv]),
        "local_transitions": local_transition_catalogue(),
        "global_tests": exhaustive_global_tests(
            values, args.maximum_period, args.maximum_width
        ),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path, default=phase1.DEFAULT_TABLE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--maximum-period", type=int, default=6)
    parser.add_argument("--maximum-width", type=int, default=8)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    payload = build_payload(args)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    temporary.replace(args.output)
    tests = payload["global_tests"]
    print(
        json.dumps(
            {
                "output": str(args.output),
                "W_bound_violations": tests["W_bound_violations"],
                "actual_radius_bound_violations": tests[
                    "actual_radius_bound_violations"
                ],
                "weight_bound_violations": tests["weight_bound_violations"],
                "elapsed_seconds": tests["elapsed_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
