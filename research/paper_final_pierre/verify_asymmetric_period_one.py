#!/usr/bin/env python3
"""Independent literal audit of the asymmetric period-one formulas."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path

RULE30 = (0, 1, 1, 1, 1, 0, 0, 0)


def rule30(left: int, centre: int, right: int) -> int:
    return RULE30[4 * left + 2 * centre + right]


def step(row: frozenset[int]) -> frozenset[int]:
    if not row:
        return frozenset()
    return frozenset(
        i
        for i in range(min(row) - 1, max(row) + 2)
        if rule30(int(i - 1 in row), int(i in row), int(i + 1 in row))
    )


def trace(initial: frozenset[int], steps: int) -> tuple[int, ...]:
    row = initial
    result = [int(0 in row)]
    for _ in range(steps):
        row = step(row)
        result.append(int(0 in row))
    return tuple(result)


def agreement_horizon(initial: frozenset[int], search: int) -> int:
    values = trace(initial, search + 1)
    first_failure = next(
        (
            t
            for t, (left, right) in enumerate(
                zip(values, values[1:])
            )
            if left != right
        ),
        search + 1,
    )
    return first_failure - 1


def predicted_horizon(ell: int, r: int) -> int:
    if ell < 0 or r < 0:
        raise ValueError("support parameters must be nonnegative")
    if r == 0:
        return ell if ell % 2 == 0 else ell - 1
    return max(ell, r - 2)


def predicted_count(ell: int, r: int) -> int:
    if ell < 0 or r < 0:
        raise ValueError("support parameters must be nonnegative")
    if r == 0:
        return 1
    if r < ell + 2:
        if ell % 2 == 0:
            return 1 << r
        if r <= ell:
            return (1 << r) - 1
        return (1 << r) - 2
    if r == ell + 2:
        return (1 << r) + 1 if ell % 2 == 0 else (1 << r) - 3
    return 1


def configurations(ell: int, r: int):
    coordinates = tuple(range(-ell, r + 1))
    for bits in itertools.product((0, 1), repeat=len(coordinates)):
        if any(bits):
            yield frozenset(
                coordinate
                for coordinate, bit in zip(coordinates, bits)
                if bit
            )


def exhaustive_case(ell: int, r: int) -> dict[str, int]:
    prediction = predicted_horizon(ell, r)
    best = -1
    count = 0
    for initial in configurations(ell, r):
        horizon = agreement_horizon(initial, prediction + 1)
        if horizon > best:
            best, count = horizon, 1
        elif horizon == best:
            count += 1
    assert best == prediction
    assert count == predicted_count(ell, r)
    return {
        "ell": ell,
        "r": r,
        "maximum_inclusive_horizon": best,
        "extremizer_count": count,
        "configuration_count": (1 << (ell + r + 1)) - 1,
    }


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audit(maximum_parameter: int) -> dict[str, object]:
    script = Path(__file__).resolve()
    cases = [
        exhaustive_case(ell, r)
        for ell in range(maximum_parameter + 1)
        for r in range(maximum_parameter + 1)
    ]
    return {
        "status": "PROVED_BOUNDED",
        "rule": "left XOR (centre OR right)",
        "support": "nonzero configurations supported within [-ell,r]",
        "horizon": "inclusive H: c(t)=c(t+1) for 0<=t<=H",
        "range": {
            "ell": [0, maximum_parameter],
            "r": [0, maximum_parameter],
        },
        "case_count": len(cases),
        "configuration_count": sum(
            int(case["configuration_count"]) for case in cases
        ),
        "source_script_sha256": sha256_file(script),
        "cases": cases,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-parameter", type=int, default=5)
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    payload = audit(args.maximum_parameter)
    rendered = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(rendered, encoding="utf-8")
    print(
        f"checked {payload['case_count']} asymmetric boxes and "
        f"{payload['configuration_count']} nonzero configurations"
    )


if __name__ == "__main__":
    main()
