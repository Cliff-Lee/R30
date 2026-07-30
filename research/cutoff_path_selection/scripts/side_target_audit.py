#!/usr/bin/env python3
"""Compare closest-left and closest-right cutoff target selectors."""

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
    / "side-target-p2-w9.json"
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


def closest_side_targets(
    layer: Iterable[int],
) -> tuple[int | None, int | None]:
    current = tuple(layer)
    left = max((i for i in current if i < 0), default=None)
    right = min((i for i in current if i > 0), default=None)
    if left is None and right is None:
        raise AssertionError("nonempty off-centre defect layer is empty")
    return left, right


def target_result(
    layers: Sequence[Iterable[int]],
    period: int,
    width: int,
    target: int,
) -> dict[str, Any]:
    minimum, starts, edges = inherited.minimum_path_dag(layers, target)
    path = optimal.path_with_multiplicity_bound(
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
        "injective_path": path,
        "injective_minimum_path": minimum_path,
        "some_minimum_path_collides": scope.some_path_collides(
            layers, period, width, starts, edges, target
        ),
    }


def analyze_layers(
    layers: Sequence[Iterable[int]], period: int, width: int
) -> dict[str, Any]:
    left, right = closest_side_targets(layers[-1])
    left_result = (
        None
        if left is None
        else target_result(layers, period, width, left)
    )
    right_result = (
        None
        if right is None
        else target_result(layers, period, width, right)
    )
    return {
        "left": left_result,
        "right": right_result,
        "left_preferred": (
            left_result if left_result is not None else right_result
        ),
        "right_preferred": (
            right_result if right_result is not None else left_result
        ),
    }


def make_witness(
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
        "left": result["left"],
        "right": result["right"],
    }
    payload["witness_sha256"] = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode()
    ).hexdigest()
    return payload


def run(period: int, width: int, witness_cap: int) -> dict[str, Any]:
    maxima = optimal.load_maxima(optimal.DEFAULT_TABLE)
    maximum = optimal.maximum_for(maxima, period, width)
    counts = Counter()
    first = {
        "left_preferred_injective_failure": [],
        "left_preferred_minimum_injective_failure": [],
        "available_left_injective_failure": [],
        "available_right_injective_failure": [],
        "both_sides_injective_failure": [],
        "left_some_minimum_path_collides": [],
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
            left_good = (
                result["left"] is not None
                and result["left"]["injective_path"] is not None
            )
            right_good = (
                result["right"] is not None
                and result["right"]["injective_path"] is not None
            )
            left_preferred_good = (
                result["left_preferred"]["injective_path"] is not None
            )
            flags = {
                "left_preferred_injective_failure": (
                    not left_preferred_good
                ),
                "left_preferred_minimum_injective_failure": (
                    result["left_preferred"]["injective_minimum_path"] is None
                ),
                "available_left_injective_failure": (
                    result["left"] is not None and not left_good
                ),
                "available_right_injective_failure": (
                    result["right"] is not None and not right_good
                ),
                "both_sides_injective_failure": (
                    result["left"] is not None
                    and result["right"] is not None
                    and not left_good
                    and not right_good
                ),
                "left_some_minimum_path_collides": (
                    result["left"] is not None
                    and result["left"]["some_minimum_path_collides"]
                ),
            }
            for name, flag in flags.items():
                if not flag:
                    continue
                counts[name] += 1
                if len(first[name]) < witness_cap:
                    first[name].append(
                        make_witness(
                            word, width, period, horizon, result
                        )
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
            "left_target": "greatest negative cutoff defect",
            "right_target": "least positive cutoff defect",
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
