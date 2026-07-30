#!/usr/bin/env python3
"""Exact cone-phase multiplicity on finite Rule 30 cutoff path DAGs."""

from __future__ import annotations

import argparse
import csv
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

import audit_inherited as literal
import core
import finite_horizon_paths as inherited

DEFAULT_TABLE = ROOT / "results" / "exact_transitions.csv"
DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "cutoff_path_selection"
    / "data"
    / "optimal-multiplicity.json"
)

Colour = tuple[tuple[int, int] | None, int]


def colour(
    child: int, time_index: int, period: int, width: int
) -> Colour:
    return (literal.cone(child, time_index, width), time_index % period)


def path_multiplicity(
    path: Sequence[int], period: int, width: int
) -> int:
    counts = Counter(literal.labels(path, period, width))
    return max(counts.values(), default=0)


def insert_mask_antichain(bucket: set[int], candidate: int) -> bool:
    """Insert unless a subset mask already dominates; remove supersets."""

    if any(existing & candidate == existing for existing in bucket):
        return False
    dominated = {
        existing
        for existing in bucket
        if candidate & existing == candidate
    }
    bucket.difference_update(dominated)
    bucket.add(candidate)
    return True


def injective_profiles(
    layers: Sequence[Iterable[int]], period: int, width: int
) -> list[dict[str, int | bool]]:
    """Incrementally test unrestricted multiplicity zero and one."""

    frozen = [frozenset(layer) for layer in layers]
    if not frozen:
        raise ValueError("layers must be nonempty")
    colour_ids: dict[Colour, int] = {}
    states: dict[int, set[int]] = {
        coordinate: {0} for coordinate in frozen[0]
    }
    profiles: list[dict[str, int | bool]] = [
        {
            "multiplicity_zero_exists": bool(states),
            "injective_exists": bool(states),
            "state_count": sum(len(values) for values in states.values()),
        }
    ]
    for time_index, layer in enumerate(frozen[1:], start=1):
        next_states: dict[int, set[int]] = {}
        for child in layer:
            bucket: set[int] = set()
            for parent in (child - 1, child, child + 1):
                for mask in states.get(parent, ()):
                    candidate = mask
                    if literal.charge(parent, child):
                        path_colour = colour(child, time_index, period, width)
                        colour_id = colour_ids.setdefault(
                            path_colour, len(colour_ids)
                        )
                        bit = 1 << colour_id
                        if mask & bit:
                            continue
                        candidate = mask | bit
                    insert_mask_antichain(bucket, candidate)
            if bucket:
                next_states[child] = bucket
        states = next_states
        profiles.append(
            {
                "multiplicity_zero_exists": any(
                    0 in values for values in states.values()
                ),
                "injective_exists": bool(states),
                "state_count": sum(
                    len(values) for values in states.values()
                ),
            }
        )
    return profiles


def all_colours(
    layers: Sequence[Iterable[int]], period: int, width: int
) -> tuple[Colour, ...]:
    values = {
        colour(child, time_index, period, width)
        for time_index in range(1, len(layers))
        for child in layers[time_index]
        for parent in (child - 1, child, child + 1)
        if parent in layers[time_index - 1]
        and literal.charge(parent, child)
    }
    return tuple(sorted(values, key=repr))


def usage_dominates(
    left: tuple[int, ...], right: tuple[int, ...]
) -> bool:
    """Whether left is componentwise no larger than right."""

    return all(a <= b for a, b in zip(left, right, strict=True))


def insert_usage_antichain(
    bucket: dict[tuple[int, ...], tuple[int, ...]],
    usage: tuple[int, ...],
    path: tuple[int, ...],
) -> bool:
    for existing in bucket:
        if usage_dominates(existing, usage):
            if existing == usage and path < bucket[existing]:
                bucket[existing] = path
            return False
    dominated = [
        existing
        for existing in bucket
        if usage_dominates(usage, existing)
    ]
    for existing in dominated:
        del bucket[existing]
    bucket[usage] = path
    return True


def path_with_multiplicity_bound(
    layers: Sequence[Iterable[int]],
    period: int,
    width: int,
    bound: int,
    targets: Iterable[int] | None = None,
    starts: Iterable[int] | None = None,
    allowed_edges: dict[tuple[int, int], tuple[int, ...]] | None = None,
    charge_limit: int | None = None,
) -> tuple[int, ...] | None:
    """Exact bounded-multiplicity reachability with dominance pruning."""

    frozen = [frozenset(layer) for layer in layers]
    if not frozen or bound < 0:
        raise ValueError("layers must be nonempty and bound nonnegative")
    colours = all_colours(frozen, period, width)
    colour_ids = {value: index for index, value in enumerate(colours)}
    zero = (0,) * len(colours)
    initial = tuple(sorted(frozen[0] if starts is None else starts))
    states: dict[int, dict[tuple[int, ...], tuple[int, ...]]] = {
        coordinate: {zero: (coordinate,)}
        for coordinate in initial
        if coordinate in frozen[0]
    }
    for time_index, layer in enumerate(frozen[1:], start=1):
        next_states: dict[
            int, dict[tuple[int, ...], tuple[int, ...]]
        ] = {}
        for child in layer:
            bucket: dict[tuple[int, ...], tuple[int, ...]] = {}
            for parent in (child - 1, child, child + 1):
                if allowed_edges is not None and child not in allowed_edges.get(
                    (time_index - 1, parent), ()
                ):
                    continue
                for usage, prefix in states.get(parent, {}).items():
                    candidate = usage
                    if literal.charge(parent, child):
                        index = colour_ids[
                            colour(child, time_index, period, width)
                        ]
                        if usage[index] >= bound:
                            continue
                        mutable = list(usage)
                        mutable[index] += 1
                        candidate = tuple(mutable)
                    if charge_limit is not None and sum(candidate) > charge_limit:
                        continue
                    insert_usage_antichain(
                        bucket, candidate, prefix + (child,)
                    )
            if bucket:
                next_states[child] = bucket
        states = next_states
        if not states:
            return None
    terminal = frozenset(frozen[-1] if targets is None else targets)
    candidates = [
        (usage, path)
        for coordinate, bucket in states.items()
        if coordinate in terminal
        for usage, path in bucket.items()
        if charge_limit is None or sum(usage) <= charge_limit
    ]
    if not candidates:
        return None
    return min(candidates, key=lambda item: (sum(item[0]), item[1]))[1]


def optimal_path(
    layers: Sequence[Iterable[int]],
    period: int,
    width: int,
    targets: Iterable[int] | None = None,
    starts: Iterable[int] | None = None,
    allowed_edges: dict[tuple[int, int], tuple[int, ...]] | None = None,
    charge_limit: int | None = None,
) -> tuple[int, tuple[int, ...]]:
    """Return exact least maximum multiplicity and a witnessing path."""

    for bound in range(len(layers)):
        path = path_with_multiplicity_bound(
            layers,
            period,
            width,
            bound,
            targets=targets,
            starts=starts,
            allowed_edges=allowed_edges,
            charge_limit=charge_limit,
        )
        if path is not None:
            return bound, path
    raise AssertionError("finite nonempty path DAG has no path")


def nearest_minimum_optimum(
    layers: Sequence[Iterable[int]], period: int, width: int
) -> tuple[int, tuple[int, ...]]:
    target = inherited.nearest_defect(layers[-1])
    _charge, starts, edges = inherited.minimum_path_dag(layers, target)
    return optimal_path(
        layers,
        period,
        width,
        targets=(target,),
        starts=starts,
        allowed_edges=edges,
    )


def nearest_charge_overhead_optimum(
    layers: Sequence[Iterable[int]],
    period: int,
    width: int,
    overhead: int,
) -> tuple[int, tuple[int, ...]]:
    target = inherited.nearest_defect(layers[-1])
    minimum, _starts, _edges = inherited.minimum_path_dag(layers, target)
    return optimal_path(
        layers,
        period,
        width,
        targets=(target,),
        charge_limit=minimum + overhead,
    )


def load_maxima(path: Path) -> dict[tuple[int, int], int]:
    with path.open(encoding="utf-8", newline="") as handle:
        return {
            (int(row["p"]), int(row["W"])): int(
                row["exact_maximum_agreement_horizon"]
            )
            for row in csv.DictReader(handle)
        }


def maximum_for(
    maxima: dict[tuple[int, int], int], period: int, width: int
) -> int:
    """Inherited maximum, with the single W=0 orbit computed literally."""

    if (period, width) in maxima:
        return maxima[(period, width)]
    if width != 0:
        raise KeyError((period, width))
    trace = [
        int(0 in row)
        for row in literal.evolution({0}, 100 + period)
    ]
    failure = next(
        time_index
        for time_index in range(101)
        if trace[time_index] != trace[time_index + period]
    )
    return failure - 1


def divisors(value: int) -> tuple[int, ...]:
    return tuple(
        candidate
        for candidate in range(1, value + 1)
        if value % candidate == 0
    )


def least_divisor_period(
    trace: Sequence[int], period: int, horizon: int
) -> int:
    for candidate in divisors(period):
        if all(
            trace[time_index] == trace[time_index + candidate]
            for time_index in range(horizon + 1)
        ):
            return candidate
    raise AssertionError("p is known to be valid through H")


def packed_instance(
    word: int, width: int, period: int, maximum: int
) -> tuple[list[int], list[frozenset[int]], int]:
    rows, offset = core.packed_rows(
        word, -width, width, maximum + 1 + period
    )
    trace = [(row >> offset) & 1 for row in rows]
    failure = next(
        time_index
        for time_index in range(maximum + 2)
        if trace[time_index] != trace[time_index + period]
    )
    defects = [
        frozenset(core.set_bit_positions(rows[t] ^ rows[t + period], offset))
        for t in range(failure)
    ]
    return trace, defects, failure


def empty_table_record(period: int, width: int, horizon: int) -> dict[str, Any]:
    return {
        "p": period,
        "W": width,
        "H": horizon,
        "admissible_configurations": 0,
        "primitive_p_configurations": 0,
        "mu_zero_configurations": 0,
        "mu_one_configurations": 0,
        "mu_greater_than_one_configurations": 0,
        "K": 0,
        "primitive_K": None,
        "maximum_injective_state_count": 0,
    }


def witness_payload(
    word: int,
    width: int,
    period: int,
    horizon: int,
    multiplicity: int,
    path: Sequence[int],
) -> dict[str, Any]:
    initial = literal.decode(word, width)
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
        "mu": multiplicity,
        "path": list(path),
        "path_charge": literal.path_charge(path),
        "labels": [
            [label[0], label[1]]
            for label in literal.labels(path, period, width)
        ],
    }
    canonical = json.dumps(
        payload, sort_keys=True, separators=(",", ":")
    ).encode()
    payload["witness_sha256"] = hashlib.sha256(canonical).hexdigest()
    return payload


def audit_grid(
    maximum_width: int,
    maximum_period: int,
    maxima: dict[tuple[int, int], int],
) -> dict[str, Any]:
    table = {
        (period, width, horizon): empty_table_record(
            period, width, horizon
        )
        for width in range(maximum_width + 1)
        for period in range(1, maximum_period + 1)
        for horizon in range(maximum_for(maxima, period, width) + 1)
    }
    configuration_periods = 0
    admissible_instances = 0
    injective_failures: list[dict[str, Any]] = []
    representative_witnesses: dict[tuple[int, int], dict[str, Any]] = {}
    maximum_state_count = 0
    total_state_count = 0
    for width in range(maximum_width + 1):
        for period in range(1, maximum_period + 1):
            maximum = maximum_for(maxima, period, width)
            for word in range(1, 1 << (2 * width + 1)):
                configuration_periods += 1
                trace, layers, failure = packed_instance(
                    word, width, period, maximum
                )
                if failure == 0:
                    continue
                profiles = injective_profiles(layers, period, width)
                if len(profiles) != failure:
                    raise AssertionError("profile/horizon convention mismatch")
                for horizon, profile in enumerate(profiles):
                    admissible_instances += 1
                    record = table[(period, width, horizon)]
                    record["admissible_configurations"] += 1
                    primitive = (
                        least_divisor_period(trace, period, horizon) == period
                    )
                    if primitive:
                        record["primitive_p_configurations"] += 1
                    state_count = int(profile["state_count"])
                    maximum_state_count = max(maximum_state_count, state_count)
                    total_state_count += state_count
                    record["maximum_injective_state_count"] = max(
                        record["maximum_injective_state_count"], state_count
                    )
                    if bool(profile["multiplicity_zero_exists"]):
                        multiplicity = 0
                        record["mu_zero_configurations"] += 1
                    elif bool(profile["injective_exists"]):
                        multiplicity = 1
                        record["mu_one_configurations"] += 1
                    else:
                        multiplicity, path = optimal_path(
                            layers[: horizon + 1], period, width
                        )
                        record["mu_greater_than_one_configurations"] += 1
                        injective_failures.append(
                            witness_payload(
                                word,
                                width,
                                period,
                                horizon,
                                multiplicity,
                                path,
                            )
                        )
                    record["K"] = max(record["K"], multiplicity)
                    if primitive:
                        record["primitive_K"] = max(
                            record["primitive_K"] or 0, multiplicity
                        )
                    key = (period, width)
                    existing = representative_witnesses.get(key)
                    if (
                        multiplicity > 0
                        and (
                            existing is None
                            or horizon > existing["H"]
                            or (
                                horizon == existing["H"]
                                and multiplicity > existing["mu"]
                            )
                        )
                    ):
                        path = path_with_multiplicity_bound(
                            layers[: horizon + 1],
                            period,
                            width,
                            multiplicity,
                        )
                        if path is None:
                            raise AssertionError("failed to replay optimum")
                        representative_witnesses[key] = witness_payload(
                            word,
                            width,
                            period,
                            horizon,
                            multiplicity,
                            path,
                        )
    records = [table[key] for key in sorted(table)]
    witnesses = [
        representative_witnesses[key]
        for key in sorted(representative_witnesses)
    ]
    return {
        "claim_status": "PROVED_BOUNDED",
        "configuration_class": (
            "every nonzero row supported in [-W,W], centre agreement from "
            "time zero through inclusive H, period dividing p allowed"
        ),
        "path_scope": (
            "all real causal paths from any time-zero defect to any real "
            "layer-H defect; no minimum-charge or nearest-target restriction"
        ),
        "p_range": [1, maximum_period],
        "W_range": [0, maximum_width],
        "configuration_periods": configuration_periods,
        "admissible_instances": admissible_instances,
        "maximum_injective_state_count": maximum_state_count,
        "total_injective_state_count": total_state_count,
        "injective_failure_count": len(injective_failures),
        "first_injective_failures": injective_failures[:10],
        "records": records,
        "representative_witnesses": witnesses,
        "witness_hashes": [
            witness["witness_sha256"]
            for witness in witnesses + injective_failures[:10]
        ],
    }


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_head() -> str:
    return subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path, default=DEFAULT_TABLE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--maximum-period", type=int, default=6)
    parser.add_argument("--maximum-width", type=int, default=8)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    maxima = load_maxima(args.table)
    started = time.monotonic()
    result = audit_grid(args.maximum_width, args.maximum_period, maxima)
    payload = {
        "schema_version": 1,
        "claim_status": "PROVED_BOUNDED",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python_version": platform.python_version(),
        "source_commit": git_head(),
        "source_script": str(Path(__file__).relative_to(ROOT)),
        "source_script_sha256": sha256(Path(__file__)),
        "inherited_core_sha256": sha256(Path(core.__file__)),
        "input_table": str(args.table.relative_to(ROOT)),
        "input_table_sha256": sha256(args.table),
        "command": shlex.join([sys.executable, *sys.argv]),
        "parameter_range": {
            "p": [1, args.maximum_period],
            "W": [0, args.maximum_width],
            "H": (
                "every admissible inclusive cutoff through the inherited "
                "exact maximum"
            ),
        },
        "conventions": {
            "mu": (
                "minimum over all real cutoff paths and all real cutoff "
                "targets of maximum charged A-cone/phase multiplicity"
            ),
            "mu_zero": "a path with no charged arrivals exists",
            "primitive_p": (
                "no proper divisor q of p satisfies all comparisons through "
                "the same finite inclusive horizon"
            ),
        },
        "result": result,
        "result_counts": {
            "configuration_periods": result["configuration_periods"],
            "admissible_instances": result["admissible_instances"],
            "injective_failures": result["injective_failure_count"],
            "records": len(result["records"]),
        },
        "witness_hashes": result["witness_hashes"],
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(args.output.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    temporary.replace(args.output)
    print(
        json.dumps(
            {
                "output": str(args.output),
                "result_counts": payload["result_counts"],
                "maximum_injective_state_count": result[
                    "maximum_injective_state_count"
                ],
                "elapsed_seconds": payload["elapsed_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
