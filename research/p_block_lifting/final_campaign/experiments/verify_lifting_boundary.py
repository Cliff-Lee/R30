#!/usr/bin/env python3
"""Independent exact checks for the final p=2 lifting-boundary campaign."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections.abc import Callable
from pathlib import Path

Row = tuple[int, ...]

# Indexed by the binary integer 4*l+2*c+r.
LITERAL_RULE30 = (0, 1, 1, 1, 1, 0, 0, 0)


def rule_table(left: int, centre: int, right: int) -> int:
    return LITERAL_RULE30[4 * left + 2 * centre + right]


def rule_boolean(left: int, centre: int, right: int) -> int:
    return left ^ (centre | right)


def ring_step(row: Row, local_rule: Callable[[int, int, int], int]) -> Row:
    n = len(row)
    return tuple(
        local_rule(row[(i - 1) % n], row[i], row[(i + 1) % n])
        for i in range(n)
    )


def orbit(row: Row, local_rule: Callable[[int, int, int], int]) -> tuple[list[Row], int]:
    seen: dict[Row, int] = {}
    rows: list[Row] = []
    while row not in seen:
        seen[row] = len(rows)
        rows.append(row)
        row = ring_step(row, local_rule)
    return rows, seen[row]


def is_counterexample(cycle: list[Row]) -> bool:
    n = len(cycle)
    return (
        all(cycle[t][0] != cycle[(t + 1) % n][0] for t in range(n))
        and all(cycle[t][0] == cycle[(t + 2) % n][0] for t in range(n))
        and any(cycle[t][1] != cycle[(t + 2) % n][1] for t in range(n))
    )


def witnesses_through(
    max_size: int, local_rule: Callable[[int, int, int], int]
) -> list[dict[str, object]]:
    found: list[dict[str, object]] = []
    for size in range(1, max_size + 1):
        for value in range(1 << size):
            initial = tuple((value >> i) & 1 for i in range(size))
            rows, start = orbit(initial, local_rule)
            cycle = rows[start:]
            if is_counterexample(cycle):
                found.append(
                    {
                        "ring_size": size,
                        "initial": "".join(map(str, initial)),
                        "preperiod": start,
                        "period": len(cycle),
                        "cycle": ["".join(map(str, row)) for row in cycle],
                        "centre_trace": "".join(str(row[0]) for row in cycle),
                        "right_trace": "".join(str(row[1]) for row in cycle),
                    }
                )
    return found


def verify_periodic_line_lift(cycle: list[Row]) -> int:
    """Check each lifted transition over several copies of the ring."""
    n = len(cycle[0])
    checks = 0
    for t, row in enumerate(cycle):
        successor = cycle[(t + 1) % len(cycle)]
        for position in range(-3 * n, 3 * n + 1):
            actual = rule_table(
                row[(position - 1) % n],
                row[position % n],
                row[(position + 1) % n],
            )
            assert actual == successor[position % n]
            checks += 1
    return checks


def verify_trace_inverse(max_length: int = 7) -> int:
    """Exhaust the exact left inverse without importing project helpers."""
    checks = 0
    for length in range(1, max_length + 1):
        for centre_value in range(1 << (length + 1)):
            centre = tuple((centre_value >> t) & 1 for t in range(length + 1))
            for right_value in range(1 << length):
                right = tuple((right_value >> t) & 1 for t in range(length))
                left = tuple(
                    centre[t + 1] ^ (centre[t] | right[t])
                    for t in range(length)
                )
                for t in range(length):
                    assert rule_table(left[t], centre[t], right[t]) == centre[t + 1]
                    assert all(
                        rule_table(candidate, centre[t], right[t]) != centre[t + 1]
                        for candidate in (0, 1)
                        if candidate != left[t]
                    )
                    checks += 1
    return checks


def build_report(max_ring: int) -> dict[str, object]:
    table = witnesses_through(max_ring, rule_table)
    boolean = witnesses_through(max_ring, rule_boolean)
    assert table == boolean
    assert table
    minimum = min(int(item["ring_size"]) for item in table)
    first = next(item for item in table if item["ring_size"] == minimum)
    cycle = [tuple(map(int, row)) for row in first["cycle"]]
    lift_checks = verify_periodic_line_lift(cycle)
    inverse_checks = verify_trace_inverse()
    payload: dict[str, object] = {
        "status": "PROVED_FINITE_ENUMERATION",
        "scope": "periodic rings of sizes 1 through max_ring",
        "max_ring": max_ring,
        "independent_local_rules": ["literal truth table", "l XOR (c OR r)"],
        "minimum_counterexample_ring_size": minimum,
        "first_counterexample": first,
        "counterexamples_found": len(table),
        "periodic_line_lift_local_checks": lift_checks,
        "trace_inverse_checks": inverse_checks,
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    payload["report_content_sha256_without_hash_field"] = hashlib.sha256(encoded).hexdigest()
    return payload


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-ring", type=int, default=8)
    parser.add_argument("--emit", type=Path)
    args = parser.parse_args()
    if args.max_ring < 1:
        raise SystemExit("--max-ring must be positive")
    rendered = json.dumps(build_report(args.max_ring), indent=2, sort_keys=True) + "\n"
    if args.emit:
        args.emit.parent.mkdir(parents=True, exist_ok=True)
        args.emit.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
