#!/usr/bin/env python3
"""Independent exhaustive analysis of spatially periodic Rule 30 orbits.

Bits of an integer state are sites 0, 1, ..., n-1, with site 0 in the least
significant bit.  Words are printed in that same left-to-right site order.
This script deliberately imports no project simulator or earlier ring checker.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import platform
import subprocess
from collections import Counter
from collections.abc import Callable, Iterable, Sequence
from pathlib import Path
from typing import TypeVar

Bit = int
State = int
Symbol = TypeVar("Symbol")

# The four Rule 30 neighbourhoods with output one.
RULE30_ONE_NEIGHBOURHOODS = {
    (0, 0, 1),
    (0, 1, 0),
    (0, 1, 1),
    (1, 0, 0),
}


def rule30_literal(left: Bit, centre: Bit, right: Bit) -> Bit:
    """Literal four-row definition, independent of Boolean simplification."""
    return int((left, centre, right) in RULE30_ONE_NEIGHBOURHOODS)


def rule30_boolean(left: Bit, centre: Bit, right: Bit) -> Bit:
    """Repository-orientation Boolean equation."""
    return left ^ (centre | right)


def inverse_left(next_centre: Bit, centre: Bit, right: Bit) -> Bit:
    """Solve Rule 30 uniquely for its left input."""
    return next_centre ^ (centre | right)


def bit(state: State, position: int, size: int) -> Bit:
    return (state >> (position % size)) & 1


def state_word(state: State, size: int) -> str:
    return "".join(str(bit(state, position, size)) for position in range(size))


def word_state(word: str) -> State:
    state = 0
    for position, letter in enumerate(word):
        if letter not in "01":
            raise ValueError(f"non-binary letter {letter!r}")
        state |= int(letter) << position
    return state


def ring_step(
    state: State,
    size: int,
    local_rule: Callable[[Bit, Bit, Bit], Bit] = rule30_literal,
) -> State:
    successor = 0
    for position in range(size):
        successor |= local_rule(
            bit(state, position - 1, size),
            bit(state, position, size),
            bit(state, position + 1, size),
        ) << position
    return successor


def line_step(row: dict[int, Bit]) -> dict[int, Bit]:
    """Sparse finite-support step used only to audit the coordinate convention."""
    if not row:
        return {}
    lo = min(row) - 1
    hi = max(row) + 1
    successor = {
        position: rule30_literal(
            row.get(position - 1, 0),
            row.get(position, 0),
            row.get(position + 1, 0),
        )
        for position in range(lo, hi + 1)
    }
    return {position: value for position, value in successor.items() if value}


def canonical_cycle(cycle: Sequence[State]) -> tuple[State, ...]:
    rotations = [
        tuple(cycle[offset:]) + tuple(cycle[:offset])
        for offset in range(len(cycle))
    ]
    return min(rotations)


def ring_cycles(
    size: int,
    local_rule: Callable[[Bit, Bit, Bit], Bit] = rule30_literal,
) -> list[tuple[State, ...]]:
    """Return every temporal cycle once, in canonical temporal phase."""
    successors = [
        ring_step(state, size, local_rule) for state in range(1 << size)
    ]
    finished: set[State] = set()
    cycles: set[tuple[State, ...]] = set()
    for start in range(1 << size):
        if start in finished:
            continue
        path: list[State] = []
        positions: dict[State, int] = {}
        state = start
        while state not in positions and state not in finished:
            positions[state] = len(path)
            path.append(state)
            state = successors[state]
        if state in positions:
            cycles.add(canonical_cycle(path[positions[state] :]))
        finished.update(path)
    return sorted(cycles)


def divisors(value: int) -> Iterable[int]:
    for candidate in range(1, value + 1):
        if value % candidate == 0:
            yield candidate


def least_cyclic_period(sequence: Sequence[Symbol]) -> int:
    if not sequence:
        raise ValueError("period is undefined for an empty sequence")
    for period in divisors(len(sequence)):
        if all(
            sequence[index] == sequence[(index + period) % len(sequence)]
            for index in range(len(sequence))
        ):
            return period
    raise AssertionError("the full sequence length must be a period")


def column_trace(cycle: Sequence[State], position: int, size: int) -> tuple[Bit, ...]:
    return tuple(bit(state, position, size) for state in cycle)


def pair_trace(
    cycle: Sequence[State], left_position: int, right_position: int, size: int
) -> tuple[tuple[Bit, Bit], ...]:
    return tuple(
        (bit(state, left_position, size), bit(state, right_position, size))
        for state in cycle
    )


def verify_rule_and_inverse() -> int:
    checks = 0
    for left in (0, 1):
        for centre in (0, 1):
            for right in (0, 1):
                output = rule30_literal(left, centre, right)
                assert output == rule30_boolean(left, centre, right)
                reconstructed = inverse_left(output, centre, right)
                assert reconstructed == left
                assert rule30_literal(reconstructed, centre, right) == output
                assert rule30_literal(1 - reconstructed, centre, right) != output
                checks += 1
    return checks


KNOWN_CYCLE_WORDS = ("1111101", "0000001", "1000011", "0100110")


def known_cycle() -> tuple[State, ...]:
    cycle = tuple(word_state(word) for word in KNOWN_CYCLE_WORDS)
    for state, successor in zip(cycle, cycle[1:] + cycle[:1], strict=True):
        assert ring_step(state, 7, rule30_literal) == successor
        assert ring_step(state, 7, rule30_boolean) == successor
    return cycle


def verify_periodic_line_lift(cycle: Sequence[State], size: int) -> int:
    """Check the ring orbit as a literal bi-infinite spatially periodic orbit."""
    checks = 0
    for time, state in enumerate(cycle):
        successor = cycle[(time + 1) % len(cycle)]
        for position in range(-3 * size, 3 * size + 1):
            actual = rule30_literal(
                bit(state, position - 1, size),
                bit(state, position, size),
                bit(state, position + 1, size),
            )
            assert actual == bit(successor, position, size)
            checks += 1
    return checks


def mapping_record(
    size: int, cycle: Sequence[State], phase: int
) -> dict[str, int | str]:
    centre = column_trace(cycle, phase, size)
    left = column_trace(cycle, phase - 1, size)
    right = column_trace(cycle, phase + 1, size)
    left_pair = pair_trace(cycle, phase - 1, phase, size)
    right_pair = pair_trace(cycle, phase, phase + 1, size)
    return {
        "ring_size": size,
        "orbit_period": len(cycle),
        "centre_period": least_cyclic_period(centre),
        "left_period": least_cyclic_period(left),
        "right_period": least_cyclic_period(right),
        "left_pair_period": least_cyclic_period(left_pair),
        "right_pair_period": least_cyclic_period(right_pair),
        "representative_cycle": "->".join(
            state_word(state, size) for state in cycle
        ),
        "representative_phase": phase,
        "centre_trace": "".join(map(str, centre)),
        "left_trace": "".join(map(str, left)),
        "right_trace": "".join(map(str, right)),
    }


MAPPING_FIELDS = (
    "ring_size",
    "orbit_period",
    "centre_period",
    "left_period",
    "right_period",
    "left_pair_period",
    "right_pair_period",
)


def enumerate_mappings(
    max_ring: int,
) -> tuple[list[dict[str, int | str]], dict[int, list[tuple[State, ...]]]]:
    all_cycles: dict[int, list[tuple[State, ...]]] = {}
    counts: Counter[tuple[int, ...]] = Counter()
    representatives: dict[tuple[int, ...], dict[str, int | str]] = {}
    for size in range(1, max_ring + 1):
        literal_cycles = ring_cycles(size, rule30_literal)
        boolean_cycles = ring_cycles(size, rule30_boolean)
        assert literal_cycles == boolean_cycles
        all_cycles[size] = literal_cycles
        for cycle in literal_cycles:
            for phase in range(size):
                record = mapping_record(size, cycle, phase)
                key = tuple(int(record[field]) for field in MAPPING_FIELDS)
                counts[key] += 1
                representatives.setdefault(key, record)
    rows: list[dict[str, int | str]] = []
    for key in sorted(counts):
        row = dict(representatives[key])
        row["phase_cycle_count"] = counts[key]
        rows.append(row)
    return rows, all_cycles


def first_obstruction(
    rows: Sequence[dict[str, int | str]], side: str
) -> dict[str, int | str] | None:
    period_key = f"{side}_period"
    candidates = [
        row
        for row in rows
        if int(row["centre_period"]) == 2
        and 2 % int(row[period_key]) != 0
    ]
    return min(
        candidates,
        key=lambda row: (
            int(row["ring_size"]),
            int(row["orbit_period"]),
            str(row["representative_cycle"]),
            int(row["representative_phase"]),
        ),
        default=None,
    )


def known_phase_table() -> list[dict[str, int | str]]:
    cycle = known_cycle()
    return [mapping_record(7, cycle, phase) for phase in range(7)]


def command_line() -> str:
    return " ".join(
        [
            "python3",
            "research/width2_lifting/scripts/periodic_ring_analysis.py",
        ]
    )


def git_value(args: Sequence[str], fallback: str) -> str:
    try:
        return subprocess.run(
            ["git", *args],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return fallback


def build_report(
    max_ring: int,
    source_commit: str,
    invoked_command: str,
) -> tuple[dict[str, object], list[dict[str, int | str]]]:
    if max_ring < 1:
        raise ValueError("max_ring must be positive")
    truth_checks = verify_rule_and_inverse()
    cycle = known_cycle()
    lift_checks = verify_periodic_line_lift(cycle, 7)
    rows, cycles = enumerate_mappings(max_ring)
    right_obstruction = first_obstruction(rows, "right")
    left_obstruction = first_obstruction(rows, "left")
    period_inflations = sorted(
        {
            (
                int(row["centre_period"]),
                int(row["left_period"]),
                int(row["right_period"]),
                int(row["left_pair_period"]),
                int(row["right_pair_period"]),
            )
            for row in rows
            if int(row["centre_period"]) > 1
        }
    )
    report: dict[str, object] = {
        "claim_status": "OBSERVED_EXHAUSTIVE_FINITE_ENUMERATION",
        "model": "spatially periodic Rule 30 rings",
        "boundary_condition": "periodic spatial boundary",
        "ring_sizes": [1, max_ring],
        "initial_states_enumerated": sum(1 << size for size in range(1, max_ring + 1)),
        "temporal_cycles_by_ring": {
            str(size): len(cycles[size]) for size in sorted(cycles)
        },
        "mapping_rows": len(rows),
        "local_rule_truth_table_checks": truth_checks,
        "independent_local_rules": [
            "literal set of four output-one neighbourhoods",
            "left XOR (centre OR right)",
        ],
        "known_cycle_words": list(KNOWN_CYCLE_WORDS),
        "known_cycle_line_lift_checks": lift_checks,
        "known_cycle_phases": known_phase_table(),
        "minimum_right_same_period_obstruction": right_obstruction,
        "minimum_left_same_period_obstruction": left_obstruction,
        "period_mapping_tuples": period_inflations,
        "source_commit": source_commit,
        "python": platform.python_version(),
        "command": invoked_command,
        "random_seed": None,
        "independent_validation": [
            "all eight truth-table rows and unique left inverse",
            "literal and Boolean ring enumerations agree exactly",
            "known four-row cycle checked transition by transition",
            "periodic full-line lift checked over six spatial copies",
            "least periods computed over divisors of each orbit period",
        ],
    }
    digest_payload = json.dumps(
        report, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    report["content_sha256_without_hash_field"] = hashlib.sha256(
        digest_payload
    ).hexdigest()
    return report, rows


def write_csv(path: Path, rows: Sequence[dict[str, int | str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        *MAPPING_FIELDS,
        "phase_cycle_count",
        "representative_phase",
        "centre_trace",
        "left_trace",
        "right_trace",
        "representative_cycle",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-ring", type=int, default=10)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--csv", type=Path)
    parser.add_argument(
        "--source-commit",
        default=git_value(["rev-parse", "HEAD"], "UNKNOWN"),
    )
    args = parser.parse_args()
    invocation = (
        f"{command_line()} --max-ring {args.max_ring}"
        + (f" --json {args.json}" if args.json else "")
        + (f" --csv {args.csv}" if args.csv else "")
        + f" --source-commit {args.source_commit}"
    )
    report, rows = build_report(args.max_ring, args.source_commit, invocation)
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    if args.csv:
        write_csv(args.csv, rows)


if __name__ == "__main__":
    main()
