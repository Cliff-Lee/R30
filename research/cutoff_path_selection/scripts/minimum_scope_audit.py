#!/usr/bin/env python3
"""Compare unrestricted and nearest-target minimum-charge path selection.

This is a discriminating scope audit, not an expansion of the M(p,W) grid.
It asks whether a collision-free real path disappears when paths are
restricted to minimum charge and to the nearest cutoff defect.
"""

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
CAMPAIGN_SCRIPTS = ROOT / "research" / "cutoff_path_selection" / "scripts"
INHERITED_SCRIPTS = ROOT / "research" / "fixed_width_rigidity" / "scripts"
sys.path.insert(0, str(CAMPAIGN_SCRIPTS))
sys.path.insert(0, str(INHERITED_SCRIPTS))

import finite_horizon_paths as inherited
import optimal_multiplicity as optimal

DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "cutoff_path_selection"
    / "data"
    / "minimum-scope-audit.json"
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


def some_path_collides(
    layers: Sequence[Iterable[int]],
    period: int,
    width: int,
    starts: Iterable[int],
    allowed_edges: dict[tuple[int, int], tuple[int, ...]],
    target: int,
) -> bool:
    """Exact existence of a path with at least one repeated charged colour."""

    frozen = [frozenset(layer) for layer in layers]
    states: dict[int, set[frozenset[optimal.Colour]]] = {
        coordinate: {frozenset()}
        for coordinate in starts
        if coordinate in frozen[0]
    }
    collision_reachable: set[int] = set()
    for time_index in range(1, len(frozen)):
        next_states: dict[int, set[frozenset[optimal.Colour]]] = {}
        next_collision: set[int] = set()
        for parent, used_sets in states.items():
            for child in allowed_edges.get((time_index - 1, parent), ()):
                charged = int(abs(child) >= abs(parent))
                path_colour = (
                    optimal.colour(child, time_index, period, width)
                    if charged
                    else None
                )
                bucket = next_states.setdefault(child, set())
                for used in used_sets:
                    if path_colour is not None and path_colour in used:
                        next_collision.add(child)
                    bucket.add(
                        used
                        if path_colour is None
                        else used | {path_colour}
                    )
                if parent in collision_reachable:
                    next_collision.add(child)
        states = next_states
        collision_reachable = next_collision
    return target in collision_reachable


def analyze_layers(
    layers: Sequence[Iterable[int]], period: int, width: int
) -> dict[str, Any]:
    target = inherited.nearest_defect(layers[-1])
    minimum, starts, edges = inherited.minimum_path_dag(layers, target)
    minimum_injective = optimal.path_with_multiplicity_bound(
        layers,
        period,
        width,
        1,
        targets=(target,),
        starts=starts,
        allowed_edges=edges,
    )
    target_injective = optimal.path_with_multiplicity_bound(
        layers, period, width, 1, targets=(target,)
    )
    unrestricted_injective = optimal.path_with_multiplicity_bound(
        layers, period, width, 1
    )
    canonical = inherited.minimum_charge_path(layers, target)
    if canonical is None:
        raise AssertionError("nearest target is unreachable")
    canonical_multiplicity = inherited.maximum_multiplicity(
        inherited.charged_labels(canonical.coordinates, period, width)
    )
    return {
        "target": target,
        "minimum_charge": minimum,
        "minimum_injective": minimum_injective,
        "target_injective": target_injective,
        "unrestricted_injective": unrestricted_injective,
        "some_minimum_path_collides": some_path_collides(
            layers, period, width, starts, edges, target
        ),
        "canonical_multiplicity": canonical_multiplicity,
        "canonical_path": canonical.coordinates,
    }


def word_payload(
    word: int,
    width: int,
    period: int,
    horizon: int,
    result: dict[str, Any],
) -> dict[str, Any]:
    initial = optimal.literal.decode(word, width)
    text = "".join(
        "1" if coordinate in initial else "0"
        for coordinate in range(-width, width + 1)
    )
    payload = {
        "word_integer": word,
        "word_left_to_right": text,
        "ones": sorted(initial),
        "p": period,
        "W": width,
        "H": horizon,
        "target": result["target"],
        "minimum_charge": result["minimum_charge"],
        "canonical_multiplicity": result["canonical_multiplicity"],
        "canonical_path": result["canonical_path"],
        "minimum_injective_path": result["minimum_injective"],
        "target_injective_path": result["target_injective"],
        "unrestricted_injective_path": result["unrestricted_injective"],
    }
    payload["witness_sha256"] = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode()
    ).hexdigest()
    return payload


def run_audit(
    periods: Sequence[int], widths: Sequence[int], witness_cap: int
) -> dict[str, Any]:
    maxima = optimal.load_maxima(optimal.DEFAULT_TABLE)
    counts = Counter()
    first: dict[str, list[dict[str, Any]]] = {
        "some_minimum_path_collides": [],
        "canonical_collides_but_minimum_injective": [],
        "minimum_injective_failure": [],
        "minimum_failure_but_target_injective": [],
        "target_failure_but_unrestricted_injective": [],
        "unrestricted_injective_failure": [],
    }
    by_period: dict[int, Counter[str]] = {
        period: Counter() for period in periods
    }
    started = time.perf_counter()
    for width in widths:
        for period in periods:
            maximum = optimal.maximum_for(maxima, period, width)
            for word in range(1, 1 << (2 * width + 1)):
                counts["configuration_periods"] += 1
                by_period[period]["configuration_periods"] += 1
                _trace, defects, _failure = optimal.packed_instance(
                    word, width, period, maximum
                )
                for horizon in range(len(defects)):
                    layers = defects[: horizon + 1]
                    result = analyze_layers(layers, period, width)
                    counts["admissible_instances"] += 1
                    by_period[period]["admissible_instances"] += 1
                    flags = {
                        "some_minimum_path_collides": result[
                            "some_minimum_path_collides"
                        ],
                        "canonical_collides_but_minimum_injective": (
                            result["canonical_multiplicity"] > 1
                            and result["minimum_injective"] is not None
                        ),
                        "minimum_injective_failure": (
                            result["minimum_injective"] is None
                        ),
                        "minimum_failure_but_target_injective": (
                            result["minimum_injective"] is None
                            and result["target_injective"] is not None
                        ),
                        "target_failure_but_unrestricted_injective": (
                            result["target_injective"] is None
                            and result["unrestricted_injective"] is not None
                        ),
                        "unrestricted_injective_failure": (
                            result["unrestricted_injective"] is None
                        ),
                    }
                    for name, flag in flags.items():
                        if not flag:
                            continue
                        counts[name] += 1
                        by_period[period][name] += 1
                        if len(first[name]) < witness_cap:
                            first[name].append(
                                word_payload(
                                    word,
                                    width,
                                    period,
                                    horizon,
                                    result,
                                )
                            )
    hashes = [
        witness["witness_sha256"]
        for witnesses in first.values()
        for witness in witnesses
    ]
    return {
        "claim_status": "PROVED_BOUNDED",
        "parameter_range": {
            "p_values": list(periods),
            "W_values": list(widths),
            "H": (
                "every admissible inclusive cutoff through the inherited "
                "exact maximum"
            ),
        },
        "counts": dict(counts),
        "by_period": {
            str(period): dict(values)
            for period, values in by_period.items()
        },
        "first_witnesses": first,
        "witness_hashes": hashes,
        "elapsed_seconds": time.perf_counter() - started,
    }


def build_payload(
    periods: Sequence[int],
    widths: Sequence[int],
    witness_cap: int,
    command: Sequence[str],
) -> dict[str, Any]:
    script = Path(__file__).resolve()
    result = run_audit(periods, widths, witness_cap)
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
            "centre_agreement": "period dividing p allowed, from time zero through inclusive H",
            "target": "least absolute coordinate at H, positive on a tie",
            "minimum": "minimum charged-arrival count to that target",
            "injective": "charged A-cone/phase colours are pairwise distinct",
        },
        "result": result,
        "result_counts": result["counts"],
        "witness_hashes": result["witness_hashes"],
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p-max", type=int, default=6)
    parser.add_argument("--width-max", type=int, default=6)
    parser.add_argument("--only-p", type=int)
    parser.add_argument("--only-width", type=int)
    parser.add_argument("--witness-cap", type=int, default=5)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)
    periods = (
        (args.only_p,)
        if args.only_p is not None
        else tuple(range(1, args.p_max + 1))
    )
    widths = (
        (args.only_width,)
        if args.only_width is not None
        else tuple(range(0, args.width_max + 1))
    )
    command = [
        sys.executable,
        str(Path(__file__).resolve()),
        "--p-max",
        str(args.p_max),
        "--width-max",
        str(args.width_max),
        "--witness-cap",
        str(args.witness_cap),
    ]
    if args.only_p is not None:
        command.extend(("--only-p", str(args.only_p)))
    if args.only_width is not None:
        command.extend(("--only-width", str(args.only_width)))
    if args.output != DEFAULT_OUTPUT:
        command.extend(("--output", str(args.output)))
    payload = build_payload(
        periods, widths, args.witness_cap, command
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
