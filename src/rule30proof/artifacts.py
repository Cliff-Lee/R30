"""Stable JSON artifacts for individual bounded solver runs."""

from __future__ import annotations

import json
import os
import platform
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .analysis import analyze_model
from .cadical import solve_cadical
from .verify import verify_sat_model
from .z3backend import IncrementalRule30Z3

SCHEMA_VERSION = 1


def _git_revision() -> str | None:
    try:
        return subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def environment_metadata() -> dict[str, Any]:
    return {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "git_revision": _git_revision(),
    }


def run_id(*, p: int, width: int, horizon: int, backend: str, seed: int) -> str:
    return f"p{p}-W{width}-H{horizon}-{backend}-seed{seed}"


def solve_run(
    *,
    p: int,
    width: int,
    horizon: int,
    backend: str = "z3",
    seed: int = 30,
    timeout_ms: int | None = None,
    motif_radius: int = 3,
    dimacs_path: str | Path | None = None,
    cadical_executable: str = "cadical",
    proof_path: str | Path | None = None,
) -> tuple[dict[str, Any], str | None]:
    """Solve once and return a complete record plus optional SMT-LIB text."""

    parameters = {
        "p": p,
        "support_half_width": width,
        "horizon": horizon,
        "seed": seed,
        "timeout_ms": timeout_ms,
        "motif_radius": motif_radius,
    }
    smt2: str | None = None
    if backend == "z3":
        encoder = IncrementalRule30Z3(p, width, seed=seed, timeout_ms=timeout_ms)
        result = encoder.check(horizon)
        smt2 = encoder.smt2()
        status = result.status
        initial = result.initial_ones
        solver = {
            "backend": "z3",
            "runtime_seconds": result.runtime_seconds,
            "statistics": result.statistics,
            "reason_unknown": result.reason_unknown,
            "log": "\n".join(
                [f"{key}: {value}" for key, value in sorted(result.statistics.items())]
                + ([f"reason_unknown: {result.reason_unknown}"] if result.reason_unknown else [])
            ),
        }
    elif backend == "cadical":
        if dimacs_path is None:
            raise ValueError("dimacs_path is required for the cadical backend")
        result = solve_cadical(
            p=p,
            width=width,
            horizon=horizon,
            dimacs_path=dimacs_path,
            executable=cadical_executable,
            seed=seed,
            proof_path=proof_path,
        )
        status = result.status
        initial = result.initial_ones
        solver = {
            "backend": "cadical",
            "runtime_seconds": result.runtime_seconds,
            "returncode": result.returncode,
            "log": result.log,
            "dimacs_path": str(dimacs_path),
            "proof_path": str(proof_path) if proof_path is not None else None,
            "proof_checked": False if proof_path is not None else None,
        }
    else:
        raise ValueError(f"unsupported backend: {backend}")

    record: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id(p=p, width=width, horizon=horizon, backend=backend, seed=seed),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "parameters": parameters,
        "status": status,
        "solver": solver,
        "environment": environment_metadata(),
        "model": None,
        "verification": None,
        "analysis": None,
    }
    if status == "sat":
        if initial is None:
            raise RuntimeError("SAT backend did not return a model")
        verification = verify_sat_model(initial, p=p, width=width, horizon=horizon)
        record["model"] = {
            "ones": list(initial),
            "dense_order": list(range(-width, width + 1)),
            "dense_bits": "".join("1" if i in initial else "0" for i in range(-width, width + 1)),
        }
        record["verification"] = verification
        record["analysis"] = analyze_model(
            initial, p=p, horizon=horizon, motif_radius=motif_radius
        )
    return record, smt2


def write_json_atomic(path: str | Path, data: Any) -> None:
    """Atomically publish a deterministic, human-readable JSON document."""

    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", dir=target.parent, delete=False, prefix=f".{target.name}."
    ) as handle:
        json.dump(data, handle, indent=2, sort_keys=True)
        handle.write("\n")
        temporary = handle.name
    os.replace(temporary, target)


def write_text_atomic(path: str | Path, text: str) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", dir=target.parent, delete=False, prefix=f".{target.name}."
    ) as handle:
        handle.write(text)
        temporary = handle.name
    os.replace(temporary, target)
