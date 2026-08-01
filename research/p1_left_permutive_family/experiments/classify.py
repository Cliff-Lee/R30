#!/usr/bin/env python3
"""Bounded exact reconnaissance for all eight family rules."""

from __future__ import annotations

import argparse
from dataclasses import dataclass

try:
    from .ca import (
        Config,
        configurations,
        dense_word,
        family_rules,
        observed_agreement_horizon,
        replay_witness,
        trace_direct,
    )
except ImportError:  # Allow direct execution from this directory.
    from ca import (  # type: ignore[no-redef]
        Config,
        configurations,
        dense_word,
        family_rules,
        observed_agreement_horizon,
        replay_witness,
        trace_direct,
    )


@dataclass(frozen=True)
class BoxResult:
    rule: int
    ell: int
    r: int
    comparison_limit: int
    status: str
    maximum_horizon: int | None
    extremizers: tuple[Config, ...]
    censored: tuple[Config, ...]
    certified_infinite_witness: Config | None


def structural_infinite_witness(rule: int, ell: int, r: int) -> Config | None:
    """Return an exact witness supplied by the proved catalogue mechanisms."""

    if rule == 60:
        return frozenset({0})
    if rule in (120, 180, 240) and r >= 1:
        return frozenset({1})
    if rule in (90, 210) and ell >= 1 and r >= 1:
        return frozenset({-1, 1})
    if rule == 150:
        return frozenset({0})
    return None


def search_box(rule: int, ell: int, r: int, comparison_limit: int) -> BoxResult:
    """Exhaust one box, retaining every extremizer and censored row.

    A structurally proved infinite witness is labelled ``INFINITY_PROVED``.
    Otherwise a row with no failure through ``comparison_limit`` is labelled
    ``CENSORED`` rather than guessed to be infinite.
    """

    if comparison_limit < 0:
        raise ValueError("comparison_limit must be nonnegative")

    infinite = structural_infinite_witness(rule, ell, r)
    if infinite is not None:
        trace = replay_witness(rule, infinite, comparison_limit + 1)
        if len(set(trace)) != 1:
            raise AssertionError("catalogue infinite witness did not replay as constant")

    best = -2
    extremizers: list[Config] = []
    censored: list[Config] = []
    for initial in configurations(ell, r):
        trace = trace_direct(rule, initial, comparison_limit + 1)
        horizon = observed_agreement_horizon(trace)
        if horizon is None:
            replay_witness(rule, initial, comparison_limit + 1)
            censored.append(initial)
        elif horizon > best:
            best = horizon
            extremizers = [initial]
        elif horizon == best:
            extremizers.append(initial)

    if infinite is not None:
        status = "INFINITY_PROVED"
        maximum = None
    elif censored:
        status = "CENSORED"
        maximum = None
    else:
        status = "FINITE_IN_WINDOW"
        maximum = best
        for witness in extremizers:
            replay_witness(rule, witness, comparison_limit + 1)

    return BoxResult(
        rule=rule,
        ell=ell,
        r=r,
        comparison_limit=comparison_limit,
        status=status,
        maximum_horizon=maximum,
        extremizers=tuple(extremizers),
        censored=tuple(censored),
        certified_infinite_witness=infinite,
    )


def render_value(result: BoxResult) -> str:
    if result.status == "INFINITY_PROVED":
        return "inf"
    if result.status == "CENSORED":
        return f">={result.comparison_limit}"
    return str(result.maximum_horizon)


def render_rule_table(rule: int, maximum_parameter: int, comparison_limit: int) -> str:
    results = {
        (ell, r): search_box(rule, ell, r, comparison_limit)
        for ell in range(maximum_parameter + 1)
        for r in range(maximum_parameter + 1)
    }
    lines = [
        f"Rule {rule}",
        "ell\\r " + " ".join(f"{r:>4}" for r in range(maximum_parameter + 1)),
    ]
    for ell in range(maximum_parameter + 1):
        lines.append(
            f"{ell:>5} "
            + " ".join(
                f"{render_value(results[ell, r]):>4}" for r in range(maximum_parameter + 1)
            )
        )

    lines.append("smallest retained witnesses (one per box):")
    for ell in range(maximum_parameter + 1):
        for r in range(maximum_parameter + 1):
            result = results[ell, r]
            if result.certified_infinite_witness is not None:
                witness = result.certified_infinite_witness
                label = "inf"
            elif result.censored:
                witness = min(result.censored, key=lambda row: (len(row), tuple(sorted(row))))
                label = "censored"
            else:
                witness = min(result.extremizers, key=lambda row: (len(row), tuple(sorted(row))))
                label = str(result.maximum_horizon)
            lines.append(f"  ({ell},{r}) {label}: {dense_word(witness, ell, r)}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-parameter", type=int, default=4)
    parser.add_argument("--comparison-limit", type=int, default=16)
    parser.add_argument("--rule", type=int, choices=family_rules(), action="append")
    args = parser.parse_args()
    if args.maximum_parameter < 0:
        raise SystemExit("--maximum-parameter must be nonnegative")
    rules = tuple(args.rule) if args.rule else family_rules()
    print(
        "CONVENTION: nonzero support within [-ell,r]; H is inclusive; "
        "-1 means c(0)!=c(1); >=N is censored, not infinity."
    )
    print(
        f"TESTED RANGE: 0<=ell,r<={args.maximum_parameter}; "
        f"comparisons 0<=t<={args.comparison_limit}."
    )
    for rule in rules:
        print()
        print(render_rule_table(rule, args.maximum_parameter, args.comparison_limit))


if __name__ == "__main__":
    main()
