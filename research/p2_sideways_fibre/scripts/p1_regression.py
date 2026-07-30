"""Period-one regression controls for the independent reconstruction kernel."""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from itertools import product

from .finite_cone_reconstruction import completion_prefix
from .rule30_literal import Bit, SparseRow, centre_trace


def constant_one_formula(distance: int) -> Bit:
    """The proved constant-one fibre: ``y_k=1`` exactly for even ``k``."""

    if distance < 1:
        raise ValueError("distance must be positive")
    return int(distance % 2 == 0)


def constant_zero_formula(right_positive: Sequence[int], distance: int) -> Bit:
    """The proved prefix-OR/first-one formula for the zero-centre fibre."""

    if distance < 1 or distance > len(right_positive):
        raise ValueError("distance must index the supplied right prefix")
    prefix = tuple(int(bit) for bit in right_positive[:distance])
    if any(bit not in (0, 1) for bit in prefix):
        raise ValueError("right_positive must contain bits")
    if distance % 2 == 1:
        return int(any(prefix))
    return int(prefix[-1] == 1 and not any(prefix[:-1]))


def reconstructed_constant_fibre(
    centre_value: int, right_positive: Sequence[int]
) -> tuple[Bit, ...]:
    """Reconstruct a constant-centre initial left prefix."""

    if centre_value not in (0, 1):
        raise ValueError("centre_value must be a bit")
    centre = (centre_value,) * (len(right_positive) + 1)
    return completion_prefix(centre, right_positive)


def predicted_asymmetric_horizon(ell: int, r: int) -> int:
    """The proved exact formula for ``M_1(ell,r)``."""

    if ell < 0 or r < 0:
        raise ValueError("support parameters must be nonnegative")
    if r == 0:
        return ell if ell % 2 == 0 else ell - 1
    return max(ell, r - 2)


def finite_box_configurations(ell: int, r: int) -> Iterator[SparseRow]:
    """Enumerate all nonzero rows supported within ``[-ell,r]``."""

    if ell < 0 or r < 0:
        raise ValueError("support parameters must be nonnegative")
    positions = tuple(range(-ell, r + 1))
    for values in product((0, 1), repeat=len(positions)):
        if any(values):
            yield {
                position: 1
                for position, value in zip(positions, values)
                if value
            }


def one_step_agreement_horizon(initial: SparseRow, search_depth: int) -> int:
    """Return first centre disagreement time minus one, through a safe cutoff."""

    if search_depth < 0:
        raise ValueError("search_depth must be nonnegative")
    trace = centre_trace(initial, search_depth + 1)
    for time, (current, following) in enumerate(zip(trace, trace[1:])):
        if current != following:
            return time - 1
    return search_depth


def exhaustive_asymmetric_horizon(ell: int, r: int) -> int:
    """Compute the exact maximum using a cutoff beyond the proved prediction."""

    prediction = predicted_asymmetric_horizon(ell, r)
    search_depth = prediction + 1
    return max(
        one_step_agreement_horizon(initial, search_depth)
        for initial in finite_box_configurations(ell, r)
    )
