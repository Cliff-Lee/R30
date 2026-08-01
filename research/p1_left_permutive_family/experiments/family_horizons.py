"""The proved exact period-one horizon table for the elementary family."""

from __future__ import annotations

from .c1_periodicity import FAMILY
from .one_sided_fibres import proved_left_axis_horizon


def family_horizon(rule: int, ell: int, r: int) -> int | None:
    """Return ``M_1^F(ell,r)``; ``None`` denotes infinity."""

    if rule not in FAMILY:
        raise ValueError("rule is not in the campaign family")
    if ell < 0 or r < 0:
        raise ValueError("support parameters must be nonnegative")
    if rule == 30:
        if r == 0:
            return ell if ell % 2 == 0 else ell - 1
        return max(ell, r - 2)
    if rule in (60, 150):
        return None
    if rule == 90:
        if ell >= 1 and r >= 1:
            return None
        return proved_left_axis_horizon(rule, max(ell, r))
    if rule in (120, 180, 240):
        if r >= 1:
            return None
        return proved_left_axis_horizon(rule, ell)
    if rule == 210:
        if ell >= 1 and r >= 1:
            return None
        if r == 0:
            return proved_left_axis_horizon(rule, ell)
        return r - 2
    raise AssertionError("unreachable")
