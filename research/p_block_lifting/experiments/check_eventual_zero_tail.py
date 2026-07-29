#!/usr/bin/env python3
"""Bounded SAT checks for an eventually-zero initial left tail.

For horizon T and entry distance e, the query fixes the centre trace through
time T and fixes x_j^0=0 for -T <= j <= -e.  The nearer cells
-e+1,...,-1 and all right-hand cells in the dependency cone are free.  Thus a
SAT answer is an exact finite-cone witness, while UNSAT proves only this
explicitly bounded assertion.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any

from p2_common import alternating, rule30

Clause = tuple[int, ...]


class ConeCNF:
    def __init__(self, pattern: str, horizon: int, tail_entry: int):
        if pattern not in {"01", "10"}:
            raise ValueError("pattern must be 01 or 10")
        if horizon < 1:
            raise ValueError("horizon must be positive")
        if not 1 <= tail_entry <= horizon + 1:
            raise ValueError("tail_entry must lie in [1,horizon+1]")
        self.pattern = pattern
        self.horizon = horizon
        self.tail_entry = tail_entry
        self.variables: dict[tuple[int, int], int] = {}
        next_variable = 1
        for time_index in range(horizon + 1):
            radius = horizon - time_index
            for position in range(-radius, radius + 1):
                self.variables[(time_index, position)] = next_variable
                next_variable += 1
        self.num_variables = next_variable - 1

    @staticmethod
    def forbidden_assignment_clause(
        variables: tuple[int, int, int, int],
        assignment: tuple[int, int, int, int],
    ) -> Clause:
        return tuple(
            -variable if value else variable
            for variable, value in zip(variables, assignment, strict=True)
        )

    def iter_clauses(self):
        horizon = self.horizon
        for time_index in range(horizon):
            next_radius = horizon - time_index - 1
            for position in range(-next_radius, next_radius + 1):
                variables = (
                    self.variables[(time_index, position - 1)],
                    self.variables[(time_index, position)],
                    self.variables[(time_index, position + 1)],
                    self.variables[(time_index + 1, position)],
                )
                for left in (0, 1):
                    for centre in (0, 1):
                        for right in (0, 1):
                            correct = rule30(left, centre, right)
                            incorrect = 1 ^ correct
                            yield self.forbidden_assignment_clause(
                                variables, (left, centre, right, incorrect)
                            )
        for time_index in range(horizon + 1):
            variable = self.variables[(time_index, 0)]
            yield (variable if alternating(self.pattern, time_index) else -variable,)
        for position in range(-horizon, -self.tail_entry + 1):
            yield (-self.variables[(0, position)],)

    @property
    def num_transition_cells(self) -> int:
        return self.horizon * self.horizon

    @property
    def num_clauses(self) -> int:
        tail_units = self.horizon - self.tail_entry + 1
        return 8 * self.num_transition_cells + self.horizon + 1 + tail_units

    def write_dimacs(self, path: Path) -> None:
        with path.open("w", encoding="ascii") as handle:
            handle.write(f"p cnf {self.num_variables} {self.num_clauses}\n")
            for clause in self.iter_clauses():
                handle.write(" ".join(map(str, clause)))
                handle.write(" 0\n")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def cadical_version(executable: str) -> str:
    result = subprocess.run(
        [executable, "--version"], check=True, capture_output=True, text=True
    )
    return result.stdout.strip()


def solve_query(
    pattern: str,
    horizon: int,
    tail_entry: int,
    *,
    proof_path: Path | None = None,
    keep_cnf: Path | None = None,
    time_limit: int | None = None,
) -> dict[str, Any]:
    executable = shutil.which("cadical")
    if executable is None:
        raise RuntimeError("cadical is not available")
    cnf = ConeCNF(pattern, horizon, tail_entry)
    with tempfile.TemporaryDirectory(prefix="p2-tail-") as temporary:
        temporary_path = Path(temporary)
        cnf_path = temporary_path / "query.cnf"
        cnf.write_dimacs(cnf_path)
        if keep_cnf is not None:
            keep_cnf.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(cnf_path, keep_cnf)
        command = [
            executable,
            "--seed=0",
            "--checkproof=3",
            "--no-binary",
            "-q",
        ]
        if time_limit is not None:
            command.extend(["-t", str(time_limit)])
        command.append(str(cnf_path))
        if proof_path is not None:
            proof_path.parent.mkdir(parents=True, exist_ok=True)
            command.append(str(proof_path))
        started = time.monotonic()
        result = subprocess.run(command, capture_output=True, text=True)
        elapsed = time.monotonic() - started
        if result.returncode == 10:
            status = "SAT"
        elif result.returncode == 20:
            status = "UNSAT"
        elif result.returncode == 0:
            status = "UNKNOWN"
        else:
            raise RuntimeError(
                f"CaDiCaL failed with {result.returncode}: "
                f"{result.stdout}\n{result.stderr}"
            )
        report: dict[str, Any] = {
            "status": status,
            "pattern": pattern,
            "inclusive_horizon": horizon,
            "tail_entry_distance": tail_entry,
            "fixed_zero_initial_interval": (
                None
                if tail_entry == horizon + 1
                else [-horizon, -tail_entry]
            ),
            "variables": cnf.num_variables,
            "clauses": cnf.num_clauses,
            "transition_cells": cnf.num_transition_cells,
            "solver": "CaDiCaL",
            "solver_version": cadical_version(executable),
            "seed": 0,
            "command_options": ["--seed=0", "--checkproof=3", "--no-binary", "-q"],
            "elapsed_seconds": round(elapsed, 6),
            "platform": platform.platform(),
        }
        if time_limit is not None:
            report["time_limit_seconds"] = time_limit
            report["command_options"].extend(["-t", str(time_limit)])
        if keep_cnf is not None:
            report["cnf_path"] = str(keep_cnf)
            report["cnf_sha256"] = sha256(keep_cnf)
        if status != "UNSAT" and proof_path is not None and proof_path.exists():
            proof_path.unlink()
        if status == "UNSAT" and proof_path is not None and proof_path.exists():
            report["certificate_path"] = str(proof_path)
            report["certificate_sha256"] = sha256(proof_path)
            report["certificate_format"] = "text DRAT"
            report["certificate_generation_check"] = (
                "CaDiCaL --checkproof=3 enabled; independent drat-trim "
                "verification remains required"
            )
        return report


def minimum_tail_entry(
    pattern: str, horizon: int, time_limit: int | None
) -> tuple[int | None, list[dict[str, Any]]]:
    low, high = 1, horizon + 1
    queries: list[dict[str, Any]] = []
    while low < high:
        midpoint = (low + high) // 2
        result = solve_query(
            pattern, horizon, midpoint, time_limit=time_limit
        )
        queries.append(result)
        if result["status"] == "SAT":
            high = midpoint
        elif result["status"] == "UNSAT":
            low = midpoint + 1
        else:
            return None, queries
    if not any(
        query["tail_entry_distance"] == low for query in queries
    ):
        queries.append(
            solve_query(pattern, horizon, low, time_limit=time_limit)
        )
    final_status = next(
        query for query in queries if query["tail_entry_distance"] == low
    )["status"]
    if final_status == "UNKNOWN":
        return None, queries
    assert final_status == "SAT"
    return low, queries


def bounded_report(
    pattern: str,
    depth: int,
    *,
    tail_entry: int | None,
    emit_certificate: bool,
    cert_dir: Path,
    time_limit: int | None,
) -> dict[str, Any]:
    if tail_entry is not None:
        proof = (
            cert_dir / f"tail-{pattern}-T{depth:03d}-e{tail_entry:03d}.drat"
            if emit_certificate
            else None
        )
        cnf_path = (
            cert_dir / f"tail-{pattern}-T{depth:03d}-e{tail_entry:03d}.cnf"
            if emit_certificate
            else None
        )
        return solve_query(
            pattern,
            depth,
            tail_entry,
            proof_path=proof,
            keep_cnf=cnf_path,
            time_limit=time_limit,
        )

    minimum, queries = minimum_tail_entry(pattern, depth, time_limit)
    if minimum is None:
        return {
            "status": "OBSERVED_BOUNDED_TIMEOUT",
            "scope": (
                "The exact finite-cone query reached the per-instance time "
                "limit. No SAT or UNSAT conclusion and no certificate is claimed."
            ),
            "pattern": pattern,
            "inclusive_horizon": depth,
            "queries": queries,
        }
    report: dict[str, Any] = {
        "status": "OBSERVED_BOUNDED_CLASSIFICATION",
        "scope": (
            "Exact finite-cone SAT classification only. It is not an "
            "unbounded eventual-tail theorem."
        ),
        "pattern": pattern,
        "inclusive_horizon": depth,
        "minimum_sat_tail_entry_distance": minimum,
        "maximum_unsat_tail_entry_distance": minimum - 1,
        "monotonicity": (
            "Increasing the entry distance removes initial-zero unit clauses."
        ),
        "queries": queries,
    }
    if emit_certificate and minimum > 1:
        entry = minimum - 1
        stem = f"tail-{pattern}-T{depth:03d}-e{entry:03d}"
        certified = solve_query(
            pattern,
            depth,
            entry,
            proof_path=cert_dir / f"{stem}.drat",
            keep_cnf=cert_dir / f"{stem}.cnf",
            time_limit=time_limit,
        )
        assert certified["status"] == "UNSAT"
        report["boundary_unsat_instance"] = certified
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pattern", choices=("01", "10"), default="01")
    parser.add_argument("--depth", type=int, default=200)
    parser.add_argument("--engine", choices=("sat", "bdd"), default="sat")
    parser.add_argument("--tail-entry", type=int)
    parser.add_argument("--emit", type=Path)
    parser.add_argument("--emit-certificate", action="store_true")
    parser.add_argument(
        "--time-limit",
        type=int,
        default=60,
        help="per-CaDiCaL-query wall-clock limit in seconds",
    )
    parser.add_argument(
        "--cert-dir", type=Path, default=Path("research/p_block_lifting/certs")
    )
    args = parser.parse_args()
    if args.engine == "bdd":
        report: dict[str, Any] = {
            "status": "OBSERVED_SKIPPED",
            "engine": "BDD",
            "reason": (
                "No BDD package is installed. The script does not relabel the "
                "SAT encoding or the restricted four-symbol graph as a BDD."
            ),
            "fallback_command": (
                f"{Path(__file__).name} --pattern {args.pattern} "
                f"--depth {args.depth} --engine sat"
            ),
        }
    else:
        report = bounded_report(
            args.pattern,
            args.depth,
            tail_entry=args.tail_entry,
            emit_certificate=args.emit_certificate,
            cert_dir=args.cert_dir,
            time_limit=args.time_limit,
        )
        report["engine"] = "SAT"
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.emit:
        args.emit.parent.mkdir(parents=True, exist_ok=True)
        args.emit.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
