"""Independent simulator cross-checks used by tests and command-line runs."""

from __future__ import annotations

import random
from collections.abc import Iterable

from .bitparallel import rows_bitparallel, trace_bitparallel
from .reference import rows_reference, trace_reference


def assert_simulators_agree(initial: Iterable[int], steps: int) -> None:
    """Raise AssertionError at the first row or trace discrepancy."""

    ones = frozenset(initial)
    reference_rows = list(rows_reference(ones, steps))
    bit_rows = list(rows_bitparallel(ones, steps))
    if len(reference_rows) != len(bit_rows):
        raise AssertionError("simulators produced different row counts")
    for time, (reference, packed) in enumerate(zip(reference_rows, bit_rows, strict=True)):
        observed = packed.ones()
        if reference != observed:
            missing = sorted(reference - observed)
            extra = sorted(observed - reference)
            raise AssertionError(
                f"row mismatch at t={time}: missing={missing[:10]}, extra={extra[:10]}"
            )
    a = trace_reference(ones, steps)
    b = trace_bitparallel(ones, steps)
    if a != b:
        raise AssertionError(f"centre trace mismatch: reference={a}, bitparallel={b}")


def randomized_crosscheck(*, trials: int, half_width: int, steps: int, seed: int) -> None:
    """Cross-check deterministic pseudorandom nonzero configurations."""

    if trials < 0 or half_width < 0 or steps < 0:
        raise ValueError("trials, half_width and steps must be nonnegative")
    rng = random.Random(seed)
    coordinates = list(range(-half_width, half_width + 1))
    for _ in range(trials):
        initial = {i for i in coordinates if rng.getrandbits(1)}
        if coordinates and not initial:
            initial.add(coordinates[rng.randrange(len(coordinates))])
        assert_simulators_agree(initial, steps)
