#!/usr/bin/env python3
"""Validated bounded SAT search for finite-support width-two lifting prefixes.

The query is an exact finite light cone with an asymmetric initial support
[-L, R].  It can require a centre period (or exact least period) on a finite
time window and require a left or right adjacent pair to fail every tested
period q <= Q on that same window.

No finite query produced here is an infinite counterexample.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import platform
import subprocess
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

Bit = int
Side = Literal["left", "right"]

RULE30_TABLE = (0, 1, 1, 1, 1, 0, 0, 0)


def rule30_table(left: Bit, centre: Bit, right: Bit) -> Bit:
    return RULE30_TABLE[4 * left + 2 * centre + right]


def rule30_boolean(left: Bit, centre: Bit, right: Bit) -> Bit:
    return left ^ (centre | right)


def inverse_left(next_centre: Bit, centre: Bit, right: Bit) -> Bit:
    return next_centre ^ (centre | right)


def evolve(initial: set[int], horizon: int) -> list[set[int]]:
    """Literal sparse evolution, independent of the CNF clauses."""
    rows = [set(initial)]
    for _time in range(horizon):
        row = rows[-1]
        if not row:
            rows.append(set())
            continue
        successor = {
            position
            for position in range(min(row) - 1, max(row) + 2)
            if rule30_table(
                int(position - 1 in row),
                int(position in row),
                int(position + 1 in row),
            )
        }
        rows.append(successor)
    return rows


def trace(rows: list[set[int]], position: int) -> tuple[Bit, ...]:
    return tuple(int(position in row) for row in rows)


def pair_positions(side: Side) -> tuple[int, int]:
    return (-1, 0) if side == "left" else (0, 1)


def proper_divisors(period: int) -> list[int]:
    return [
        candidate
        for candidate in range(1, period)
        if period % candidate == 0
    ]


def is_periodic_on_window(
    sequence: tuple[object, ...],
    period: int,
    transient: int,
    horizon: int,
) -> bool:
    if not (0 <= transient <= horizon):
        raise ValueError("invalid time window")
    if period < 1 or transient + period > horizon:
        raise ValueError("period must have at least one comparison")
    return all(
        sequence[time] == sequence[time + period]
        for time in range(transient, horizon - period + 1)
    )


def direct_predicate(
    rows: list[set[int]],
    centre_period: int,
    transient: int,
    horizon: int,
    exact_centre_period: bool,
    side: Side,
    avoid_pair_periods_through: int,
) -> bool:
    if not rows[0]:
        return False
    centre = trace(rows, 0)
    if not is_periodic_on_window(
        centre, centre_period, transient, horizon
    ):
        return False
    if exact_centre_period and any(
        is_periodic_on_window(centre, divisor, transient, horizon)
        for divisor in proper_divisors(centre_period)
    ):
        return False
    left, right = pair_positions(side)
    pair = tuple(zip(trace(rows, left), trace(rows, right), strict=True))
    return all(
        not is_periodic_on_window(pair, period, transient, horizon)
        for period in range(1, avoid_pair_periods_through + 1)
    )


@dataclass
class CNF:
    clauses: list[list[int]] = field(default_factory=list)
    names: dict[str, int] = field(default_factory=dict)

    def variable(self, name: str) -> int:
        if name not in self.names:
            self.names[name] = len(self.names) + 1
        return self.names[name]

    @property
    def variable_count(self) -> int:
        return len(self.names)

    def add(self, *literals: int) -> None:
        self.clauses.append(list(literals))

    def render(self) -> str:
        lines = [f"p cnf {self.variable_count} {len(self.clauses)}"]
        lines.extend(" ".join(map(str, clause)) + " 0" for clause in self.clauses)
        return "\n".join(lines) + "\n"


@dataclass
class EncodedQuery:
    cnf: CNF
    cells: dict[tuple[int, int], int]
    xor_definitions: list[tuple[int, int | None, int | None]]
    left_support: int
    right_support: int
    centre_period: int
    transient: int
    horizon: int
    exact_centre_period: bool
    side: Side
    avoid_pair_periods_through: int


def forbidden_clause(
    cnf: CNF, assignments: list[tuple[int | None, Bit]]
) -> None:
    """Forbid one assignment; ``None`` is the constant zero."""
    clause: list[int] = []
    for variable, value in assignments:
        if variable is None:
            if value != 0:
                return
            continue
        clause.append(-variable if value else variable)
    cnf.add(*clause)


def add_xor(
    cnf: CNF,
    first: int | None,
    second: int | None,
    name: str,
    definitions: list[tuple[int, int | None, int | None]],
) -> int:
    difference = cnf.variable(name)
    definitions.append((difference, first, second))
    for a, b, d in itertools.product((0, 1), repeat=3):
        if d != (a ^ b):
            forbidden_clause(
                cnf,
                [(first, a), (second, b), (difference, d)],
            )
    return difference


def encode_query(
    left_support: int,
    right_support: int,
    centre_period: int,
    transient: int,
    horizon: int,
    exact_centre_period: bool,
    side: Side,
    avoid_pair_periods_through: int,
) -> EncodedQuery:
    if min(left_support, right_support) < 0:
        raise ValueError("support radii must be nonnegative")
    if centre_period < 1:
        raise ValueError("centre period must be positive")
    if transient < 0 or transient + centre_period > horizon:
        raise ValueError("centre period has no comparison in the window")
    if (
        avoid_pair_periods_through < 1
        or transient + avoid_pair_periods_through > horizon
    ):
        raise ValueError("tested pair periods must have comparisons")
    if side not in ("left", "right"):
        raise ValueError("side must be left or right")

    cnf = CNF()
    cells: dict[tuple[int, int], int] = {}
    for time_index in range(horizon + 1):
        for position in range(
            -left_support - time_index,
            right_support + time_index + 1,
        ):
            cells[(time_index, position)] = cnf.variable(
                f"x_{time_index}_{position}"
            )

    cnf.add(
        *[
            cells[(0, position)]
            for position in range(-left_support, right_support + 1)
        ]
    )

    for time_index in range(1, horizon + 1):
        previous_lo = -left_support - (time_index - 1)
        previous_hi = right_support + (time_index - 1)
        for position in range(
            -left_support - time_index,
            right_support + time_index + 1,
        ):
            inputs = [
                cells.get((time_index - 1, position - 1))
                if previous_lo <= position - 1 <= previous_hi
                else None,
                cells.get((time_index - 1, position))
                if previous_lo <= position <= previous_hi
                else None,
                cells.get((time_index - 1, position + 1))
                if previous_lo <= position + 1 <= previous_hi
                else None,
            ]
            output = cells[(time_index, position)]
            for left, centre, right in itertools.product((0, 1), repeat=3):
                bad_output = 1 - rule30_table(left, centre, right)
                forbidden_clause(
                    cnf,
                    [
                        (inputs[0], left),
                        (inputs[1], centre),
                        (inputs[2], right),
                        (output, bad_output),
                    ],
                )

    for time_index in range(transient, horizon - centre_period + 1):
        first = cells[(time_index, 0)]
        second = cells[(time_index + centre_period, 0)]
        cnf.add(-first, second)
        cnf.add(first, -second)

    xor_definitions: list[tuple[int, int | None, int | None]] = []

    def require_nonperiod(
        positions: tuple[int, ...], period: int, label: str
    ) -> None:
        differences: list[int] = []
        for position in positions:
            for time_index in range(transient, horizon - period + 1):
                differences.append(
                    add_xor(
                        cnf,
                        cells.get((time_index, position)),
                        cells.get((time_index + period, position)),
                        f"d_{label}_{position}_{time_index}",
                        xor_definitions,
                    )
                )
        if not differences:
            raise ValueError("nonperiod constraint has no comparisons")
        cnf.add(*differences)

    if exact_centre_period:
        for divisor in proper_divisors(centre_period):
            require_nonperiod((0,), divisor, f"centre_{divisor}")

    positions = pair_positions(side)
    for period in range(1, avoid_pair_periods_through + 1):
        require_nonperiod(positions, period, f"pair_{side}_{period}")

    return EncodedQuery(
        cnf=cnf,
        cells=cells,
        xor_definitions=xor_definitions,
        left_support=left_support,
        right_support=right_support,
        centre_period=centre_period,
        transient=transient,
        horizon=horizon,
        exact_centre_period=exact_centre_period,
        side=side,
        avoid_pair_periods_through=avoid_pair_periods_through,
    )


def assignment_for_rows(
    query: EncodedQuery, rows: list[set[int]]
) -> set[int]:
    positive: set[int] = set()
    for (time_index, position), variable in query.cells.items():
        if position in rows[time_index]:
            positive.add(variable)
    for difference, first, second in query.xor_definitions:
        if (first is not None and first in positive) ^ (
            second is not None and second in positive
        ):
            positive.add(difference)
    return positive


def assignment_satisfies(cnf: CNF, positive: set[int]) -> bool:
    return all(
        any(
            (literal > 0 and literal in positive)
            or (literal < 0 and -literal not in positive)
            for literal in clause
        )
        for clause in cnf.clauses
    )


def parse_model(output: str) -> set[int]:
    positive: set[int] = set()
    saw_model = False
    for line in output.splitlines():
        if not line.startswith("v "):
            continue
        saw_model = True
        for token in line.split()[1:]:
            literal = int(token)
            if literal > 0:
                positive.add(literal)
    if not saw_model:
        raise ValueError("SAT output contained no model lines")
    return positive


def solve_query(
    query: EncodedQuery,
    solver: Path,
    seed: int,
    timeout_seconds: float,
) -> tuple[str, float, set[int] | None, str]:
    with tempfile.TemporaryDirectory(prefix="width2-lifting-") as directory:
        cnf_path = Path(directory) / "query.cnf"
        cnf_path.write_text(query.cnf.render(), encoding="ascii")
        command = [str(solver), f"--seed={seed}", str(cnf_path)]
        started = time.monotonic()
        try:
            completed = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=timeout_seconds,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return "UNKNOWN_TIMEOUT", time.monotonic() - started, None, " ".join(command)
        elapsed = time.monotonic() - started
        combined = completed.stdout + "\n" + completed.stderr
        if completed.returncode == 10 and "s SATISFIABLE" in combined:
            return "SAT", elapsed, parse_model(combined), " ".join(command)
        if completed.returncode == 20 and "s UNSATISFIABLE" in combined:
            return "UNSAT", elapsed, None, " ".join(command)
        return (
            f"UNKNOWN_EXIT_{completed.returncode}",
            elapsed,
            None,
            " ".join(command),
        )


def replay_model(query: EncodedQuery, model: set[int]) -> dict[str, object]:
    initial = {
        position
        for position in range(-query.left_support, query.right_support + 1)
        if query.cells[(0, position)] in model
    }
    rows = evolve(initial, query.horizon)
    expected = assignment_for_rows(query, rows)
    if not assignment_satisfies(query.cnf, expected):
        raise AssertionError("literal replay does not satisfy generated CNF")
    if not direct_predicate(
        rows,
        query.centre_period,
        query.transient,
        query.horizon,
        query.exact_centre_period,
        query.side,
        query.avoid_pair_periods_through,
    ):
        raise AssertionError("literal replay does not satisfy direct predicate")
    for key, variable in query.cells.items():
        if (variable in model) != (variable in expected):
            raise AssertionError(f"solver/replay cell mismatch at {key}")
    left, right = pair_positions(query.side)
    return {
        "initial_ones": sorted(initial),
        "initial_weight": len(initial),
        "centre_trace": "".join(map(str, trace(rows, 0))),
        "pair_trace": "".join(
            f"{a}{b}"
            for a, b in zip(
                trace(rows, left), trace(rows, right), strict=True
            )
        ),
        "replay": "VERIFIED",
    }


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def solver_version(solver: Path) -> str:
    completed = subprocess.run(
        [str(solver), "--version"],
        capture_output=True,
        text=True,
        check=False,
    )
    return (completed.stdout + completed.stderr).strip()


def certify_case(args: argparse.Namespace) -> dict[str, object]:
    """Emit and independently check one bounded UNSAT instance."""
    query = encode_query(
        args.left_support,
        args.right_support,
        args.centre_period,
        args.transient,
        args.horizon,
        args.exact_centre_period,
        args.side,
        args.q_max,
    )
    solver = args.solver.resolve()
    checker = args.checker.resolve()
    mode = "exact" if args.exact_centre_period else "dividing"
    stem = (
        f"p{args.centre_period:02d}-L{args.left_support:02d}"
        f"-R{args.right_support:02d}-T{args.transient:02d}"
        f"-H{args.horizon:03d}-{mode}-{args.side}-q{args.q_max:02d}"
    )
    args.output_dir.mkdir(parents=True, exist_ok=True)
    cnf_path = args.output_dir / f"{stem}.cnf"
    proof_path = args.output_dir / f"{stem}.drat"
    core_path = args.output_dir / f"{stem}.core.cnf"
    log_path = args.output_dir / f"{stem}.log"
    record_path = args.output_dir / f"{stem}.json"
    cnf_path.write_text(query.cnf.render(), encoding="ascii")

    solver_command = [
        str(solver),
        f"--seed={args.seed}",
        "--checkproof=3",
        "--no-binary",
        str(cnf_path),
        str(proof_path),
    ]
    started = time.monotonic()
    solved = subprocess.run(
        solver_command,
        capture_output=True,
        text=True,
        timeout=args.timeout_seconds,
        check=False,
    )
    solver_elapsed = time.monotonic() - started
    solver_output = solved.stdout + solved.stderr
    solver_unsat = (
        solved.returncode == 20 and "s UNSATISFIABLE" in solver_output
    )

    checker_command = [
        str(checker),
        str(cnf_path),
        str(proof_path),
        "-c",
        str(core_path),
    ]
    checked: subprocess.CompletedProcess[str] | None = None
    checker_elapsed: float | None = None
    if solver_unsat and proof_path.exists():
        started = time.monotonic()
        checked = subprocess.run(
            checker_command,
            capture_output=True,
            text=True,
            timeout=args.timeout_seconds,
            check=False,
        )
        checker_elapsed = time.monotonic() - started
    checker_output = (
        "" if checked is None else checked.stdout + checked.stderr
    )
    verified = bool(
        checked is not None
        and checked.returncode == 0
        and "s VERIFIED" in checker_output
    )
    log_path.write_text(
        "===== CADICAL =====\n"
        + solver_output
        + "\n===== DRAT-TRIM =====\n"
        + checker_output,
        encoding="utf-8",
    )

    def artifact(path: Path) -> dict[str, object] | None:
        if not path.exists():
            return None
        return {
            "path": str(path),
            "bytes": path.stat().st_size,
            "sha256": file_sha256(path),
        }

    record: dict[str, object] = {
        "claim_status": (
            "PROVED_BOUNDED_UNSAT"
            if verified
            else "UNKNOWN_CERTIFICATE_NOT_VERIFIED"
        ),
        "scope_warning": (
            "This proves only the stated finite CNF UNSAT; it is not an "
            "infinite lifting theorem or a finite-support counterexample result."
        ),
        "source_commit": args.source_commit,
        "model": "finite-support configuration on the bi-infinite zero background",
        "boundary_condition": (
            "initial support is contained in [-L,R], with exact zero background"
        ),
        "query": {
            "p": args.centre_period,
            "L": args.left_support,
            "R": args.right_support,
            "transient": args.transient,
            "inclusive_horizon": args.horizon,
            "centre_mode": mode,
            "pair_side": args.side,
            "excluded_pair_periods": [1, args.q_max],
            "variables": query.cnf.variable_count,
            "clauses": len(query.cnf.clauses),
        },
        "encoding": (
            "eight forbidden truth-table rows per Rule 30 transition, "
            "equality clauses for the centre, and XOR witnesses for "
            "failure of each tested pair period"
        ),
        "solver": {
            "name": "CaDiCaL",
            "path": str(solver),
            "version": solver_version(solver),
            "sha256": file_sha256(solver),
            "seed": args.seed,
            "returncode": solved.returncode,
            "reported_unsat": solver_unsat,
            "runtime_seconds": round(solver_elapsed, 6),
            "command": solver_command,
        },
        "checker": {
            "name": "drat-trim",
            "path": str(checker),
            "sha256": file_sha256(checker),
            "returncode": None if checked is None else checked.returncode,
            "reported_verified": verified,
            "runtime_seconds": (
                None
                if checker_elapsed is None
                else round(checker_elapsed, 6)
            ),
            "command": checker_command,
        },
        "artifacts": {
            "cnf": artifact(cnf_path),
            "proof": artifact(proof_path),
            "core": artifact(core_path),
            "log": artifact(log_path),
        },
        "independent_validation": (
            "The encoding is exhaustively compared with a literal simulator "
            "on all small configurations in test_finite_support_search.py; "
            "drat-trim independently checked this saved CNF and DRAT proof."
        ),
        "python": platform.python_version(),
    }
    record_path.write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    if not verified:
        raise RuntimeError(
            f"certificate did not verify; inspect {record_path} and {log_path}"
        )
    return record


def run_grid(args: argparse.Namespace) -> dict[str, object]:
    solver = args.solver.resolve()
    cases: list[dict[str, object]] = []
    for period in range(args.p_min, args.p_max + 1):
        horizon = args.transient + args.horizon_factor * period + args.horizon_extra
        q_max = min(args.q_max, horizon - args.transient)
        for left_support in range(args.left_max + 1):
            for right_support in range(args.right_max + 1):
                for exact in (False, True):
                    for side in ("left", "right"):
                        query = encode_query(
                            left_support,
                            right_support,
                            period,
                            args.transient,
                            horizon,
                            exact,
                            side,
                            q_max,
                        )
                        status, elapsed, model, command = solve_query(
                            query,
                            solver,
                            args.seed,
                            args.timeout_seconds,
                        )
                        case: dict[str, object] = {
                            "p": period,
                            "L": left_support,
                            "R": right_support,
                            "transient": args.transient,
                            "horizon": horizon,
                            "centre_mode": "exact" if exact else "dividing",
                            "pair_side": side,
                            "pair_periods_excluded": [1, q_max],
                            "variables": query.cnf.variable_count,
                            "clauses": len(query.cnf.clauses),
                            "status": status,
                            "runtime_seconds": round(elapsed, 6),
                            "solver_command_template": command.replace(
                                command.split()[-1], "QUERY.cnf"
                            ),
                        }
                        if status == "SAT":
                            assert model is not None
                            case.update(replay_model(query, model))
                            case["claim_status"] = "OBSERVED_SAT_REPLAY_VERIFIED"
                        elif status == "UNSAT":
                            case["claim_status"] = (
                                "OBSERVED_SOLVER_UNSAT_UNCERTIFIED"
                            )
                        else:
                            case["claim_status"] = "UNKNOWN"
                        cases.append(case)
    counts: dict[str, int] = {}
    for case in cases:
        status = str(case["status"])
        counts[status] = counts.get(status, 0) + 1
    payload: dict[str, object] = {
        "claim_status": "OBSERVED_BOUNDED_EXPERIMENT",
        "source_commit": args.source_commit,
        "model": "finite-support configuration on the bi-infinite zero background",
        "boundary_condition": "exact finite light cone; implicit zero outside initial support",
        "hypothesis": (
            "centre is p-periodic on the stated finite window; adjacent pair "
            "fails every tested q-period on that window"
        ),
        "parameter_ranges": {
            "p": [args.p_min, args.p_max],
            "L": [0, args.left_max],
            "R": [0, args.right_max],
            "transient": args.transient,
            "horizon_formula": (
                f"T + {args.horizon_factor}*p + {args.horizon_extra}"
            ),
            "pair_q_max": args.q_max,
            "centre_modes": ["period_dividing_p", "exact_p"],
            "pair_sides": ["left", "right"],
        },
        "solver": {
            "path": str(solver),
            "version": solver_version(solver),
            "sha256": file_sha256(solver),
            "seed": args.seed,
            "timeout_seconds_per_case": args.timeout_seconds,
        },
        "python": platform.python_version(),
        "command": args.invoked_command,
        "case_counts": counts,
        "cases": cases,
        "independent_validation": (
            "all SAT models replayed with a literal sparse simulator; unit "
            "tests exhaust every initial configuration on small cones and "
            "compare the CNF truth value with the direct predicate"
        ),
        "certificate_policy": (
            "grid UNSAT statuses are solver observations, not certificate-verified"
        ),
        "random_seed": args.seed,
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    payload["content_sha256_without_hash_field"] = hashlib.sha256(encoded).hexdigest()
    return payload


def write_grid_csv(path: Path, cases: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "p",
        "L",
        "R",
        "transient",
        "horizon",
        "centre_mode",
        "pair_side",
        "pair_periods_excluded",
        "variables",
        "clauses",
        "status",
        "claim_status",
        "runtime_seconds",
        "initial_weight",
        "initial_ones",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(cases)


def main() -> None:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="mode", required=True)
    grid = subparsers.add_parser("grid")
    grid.add_argument("--p-min", type=int, default=2)
    grid.add_argument("--p-max", type=int, default=4)
    grid.add_argument("--left-max", type=int, default=3)
    grid.add_argument("--right-max", type=int, default=3)
    grid.add_argument("--transient", type=int, default=0)
    grid.add_argument("--horizon-factor", type=int, default=3)
    grid.add_argument("--horizon-extra", type=int, default=6)
    grid.add_argument("--q-max", type=int, default=6)
    grid.add_argument("--solver", type=Path, default=Path("/home/cliff/opt/bin/cadical"))
    grid.add_argument("--seed", type=int, default=30)
    grid.add_argument("--timeout-seconds", type=float, default=10.0)
    grid.add_argument("--source-commit", default="WORKTREE")
    grid.add_argument("--json", type=Path, required=True)
    grid.add_argument("--csv", type=Path, required=True)
    certify = subparsers.add_parser("certify")
    certify.add_argument("--left-support", type=int, required=True)
    certify.add_argument("--right-support", type=int, required=True)
    certify.add_argument("--centre-period", type=int, required=True)
    certify.add_argument("--transient", type=int, required=True)
    certify.add_argument("--horizon", type=int, required=True)
    certify.add_argument("--exact-centre-period", action="store_true")
    certify.add_argument("--side", choices=("left", "right"), required=True)
    certify.add_argument("--q-max", type=int, required=True)
    certify.add_argument(
        "--solver",
        type=Path,
        default=Path("/home/cliff/opt/bin/cadical"),
    )
    certify.add_argument(
        "--checker",
        type=Path,
        default=Path("/home/cliff/opt/bin/drat-trim"),
    )
    certify.add_argument("--seed", type=int, default=30)
    certify.add_argument("--timeout-seconds", type=float, default=60.0)
    certify.add_argument("--source-commit", default="WORKTREE")
    certify.add_argument(
        "--output-dir",
        type=Path,
        default=Path("research/width2_lifting/certificates"),
    )
    args = parser.parse_args()
    if args.mode == "grid":
        args.invoked_command = (
            "python3 research/width2_lifting/scripts/finite_support_search.py grid "
            f"--p-min {args.p_min} --p-max {args.p_max} "
            f"--left-max {args.left_max} --right-max {args.right_max} "
            f"--transient {args.transient} "
            f"--horizon-factor {args.horizon_factor} "
            f"--horizon-extra {args.horizon_extra} --q-max {args.q_max} "
            f"--solver {args.solver} --seed {args.seed} "
            f"--timeout-seconds {args.timeout_seconds} "
            f"--source-commit {args.source_commit} "
            f"--json {args.json} --csv {args.csv}"
        )
        report = run_grid(args)
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(
            json.dumps(report, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        write_grid_csv(args.csv, report["cases"])  # type: ignore[arg-type]
    elif args.mode == "certify":
        record = certify_case(args)
        print(json.dumps(record, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
