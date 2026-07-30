#!/usr/bin/env python3
"""Audit whether target-sign freedom resolves nearest-target obstructions."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import shlex
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
INHERITED = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(INHERITED))

import finite_horizon_paths as inherited
import minimum_scope_audit as scope
import optimal_multiplicity as optimal

DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "cutoff_path_selection"
    / "data"
    / "tie-target-p2-w9.json"
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def source_commit() -> str:
    return subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def nearest_radius_targets(layer: Iterable[int]) -> tuple[int, ...]:
    current = tuple(layer)
    if not current:
        raise ValueError("target layer is empty")
    radius = min(map(abs, current))
    return tuple(sorted(i for i in current if abs(i) == radius))


def target_paths(
    layers: Sequence[Iterable[int]],
    period: int,
    width: int,
    target: int,
) -> dict[str, Any]:
    minimum, starts, edges = inherited.minimum_path_dag(layers, target)
    unrestricted = optimal.path_with_multiplicity_bound(
        layers, period, width, 1, targets=(target,)
    )
    minimum_path = optimal.path_with_multiplicity_bound(
        layers,
        period,
        width,
        1,
        targets=(target,),
        starts=starts,
        allowed_edges=edges,
    )
    return {
        "target": target,
        "minimum_charge": minimum,
        "injective_path": unrestricted,
        "injective_minimum_path": minimum_path,
    }


def analyze_layers(
    layers: Sequence[Iterable[int]], period: int, width: int
) -> dict[str, Any]:
    targets = nearest_radius_targets(layers[-1])
    nearest_radius = abs(targets[0])
    ordered_targets = tuple(
        sorted(layers[-1], key=lambda coordinate: (abs(coordinate), coordinate))
    )
    cached: dict[int, dict[str, Any]] = {}
    least_injective_radius: int | None = None
    least_minimum_injective_radius: int | None = None
    for target in ordered_targets:
        result = target_paths(layers, period, width, target)
        cached[target] = result
        if (
            least_injective_radius is None
            and result["injective_path"] is not None
        ):
            least_injective_radius = abs(target)
        if (
            least_minimum_injective_radius is None
            and result["injective_minimum_path"] is not None
        ):
            least_minimum_injective_radius = abs(target)
        if (
            least_injective_radius is not None
            and least_minimum_injective_radius is not None
            and abs(target) > max(
                least_injective_radius, least_minimum_injective_radius
            )
        ):
            break
    results = tuple(cached[target] for target in targets)
    return {
        "targets": targets,
        "target_results": results,
        "some_nearest_target_injective": any(
            result["injective_path"] is not None for result in results
        ),
        "some_nearest_target_minimum_injective": any(
            result["injective_minimum_path"] is not None
            for result in results
        ),
        "positive_preference_injective": next(
            (
                result["injective_path"] is not None
                for result in results
                if result["target"] == max(targets)
            ),
            False,
        ),
        "least_injective_target_radius": least_injective_radius,
        "least_minimum_injective_target_radius": (
            least_minimum_injective_radius
        ),
        "injective_radius_overhead": (
            None
            if least_injective_radius is None
            else least_injective_radius - nearest_radius
        ),
        "minimum_injective_radius_overhead": (
            None
            if least_minimum_injective_radius is None
            else least_minimum_injective_radius - nearest_radius
        ),
        "searched_target_results": tuple(cached.values()),
    }


def witness(
    word: int,
    width: int,
    period: int,
    horizon: int,
    result: dict[str, Any],
) -> dict[str, Any]:
    initial = optimal.literal.decode(word, width)
    payload = {
        "word_integer": word,
        "word_left_to_right": "".join(
            "1" if coordinate in initial else "0"
            for coordinate in range(-width, width + 1)
        ),
        "ones": sorted(initial),
        "p": period,
        "W": width,
        "H": horizon,
        "targets": result["targets"],
        "target_results": result["target_results"],
        "injective_radius_overhead": result["injective_radius_overhead"],
        "minimum_injective_radius_overhead": result[
            "minimum_injective_radius_overhead"
        ],
        "searched_target_results": result["searched_target_results"],
    }
    payload["witness_sha256"] = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode()
    ).hexdigest()
    return payload


def run(period: int, width: int, witness_cap: int) -> dict[str, Any]:
    maxima = optimal.load_maxima(optimal.DEFAULT_TABLE)
    maximum = optimal.maximum_for(maxima, period, width)
    counts = Counter()
    first: dict[str, list[dict[str, Any]]] = {
        "positive_preference_failure": [],
        "positive_failure_rescued_by_tie": [],
        "all_nearest_target_failure": [],
        "all_nearest_minimum_failure": [],
    }
    started = time.perf_counter()
    for word in range(1, 1 << (2 * width + 1)):
        counts["configuration_periods"] += 1
        _trace, defects, _failure = optimal.packed_instance(
            word, width, period, maximum
        )
        for horizon in range(len(defects)):
            counts["admissible_instances"] += 1
            result = analyze_layers(
                defects[: horizon + 1], period, width
            )
            for metric in (
                "injective_radius_overhead",
                "minimum_injective_radius_overhead",
            ):
                value = result[metric]
                counts[f"{metric}_{value}"] += 1
            flags = {
                "positive_preference_failure": (
                    not result["positive_preference_injective"]
                ),
                "positive_failure_rescued_by_tie": (
                    not result["positive_preference_injective"]
                    and result["some_nearest_target_injective"]
                ),
                "all_nearest_target_failure": (
                    not result["some_nearest_target_injective"]
                ),
                "all_nearest_minimum_failure": (
                    not result["some_nearest_target_minimum_injective"]
                ),
            }
            for name, flag in flags.items():
                if not flag:
                    continue
                counts[name] += 1
                if len(first[name]) < witness_cap:
                    first[name].append(
                        witness(word, width, period, horizon, result)
                    )
    hashes = [
        item["witness_sha256"]
        for values in first.values()
        for item in values
    ]
    return {
        "claim_status": "PROVED_BOUNDED",
        "parameter_range": {
            "p_values": [period],
            "W_values": [width],
            "H": (
                "every admissible inclusive cutoff through the inherited "
                "exact maximum"
            ),
        },
        "counts": dict(counts),
        "first_witnesses": first,
        "witness_hashes": hashes,
        "elapsed_seconds": time.perf_counter() - started,
    }


def build_payload(
    period: int,
    width: int,
    witness_cap: int,
    command: Sequence[str],
) -> dict[str, Any]:
    script = Path(__file__).resolve()
    result = run(period, width, witness_cap)
    return {
        "schema_version": 1,
        "claim_status": "PROVED_BOUNDED",
        "source_commit": source_commit(),
        "source_script": str(script.relative_to(ROOT)),
        "source_script_sha256": sha256_file(script),
        "input_table": str(optimal.DEFAULT_TABLE.relative_to(ROOT)),
        "input_table_sha256": sha256_file(optimal.DEFAULT_TABLE),
        "python_version": platform.python_version(),
        "command": shlex.join(command),
        "conventions": {
            "nearest_radius_targets": (
                "all cutoff defects with globally minimum absolute coordinate"
            ),
            "positive_preference": (
                "the positive target when the minimum radius is tied"
            ),
            "injective": "charged A-cone/phase colours are pairwise distinct",
        },
        "result": result,
        "result_counts": result["counts"],
        "witness_hashes": result["witness_hashes"],
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--period", type=int, default=2)
    parser.add_argument("--width", type=int, default=9)
    parser.add_argument("--witness-cap", type=int, default=5)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)
    command = [
        sys.executable,
        str(Path(__file__).resolve()),
        "--period",
        str(args.period),
        "--width",
        str(args.width),
        "--witness-cap",
        str(args.witness_cap),
    ]
    if args.output != DEFAULT_OUTPUT:
        command.extend(("--output", str(args.output)))
    payload = build_payload(
        args.period, args.width, args.witness_cap, command
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "output": str(args.output),
                "result_counts": payload["result_counts"],
                "elapsed_seconds": payload["result"]["elapsed_seconds"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
