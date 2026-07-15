"""Resumable deterministic parameter sweeps with parent-only artifact writes."""

from __future__ import annotations

import csv
import hashlib
import json
import multiprocessing
from itertools import product
from pathlib import Path
from typing import Any

from .artifacts import run_id, solve_run, write_json_atomic


def parse_int_set(specification: str) -> list[int]:
    """Parse comma-separated integers and inclusive ranges such as 1-4,8."""

    values: set[int] = set()
    for piece in specification.split(","):
        piece = piece.strip()
        if not piece:
            continue
        if "-" in piece[1:]:
            left, right = piece.split("-", 1)
            start, stop = int(left), int(right)
            if stop < start:
                raise ValueError(f"descending range is not allowed: {piece}")
            values.update(range(start, stop + 1))
        else:
            values.add(int(piece))
    if not values:
        raise ValueError("parameter set must not be empty")
    return sorted(values)


def deterministic_seed(base_seed: int, p: int, width: int, horizon: int) -> int:
    payload = f"{base_seed}:{p}:{width}:{horizon}".encode("ascii")
    offset = int.from_bytes(hashlib.sha256(payload).digest()[:4], "big")
    return (base_seed + offset) % (2**31 - 1)


def _worker(task: dict[str, Any]) -> tuple[dict[str, Any], str | None]:
    return solve_run(**task)


def _record_summary(record: dict[str, Any], path: Path) -> dict[str, Any]:
    parameters = record["parameters"]
    analysis = record.get("analysis") or {}
    model = record.get("model") or {}
    return {
        "p": parameters["p"],
        "W": parameters["support_half_width"],
        "H": parameters["horizon"],
        "seed": parameters["seed"],
        "backend": record["solver"]["backend"],
        "status": record["status"],
        "runtime_seconds": record["solver"]["runtime_seconds"],
        "model_ones": " ".join(map(str, model.get("ones", []))),
        "first_centre_disagreement": analysis.get("first_centre_disagreement"),
        "extends_to_doubled_horizon": analysis.get("extends_to_doubled_horizon"),
        "artifact": str(path),
    }


def run_sweep(
    *,
    p_values: list[int],
    width_values: list[int],
    horizon_values: list[int],
    output_directory: str | Path,
    jobs: int,
    base_seed: int,
    timeout_ms: int | None,
    motif_radius: int,
    resume: bool = True,
) -> dict[str, Any]:
    """Run the Cartesian product and rebuild a stable CSV summary."""

    if jobs < 1:
        raise ValueError("jobs must be at least one")
    output = Path(output_directory)
    runs = output / "runs"
    runs.mkdir(parents=True, exist_ok=True)
    specifications: list[tuple[dict[str, Any], Path]] = []
    for p, width, horizon in product(p_values, width_values, horizon_values):
        seed = deterministic_seed(base_seed, p, width, horizon)
        identifier = run_id(p=p, width=width, horizon=horizon, backend="z3", seed=seed)
        path = runs / f"{identifier}.json"
        task = {
            "p": p,
            "width": width,
            "horizon": horizon,
            "backend": "z3",
            "seed": seed,
            "timeout_ms": timeout_ms,
            "motif_radius": motif_radius,
        }
        specifications.append((task, path))

    completed: dict[Path, dict[str, Any]] = {}
    pending: list[tuple[dict[str, Any], Path]] = []
    for task, path in specifications:
        if resume and path.exists():
            try:
                candidate = json.loads(path.read_text(encoding="utf-8"))
                expected_id = path.stem
                if candidate.get("run_id") == expected_id:
                    completed[path] = candidate
                    continue
            except (json.JSONDecodeError, OSError):
                pass
        pending.append((task, path))

    if pending:
        if jobs == 1:
            iterator = map(_worker, (task for task, _ in pending))
            for (_, path), (record, _) in zip(pending, iterator, strict=True):
                write_json_atomic(path, record)
                completed[path] = record
        else:
            context = multiprocessing.get_context("spawn")
            with context.Pool(processes=jobs) as pool:
                iterator = pool.imap(_worker, (task for task, _ in pending))
                for (_, path), (record, _) in zip(pending, iterator, strict=True):
                    write_json_atomic(path, record)
                    completed[path] = record

    summaries = [
        _record_summary(completed[path], path)
        for _, path in specifications
        if path in completed
    ]
    csv_path = output / "summary.csv"
    fieldnames = list(summaries[0]) if summaries else [
        "p", "W", "H", "seed", "backend", "status", "runtime_seconds",
        "model_ones", "first_centre_disagreement", "extends_to_doubled_horizon", "artifact",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summaries)
    manifest = {
        "schema_version": 1,
        "parameters": {
            "p": p_values,
            "W": width_values,
            "H": horizon_values,
            "base_seed": base_seed,
            "timeout_ms": timeout_ms,
            "motif_radius": motif_radius,
        },
        "planned_runs": len(specifications),
        "completed_runs": len(summaries),
        "new_runs": len(pending),
        "summary_csv": str(csv_path),
    }
    write_json_atomic(output / "manifest.json", manifest)
    return manifest
