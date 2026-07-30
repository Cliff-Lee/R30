from __future__ import annotations

from research.p2_sideways_fibre.scripts.residual_signatures import (
    partition_prefixes,
    reduced_ordered_decision_dag,
    residual_signature,
    verify_lower_depth_transition_closure,
)
from research.p2_sideways_fibre.scripts.state_counterexamples import (
    find_counterexample,
)


def test_signature_output_count_and_digest_are_canonical() -> None:
    signature = residual_signature(0, (0, 1), 2)
    assert len(signature.outputs) == 16
    assert len(signature.digest) == 64
    assert signature == residual_signature(0, (0, 1), 2)


def test_partition_covers_every_prefix_exactly() -> None:
    for epsilon in (0, 1):
        for pair_count in range(4):
            for depth in range(1, 4):
                partition = partition_prefixes(epsilon, pair_count, depth)
                prefixes = [
                    prefix for members in partition.values() for prefix in members
                ]
                assert len(prefixes) == 4**pair_count
                assert len(set(prefixes)) == len(prefixes)


def test_depth_drop_transition_closure() -> None:
    for epsilon in (0, 1):
        for pair_count in range(4):
            for depth in range(1, 4):
                assert verify_lower_depth_transition_closure(
                    epsilon, pair_count, depth
                ) >= 4


def test_reduced_ordered_decision_dag_reduces_constant_table() -> None:
    constant = reduced_ordered_decision_dag((3,) * 16)
    assert constant.internal_node_count == 0
    assert constant.terminal_count == 1
    nonconstant = reduced_ordered_decision_dag((0, 1, 0, 1))
    assert nonconstant.internal_node_count == 1
    assert nonconstant.terminal_count == 2
    assert nonconstant.variable_order == ("z_1", "z_2")


def test_naive_last_pair_summaries_have_exact_counterexamples() -> None:
    for summary_name in (
        "last_input_pair",
        "last_output_pair",
        "last_input_and_output_pair",
    ):
        for epsilon in (0, 1):
            example = find_counterexample(summary_name, epsilon, 4, 3)
            assert example is not None
            assert example["status"] == "REFUTED"
            assert example["future_output_a"] != example["future_output_b"]
