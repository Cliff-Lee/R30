#!/usr/bin/env python3
"""Constraint-consumption and small-ANF analysis for Phase 1."""

from __future__ import annotations

import argparse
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
    ROOT / "research" / "fixed_width_rigidity" / "data" / "constraint-analysis.json"
)


def anf_coefficients(truth_table: list[int]) -> list[int]:
    """Möbius transform a Boolean truth table into ANF coefficients."""

    size = len(truth_table)
    if size == 0 or size & (size - 1):
        raise ValueError("truth-table length must be a positive power of two")
    result = [int(bool(value)) for value in truth_table]
    variables = size.bit_length() - 1
    for bit in range(variables):
        flag = 1 << bit
        for mask in range(size):
            if mask & flag:
                result[mask] ^= result[mask ^ flag]
    return result


def evaluate_anf(coefficients: list[int], assignment: int) -> int:
    """Evaluate ANF coefficients indexed by variable-subset bit masks."""

    if assignment < 0 or assignment >= len(coefficients):
        raise ValueError("assignment outside ANF domain")
    value = 0
    subset = assignment
    while True:
        value ^= coefficients[subset]
        if subset == 0:
            break
        subset = (subset - 1) & assignment
    return value


def coordinates(mask: int, width: int) -> list[int]:
    return [
        bit - width
        for bit in range(2 * width + 1)
        if mask & (1 << bit)
    ]


def truth_data(
    period: int, width: int, maximum: int
) -> tuple[list[int | None], list[list[int]]]:
    """First failures for nonzero rows and defect truth tables for every t."""

    variables = 2 * width + 1
    final_comparison = maximum + 1
    steps = final_comparison + period
    failures: list[int | None] = [None] * (1 << variables)
    defects = [
        [0] * (1 << variables) for _ in range(final_comparison + 1)
    ]
    for word in range(1 << variables):
        trace = core.packed_trace(word, -width, width, steps)
        failure = None
        for comparison_time in range(final_comparison + 1):
            value = trace[comparison_time] ^ trace[comparison_time + period]
            defects[comparison_time][word] = value
            if value and failure is None:
                failure = comparison_time
        failures[word] = failure
    return failures, defects


def survivor_profile(
    failures: list[int | None], width: int, maximum: int, period: int
) -> dict[str, Any]:
    """Counts and backbones after each inclusive equality constraint."""

    full_mask = (1 << (2 * width + 1)) - 1
    records = []
    previous_backbone: set[int] = set()
    survivor_sets: list[frozenset[int]] = []
    for horizon in range(-1, maximum + 2):
        survivors = [
            word
            for word in range(1, len(failures))
            if failures[word] is None or failures[word] > horizon
        ]
        survivor_set = frozenset(survivors)
        survivor_sets.append(survivor_set)
        if survivors:
            bit_and = full_mask
            bit_or = 0
            for word in survivors:
                bit_and &= word
                bit_or |= word
            forced_one = set(coordinates(bit_and, width))
            forced_zero = set(coordinates(full_mask ^ bit_or, width))
        else:
            forced_one = set()
            forced_zero = set()
        backbone = forced_one | forced_zero
        records.append(
            {
                "H": horizon,
                "model_count": len(survivors),
                "constraint_reduces_model_set": (
                    None
                    if horizon == -1
                    else survivor_sets[-1] != survivor_sets[-2]
                ),
                "forced_one_coordinates": sorted(forced_one),
                "forced_zero_coordinates": sorted(forced_zero),
                "backbone_size": len(backbone),
                "new_backbone_coordinates": sorted(backbone - previous_backbone),
            }
        )
        previous_backbone = backbone

    endpoints = [-1]
    block = 1
    while block * period - 1 <= maximum + 1:
        endpoints.append(block * period - 1)
        block += 1
    if endpoints[-1] != maximum + 1:
        endpoints.append(maximum + 1)
    block_records = []
    for previous, endpoint in zip(endpoints, endpoints[1:]):
        previous_set = survivor_sets[previous + 1]
        endpoint_set = survivor_sets[endpoint + 1]
        block_records.append(
            {
                "previous_endpoint": previous,
                "endpoint": endpoint,
                "models_before": len(previous_set),
                "models_after": len(endpoint_set),
                "strictly_reduces": endpoint_set != previous_set,
            }
        )
    plateau = 0
    longest_plateau = 0
    for record in records[1:]:
        if record["constraint_reduces_model_set"]:
            plateau = 0
        else:
            plateau += 1
            longest_plateau = max(longest_plateau, plateau)
    return {
        "records": records,
        "p_block_records": block_records,
        "all_complete_p_blocks_strictly_reduce": all(
            record["strictly_reduces"] for record in block_records
        ),
        "longest_run_of_individually_redundant_constraints": longest_plateau,
    }


def anf_profile(
    defect_tables: list[list[int]], width: int
) -> list[dict[str, Any]]:
    """Compact algebraic-normal-form metrics for each equality defect."""

    result = []
    for comparison_time, truth_table in enumerate(defect_tables):
        coefficients = anf_coefficients(truth_table)
        monomials = [mask for mask, value in enumerate(coefficients) if value]
        degree = max((mask.bit_count() for mask in monomials), default=0)
        top = [mask for mask in monomials if mask.bit_count() == degree]
        common_top = top[0] if top else 0
        for mask in top[1:]:
            common_top &= mask
        variable_union = 0
        for mask in monomials:
            variable_union |= mask
        result.append(
            {
                "t": comparison_time,
                "degree": degree,
                "monomial_count": len(monomials),
                "linear_coordinates": coordinates(
                    sum(1 << bit for bit in range(2 * width + 1) if coefficients[1 << bit]),
                    width,
                ),
                "variables_occurring": coordinates(variable_union, width),
                "variables_in_every_max_degree_monomial": coordinates(
                    common_top, width
                ),
                "lexicographically_largest_max_degree_monomial": (
                    coordinates(max(top), width) if top else []
                ),
            }
        )
    return result


def analyze_case(
    period: int, width: int, maximum: int, anf_max_width: int
) -> dict[str, Any]:
    failures, defects = truth_data(period, width, maximum)
    nonzero_failures = failures[1:]
    histogram = Counter(
        "unresolved" if value is None else str(value)
        for value in nonzero_failures
    )
    profile = survivor_profile(failures, width, maximum, period)
    return {
        "claim_status": "PROVED_BOUNDED",
        "p": period,
        "W": width,
        "M": maximum,
        "nonzero_rows": len(nonzero_failures),
        "first_failure_histogram": dict(histogram),
        "survivors": profile,
        "anf": anf_profile(defects, width) if width <= anf_max_width else None,
    }


def build_payload(args: argparse.Namespace) -> dict[str, Any]:
    _, values = phase1.load_table(args.table)
    started = time.monotonic()
    cases = [
        analyze_case(period, width, values[(period, width)], args.anf_max_width)
        for width in range(1, args.maximum_width + 1)
        for period in range(1, args.maximum_period + 1)
    ]
    failures_of_block_reduction = [
        {
            "p": case["p"],
            "W": case["W"],
            "nonreducing_blocks": [
                block
                for block in case["survivors"]["p_block_records"]
                if not block["strictly_reduces"]
            ],
        }
        for case in cases
        if not case["survivors"]["all_complete_p_blocks_strictly_reduce"]
    ]
    return {
        "schema_version": 1,
        "claim_status": "PROVED_BOUNDED",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python_version": platform.python_version(),
        "source_script": str(Path(__file__).relative_to(ROOT)),
        "source_script_sha256": phase1.sha256(Path(__file__)),
        "core_script_sha256": phase1.sha256(Path(core.__file__)),
        "command": shlex.join([sys.executable, *sys.argv]),
        "domain": {
            "p": [1, args.maximum_period],
            "W": [1, args.maximum_width],
            "ANF_W": [1, min(args.anf_max_width, args.maximum_width)],
            "period_condition": "divides p",
            "horizon": "inclusive",
            "zero_row_excluded_from_model_counts": True,
        },
        "cases": cases,
        "all_p_blocks_strictly_reduce_on_domain": not failures_of_block_reduction,
        "p_block_reduction_failures": failures_of_block_reduction,
        "maximum_redundant_constraint_run": max(
            case["survivors"][
                "longest_run_of_individually_redundant_constraints"
            ]
            for case in cases
        ),
        "elapsed_seconds": time.monotonic() - started,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path, default=phase1.DEFAULT_TABLE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--maximum-period", type=int, default=6)
    parser.add_argument("--maximum-width", type=int, default=8)
    parser.add_argument("--anf-max-width", type=int, default=5)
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
                "cases": len(payload["cases"]),
                "all_p_blocks_strictly_reduce": payload[
                    "all_p_blocks_strictly_reduce_on_domain"
                ],
                "elapsed_seconds": payload["elapsed_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
