from __future__ import annotations

import itertools
import sys
from pathlib import Path

EXPERIMENTS = Path(__file__).resolve().parents[1] / "experiments"
sys.path.insert(0, str(EXPERIMENTS))

from build_block_transducer import (  # noqa: E402
    BLOCKS,
    finite_height_counts,
    periodic_graph,
    strongly_connected_components,
)
from check_eventual_zero_tail import ConeCNF  # noqa: E402
from p2_common import (  # noqa: E402
    alternating,
    configuration_from_word,
    simulate_finite,
    triple_is_legal,
)


def test_periodic_graph_matches_all_64_triples() -> None:
    graph = periodic_graph()
    encoded = {
        (state[0], state[1], target[1])
        for state, targets in graph.items()
        for target in targets
    }
    direct = {
        triple
        for triple in itertools.product(BLOCKS, repeat=3)
        if triple_is_legal(*triple)
    }
    assert encoded == direct
    assert len(encoded) == 16


def test_periodic_graph_scc_snapshot() -> None:
    components = strongly_connected_components(periodic_graph())
    cyclic = [
        component
        for component in components
        if len(component) > 1
        or any(node in periodic_graph()[node] for node in component)
    ]
    assert len(components) == 15
    assert len(cyclic) == 2


def test_finite_height_left_permutivity_count() -> None:
    assert finite_height_counts(4) == {
        "height": 4,
        "columns": 16,
        "legal_triples": 512,
        "left_reconstructions": 512,
    }


def clause_satisfied(clause: tuple[int, ...], assignment: dict[int, int]) -> bool:
    return any(
        assignment[abs(literal)] == int(literal > 0)
        for literal in clause
    )


def brute_query(pattern: str, horizon: int, tail_entry: int) -> bool:
    width = 2 * horizon + 1
    for word in itertools.product((0, 1), repeat=width):
        if any(
            word[position + horizon]
            for position in range(-horizon, -tail_entry + 1)
        ):
            continue
        rows = simulate_finite(configuration_from_word(word, -horizon), horizon)
        if all(
            rows[time].get(0, 0) == alternating(pattern, time)
            for time in range(horizon + 1)
        ):
            return True
    return False


def test_cone_cnf_accepts_exactly_literal_small_patches() -> None:
    for encoding, pattern, horizon, entry in itertools.product(
        ("prime6", "table8"), ("01", "10"), range(1, 4), range(1, 4)
    ):
        if entry > horizon + 1:
            continue
        cnf = ConeCNF(pattern, horizon, entry, encoding)
        accepted = False
        width = 2 * horizon + 1
        for word in itertools.product((0, 1), repeat=width):
            rows = simulate_finite(configuration_from_word(word, -horizon), horizon)
            assignment: dict[int, int] = {}
            for (time, position), variable in cnf.variables.items():
                assignment[variable] = rows[time].get(position, 0)
            if all(clause_satisfied(clause, assignment) for clause in cnf.iter_clauses()):
                accepted = True
                break
        assert accepted == brute_query(pattern, horizon, entry)
