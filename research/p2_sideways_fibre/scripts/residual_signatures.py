"""Canonical exact finite-depth residual signatures and decision DAGs."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import resource
import sys
import time
from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, TypeAlias

from .alternating_completion import future_output
from .paired_transducer import (
    INPUT_PAIRS,
    all_even_prefixes,
    emitted_pair,
    flatten_pairs,
)
from .rule30_literal import Bit, checked_bit

OutputWord: TypeAlias = tuple[Bit, ...]


def bits_to_string(bits: Sequence[int]) -> str:
    return "".join(str(int(bit)) for bit in bits)


def pack_bits(bits: Sequence[int]) -> int:
    """Pack the first coordinate into the least-significant bit."""

    result = 0
    for index, value in enumerate(bits):
        result |= checked_bit(value) << index
    return result


def unpack_bits(value: int, width: int) -> tuple[Bit, ...]:
    return tuple((value >> index) & 1 for index in range(width))


@dataclass(frozen=True)
class ResidualSignature:
    """Truth table for all continuations of a fixed pair depth."""

    epsilon: Bit
    prefix: tuple[Bit, ...]
    continuation_pair_depth: int
    outputs: tuple[int, ...]

    @property
    def digest(self) -> str:
        width = 2 * self.continuation_pair_depth
        byte_width = max(1, (width + 7) // 8)
        payload = b"".join(
            output.to_bytes(byte_width, "little") for output in self.outputs
        )
        return hashlib.sha256(payload).hexdigest()


def residual_signature(
    epsilon: int | bool,
    prefix: Sequence[int | bool],
    continuation_pair_depth: int,
) -> ResidualSignature:
    """Compute ``rho_w^(d)`` in canonical integer-mask continuation order."""

    phase = checked_bit(epsilon)
    prefix_bits = tuple(checked_bit(value) for value in prefix)
    if len(prefix_bits) % 2:
        raise ValueError("residual prefixes must have even length")
    if continuation_pair_depth < 0:
        raise ValueError("continuation_pair_depth must be nonnegative")
    continuation_width = 2 * continuation_pair_depth
    outputs: list[int] = []
    for mask in range(1 << continuation_width):
        continuation = tuple(
            (mask >> index) & 1 for index in range(continuation_width)
        )
        outputs.append(
            pack_bits(future_output(phase, prefix_bits, continuation))
        )
    return ResidualSignature(
        phase,
        prefix_bits,
        continuation_pair_depth,
        tuple(outputs),
    )


def partition_prefixes(
    epsilon: int | bool,
    pair_count: int,
    continuation_pair_depth: int,
) -> dict[tuple[int, ...], tuple[tuple[Bit, ...], ...]]:
    """Group fixed-length prefixes by exact bounded residual equality."""

    classes: dict[tuple[int, ...], list[tuple[Bit, ...]]] = defaultdict(list)
    for prefix in all_even_prefixes(pair_count):
        signature = residual_signature(
            epsilon, prefix, continuation_pair_depth
        )
        classes[signature.outputs].append(prefix)
    return {
        key: tuple(sorted(prefixes))
        for key, prefixes in classes.items()
    }


@dataclass(frozen=True)
class DecisionDagStats:
    """Size data for a reduced ordered multi-terminal decision diagram."""

    variable_order: tuple[str, ...]
    internal_node_count: int
    terminal_count: int

    @property
    def total_node_count(self) -> int:
        return self.internal_node_count + self.terminal_count


def reduced_ordered_decision_dag(outputs: Sequence[int]) -> DecisionDagStats:
    """Build a canonical reduced ordered multi-terminal decision DAG.

    The table length must be a power of two. Variables are ordered
    ``z_1,z_2,...`` and table mask bit ``i-1`` is ``z_i``.
    """

    table = tuple(int(value) for value in outputs)
    if not table or len(table) & (len(table) - 1):
        raise ValueError("outputs length must be a nonzero power of two")
    variable_count = len(table).bit_length() - 1
    terminal_ids: dict[int, int] = {}
    unique_nodes: dict[tuple[int, int, int], int] = {}
    memo: dict[tuple[int, tuple[int, ...]], int] = {}

    def terminal(value: int) -> int:
        if value not in terminal_ids:
            terminal_ids[value] = -(len(terminal_ids) + 1)
        return terminal_ids[value]

    def build(level: int, subtable: tuple[int, ...]) -> int:
        key = (level, subtable)
        if key in memo:
            return memo[key]
        if level == variable_count:
            assert len(subtable) == 1
            node_id = terminal(subtable[0])
            memo[key] = node_id
            return node_id
        low = subtable[0::2]
        high = subtable[1::2]
        low_id = build(level + 1, low)
        high_id = build(level + 1, high)
        if low_id == high_id:
            memo[key] = low_id
            return low_id
        node_key = (level, low_id, high_id)
        if node_key not in unique_nodes:
            unique_nodes[node_key] = len(unique_nodes) + 1
        node_id = unique_nodes[node_key]
        memo[key] = node_id
        return node_id

    build(0, table)
    return DecisionDagStats(
        tuple(f"z_{index}" for index in range(1, variable_count + 1)),
        len(unique_nodes),
        len(terminal_ids),
    )


def same_depth_transition_conflicts(
    epsilon: int | bool,
    pair_count: int,
    continuation_pair_depth: int,
) -> tuple[dict[str, Any], ...]:
    """Find failures of same-depth closure in a bounded partition."""

    if continuation_pair_depth < 1:
        return ()
    partition = partition_prefixes(
        epsilon, pair_count, continuation_pair_depth
    )
    conflicts: list[dict[str, Any]] = []
    for prefixes in partition.values():
        if len(prefixes) < 2:
            continue
        for input_pair in INPUT_PAIRS:
            outcomes: dict[
                tuple[tuple[Bit, Bit], tuple[int, ...]],
                tuple[Bit, ...],
            ] = {}
            for prefix in prefixes:
                child = prefix + input_pair
                outcome = (
                    emitted_pair(epsilon, prefix, input_pair),
                    residual_signature(
                        epsilon, child, continuation_pair_depth
                    ).outputs,
                )
                if outcome not in outcomes:
                    outcomes[outcome] = prefix
            if len(outcomes) > 1:
                representatives = list(outcomes.items())
                first_outcome, first_prefix = representatives[0]
                second_outcome, second_prefix = representatives[1]
                first_child = first_outcome[1]
                second_child = second_outcome[1]
                distinguishing_mask = next(
                    mask
                    for mask, (left, right) in enumerate(
                        zip(first_child, second_child)
                    )
                    if left != right
                )
                width = 2 * continuation_pair_depth
                conflicts.append(
                    {
                        "phase": int(epsilon),
                        "pair_count": pair_count,
                        "depth": continuation_pair_depth,
                        "input_pair": bits_to_string(input_pair),
                        "prefix_a": bits_to_string(first_prefix),
                        "prefix_b": bits_to_string(second_prefix),
                        "emission_a": bits_to_string(first_outcome[0]),
                        "emission_b": bits_to_string(second_outcome[0]),
                        "distinguishing_child_continuation": bits_to_string(
                            unpack_bits(distinguishing_mask, width)
                        ),
                        "child_output_a": bits_to_string(
                            unpack_bits(
                                first_child[distinguishing_mask], width
                            )
                        ),
                        "child_output_b": bits_to_string(
                            unpack_bits(
                                second_child[distinguishing_mask], width
                            )
                        ),
                    }
                )
                break
    return tuple(conflicts)


def verify_lower_depth_transition_closure(
    epsilon: int | bool,
    pair_count: int,
    continuation_pair_depth: int,
) -> int:
    """Verify the proved depth-drop transition property exactly."""

    if continuation_pair_depth < 1:
        raise ValueError("depth-drop closure requires depth at least one")
    partition = partition_prefixes(
        epsilon, pair_count, continuation_pair_depth
    )
    checked = 0
    for prefixes in partition.values():
        for input_pair in INPUT_PAIRS:
            expected_emission: tuple[Bit, Bit] | None = None
            expected_child: tuple[int, ...] | None = None
            for prefix in prefixes:
                emission = emitted_pair(epsilon, prefix, input_pair)
                child = residual_signature(
                    epsilon,
                    prefix + input_pair,
                    continuation_pair_depth - 1,
                ).outputs
                if expected_emission is None:
                    expected_emission = emission
                    expected_child = child
                else:
                    assert emission == expected_emission
                    assert child == expected_child
                checked += 1
    return checked


def growth_record(
    epsilon: int,
    pair_count: int,
    continuation_pair_depth: int,
) -> dict[str, Any]:
    started = time.perf_counter()
    partition = partition_prefixes(
        epsilon, pair_count, continuation_pair_depth
    )
    previous_partition = (
        partition_prefixes(
            epsilon, pair_count, continuation_pair_depth - 1
        )
        if continuation_pair_depth > 1
        else None
    )
    refinement_verified = True
    strict_refinement_count = 0
    if previous_partition is not None:
        previous_class_for_prefix = {
            prefix: signature
            for signature, prefixes in previous_partition.items()
            for prefix in prefixes
        }
        for prefixes in partition.values():
            previous_classes = {
                previous_class_for_prefix[prefix] for prefix in prefixes
            }
            if len(previous_classes) != 1:
                refinement_verified = False
        strict_refinement_count = len(partition) - len(previous_partition)
    state_catalogue: list[dict[str, Any]] = []
    dag_stats: list[DecisionDagStats] = []
    for signature_outputs, prefixes in partition.items():
        representative = min(prefixes)
        stats = reduced_ordered_decision_dag(signature_outputs)
        dag_stats.append(stats)
        signature = ResidualSignature(
            epsilon,
            representative,
            continuation_pair_depth,
            signature_outputs,
        )
        state_catalogue.append(
            {
                "minimal_prefix_representative": bits_to_string(
                    representative
                ),
                "class_size": len(prefixes),
                "signature_sha256": signature.digest,
                "emissions": {
                    bits_to_string(input_pair): bits_to_string(
                        emitted_pair(epsilon, representative, input_pair)
                    )
                    for input_pair in INPUT_PAIRS
                },
                "mtbdd_internal_nodes": stats.internal_node_count,
                "mtbdd_terminal_nodes": stats.terminal_count,
            }
        )
    conflicts = same_depth_transition_conflicts(
        epsilon, pair_count, continuation_pair_depth
    )
    elapsed = time.perf_counter() - started
    return {
        "status": "OBSERVED",
        "phase": epsilon,
        "prefix_pair_count": pair_count,
        "continuation_pair_depth": continuation_pair_depth,
        "prefix_count": 4**pair_count,
        "signature_count": len(partition),
        "refines_depth_minus_one": refinement_verified,
        "new_classes_from_depth_minus_one": strict_refinement_count,
        "state_catalogue": sorted(
            state_catalogue,
            key=lambda state: state["minimal_prefix_representative"],
        ),
        "representation": "canonical truth table plus reduced ordered MTBDD",
        "variable_order": [
            f"z_{index}"
            for index in range(1, 2 * continuation_pair_depth + 1)
        ],
        "mtbdd_internal_nodes": {
            "minimum": min(
                (stats.internal_node_count for stats in dag_stats),
                default=0,
            ),
            "maximum": max(
                (stats.internal_node_count for stats in dag_stats),
                default=0,
            ),
            "sum": sum(stats.internal_node_count for stats in dag_stats),
        },
        "mtbdd_terminal_nodes": {
            "minimum": min(
                (stats.terminal_count for stats in dag_stats), default=0
            ),
            "maximum": max(
                (stats.terminal_count for stats in dag_stats), default=0
            ),
            "sum": sum(stats.terminal_count for stats in dag_stats),
        },
        "same_depth_transition_conflict_count": len(conflicts),
        "first_same_depth_conflict": conflicts[0] if conflicts else None,
        "lower_depth_transition_checks": (
            verify_lower_depth_transition_closure(
                epsilon, pair_count, continuation_pair_depth
            )
            if continuation_pair_depth >= 1
            else 0
        ),
        "runtime_seconds": elapsed,
        "process_peak_rss_kib": resource.getrusage(
            resource.RUSAGE_SELF
        ).ru_maxrss,
    }


def generate_growth_data(max_pairs: int, max_depth: int) -> dict[str, Any]:
    records = [
        growth_record(epsilon, pair_count, depth)
        for epsilon in (0, 1)
        for pair_count in range(max_pairs + 1)
        for depth in range(1, max_depth + 1)
    ]
    return {
        "status": "OBSERVED",
        "environment": {
            "python": sys.version,
            "platform": platform.platform(),
        },
        "scope": {
            "phases": [0, 1],
            "prefix_pair_count": [0, max_pairs],
            "continuation_pair_depth": [1, max_depth],
        },
        "records": records,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-pairs", type=int, default=4)
    parser.add_argument("--max-depth", type=int, default=3)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    payload = generate_growth_data(args.max_pairs, args.max_depth)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
