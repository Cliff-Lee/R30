"""Mandatory independent validation for configurations returned by a solver."""

from __future__ import annotations

import hashlib
from typing import Any

from .bitparallel import rows_bitparallel, trace_bitparallel
from .reference import rows_reference, trace_reference


class ModelVerificationError(AssertionError):
    """A SAT assignment failed an independent simulation check."""


def configuration_digest(initial: frozenset[int]) -> str:
    canonical = ",".join(map(str, sorted(initial))).encode("ascii")
    return hashlib.sha256(canonical).hexdigest()


def verify_sat_model(
    initial: set[int] | frozenset[int] | tuple[int, ...], *, p: int, width: int, horizon: int
) -> dict[str, Any]:
    """Check support/nonzero constraints, every row, and the complete trace condition."""

    ones = frozenset(initial)
    if not ones:
        raise ModelVerificationError("solver model violates x != 0")
    if any(abs(i) > width for i in ones):
        raise ModelVerificationError("solver model violates support bound")
    last_time = horizon + p
    reference = list(rows_reference(ones, last_time))
    packed = list(rows_bitparallel(ones, last_time))
    for time, (expected, observed_row) in enumerate(zip(reference, packed, strict=True)):
        observed = observed_row.ones()
        if expected != observed:
            raise ModelVerificationError(
                f"independent simulators disagree at row {time}: "
                f"reference={sorted(expected)}, bitparallel={sorted(observed)}"
            )
    reference_trace = trace_reference(ones, last_time)
    packed_trace = trace_bitparallel(ones, last_time)
    if reference_trace != packed_trace:
        raise ModelVerificationError("independent centre traces disagree")
    bad_times = [
        s for s in range(horizon + 1) if reference_trace[s] != reference_trace[s + p]
    ]
    if bad_times:
        raise ModelVerificationError(
            f"solver model violates centre agreement first at s={bad_times[0]}"
        )
    return {
        "verified": True,
        "simulators": ["reference-cell-array", "python-integer-bitparallel"],
        "rows_cross_checked": last_time + 1,
        "trace_entries_cross_checked": last_time + 1,
        "agreement_constraints_checked": horizon + 1,
        "configuration_sha256": configuration_digest(ones),
    }

