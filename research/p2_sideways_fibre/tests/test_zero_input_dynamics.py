from __future__ import annotations

from research.p2_sideways_fibre.scripts.zero_input_dynamics import (
    first_bounded_zero_cycle,
    longest_zero_pair_run,
    zero_tail_output_pairs,
)
from research.p2_sideways_fibre.experiments.long_zero_tail_probe import (
    prior_long_run_regressions,
)


def test_zero_tail_output_is_aligned_after_prefix() -> None:
    assert zero_tail_output_pairs(0, (), 4) == (
        (1, 0),
        (0, 0),
        (0, 0),
        (1, 0),
    )
    assert zero_tail_output_pairs(1, (), 4) == (
        (1, 1),
        (0, 0),
        (0, 1),
        (1, 0),
    )


def test_longest_zero_pair_run_uses_first_maximal_start() -> None:
    outputs = ((0, 0), (0, 0), (1, 0), (0, 0), (0, 0))
    assert longest_zero_pair_run(outputs) == (0, 2)


def test_depth_one_zero_cycles_are_explicitly_bounded_artifacts() -> None:
    phase_zero = first_bounded_zero_cycle(0, 3, 3, 16)
    phase_one = first_bounded_zero_cycle(1, 3, 3, 16)
    assert phase_zero is not None
    assert phase_one is not None
    assert phase_zero["continuation_pair_depth"] == 1
    assert phase_one["continuation_pair_depth"] == 1
    assert any(
        output != "00"
        for output in phase_zero["literal_following_outputs"]
    )
    assert any(
        output != "00"
        for output in phase_one["literal_following_outputs"]
    )


def test_prior_long_zero_runs_are_independently_recovered() -> None:
    records = prior_long_run_regressions()
    assert [record["zero_run_length_bits"] for record in records] == [15, 17]
