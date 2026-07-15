"""CaDiCaL process adapter for DIMACS instances."""

from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter

from .dimacs import CNF, write_dimacs


@dataclass(frozen=True, slots=True)
class CadicalResult:
    status: str
    initial_ones: tuple[int, ...] | None
    runtime_seconds: float
    log: str
    returncode: int


def solve_cadical(
    *,
    p: int,
    width: int,
    horizon: int,
    dimacs_path: str | Path,
    executable: str = "cadical",
    seed: int = 30,
    proof_path: str | Path | None = None,
) -> CadicalResult:
    """Generate DIMACS, run CaDiCaL, and decode the initial variables."""

    resolved = shutil.which(executable)
    if resolved is None:
        raise RuntimeError(f"CaDiCaL executable not found: {executable}")
    cnf: CNF = write_dimacs(dimacs_path, p=p, width=width, horizon=horizon)
    started = perf_counter()
    command = [resolved, f"--seed={seed}", str(dimacs_path)]
    if proof_path is not None:
        proof = Path(proof_path)
        proof.parent.mkdir(parents=True, exist_ok=True)
        command.append(str(proof))
    process = subprocess.run(command, capture_output=True, text=True, check=False)
    runtime = perf_counter() - started
    log = process.stdout + process.stderr
    true_variables: set[int] = set()
    for line in process.stdout.splitlines():
        if line.startswith("v "):
            true_variables.update(int(word) for word in line[2:].split() if int(word) > 0)
    if "s SATISFIABLE" in process.stdout:
        status = "sat"
        initial_ones = tuple(
            coordinate
            for (time, coordinate), variable in sorted(cnf.names.items())
            if time == 0 and variable in true_variables
        )
    elif "s UNSATISFIABLE" in process.stdout:
        status = "unsat"
        initial_ones = None
    else:
        status = "unknown"
        initial_ones = None
    return CadicalResult(status, initial_ones, runtime, log, process.returncode)
