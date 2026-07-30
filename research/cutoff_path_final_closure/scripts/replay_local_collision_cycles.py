#!/usr/bin/env python3
"""Replay finite-support collision cycles on real, nonselected defect paths.

These witnesses do not refute the deterministic outward selector.  They show
that the empty, full, and proper-ballistic collision forms cannot be excluded
using only local Rule 30 dynamics, zero tails, and centre agreement.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import shlex
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Iterable, Sequence

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "cutoff_path_final_closure"
    / "data"
    / "local-collision-cycle-witnesses.json"
)

Row = frozenset[int]
Cone = tuple[int, int] | None


def rule30(left: int, centre: int, right: int) -> int:
    return left ^ (centre | right)


def step(row: Iterable[int]) -> Row:
    current = frozenset(row)
    if not current:
        return frozenset()
    return frozenset(
        coordinate
        for coordinate in range(min(current) - 1, max(current) + 2)
        if rule30(
            int(coordinate - 1 in current),
            int(coordinate in current),
            int(coordinate + 1 in current),
        )
    )


def rows(initial: Iterable[int], steps: int) -> tuple[Row, ...]:
    result = [frozenset(initial)]
    for _ in range(steps):
        result.append(step(result[-1]))
    return tuple(result)


def defect_layers(
    initial: Iterable[int], period: int, horizon: int
) -> tuple[tuple[Row, ...], tuple[Row, ...]]:
    orbit = rows(initial, horizon + period)
    defects = tuple(
        orbit[time_index] ^ orbit[time_index + period]
        for time_index in range(horizon + 1)
    )
    return orbit, defects


def cone(coordinate: int, time_index: int, width: int) -> Cone:
    left = max(-width, coordinate - time_index)
    right = min(width, coordinate + time_index)
    return None if left > right else (left, right)


def charged(parent: int, child: int) -> bool:
    return abs(child) >= abs(parent)


def label(
    path: Sequence[int], time_index: int, period: int, width: int
) -> tuple[Cone, int]:
    if time_index <= 0 or time_index >= len(path):
        raise ValueError("labels are defined on arrivals")
    return cone(path[time_index], time_index, width), time_index % period


def left_preferred_target(layer: Iterable[int]) -> int:
    current = frozenset(layer)
    negative = [coordinate for coordinate in current if coordinate < 0]
    if negative:
        return max(negative)
    positive = [coordinate for coordinate in current if coordinate > 0]
    if positive:
        return min(positive)
    raise ValueError("no off-centre defect")


def outward_path(
    layers: Sequence[Iterable[int]], target: int | None = None
) -> tuple[int, ...]:
    frozen = tuple(frozenset(layer) for layer in layers)
    child = (
        left_preferred_target(frozen[-1]) if target is None else target
    )
    if child == 0 or child not in frozen[-1]:
        raise ValueError("invalid target")
    choose = min if child < 0 else max
    reverse = [child]
    for time_index in range(len(frozen) - 1, 0, -1):
        child = reverse[-1]
        parents = [
            parent
            for parent in (child - 1, child, child + 1)
            if parent in frozen[time_index - 1]
        ]
        if not parents:
            raise AssertionError("defect child has no real defect parent")
        reverse.append(choose(parents))
    return tuple(reversed(reverse))


def path_is_real(path: Sequence[int], defects: Sequence[Row]) -> bool:
    return (
        len(path) == len(defects)
        and all(
            coordinate != 0 and coordinate in defects[time_index]
            for time_index, coordinate in enumerate(path)
        )
        and all(
            abs(child - parent) <= 1
            for parent, child in zip(path, path[1:])
        )
    )


def charged_collisions(
    path: Sequence[int], period: int, width: int
) -> tuple[dict[str, object], ...]:
    occurrences: dict[tuple[Cone, int], list[int]] = {}
    for time_index, (parent, child) in enumerate(
        zip(path, path[1:]), start=1
    ):
        if charged(parent, child):
            occurrences.setdefault(
                label(path, time_index, period, width), []
            ).append(time_index)
    return tuple(
        {
            "label": [colour[0], colour[1]],
            "earlier_time": earlier,
            "later_time": later,
        }
        for colour, times in occurrences.items()
        for earlier, later in zip(times, times[1:])
    )


def bit(row: Row, coordinate: int) -> int:
    return int(coordinate in row)


def local_record(
    orbit: Sequence[Row],
    defects: Sequence[Row],
    path: Sequence[int],
    period: int,
    width: int,
    time_index: int,
) -> dict[str, object]:
    coordinate = path[time_index]
    neighbourhood = (coordinate - 1, coordinate, coordinate + 1)
    a_bits = tuple(bit(orbit[time_index], i) for i in neighbourhood)
    b_bits = tuple(
        bit(orbit[time_index + period], i) for i in neighbourhood
    )
    product = tuple(f"{a}{b}" for a, b in zip(a_bits, b_bits))
    defect_parent_pattern = None
    parent_layer_product_centre = None
    arrival_is_charged = None
    if time_index:
        defect_parent_pattern = tuple(
            int(i in defects[time_index - 1]) for i in neighbourhood
        )
        parent_layer_product_centre = (
            f"{bit(orbit[time_index - 1], coordinate)}"
            f"{bit(orbit[time_index - 1 + period], coordinate)}"
        )
        arrival_is_charged = charged(
            path[time_index - 1], coordinate
        )
    return {
        "time": time_index,
        "coordinate": coordinate,
        "A_neighbourhood": a_bits,
        "B_neighbourhood": b_bits,
        "product_neighbourhood": product,
        "defect_parent_pattern": defect_parent_pattern,
        "parent_layer_product_centre": parent_layer_product_centre,
        "charged_arrival": arrival_is_charged,
        "cone": cone(coordinate, time_index, width),
        "phase": time_index % period,
    }


def witness_specifications() -> tuple[dict[str, object], ...]:
    return (
        {
            "name": "empty_negative_outer_ray",
            "initial": (-10,),
            "p": 2,
            "W": 10,
            "H": 4,
            "path": tuple(-12 - time_index for time_index in range(5)),
            "expected_cone": None,
            "expected_pattern": (0, 0, 1),
        },
        {
            "name": "proper_negative_001_zero",
            "initial": (-10,),
            "p": 2,
            "W": 14,
            "H": 4,
            "path": tuple(-12 - time_index for time_index in range(5)),
            "expected_cone": (-14, -12),
            "expected_pattern": (0, 0, 1),
        },
        {
            "name": "proper_positive_100",
            "initial": (10,),
            "p": 2,
            "W": 14,
            "H": 4,
            "path": tuple(12 + time_index for time_index in range(5)),
            "expected_cone": (12, 14),
            "expected_pattern": (1, 0, 0),
        },
        {
            "name": "full_nonselected_collision",
            "initial": (-1,),
            "p": 2,
            "W": 1,
            "H": 4,
            "path": (1, 1, 1, 1, 2),
            "expected_cone": (-1, 1),
            "expected_pattern": None,
        },
    )


def replay_specification(specification: dict[str, object]) -> dict[str, object]:
    initial = tuple(int(i) for i in specification["initial"])
    period = int(specification["p"])
    width = int(specification["W"])
    horizon = int(specification["H"])
    path = tuple(int(i) for i in specification["path"])
    orbit, defects = defect_layers(initial, period, horizon)
    if not all(0 not in layer for layer in defects):
        raise AssertionError("centre agreement failed")
    if not path_is_real(path, defects):
        raise AssertionError("stored path is not a real off-centre defect path")
    collisions = charged_collisions(path, period, width)
    if not collisions:
        raise AssertionError("stored path has no charged-label collision")
    repeated_cones = {
        tuple(collision["label"][0])
        if collision["label"][0] is not None
        else None
        for collision in collisions
    }
    expected_cone = specification["expected_cone"]
    if expected_cone is not None:
        expected_cone = tuple(expected_cone)
    if expected_cone not in repeated_cones:
        raise AssertionError((expected_cone, repeated_cones))
    expected_pattern = specification["expected_pattern"]
    if expected_pattern is not None:
        expected_pattern = tuple(expected_pattern)
        for time_index in range(1, len(path)):
            pattern = tuple(
                int(i in defects[time_index - 1])
                for i in (
                    path[time_index] - 1,
                    path[time_index],
                    path[time_index] + 1,
                )
            )
            if pattern != expected_pattern:
                raise AssertionError((time_index, pattern, expected_pattern))
    selected = outward_path(defects)
    selected_collisions = charged_collisions(selected, period, width)
    if selected_collisions:
        raise AssertionError(
            "a local-cycle witness unexpectedly refuted the selector"
        )
    result = {
        **specification,
        "initial": list(initial),
        "path": list(path),
        "centre_agreement_through_H": True,
        "path_is_real": True,
        "charged_collisions": collisions,
        "selector_path": list(selected),
        "selector_collisions": selected_collisions,
        "selected_target": selected[-1],
        "stored_target": path[-1],
        "stored_path_is_selector": path == selected,
        "records": [
            local_record(
                orbit, defects, path, period, width, time_index
            )
            for time_index in range(horizon + 1)
        ],
    }
    canonical = json.dumps(
        result, sort_keys=True, separators=(",", ":")
    ).encode()
    result["witness_sha256"] = hashlib.sha256(canonical).hexdigest()
    return result


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def git_head() -> str:
    return subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def build_payload(command: Sequence[str] | None = None) -> dict[str, object]:
    script = Path(__file__).resolve()
    witnesses = tuple(
        replay_specification(specification)
        for specification in witness_specifications()
    )
    return {
        "schema_version": 1,
        "claim_status": "PROVED_BOUNDED",
        "source_commit": git_head(),
        "source_script": str(script.relative_to(ROOT)),
        "source_script_sha256": sha256_file(script),
        "python_version": platform.python_version(),
        "command": shlex.join(
            command
            if command is not None
            else (sys.executable, str(script))
        ),
        "parameter_range": {
            "p": [2, 2],
            "W_values": [1, 10, 14],
            "H": [4, 4],
        },
        "exact_conventions": {
            "charged": "|child| >= |parent|",
            "cone": "[i-t,i+t] intersect [-W,W], with empty as null",
            "phase": "arrival time modulo p",
            "selector": (
                "closest negative final defect if present, otherwise "
                "closest positive; outward real parent during backtracking"
            ),
        },
        "configuration_class": (
            "explicit nonzero configurations supported within [-W,W]"
        ),
        "conclusion": (
            "empty, full, negative-proper, and positive-proper charged "
            "cone-phase collisions occur on genuine finite-support causal "
            "paths, but none of the stored paths is the deterministic "
            "closest-target/outward-parent selector"
        ),
        "witness_count": len(witnesses),
        "witnesses": witnesses,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    arguments = parser.parse_args(argv)
    command = [sys.executable, str(Path(__file__).resolve())]
    if arguments.output != DEFAULT_OUTPUT:
        command.extend(("--output", str(arguments.output)))
    payload = build_payload(command)
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    summary = Counter(
        witness["name"] for witness in payload["witnesses"]
    )
    print(
        json.dumps(
            {
                "witness_count": payload["witness_count"],
                "names": dict(summary),
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
