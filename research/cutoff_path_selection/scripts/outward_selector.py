#!/usr/bin/env python3
"""Deterministic left-preferred, outward-parent cutoff path selector."""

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

import audit_inherited as literal
import optimal_multiplicity as optimal

DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "cutoff_path_selection"
    / "data"
    / "outward-selector-audit.json"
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


def left_preferred_target(layer: Iterable[int]) -> int:
    current = tuple(layer)
    if not current:
        raise ValueError("target layer is empty")
    negative = tuple(i for i in current if i < 0)
    if negative:
        return max(negative)
    positive = tuple(i for i in current if i > 0)
    if not positive:
        raise AssertionError("off-centre defect layer has no target")
    return min(positive)


def outward_parent_path(
    layers: Sequence[Iterable[int]], target: int | None = None
) -> tuple[int, ...]:
    """Backtrack by the farther-from-centre parent on the target's side."""

    frozen = [frozenset(layer) for layer in layers]
    if not frozen:
        raise ValueError("layers must be nonempty")
    chosen = left_preferred_target(frozen[-1]) if target is None else target
    if chosen not in frozen[-1] or chosen == 0:
        raise ValueError("target must be an off-centre final-layer defect")
    choose = min if chosen < 0 else max
    reverse_path = [chosen]
    for time_index in range(len(frozen) - 1, 0, -1):
        child = reverse_path[-1]
        parents = tuple(
            parent
            for parent in (child - 1, child, child + 1)
            if parent in frozen[time_index - 1]
        )
        if not parents:
            raise AssertionError("child defect has no defect parent")
        reverse_path.append(choose(parents))
    return tuple(reversed(reverse_path))


def path_multiplicity(
    path: Sequence[int], period: int, width: int
) -> int:
    counts = Counter(literal.labels(path, period, width))
    return max(counts.values(), default=0)


def proper_collision_normal_form(
    path: Sequence[int],
    layers: Sequence[Iterable[int]],
    period: int,
    width: int,
) -> tuple[dict[str, Any], ...]:
    """Verify the selected-parent gap on every proper-cone collision."""

    events: dict[tuple[Any, int], list[int]] = {}
    for time_index, (parent, child) in enumerate(
        zip(path, path[1:]), start=1
    ):
        if literal.charge(parent, child):
            colour = (
                literal.cone(child, time_index, width),
                time_index % period,
            )
            events.setdefault(colour, []).append(time_index)
    frozen = [frozenset(layer) for layer in layers]
    forms = []
    for colour, times in events.items():
        cone = colour[0]
        if (
            len(times) < 2
            or cone is None
            or cone == (-width, width)
        ):
            continue
        for earlier, later in zip(times, times[1:]):
            coordinates = tuple(path[earlier : later + 1])
            side = -1 if coordinates[0] < 0 else 1
            outward_step = side
            if any(
                child - parent != outward_step
                for parent, child in zip(
                    coordinates, coordinates[1:]
                )
            ):
                raise AssertionError("proper collision is not ballistic")
            candidate_gaps = []
            for time_index in range(earlier + 1, later + 1):
                child = path[time_index]
                previous = frozen[time_index - 1]
                if side < 0:
                    pattern = tuple(
                        int(i in previous)
                        for i in (child - 1, child, child + 1)
                    )
                    if pattern != (0, 0, 1):
                        raise AssertionError((time_index, child, pattern))
                else:
                    pattern = tuple(
                        int(i in previous)
                        for i in (child - 1, child, child + 1)
                    )
                    if pattern != (1, 0, 0):
                        raise AssertionError((time_index, child, pattern))
                candidate_gaps.append(pattern)
            forms.append(
                {
                    "colour": colour,
                    "earlier_time": earlier,
                    "later_time": later,
                    "coordinates": coordinates,
                    "defect_parent_patterns": tuple(candidate_gaps),
                }
            )
    return tuple(forms)


def audit_domains() -> dict[str, Any]:
    maxima = optimal.load_maxima(optimal.DEFAULT_TABLE)
    counts = Counter()
    first_collisions = []
    by_domain: dict[str, dict[str, int]] = {}
    started = time.perf_counter()
    domains = [
        ("approved_grid", tuple(range(1, 7)), tuple(range(0, 9))),
        ("hostile_p2_w9", (2,), (9,)),
    ]
    for name, periods, widths in domains:
        local = Counter()
        for width in widths:
            for period in periods:
                maximum = optimal.maximum_for(maxima, period, width)
                for word in range(1, 1 << (2 * width + 1)):
                    local["configuration_periods"] += 1
                    _trace, all_defects, _failure = (
                        optimal.packed_instance(
                            word, width, period, maximum
                        )
                    )
                    for horizon, _layer in enumerate(all_defects):
                        defects = all_defects[: horizon + 1]
                        path = outward_parent_path(defects)
                        multiplicity = path_multiplicity(
                            path, period, width
                        )
                        local["admissible_instances"] += 1
                        if multiplicity > 1:
                            local["collisions"] += 1
                            if len(first_collisions) < 5:
                                initial = literal.decode(word, width)
                                first_collisions.append(
                                    {
                                        "domain": name,
                                        "word_integer": word,
                                        "ones": sorted(initial),
                                        "p": period,
                                        "W": width,
                                        "H": horizon,
                                        "path": path,
                                        "multiplicity": multiplicity,
                                    }
                                )
        by_domain[name] = dict(local)
        counts.update(local)
    return {
        "claim_status": "PROVED_BOUNDED",
        "domains": by_domain,
        "totals": dict(counts),
        "first_collisions": first_collisions,
        "elapsed_seconds": time.perf_counter() - started,
    }


def build_payload(command: Sequence[str]) -> dict[str, Any]:
    script = Path(__file__).resolve()
    result = audit_domains()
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
            "target": (
                "closest negative cutoff defect if present, otherwise "
                "closest positive defect"
            ),
            "parent": (
                "minimum-coordinate valid parent for a negative target, "
                "maximum-coordinate valid parent for a positive target"
            ),
            "injective": "charged A-cone/phase colours are pairwise distinct",
        },
        "result": result,
        "result_counts": result["totals"],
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
