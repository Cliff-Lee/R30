"""Exact repeated-``00`` experiments for paired completion residuals."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import resource
import sys
import time
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from .alternating_completion import (
    BitPair,
    finite_alternating_completion,
    finite_completion_row,
    pair_word,
)
from .finite_cone_reconstruction import alternating_centre
from .paired_transducer import all_even_prefixes, emitted_pair
from .residual_signatures import (
    bits_to_string,
    partition_prefixes,
    residual_signature,
)
from .rule30_literal import Bit, centre_trace, checked_bit

ZERO_PAIR: BitPair = (0, 0)


def zero_tail_output_pairs(
    epsilon: int | bool,
    prefix: Sequence[int | bool],
    zero_pair_steps: int,
) -> tuple[BitPair, ...]:
    """Append ``zero_pair_steps`` zero pairs and return their aligned output."""

    prefix_bits = tuple(checked_bit(value) for value in prefix)
    if len(prefix_bits) % 2:
        raise ValueError("prefix must have even length")
    if zero_pair_steps < 0:
        raise ValueError("zero_pair_steps must be nonnegative")
    completed = finite_alternating_completion(
        epsilon, prefix_bits + (0,) * (2 * zero_pair_steps)
    )
    return pair_word(completed)[len(prefix_bits) // 2 :]


def longest_zero_pair_run(
    outputs: Sequence[BitPair],
) -> tuple[int, int]:
    """Return the start and length of the first longest ``00`` run."""

    best_start = 0
    best_length = 0
    current_start = 0
    current_length = 0
    for index, output in enumerate(outputs):
        if output == ZERO_PAIR:
            if current_length == 0:
                current_start = index
            current_length += 1
            if current_length > best_length:
                best_start = current_start
                best_length = current_length
        else:
            current_length = 0
    return best_start, best_length


def prefix_length_summary(
    epsilon: int, prefix_pair_count: int, zero_pair_steps: int
) -> dict[str, Any]:
    """Aggregate exact zero-tail outputs over all prefixes of one length."""

    started = time.perf_counter()
    maximum_run = -1
    maximum_run_start = -1
    maximum_witness: tuple[Bit, ...] = ()
    minimum_nonzero_outputs = zero_pair_steps + 1
    minimum_nonzero_witness: tuple[Bit, ...] = ()
    first_output_zero_count = 0
    final_sixteen_all_zero_count = 0
    for prefix in all_even_prefixes(prefix_pair_count):
        outputs = zero_tail_output_pairs(epsilon, prefix, zero_pair_steps)
        run_start, run_length = longest_zero_pair_run(outputs)
        nonzero_count = sum(output != ZERO_PAIR for output in outputs)
        if run_length > maximum_run:
            maximum_run = run_length
            maximum_run_start = run_start
            maximum_witness = prefix
        if nonzero_count < minimum_nonzero_outputs:
            minimum_nonzero_outputs = nonzero_count
            minimum_nonzero_witness = prefix
        if outputs and outputs[0] == ZERO_PAIR:
            first_output_zero_count += 1
        if (
            len(outputs) >= 16
            and all(output == ZERO_PAIR for output in outputs[-16:])
        ):
            final_sixteen_all_zero_count += 1
    return {
        "status": "OBSERVED",
        "phase": epsilon,
        "prefix_pair_count": prefix_pair_count,
        "prefix_count": 4**prefix_pair_count,
        "zero_pair_steps": zero_pair_steps,
        "states_emitting_00_first": first_output_zero_count,
        "maximum_consecutive_00_outputs": maximum_run,
        "maximum_run_start_pair": maximum_run_start,
        "maximum_run_prefix": bits_to_string(maximum_witness),
        "minimum_nonzero_output_pairs": minimum_nonzero_outputs,
        "minimum_nonzero_prefix": bits_to_string(minimum_nonzero_witness),
        "final_sixteen_all_00_count": final_sixteen_all_zero_count,
        "runtime_seconds": time.perf_counter() - started,
        "process_peak_rss_kib": resource.getrusage(
            resource.RUSAGE_SELF
        ).ru_maxrss,
    }


def first_bounded_zero_cycle(
    epsilon: int,
    max_prefix_pairs: int,
    max_depth: int,
    orbit_steps: int,
) -> dict[str, Any] | None:
    """Find an apparent all-zero cycle in a bounded residual quotient."""

    for depth in range(1, max_depth + 1):
        for prefix_pair_count in range(max_prefix_pairs + 1):
            for prefix in all_even_prefixes(prefix_pair_count):
                seen: dict[tuple[int, ...], int] = {}
                emissions: list[BitPair] = []
                for step in range(orbit_steps):
                    orbit_prefix = prefix + ZERO_PAIR * step
                    signature = residual_signature(
                        epsilon, orbit_prefix, depth
                    )
                    if signature.outputs in seen:
                        first = seen[signature.outputs]
                        if all(
                            output == ZERO_PAIR
                            for output in emissions[first:step]
                        ):
                            verification_steps = step + depth + 8
                            right = prefix + (0,) * (
                                2 * verification_steps
                            )
                            row = finite_completion_row(epsilon, right)
                            expected = alternating_centre(
                                epsilon, len(right)
                            )
                            assert centre_trace(row, len(right)) == expected
                            literal_outputs = zero_tail_output_pairs(
                                epsilon, prefix, verification_steps
                            )
                            return {
                                "status": "OBSERVED",
                                "warning": (
                                    "bounded quotient cycle; not an exact "
                                    "infinite residual cycle"
                                ),
                                "phase": epsilon,
                                "continuation_pair_depth": depth,
                                "prefix_pair_count": prefix_pair_count,
                                "prefix": bits_to_string(prefix),
                                "cycle_start": first,
                                "cycle_end": step,
                                "cycle_emissions": [
                                    bits_to_string(output)
                                    for output in emissions[first:step]
                                ],
                                "literal_following_outputs": [
                                    bits_to_string(output)
                                    for output in literal_outputs[
                                        step : step + 8
                                    ]
                                ],
                                "literal_centre_trace_sha256": hashlib.sha256(
                                    bits_to_string(expected).encode("ascii")
                                ).hexdigest(),
                            }
                    else:
                        seen[signature.outputs] = step
                    emissions.append(
                        emitted_pair(
                            epsilon, orbit_prefix, ZERO_PAIR
                        )
                    )
    return None


def representative_orbits(
    epsilon: int,
    max_prefix_pairs: int,
    residual_depth: int,
    orbit_steps: int,
) -> list[dict[str, Any]]:
    """Track one exact zero-extension orbit per discovered bounded class."""

    records: list[dict[str, Any]] = []
    for pair_count in range(max_prefix_pairs + 1):
        partition = partition_prefixes(
            epsilon, pair_count, residual_depth
        )
        for prefixes in partition.values():
            representative = min(prefixes)
            digests: list[str] = []
            emissions: list[str] = []
            first_seen: dict[tuple[int, ...], int] = {}
            first_repeat: tuple[int, int] | None = None
            for step in range(orbit_steps):
                orbit_prefix = representative + ZERO_PAIR * step
                signature = residual_signature(
                    epsilon, orbit_prefix, residual_depth
                )
                digest = signature.digest
                if (
                    first_repeat is None
                    and signature.outputs in first_seen
                ):
                    first_repeat = (
                        first_seen[signature.outputs],
                        step,
                    )
                first_seen.setdefault(signature.outputs, step)
                digests.append(digest)
                emissions.append(
                    bits_to_string(
                        emitted_pair(epsilon, orbit_prefix, ZERO_PAIR)
                    )
                )
            _, maximum_run = longest_zero_pair_run(
                tuple(
                    (int(output[0]), int(output[1]))
                    for output in emissions
                )
            )
            records.append(
                {
                    "status": "OBSERVED",
                    "phase": epsilon,
                    "source_prefix_pair_count": pair_count,
                    "source_representative": bits_to_string(representative),
                    "residual_depth": residual_depth,
                    "orbit_steps": orbit_steps,
                    "emissions": emissions,
                    "distinct_bounded_signatures": len(set(digests)),
                    "first_bounded_signature_repeat": (
                        list(first_repeat) if first_repeat else None
                    ),
                    "maximum_consecutive_00_outputs": maximum_run,
                }
            )
    return records


def generate_zero_input_data(
    max_prefix_pairs: int,
    zero_pair_steps: int,
    residual_prefix_pairs: int,
    residual_depth: int,
    orbit_steps: int,
) -> dict[str, Any]:
    started = time.perf_counter()
    summaries = [
        prefix_length_summary(epsilon, pair_count, zero_pair_steps)
        for epsilon in (0, 1)
        for pair_count in range(max_prefix_pairs + 1)
    ]
    cycles = [
        first_bounded_zero_cycle(
            epsilon,
            residual_prefix_pairs,
            residual_depth,
            orbit_steps,
        )
        for epsilon in (0, 1)
    ]
    orbits = [
        record
        for epsilon in (0, 1)
        for record in representative_orbits(
            epsilon,
            residual_prefix_pairs,
            residual_depth,
            orbit_steps,
        )
    ]
    return {
        "status": "OBSERVED",
        "scope": {
            "phases": [0, 1],
            "prefix_pair_count": [0, max_prefix_pairs],
            "zero_pair_steps": zero_pair_steps,
            "residual_prefix_pair_count": [
                0,
                residual_prefix_pairs,
            ],
            "residual_depth": residual_depth,
            "orbit_steps": orbit_steps,
        },
        "environment": {
            "python": sys.version,
            "platform": platform.platform(),
        },
        "prefix_length_summaries": summaries,
        "bounded_zero_cycle_examples": cycles,
        "representative_bounded_orbits": orbits,
        "total_runtime_seconds": time.perf_counter() - started,
        "process_peak_rss_kib": resource.getrusage(
            resource.RUSAGE_SELF
        ).ru_maxrss,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-prefix-pairs", type=int, default=5)
    parser.add_argument("--zero-pair-steps", type=int, default=60)
    parser.add_argument("--residual-prefix-pairs", type=int, default=3)
    parser.add_argument("--residual-depth", type=int, default=3)
    parser.add_argument("--orbit-steps", type=int, default=16)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--counterexample-output", type=Path)
    args = parser.parse_args()
    payload = generate_zero_input_data(
        args.max_prefix_pairs,
        args.zero_pair_steps,
        args.residual_prefix_pairs,
        args.residual_depth,
        args.orbit_steps,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    if args.counterexample_output:
        counterexamples = {
            "status": "OBSERVED",
            "examples": payload["bounded_zero_cycle_examples"],
        }
        args.counterexample_output.parent.mkdir(parents=True, exist_ok=True)
        args.counterexample_output.write_text(
            json.dumps(counterexamples, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
