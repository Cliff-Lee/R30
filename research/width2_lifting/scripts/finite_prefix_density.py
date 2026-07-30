#!/usr/bin/env python3
"""Check light-cone truncations of the period-seven Rule 30 orbit.

The accompanying theorem is general: a radius-one cellular automaton trace on
a finite spacetime window depends on only a finite interval of the initial
row.  This script independently checks the Rule 30 convention and demonstrates
the theorem on the known period-seven obstruction at several horizons.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path
from typing import Iterable, Sequence

Bit = int

RULE30_TABLE = (0, 1, 1, 1, 1, 0, 0, 0)
KNOWN_CYCLE_WORDS = ("1111101", "0000001", "1000011", "0100110")


def rule30(left: Bit, centre: Bit, right: Bit) -> Bit:
    return RULE30_TABLE[4 * left + 2 * centre + right]


def rule30_boolean(left: Bit, centre: Bit, right: Bit) -> Bit:
    return left ^ (centre | right)


def inverse_left(next_centre: Bit, centre: Bit, right: Bit) -> Bit:
    return next_centre ^ (centre | right)


def line_evolution(initial: set[int], horizon: int) -> list[set[int]]:
    rows = [set(initial)]
    for _time in range(horizon):
        row = rows[-1]
        if not row:
            rows.append(set())
            continue
        rows.append(
            {
                position
                for position in range(min(row) - 1, max(row) + 2)
                if rule30(
                    int(position - 1 in row),
                    int(position in row),
                    int(position + 1 in row),
                )
            }
        )
    return rows


def ring_step(word: str) -> str:
    size = len(word)
    return "".join(
        str(
            rule30(
                int(word[(position - 1) % size]),
                int(word[position]),
                int(word[(position + 1) % size]),
            )
        )
        for position in range(size)
    )


def dependency_interval(
    observed_columns: Sequence[int], horizon: int
) -> tuple[int, int]:
    if not observed_columns:
        raise ValueError("at least one observed column is required")
    if horizon < 0:
        raise ValueError("horizon must be nonnegative")
    return min(observed_columns) - horizon, max(observed_columns) + horizon


def truncate_periodic_word(
    word: str, observed_columns: Sequence[int], horizon: int
) -> set[int]:
    lo, hi = dependency_interval(observed_columns, horizon)
    return {
        position
        for position in range(lo, hi + 1)
        if word[position % len(word)] == "1"
    }


def trace(rows: Sequence[set[int]], position: int) -> str:
    return "".join(str(int(position in row)) for row in rows)


def pair_trace(
    rows: Sequence[set[int]], left: int, right: int
) -> list[str]:
    return [
        f"{int(left in row)}{int(right in row)}"
        for row in rows
    ]


def periodic_expected(
    cycle: Sequence[str], position: int, horizon: int
) -> str:
    return "".join(
        cycle[time % len(cycle)][position % len(cycle[0])]
        for time in range(horizon + 1)
    )


def verify_truth_table() -> int:
    checks = 0
    for left in (0, 1):
        for centre in (0, 1):
            for right in (0, 1):
                output = rule30(left, centre, right)
                assert output == rule30_boolean(left, centre, right)
                assert inverse_left(output, centre, right) == left
                checks += 1
    return checks


def verify_known_cycle() -> int:
    checks = 0
    for word, successor in zip(
        KNOWN_CYCLE_WORDS,
        KNOWN_CYCLE_WORDS[1:] + KNOWN_CYCLE_WORDS[:1],
        strict=True,
    ):
        assert ring_step(word) == successor
        checks += len(word)
    return checks


def truncation_record(horizon: int) -> dict[str, object]:
    observed = (-1, 0, 1)
    lo, hi = dependency_interval(observed, horizon)
    initial = truncate_periodic_word(
        KNOWN_CYCLE_WORDS[0], observed, horizon
    )
    rows = line_evolution(initial, horizon)
    expected = {
        str(position): periodic_expected(
            KNOWN_CYCLE_WORDS, position, horizon
        )
        for position in observed
    }
    actual = {
        str(position): trace(rows, position) for position in observed
    }
    assert actual == expected
    return {
        "claim_status": "OBSERVED_EXACT_REPLAY",
        "inclusive_horizon": horizon,
        "observed_columns": list(observed),
        "dependency_interval": [lo, hi],
        "initial_support_bound": [lo, hi],
        "initial_ones": sorted(initial),
        "initial_weight": len(initial),
        "exact_zero_outside_support_bound": True,
        "column_traces": actual,
        "left_pair_trace": pair_trace(rows, -1, 0),
        "right_pair_trace": pair_trace(rows, 0, 1),
        "comparison_count": (horizon + 1) * len(observed),
        "all_comparisons_agree": True,
    }


def build_report(
    horizons: Iterable[int], source_commit: str, command: str
) -> dict[str, object]:
    horizon_list = sorted(set(horizons))
    if not horizon_list or horizon_list[0] < 0:
        raise ValueError("horizons must be a nonempty set of nonnegative integers")
    records = [truncation_record(horizon) for horizon in horizon_list]
    payload: dict[str, object] = {
        "claim_status": "OBSERVED_EXACT_FINITE_REPLAYS",
        "proved_lemma": {
            "claim_status": "PROVED",
            "statement": (
                "For any radius-one cellular automaton, columns in a finite "
                "set S through time H depend only on the initial interval "
                "[min(S)-H,max(S)+H]. Truncating any initial configuration "
                "to that interval preserves the observed finite trace."
            ),
            "proof_method": (
                "induction on time using the radius-one dependency cone"
            ),
        },
        "consequence": {
            "claim_status": "PROVED",
            "statement": (
                "Unrestricted and finite-support configurations have the "
                "same finite temporal trace language on every fixed finite "
                "set of columns."
            ),
        },
        "scope_warning": (
            "The finite-support initial row changes with H. These records do "
            "not produce one finite-support configuration with an infinite "
            "periodic centre, and do not refute eventual lifting."
        ),
        "model_source": (
            "spatially period-seven bi-infinite configuration, truncated "
            "separately for each horizon"
        ),
        "boundary_condition_after_truncation": (
            "two-sided finite support with exact zero tails"
        ),
        "known_cycle_words": list(KNOWN_CYCLE_WORDS),
        "truth_table_checks": verify_truth_table(),
        "known_cycle_transition_checks": verify_known_cycle(),
        "source_commit": source_commit,
        "python": platform.python_version(),
        "random_seed": None,
        "command": command,
        "independent_validation": (
            "standalone literal Rule 30 implementation; tests exhaust all "
            "spatial ring states of sizes 1 through 5 at horizon 4 and "
            "compare each periodic orbit with its finite light-cone truncation"
        ),
        "records": records,
    }
    encoded = json.dumps(
        payload, sort_keys=True, separators=(",", ":")
    ).encode()
    payload["content_sha256_without_hash_field"] = hashlib.sha256(
        encoded
    ).hexdigest()
    return payload


def parse_horizons(text: str) -> list[int]:
    return [int(item) for item in text.split(",") if item]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--horizons", default="4,8,16,32,64")
    parser.add_argument("--source-commit", default="WORKTREE")
    parser.add_argument("--json", type=Path, required=True)
    args = parser.parse_args()
    command = (
        "python3 research/width2_lifting/scripts/finite_prefix_density.py "
        f"--horizons {args.horizons} --source-commit {args.source_commit} "
        f"--json {args.json}"
    )
    report = build_report(
        parse_horizons(args.horizons), args.source_commit, command
    )
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
