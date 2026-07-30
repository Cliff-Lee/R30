from __future__ import annotations

import importlib.util
import itertools
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "neighbour_transducer.py"
)
SPEC = importlib.util.spec_from_file_location("neighbour_transducer", SCRIPT)
assert SPEC and SPEC.loader
transducer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(transducer)


def test_edges_equal_literal_right_input_existence() -> None:
    for centre, neighbour, successor in itertools.product(
        (0, 1), repeat=3
    ):
        literal = tuple(
            right
            for right in (0, 1)
            if transducer.rule30(centre, neighbour, right) == successor
        )
        assert (
            transducer.admissible_right_inputs(
                centre, neighbour, successor
            )
            == literal
        )
        assert transducer.locally_admissible(
            centre, neighbour, successor
        ) == bool(literal)
    for centre in (0, 1):
        assert transducer.locally_admissible(centre, 0, 0)
        assert transducer.locally_admissible(centre, 0, 1)
        assert transducer.locally_admissible(
            centre, 1, 1 - centre
        )
        assert not transducer.locally_admissible(
            centre, 1, centre
        )


def test_prefix_counts_match_brute_force() -> None:
    for centre_word in ((0,), (1,), (0, 1), (1, 0, 1)):
        maximum = 6
        actual = transducer.prefix_counts(centre_word, maximum)
        expected = []
        for length in range(1, maximum + 1):
            count = 0
            for word in itertools.product((0, 1), repeat=length):
                if all(
                    transducer.locally_admissible(
                        centre_word[time % len(centre_word)],
                        word[time],
                        word[time + 1],
                    )
                    for time in range(length - 1)
                ):
                    count += 1
            expected.append(count)
        assert actual == expected


def test_period_seven_projection() -> None:
    centre = (1, 0)
    right = (1, 0, 0, 1)
    assert transducer.cyclic_neighbour_is_admissible(centre, right)
    left = tuple(
        transducer.reconstructed_left(
            centre[time % 2],
            centre[(time + 1) % 2],
            right[time],
        )
        for time in range(4)
    )
    assert left == (1, 1, 1, 0)


def test_sccs_partition_graph_and_detect_internal_branching() -> None:
    adjacency = transducer.graph((1, 0))
    components = transducer.strongly_connected_components(adjacency)
    members = [node for component in components for node in component]
    assert sorted(members) == sorted(adjacency)
    assert len(members) == len(set(members))
    recurrent = [
        component
        for component in components
        if transducer.component_is_recurrent(component, adjacency)
    ]
    assert any(
        transducer.component_has_internal_branch(component, adjacency)
        for component in recurrent
    )


def test_general_branching_classification_on_all_small_words() -> None:
    for period in range(1, 7):
        for centre_word in itertools.product((0, 1), repeat=period):
            record = transducer.transducer_record(
                centre_word, 2 * period
            )
            assert record[
                "local_graph_supports_non_eventually_periodic_neighbour_paths"
            ] == any(centre_word)


def test_least_cyclic_period() -> None:
    assert transducer.least_cyclic_period((0, 0, 0, 0)) == 1
    assert transducer.least_cyclic_period((1, 0, 1, 0)) == 2
    assert transducer.least_cyclic_period((1, 0, 0, 1)) == 4
