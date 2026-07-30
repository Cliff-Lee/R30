"""Find minimal exact counterexamples to inadequate paired-state summaries."""

from __future__ import annotations

import argparse
import json
from collections.abc import Callable
from itertools import combinations
from pathlib import Path
from typing import Any, Hashable

from .alternating_completion import finite_alternating_completion
from .paired_transducer import all_even_prefixes
from .residual_signatures import (
    bits_to_string,
    residual_signature,
    unpack_bits,
)
from .rule30_literal import Bit

Summary = Callable[[int, tuple[Bit, ...]], Hashable]


def last_input_pair(_: int, prefix: tuple[Bit, ...]) -> Hashable:
    return prefix[-2:]


def last_output_pair(epsilon: int, prefix: tuple[Bit, ...]) -> Hashable:
    return finite_alternating_completion(epsilon, prefix)[-2:]


def last_input_output_pair(epsilon: int, prefix: tuple[Bit, ...]) -> Hashable:
    return (last_input_pair(epsilon, prefix), last_output_pair(epsilon, prefix))


SUMMARIES: dict[str, Summary] = {
    "last_input_pair": last_input_pair,
    "last_output_pair": last_output_pair,
    "last_input_and_output_pair": last_input_output_pair,
}


def find_counterexample(
    summary_name: str,
    epsilon: int,
    max_pair_count: int,
    max_depth: int,
) -> dict[str, Any] | None:
    """Return the first same-length prefixes split by a residual signature."""

    summary = SUMMARIES[summary_name]
    for pair_count in range(1, max_pair_count + 1):
        prefixes = all_even_prefixes(pair_count)
        for depth in range(1, max_depth + 1):
            signatures = {
                prefix: residual_signature(epsilon, prefix, depth)
                for prefix in prefixes
            }
            for prefix_a, prefix_b in combinations(prefixes, 2):
                if summary(epsilon, prefix_a) != summary(epsilon, prefix_b):
                    continue
                first = signatures[prefix_a].outputs
                second = signatures[prefix_b].outputs
                if first == second:
                    continue
                distinguishing_mask = next(
                    mask
                    for mask, (left, right) in enumerate(zip(first, second))
                    if left != right
                )
                width = 2 * depth
                return {
                    "status": "REFUTED",
                    "claim": (
                        f"{summary_name} determines the future alternating "
                        "completion residual"
                    ),
                    "phase": epsilon,
                    "prefix_pair_count": pair_count,
                    "continuation_pair_depth": depth,
                    "summary_value": repr(summary(epsilon, prefix_a)),
                    "prefix_a": bits_to_string(prefix_a),
                    "prefix_b": bits_to_string(prefix_b),
                    "distinguishing_continuation": bits_to_string(
                        unpack_bits(distinguishing_mask, width)
                    ),
                    "future_output_a": bits_to_string(
                        unpack_bits(first[distinguishing_mask], width)
                    ),
                    "future_output_b": bits_to_string(
                        unpack_bits(second[distinguishing_mask], width)
                    ),
                }
    return None


def generate_counterexamples(
    max_pair_count: int, max_depth: int
) -> dict[str, Any]:
    examples = []
    for summary_name in SUMMARIES:
        for epsilon in (0, 1):
            example = find_counterexample(
                summary_name, epsilon, max_pair_count, max_depth
            )
            if example is not None:
                examples.append(example)
    return {
        "status": "REFUTED",
        "scope": {
            "max_pair_count": max_pair_count,
            "max_continuation_pair_depth": max_depth,
        },
        "counterexamples": examples,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-pairs", type=int, default=4)
    parser.add_argument("--max-depth", type=int, default=3)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    payload = generate_counterexamples(args.max_pairs, args.max_depth)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
