#!/usr/bin/env python3
"""Finite local transducer beside a prescribed periodic Rule 30 column.

For a_t=x_0(t), b_t=x_1(t), and c_t=x_2(t), the update at column one is

    b_{t+1} = a_t XOR (b_t OR c_t).

The graph here records exactly when some c_t exists for one such update.
It is a necessary local projection, not a zero-tail or full-spacetime model.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import platform
from collections import Counter
from pathlib import Path
from typing import Iterable, Sequence

Bit = int
Node = tuple[int, Bit]


def rule30(left: Bit, centre: Bit, right: Bit) -> Bit:
    return left ^ (centre | right)


def admissible_right_inputs(
    centre: Bit, neighbour: Bit, neighbour_next: Bit
) -> tuple[Bit, ...]:
    return tuple(
        right
        for right in (0, 1)
        if rule30(centre, neighbour, right) == neighbour_next
    )


def locally_admissible(
    centre: Bit, neighbour: Bit, neighbour_next: Bit
) -> bool:
    return bool(
        admissible_right_inputs(centre, neighbour, neighbour_next)
    )


def reconstructed_left(
    centre: Bit, centre_next: Bit, right_neighbour: Bit
) -> Bit:
    return centre_next ^ (centre | right_neighbour)


def binary_words(length: int) -> Iterable[tuple[Bit, ...]]:
    return itertools.product((0, 1), repeat=length)


def least_cyclic_period(word: Sequence[Bit]) -> int:
    for period in range(1, len(word) + 1):
        if len(word) % period == 0 and all(
            word[index] == word[(index + period) % len(word)]
            for index in range(len(word))
        ):
            return period
    raise AssertionError("word length is always a cyclic period")


def graph(
    centre_word: Sequence[Bit],
) -> dict[Node, tuple[Node, ...]]:
    period = len(centre_word)
    if period < 1:
        raise ValueError("centre word must be nonempty")
    result: dict[Node, tuple[Node, ...]] = {}
    for phase in range(period):
        for neighbour in (0, 1):
            successors = [
                ((phase + 1) % period, neighbour_next)
                for neighbour_next in (0, 1)
                if locally_admissible(
                    centre_word[phase], neighbour, neighbour_next
                )
            ]
            result[(phase, neighbour)] = tuple(successors)
    return result


def strongly_connected_components(
    adjacency: dict[Node, tuple[Node, ...]]
) -> list[tuple[Node, ...]]:
    index = 0
    stack: list[Node] = []
    on_stack: set[Node] = set()
    indices: dict[Node, int] = {}
    lowlinks: dict[Node, int] = {}
    components: list[tuple[Node, ...]] = []

    def visit(node: Node) -> None:
        nonlocal index
        indices[node] = index
        lowlinks[node] = index
        index += 1
        stack.append(node)
        on_stack.add(node)
        for successor in adjacency[node]:
            if successor not in indices:
                visit(successor)
                lowlinks[node] = min(
                    lowlinks[node], lowlinks[successor]
                )
            elif successor in on_stack:
                lowlinks[node] = min(
                    lowlinks[node], indices[successor]
                )
        if lowlinks[node] != indices[node]:
            return
        component: list[Node] = []
        while True:
            member = stack.pop()
            on_stack.remove(member)
            component.append(member)
            if member == node:
                break
        components.append(tuple(sorted(component)))

    for node in sorted(adjacency):
        if node not in indices:
            visit(node)
    return sorted(components)


def component_is_recurrent(
    component: Sequence[Node],
    adjacency: dict[Node, tuple[Node, ...]],
) -> bool:
    members = set(component)
    return len(component) > 1 or any(
        node in adjacency[node] for node in members
    )


def component_has_internal_branch(
    component: Sequence[Node],
    adjacency: dict[Node, tuple[Node, ...]],
) -> bool:
    members = set(component)
    return any(
        len({successor for successor in adjacency[node] if successor in members})
        >= 2
        for node in members
    )


def prefix_counts(
    centre_word: Sequence[Bit], maximum_length: int
) -> list[int]:
    """Count locally admissible b_0...b_(n-1) words."""
    if maximum_length < 1:
        raise ValueError("maximum length must be positive")
    adjacency = graph(centre_word)
    counts: dict[Node, int] = {(0, bit): 1 for bit in (0, 1)}
    result = [sum(counts.values())]
    for _length in range(2, maximum_length + 1):
        successors: dict[Node, int] = {}
        for node, count in counts.items():
            for successor in adjacency[node]:
                successors[successor] = (
                    successors.get(successor, 0) + count
                )
        counts = successors
        result.append(sum(counts.values()))
    return result


def cyclic_neighbour_is_admissible(
    centre_word: Sequence[Bit], neighbour_word: Sequence[Bit]
) -> bool:
    period = len(centre_word)
    total = len(neighbour_word)
    return all(
        locally_admissible(
            centre_word[time % period],
            neighbour_word[time],
            neighbour_word[(time + 1) % total],
        )
        for time in range(total)
    )


def transducer_record(
    centre_word: Sequence[Bit], prefix_length: int
) -> dict[str, object]:
    adjacency = graph(centre_word)
    components = strongly_connected_components(adjacency)
    recurrent = [
        component
        for component in components
        if component_is_recurrent(component, adjacency)
    ]
    branching = [
        component
        for component in recurrent
        if component_has_internal_branch(component, adjacency)
    ]
    assert bool(branching) == any(centre_word)
    edges = sum(len(successors) for successors in adjacency.values())
    return {
        "centre_word": "".join(map(str, centre_word)),
        "word_length": len(centre_word),
        "least_centre_period": least_cyclic_period(centre_word),
        "states": len(adjacency),
        "edges": edges,
        "scc_sizes": sorted(len(component) for component in components),
        "recurrent_scc_sizes": sorted(
            len(component) for component in recurrent
        ),
        "internally_branching_recurrent_sccs": len(branching),
        "local_graph_supports_non_eventually_periodic_neighbour_paths": bool(
            branching
        ),
        "locally_admissible_prefix_counts": prefix_counts(
            centre_word, prefix_length
        ),
    }


def build_report(
    max_period: int,
    prefix_blocks: int,
    source_commit: str,
    command: str,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    if max_period < 1 or prefix_blocks < 1:
        raise ValueError("bounds must be positive")
    rows: list[dict[str, object]] = []
    for period in range(1, max_period + 1):
        for word in binary_words(period):
            rows.append(
                transducer_record(word, prefix_blocks * period)
            )
    summary = Counter(
        (
            int(row["word_length"]),
            bool(
                row[
                    "local_graph_supports_non_eventually_periodic_neighbour_paths"
                ]
            ),
        )
        for row in rows
    )
    known_centre = (1, 0)
    known_right = (1, 0, 0, 1)
    assert cyclic_neighbour_is_admissible(known_centre, known_right)
    known_left = tuple(
        reconstructed_left(
            known_centre[time % 2],
            known_centre[(time + 1) % 2],
            known_right[time],
        )
        for time in range(4)
    )
    assert known_left == (1, 1, 1, 0)
    report: dict[str, object] = {
        "claim_status": "OBSERVED_EXHAUSTIVE_LOCAL_GRAPH_ENUMERATION",
        "source_commit": source_commit,
        "model": (
            "necessary and one-step-complete local projection of the update "
            "at column 1 beside a prescribed periodic column 0"
        ),
        "not_encoded": [
            "a complete right half-plane",
            "a genuine initial row",
            "a fixed left zero tail",
            "a fixed right zero tail",
            "one finite-support configuration persisting for all time",
        ],
        "proved_local_relation": {
            "claim_status": "PROVED",
            "statement": (
                "An edge b_t -> b_(t+1) exists iff some c_t satisfies "
                "b_(t+1)=a_t XOR (b_t OR c_t). If b_t=0 both successor "
                "bits are possible; if b_t=1 the successor is 1-a_t."
            ),
        },
        "proved_general_scc_classification": {
            "claim_status": "PROVED",
            "statement": (
                "The local graph supports a non-eventually-periodic "
                "neighbour path iff the periodic centre word contains a 1. "
                "For the all-zero word a path switches from b=0 to b=1 at "
                "most once. For a nonzero word all 2p states are strongly "
                "connected and every b=0 state has two internal successors."
            ),
        },
        "graph_warning": {
            "claim_status": "REFUTED",
            "statement": (
                "Finiteness of a directed graph alone does not force all "
                "infinite paths to be eventually periodic. An internally "
                "branching recurrent SCC supports non-eventually-periodic "
                "paths."
            ),
        },
        "parameter_ranges": {
            "centre_word_lengths": [1, max_period],
            "all_binary_words": True,
            "prefix_blocks": prefix_blocks,
        },
        "word_counts_by_length_and_branching": {
            str(period): {
                "branching": summary[(period, True)],
                "nonbranching": summary[(period, False)],
            }
            for period in range(1, max_period + 1)
        },
        "known_period_seven_projection": {
            "centre_word": "10",
            "right_neighbour_word": "1001",
            "reconstructed_left_word": "".join(map(str, known_left)),
            "right_word_locally_admissible": True,
        },
        "python": platform.python_version(),
        "random_seed": None,
        "command": command,
        "independent_validation": (
            "tests compare every graph edge with literal enumeration of c_t, "
            "brute-force all neighbour words for small prefix counts, and "
            "check the period-seven traces"
        ),
        "records": rows,
    }
    encoded = json.dumps(
        report, sort_keys=True, separators=(",", ":")
    ).encode()
    report["content_sha256_without_hash_field"] = hashlib.sha256(
        encoded
    ).hexdigest()
    return report, rows


def write_csv(path: Path, rows: Sequence[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "centre_word",
        "word_length",
        "least_centre_period",
        "states",
        "edges",
        "scc_sizes",
        "recurrent_scc_sizes",
        "internally_branching_recurrent_sccs",
        "local_graph_supports_non_eventually_periodic_neighbour_paths",
        "locally_admissible_prefix_counts",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-period", type=int, default=8)
    parser.add_argument("--prefix-blocks", type=int, default=4)
    parser.add_argument("--source-commit", default="WORKTREE")
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--csv", type=Path, required=True)
    args = parser.parse_args()
    command = (
        "python3 research/width2_lifting/scripts/neighbour_transducer.py "
        f"--max-period {args.max_period} "
        f"--prefix-blocks {args.prefix_blocks} "
        f"--source-commit {args.source_commit} "
        f"--json {args.json} --csv {args.csv}"
    )
    report, rows = build_report(
        args.max_period,
        args.prefix_blocks,
        args.source_commit,
        command,
    )
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    write_csv(args.csv, rows)


if __name__ == "__main__":
    main()
