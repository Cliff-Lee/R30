"""Incremental Z3 encoding for exact bounded centre agreement."""

from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter
from typing import Any


def _z3() -> Any:
    try:
        import z3  # type: ignore[import-not-found]
    except ImportError as error:
        raise RuntimeError(
            "Z3 is optional; install it with `python -m pip install -e '.[sat]'`"
        ) from error
    return z3


@dataclass(frozen=True, slots=True)
class Z3CheckResult:
    status: str
    initial_ones: tuple[int, ...] | None
    runtime_seconds: float
    statistics: dict[str, str]
    reason_unknown: str | None


class IncrementalRule30Z3:
    """Incrementally grow H while reusing all previously unfolded time layers."""

    def __init__(self, p: int, width: int, *, seed: int = 30, timeout_ms: int | None = None):
        if p < 1:
            raise ValueError("p must be at least one")
        if width < 0:
            raise ValueError("W must be nonnegative")
        self.z3 = _z3()
        self.p = p
        self.width = width
        self.seed = seed
        self.solver = self.z3.Solver()
        self.solver.set(random_seed=seed)
        if timeout_ms is not None:
            self.solver.set(timeout=timeout_ms)
        initial = {
            i: self.z3.Bool(self._name(0, i)) for i in range(-width, width + 1)
        }
        self.rows: list[dict[int, Any]] = [initial]
        self.solver.add(self.z3.Or(*initial.values()))
        self.horizon = -1

    @staticmethod
    def _name(time: int, coordinate: int) -> str:
        side = "p" if coordinate >= 0 else "m"
        return f"r_{time}_{side}{abs(coordinate)}"

    def _ensure_time(self, target_time: int) -> None:
        while len(self.rows) <= target_time:
            time = len(self.rows)
            previous = self.rows[-1]
            current: dict[int, Any] = {}
            for coordinate in range(-self.width - time, self.width + time + 1):
                output = self.z3.Bool(self._name(time, coordinate))
                left = previous.get(coordinate - 1, self.z3.BoolVal(False))
                centre = previous.get(coordinate, self.z3.BoolVal(False))
                right = previous.get(coordinate + 1, self.z3.BoolVal(False))
                self.solver.add(output == self.z3.Xor(left, self.z3.Or(centre, right)))
                current[coordinate] = output
            self.rows.append(current)

    def extend(self, horizon: int) -> None:
        """Add exactly the new layers and centre equalities needed for H."""

        if horizon < 0:
            raise ValueError("H must be nonnegative")
        if horizon <= self.horizon:
            return
        self._ensure_time(horizon + self.p)
        for s in range(self.horizon + 1, horizon + 1):
            self.solver.add(self.rows[s][0] == self.rows[s + self.p][0])
        self.horizon = horizon

    def check(self, horizon: int) -> Z3CheckResult:
        if horizon < self.horizon:
            raise ValueError(
                "an incremental solver cannot check a smaller H after stronger "
                "constraints were added; create a fresh encoder"
            )
        self.extend(horizon)
        started = perf_counter()
        answer = self.solver.check()
        runtime = perf_counter() - started
        status = str(answer)
        initial_ones: tuple[int, ...] | None = None
        reason: str | None = None
        if answer == self.z3.sat:
            model = self.solver.model()
            initial_ones = tuple(
                i
                for i, variable in sorted(self.rows[0].items())
                if self.z3.is_true(model.eval(variable, model_completion=True))
            )
        elif answer == self.z3.unknown:
            reason = self.solver.reason_unknown()
        stats: dict[str, str] = {}
        statistics = self.solver.statistics()
        for key in statistics.keys():
            stats[key] = str(statistics.get_key_value(key))
        return Z3CheckResult(status, initial_ones, runtime, stats, reason)

    def smt2(self) -> str:
        """Return the complete current assertion set for audit/debugging."""

        return self.solver.to_smt2()
