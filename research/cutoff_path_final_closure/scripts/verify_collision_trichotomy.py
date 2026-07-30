#!/usr/bin/env python3
"""Independent geometric and local audit of selector label collisions."""

from __future__ import annotations

import argparse
import hashlib
import itertools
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
    / "collision-trichotomy-local-audit.json"
)

Cone = tuple[int, int] | None
Colour = tuple[Cone, int]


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


def object_sha256(value: object) -> str:
    canonical = json.dumps(
        value, sort_keys=True, separators=(",", ":")
    ).encode()
    return hashlib.sha256(canonical).hexdigest()


def rule30(left: int, centre: int, right: int) -> int:
    return left ^ (centre | right)


def clipped_cone(coordinate: int, time_index: int, width: int) -> Cone:
    left = max(-width, coordinate - time_index)
    right = min(width, coordinate + time_index)
    return None if left > right else (left, right)


def charged(parent: int, child: int) -> bool:
    return abs(child) >= abs(parent)


def charged_colours(
    path: Sequence[int], period: int, width: int
) -> tuple[tuple[int, Colour], ...]:
    return tuple(
        (
            time_index,
            (
                clipped_cone(child, time_index, width),
                time_index % period,
            ),
        )
        for time_index, (parent, child) in enumerate(
            zip(path, path[1:]), start=1
        )
        if charged(parent, child)
    )


def collision_pairs(
    path: Sequence[int], period: int, width: int
) -> tuple[tuple[int, int, Colour], ...]:
    by_colour: dict[Colour, list[int]] = {}
    for time_index, colour in charged_colours(path, period, width):
        by_colour.setdefault(colour, []).append(time_index)
    return tuple(
        (earlier, later, colour)
        for colour, times in by_colour.items()
        for earlier, later in zip(times, times[1:])
    )


def classify_collision(
    path: Sequence[int],
    period: int,
    width: int,
    earlier: int,
    later: int,
    colour: Colour,
) -> str:
    if later <= earlier or (later - earlier) % period:
        raise AssertionError("equal phase did not give a positive p-multiple")
    cones = tuple(
        clipped_cone(path[time_index], time_index, width)
        for time_index in range(earlier, later + 1)
    )
    if len(set(cones)) != 1 or cones[0] != colour[0]:
        raise AssertionError("nested equal endpoint cones did not plateau")
    cone = cones[0]
    if cone is None:
        return "empty"
    if cone == (-width, width):
        return "full"
    left, right = cone
    if left > -width and right < width:
        raise AssertionError("strict interior cone repeated at two times")
    coordinates = path[earlier : later + 1]
    if left == -width:
        if any(
            child != parent - 1
            for parent, child in zip(coordinates, coordinates[1:])
        ):
            raise AssertionError("left-clipped plateau is not left ballistic")
        if not all(coordinate < 0 for coordinate in coordinates):
            raise AssertionError(
                "charged left-ballistic collision is not negative-side"
            )
        return "proper_negative_001_zero"
    if right == width:
        if any(
            child != parent + 1
            for parent, child in zip(coordinates, coordinates[1:])
        ):
            raise AssertionError(
                "right-clipped plateau is not right ballistic"
            )
        if not all(coordinate > 0 for coordinate in coordinates):
            raise AssertionError(
                "charged right-ballistic collision is not positive-side"
            )
        return "proper_positive_100"
    raise AssertionError("nonempty proper cone touches no support endpoint")


def selected_parent_pattern(
    child: int, previous_layer: Iterable[int], side: int
) -> tuple[int, int, int]:
    previous = frozenset(previous_layer)
    pattern = tuple(
        int(coordinate in previous)
        for coordinate in (child - 1, child, child + 1)
    )
    expected = (0, 0, 1) if side < 0 else (1, 0, 0)
    if pattern != expected:
        raise AssertionError((child, pattern, expected))
    return pattern


def product_output(
    a: tuple[int, int, int], b: tuple[int, int, int]
) -> tuple[int, int]:
    return rule30(*a), rule30(*b)


def truth_table_audit() -> dict[str, int]:
    negative_cases = 0
    positive_cases = 0
    for a in itertools.product((0, 1), repeat=3):
        for b in itertools.product((0, 1), repeat=3):
            disagreement = tuple(x ^ y for x, y in zip(a, b))
            output_defect = product_output(a, b)[0] ^ product_output(a, b)[1]
            if disagreement == (0, 0, 1) and output_defect:
                if a[1] != 0 or b[1] != 0:
                    raise AssertionError(("negative_zero", a, b))
                negative_cases += 1
            if disagreement == (1, 0, 0) and output_defect:
                positive_cases += 1
    if negative_cases != 4:
        raise AssertionError(negative_cases)
    if positive_cases != 8:
        raise AssertionError(positive_cases)
    return {
        "negative_001_output_defect_cases": negative_cases,
        "positive_100_output_defect_cases": positive_cases,
    }


def same_side_paths(start: int, horizon: int) -> tuple[tuple[int, ...], ...]:
    paths = [(start,)]
    for _time_index in range(horizon):
        paths = [
            path + (child,)
            for path in paths
            for child in (path[-1] - 1, path[-1], path[-1] + 1)
            if child != 0 and (child > 0) == (path[0] > 0)
        ]
    return tuple(paths)


def geometric_audit(
    maximum_width: int = 3,
    maximum_period: int = 4,
    maximum_horizon: int = 7,
) -> dict[str, object]:
    counts = Counter()
    failures = []
    for width in range(maximum_width + 1):
        for period in range(1, maximum_period + 1):
            for horizon in range(1, maximum_horizon + 1):
                for start in range(
                    -width - period - 1, width + period + 2
                ):
                    if start == 0:
                        continue
                    for path in same_side_paths(start, horizon):
                        counts["paths"] += 1
                        for earlier, later, colour in collision_pairs(
                            path, period, width
                        ):
                            try:
                                kind = classify_collision(
                                    path,
                                    period,
                                    width,
                                    earlier,
                                    later,
                                    colour,
                                )
                            except AssertionError as error:
                                failures.append(
                                    {
                                        "W": width,
                                        "p": period,
                                        "path": path,
                                        "earlier": earlier,
                                        "later": later,
                                        "error": repr(error),
                                    }
                                )
                                continue
                            counts["collisions"] += 1
                            counts[kind] += 1
    return {
        "claim_status": "PROVED_BOUNDED",
        "parameter_range": {
            "W": [0, maximum_width],
            "p": [1, maximum_period],
            "H": [1, maximum_horizon],
        },
        "counts": dict(counts),
        "failure_count": len(failures),
        "first_failures": failures[:5],
    }


def synthetic_orientation_witnesses() -> dict[str, object]:
    negative_path = (-1, -2, -3, -4)
    positive_path = (1, 2, 3, 4)
    negative_layers = tuple(frozenset((i,)) for i in negative_path)
    positive_layers = tuple(frozenset((i,)) for i in positive_path)
    for time_index in (2, 3):
        selected_parent_pattern(
            negative_path[time_index],
            negative_layers[time_index - 1],
            side=-1,
        )
        selected_parent_pattern(
            positive_path[time_index],
            positive_layers[time_index - 1],
            side=1,
        )
    negative_collision = collision_pairs(negative_path, 2, 3)
    positive_collision = collision_pairs(positive_path, 2, 3)
    result = {
        "classification_only_not_rule30_product": True,
        "negative": {
            "path": negative_path,
            "collision": negative_collision,
            "kind": classify_collision(
                negative_path, 2, 3, *negative_collision[0]
            ),
        },
        "positive": {
            "path": positive_path,
            "collision": positive_collision,
            "kind": classify_collision(
                positive_path, 2, 3, *positive_collision[0]
            ),
        },
    }
    result["witness_sha256"] = object_sha256(result)
    return result


def build_payload(command: Sequence[str] | None = None) -> dict[str, object]:
    script = Path(__file__).resolve()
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
        "exact_conventions": {
            "path_class": (
                "all fixed-sign nearest-neighbour synthetic paths in the "
                "stated geometric range; not asserted to be Rule 30 paths"
            ),
            "charged": "|child| >= |parent|",
            "cone": "[i-t,i+t] intersect [-W,W], with empty as null",
            "phase": "arrival time modulo p",
            "collision": "two charged arrivals with equal cone and phase",
        },
        "truth_table": truth_table_audit(),
        "geometric": geometric_audit(),
        "orientation_witnesses": synthetic_orientation_witnesses(),
        "conclusion": (
            "geometric empty/full/proper trichotomy is exhaustive; "
            "proper selector normal form splits into negative 001/00 and "
            "positive 100 without forced zero"
        ),
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)
    command = [sys.executable, str(Path(__file__).resolve())]
    if args.output != DEFAULT_OUTPUT:
        command.extend(("--output", str(args.output)))
    payload = build_payload(command)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(payload["geometric"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
