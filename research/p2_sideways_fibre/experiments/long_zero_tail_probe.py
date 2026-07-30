"""Targeted long exact probes using the validated bit-parallel completion."""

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

from research.p2_sideways_fibre.scripts.alternating_completion import (
    finite_alternating_completion_bitparallel,
)
from research.p2_sideways_fibre.scripts.zero_input_dynamics import (
    longest_zero_pair_run,
)


def longest_zero_bit_run(bits: Sequence[int]) -> tuple[int, int]:
    best_start = 0
    best_length = 0
    current_start = 0
    current_length = 0
    for index, bit in enumerate(bits):
        if bit == 0:
            if current_length == 0:
                current_start = index
            current_length += 1
            if current_length > best_length:
                best_start = current_start
                best_length = current_length
        else:
            current_length = 0
    return best_start, best_length


def empty_right_probe(
    epsilon: int, minimum_power: int, maximum_power: int
) -> dict[str, Any]:
    depth = 1 << maximum_power
    started = time.perf_counter()
    output = finite_alternating_completion_bitparallel(
        epsilon, (0,) * depth
    )
    pairs = tuple(zip(output[0::2], output[1::2]))
    records = []
    for power in range(minimum_power, maximum_power + 1):
        bit_horizon = 1 << power
        bit_start, bit_length = longest_zero_bit_run(
            output[:bit_horizon]
        )
        pair_start, pair_length = longest_zero_pair_run(
            pairs[: bit_horizon // 2]
        )
        records.append(
            {
                "bit_horizon": bit_horizon,
                "longest_zero_bit_run": bit_length,
                "zero_bit_run_start_one_based": bit_start + 1,
                "longest_00_pair_run": pair_length,
                "00_pair_run_start_one_based": pair_start + 1,
            }
        )
    return {
        "status": "OBSERVED",
        "phase": epsilon,
        "right_input": "all zero",
        "records": records,
        "full_output_sha256": hashlib.sha256(
            "".join(map(str, output)).encode("ascii")
        ).hexdigest(),
        "runtime_seconds": time.perf_counter() - started,
    }


def prior_long_run_regressions() -> list[dict[str, Any]]:
    examples = [
        (0, 1434, (18,), 1419, 15),
        (1, 821, (16, 28, 42, 43, 56, 79, 80), 804, 17),
    ]
    records = []
    for epsilon, depth, one_sites, expected_start, expected_length in examples:
        right = [0] * depth
        for site in one_sites:
            right[site - 1] = 1
        output = finite_alternating_completion_bitparallel(epsilon, right)
        start, length = longest_zero_bit_run(output)
        assert start + 1 == expected_start
        assert length == expected_length
        records.append(
            {
                "status": "OBSERVED",
                "phase": epsilon,
                "inclusive_output_depth": depth,
                "right_one_sites": list(one_sites),
                "zero_run_start_one_based": start + 1,
                "zero_run_length_bits": length,
                "output_sha256": hashlib.sha256(
                    "".join(map(str, output)).encode("ascii")
                ).hexdigest(),
            }
        )
    return records


def generate(minimum_power: int, maximum_power: int) -> dict[str, Any]:
    started = time.perf_counter()
    return {
        "status": "OBSERVED",
        "scope": {
            "minimum_power": minimum_power,
            "maximum_power": maximum_power,
        },
        "environment": {
            "python": sys.version,
            "platform": platform.platform(),
        },
        "empty_right_probes": [
            empty_right_probe(epsilon, minimum_power, maximum_power)
            for epsilon in (0, 1)
        ],
        "prior_long_run_regressions": prior_long_run_regressions(),
        "total_runtime_seconds": time.perf_counter() - started,
        "process_peak_rss_kib": resource.getrusage(
            resource.RUSAGE_SELF
        ).ru_maxrss,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--minimum-power", type=int, default=6)
    parser.add_argument("--maximum-power", type=int, default=18)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    payload = generate(args.minimum_power, args.maximum_power)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
