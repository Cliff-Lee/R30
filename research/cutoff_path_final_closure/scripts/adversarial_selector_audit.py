#!/usr/bin/env python3
"""Targeted adversarial audit of the deterministic outward selector."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import platform
import random
import shlex
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Iterable, Iterator, Sequence

ROOT = Path(__file__).resolve().parents[3]
CLOSURE_SCRIPTS = (
    ROOT / "research" / "cutoff_path_final_closure" / "scripts"
)
INHERITED_SCRIPTS = (
    ROOT / "research" / "cutoff_path_selection" / "scripts"
)
FIXED_SCRIPTS = (
    ROOT / "research" / "fixed_width_rigidity" / "scripts"
)
for directory in (CLOSURE_SCRIPTS, INHERITED_SCRIPTS, FIXED_SCRIPTS):
    sys.path.insert(0, str(directory))

import optimal_multiplicity as packed
import replay_local_collision_cycles as independent

DEFAULT_TABLE = ROOT / "results" / "exact_transitions.csv"
DEFAULT_OUTPUT = (
    ROOT
    / "research"
    / "cutoff_path_final_closure"
    / "data"
    / "adversarial-audit-summary.json"
)
SEED = 20260730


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


def load_maxima(path: Path = DEFAULT_TABLE) -> dict[tuple[int, int], int]:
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
    if (period, width) in maxima:
        return maxima[(period, width)]
    if width != 0:
        raise KeyError((period, width))
    initial = frozenset((0,))
    orbit = independent.rows(initial, period + 100)
    return (
        next(
            time_index
            for time_index in range(101)
            if int(0 in orbit[time_index])
            != int(0 in orbit[time_index + period])
        )
        - 1
    )


def decode(word: int, width: int) -> frozenset[int]:
    return frozenset(
        coordinate
        for coordinate in range(-width, width + 1)
        if word & (1 << (coordinate + width))
    )


def independent_instance(
    word: int, width: int, period: int, maximum: int
) -> tuple[tuple[frozenset[int], ...], int]:
    orbit = independent.rows(decode(word, width), maximum + period + 1)
    trace = tuple(int(0 in row) for row in orbit)
    failure = next(
        time_index
        for time_index in range(maximum + 2)
        if trace[time_index] != trace[time_index + period]
    )
    defects = tuple(
        orbit[time_index] ^ orbit[time_index + period]
        for time_index in range(failure)
    )
    return defects, failure


def word_sample(width: int, sample_size: int, seed: int) -> tuple[int, ...]:
    """Deterministic hostile mix of sparse, dense, edge, and random rows."""

    bit_count = 2 * width + 1
    full = (1 << bit_count) - 1
    words: set[int] = {full}
    for bit_index in range(bit_count):
        bit = 1 << bit_index
        words.add(bit)
        words.add(full ^ bit)
    for left in range(bit_count):
        words.add(sum(1 << j for j in range(left, bit_count)))
        words.add(sum(1 << j for j in range(0, left + 1)))
    words.add(sum(1 << j for j in range(0, bit_count, 2)))
    words.add(sum(1 << j for j in range(1, bit_count, 2)))
    for distance in range(width + 1):
        words.add(
            (1 << (width - distance)) | (1 << (width + distance))
        )
    generator = random.Random(seed)
    target = min(sample_size, full)
    while len(words) < target:
        words.add(generator.randrange(1, full + 1))
    return tuple(sorted(words))[:target]


def collision_profile(
    path: Sequence[int], period: int, width: int
) -> tuple[int, tuple[dict[str, object], ...]]:
    occurrences: dict[tuple[object, int], list[int]] = {}
    for time_index, (parent, child) in enumerate(
        zip(path, path[1:]), start=1
    ):
        if independent.charged(parent, child):
            colour = (
                independent.cone(child, time_index, width),
                time_index % period,
            )
            occurrences.setdefault(colour, []).append(time_index)
    multiplicity = max(map(len, occurrences.values()), default=0)
    collisions = []
    for colour, times in occurrences.items():
        if len(times) < 2:
            continue
        cone_value = colour[0]
        if cone_value is None:
            kind = "empty"
        elif cone_value == (-width, width):
            kind = "full"
        elif cone_value[0] == -width:
            kind = "proper_negative"
        elif cone_value[1] == width:
            kind = "proper_positive"
        else:
            kind = "unclassified"
        collisions.append(
            {
                "label": [cone_value, colour[1]],
                "times": times,
                "kind": kind,
            }
        )
    return multiplicity, tuple(collisions)


def update_cutoff_counts(
    counts: Counter[str],
    path: Sequence[int],
    defects: Sequence[frozenset[int]],
    period: int,
    width: int,
    word: int,
) -> tuple[int, tuple[dict[str, object], ...]]:
    final_layer = defects[-1]
    target = path[-1]
    counts["admissible_cutoffs"] += 1
    counts["negative_targets" if target < 0 else "positive_fallback_targets"] += 1
    if any(i < 0 for i in final_layer) and any(i > 0 for i in final_layer):
        counts["both_sign_final_layers"] += 1
    if -abs(target) in final_layer and abs(target) in final_layer:
        counts["opposite_radial_target_ties"] += 1
    first_full = None
    charge_count = 0
    for time_index, (parent, child) in enumerate(
        zip(path, path[1:]), start=1
    ):
        parents = tuple(
            candidate
            for candidate in (child - 1, child, child + 1)
            if candidate in defects[time_index - 1]
        )
        if len(parents) > 1:
            counts["parent_choice_ties"] += 1
        if not independent.charged(parent, child):
            continue
        charge_count += 1
        cone_value = independent.cone(child, time_index, width)
        if cone_value is None:
            counts["charged_empty"] += 1
        elif cone_value == (-width, width):
            counts["charged_full"] += 1
            first_full = time_index if first_full is None else first_full
        elif cone_value[0] == -width:
            counts["charged_proper_negative"] += 1
        elif cone_value[1] == width:
            counts["charged_proper_positive"] += 1
        else:
            counts["charged_proper_interior"] += 1
    if first_full is not None and len(path) - 1 > first_full:
        counts["cutoffs_after_first_full_cone"] += 1
    counts["charged_arrivals"] += charge_count
    counts["maximum_charge"] = max(counts["maximum_charge"], charge_count)
    multiplicity, collisions = collision_profile(path, period, width)
    counts["maximum_multiplicity"] = max(
        counts["maximum_multiplicity"], multiplicity
    )
    if collisions:
        counts["selector_collisions"] += 1
    initial = decode(word, width)
    weight = len(initial)
    if weight <= 2:
        counts["sparse_cutoffs"] += 1
    if weight >= 2 * width - 1:
        counts["dense_cutoffs"] += 1
    if -width in initial:
        counts["left_boundary_cutoffs"] += 1
    if width in initial:
        counts["right_boundary_cutoffs"] += 1
    if initial == frozenset(-i for i in initial):
        counts["symmetric_cutoffs"] += 1
    return multiplicity, collisions


def audit_case(
    period: int,
    width: int,
    maximum: int,
    words: Iterable[int],
    independent_crosscheck_limit: int = 8,
) -> dict[str, object]:
    counts: Counter[str] = Counter()
    first_collisions = []
    checked_words = 0
    for word in words:
        checked_words += 1
        counts["configuration_periods"] += 1
        _trace, defect_list, failure = packed.packed_instance(
            word, width, period, maximum
        )
        if checked_words <= independent_crosscheck_limit:
            independent_defects, independent_failure = independent_instance(
                word, width, period, maximum
            )
            if failure != independent_failure or tuple(defect_list) != (
                independent_defects
            ):
                raise AssertionError("packed/literal instance mismatch")
            counts["literal_crosschecked_configurations"] += 1
        for horizon in range(failure):
            defects = tuple(defect_list[: horizon + 1])
            path = independent.outward_path(defects)
            multiplicity, collisions = update_cutoff_counts(
                counts, path, defects, period, width, word
            )
            if collisions and len(first_collisions) < 5:
                first_collisions.append(
                    {
                        "word_integer": word,
                        "ones": sorted(decode(word, width)),
                        "p": period,
                        "W": width,
                        "H": horizon,
                        "path": path,
                        "multiplicity": multiplicity,
                        "collisions": collisions,
                    }
                )
    counts["maximum_tested_horizon"] = maximum
    return {
        "p": period,
        "W": width,
        "table_maximum": maximum,
        "counts": dict(counts),
        "first_collisions": first_collisions,
    }


def merge_counts(records: Iterable[dict[str, object]]) -> dict[str, int]:
    total: Counter[str] = Counter()
    maximum_keys = {
        "maximum_charge",
        "maximum_multiplicity",
        "maximum_tested_horizon",
    }
    for record in records:
        counts = record["counts"]
        for key, value in counts.items():
            if key in maximum_keys:
                total[key] = max(total[key], int(value))
            else:
                total[key] += int(value)
    return dict(total)


def exhaustive_words(width: int) -> range:
    return range(1, 1 << (2 * width + 1))


def audit_domains(sample_size: int = 512) -> dict[str, object]:
    maxima = load_maxima()
    domain_specs = (
        (
            "new_periods_p7_to_p10",
            "exhaustive",
            tuple(
                (period, width)
                for period in range(7, 11)
                for width in range(0, 9)
            ),
        ),
        (
            "new_periods_p11_to_p12",
            "exhaustive",
            tuple(
                (period, width)
                for period in range(11, 13)
                for width in range(0, 8)
            ),
        ),
        (
            "hostile_p2_w10",
            "exhaustive",
            ((2, 10),),
        ),
        (
            "wide_fixed_support_samples",
            "deterministic_hostile_sample",
            tuple(
                (period, width)
                for period in (2, 3)
                for width in (12, 16, 20)
            ),
        ),
    )
    domains = {}
    all_records = []
    started = time.perf_counter()
    for domain_name, mode, cases in domain_specs:
        records = []
        for period, width in cases:
            maximum = maximum_for(maxima, period, width)
            words: Iterable[int]
            if mode == "exhaustive":
                words = exhaustive_words(width)
            else:
                words = word_sample(
                    width,
                    sample_size,
                    SEED + period * 1000 + width,
                )
            records.append(
                audit_case(period, width, maximum, words)
            )
        domains[domain_name] = {
            "mode": mode,
            "cases": records,
            "totals": merge_counts(records),
        }
        all_records.extend(records)
    totals = merge_counts(all_records)
    return {
        "claim_status": "PROVED_BOUNDED",
        "domains": domains,
        "totals": totals,
        "first_collisions": [
            collision
            for record in all_records
            for collision in record["first_collisions"]
        ][:10],
        "elapsed_seconds": time.perf_counter() - started,
    }


def build_payload(
    command: Sequence[str], sample_size: int = 512
) -> dict[str, object]:
    script = Path(__file__).resolve()
    return {
        "schema_version": 1,
        "claim_status": "PROVED_BOUNDED",
        "source_commit": git_head(),
        "source_script": str(script.relative_to(ROOT)),
        "source_script_sha256": sha256_file(script),
        "input_table": str(DEFAULT_TABLE.relative_to(ROOT)),
        "input_table_sha256": sha256_file(DEFAULT_TABLE),
        "python_version": platform.python_version(),
        "command": shlex.join(command),
        "random_seed": SEED,
        "sample_size_per_wide_case": sample_size,
        "configuration_class": (
            "nonzero rows supported within declared symmetric [-W,W]; "
            "exact domains enumerate all such rows and sampled domains use "
            "a deterministic hostile mix"
        ),
        "admissibility": (
            "each inclusive cutoff H before the literal first failure of "
            "c(t)=c(t+p), using inherited certified maxima only to bound "
            "the simulation"
        ),
        "selector": (
            "closest negative final defect if present, otherwise closest "
            "positive; outward real defect parent at every backward step"
        ),
        "collision": (
            "a repeated (support-intersected A-cone, time mod p) label on "
            "charged arrivals"
        ),
        "result": audit_domains(sample_size),
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--sample-size", type=int, default=512)
    arguments = parser.parse_args(argv)
    if arguments.sample_size <= 0:
        raise SystemExit("--sample-size must be positive")
    command = [
        sys.executable,
        str(Path(__file__).resolve()),
        "--sample-size",
        str(arguments.sample_size),
    ]
    if arguments.output != DEFAULT_OUTPUT:
        command.extend(("--output", str(arguments.output)))
    payload = build_payload(command, arguments.sample_size)
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "totals": payload["result"]["totals"],
                "elapsed_seconds": payload["result"]["elapsed_seconds"],
                "first_collisions": payload["result"]["first_collisions"],
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
