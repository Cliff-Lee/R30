"""Independent CaDiCaL/DRAT-trim reruns of decisive exact UNSAT cases."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import multiprocessing
import os
import subprocess
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter
from typing import Any

from .artifacts import write_json_atomic, write_text_atomic
from .dimacs import write_dimacs


@dataclass(frozen=True, slots=True)
class CertificateTask:
    p: int
    width: int
    horizon: int
    repository: str
    cadical: str
    checker: str
    force: bool


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _certificate_record_path(repository: Path, p: int, width: int) -> Path:
    return repository / "results" / "certificates" / "records" / f"p{p:02d}-W{width:02d}.json"


def _run_certificate(task: CertificateTask) -> dict[str, Any]:
    repository = Path(task.repository)
    root = repository / "results" / "certificates"
    cnf = root / "cnf" / f"p{task.p:02d}-W{task.width:02d}-H{task.horizon:03d}.cnf"
    proof = root / "proofs" / f"p{task.p:02d}-W{task.width:02d}-H{task.horizon:03d}.drat"
    log = root / "logs" / f"p{task.p:02d}-W{task.width:02d}-H{task.horizon:03d}.log"
    record_path = _certificate_record_path(repository, task.p, task.width)
    if record_path.exists() and not task.force:
        try:
            existing = json.loads(record_path.read_text(encoding="utf-8"))
            if existing.get("certificate_study") == "cadical-drat-v1":
                return {"p": task.p, "W": task.width, "new": False, "status": existing["status"]}
        except (OSError, json.JSONDecodeError, KeyError):
            pass
    for directory in (cnf.parent, proof.parent, log.parent, record_path.parent):
        directory.mkdir(parents=True, exist_ok=True)
    built = write_dimacs(cnf, p=task.p, width=task.width, horizon=task.horizon)
    started = perf_counter()
    solver = subprocess.run(
        [task.cadical, "--seed=30", "--no-binary", str(cnf), str(proof)],
        capture_output=True,
        text=True,
        check=False,
    )
    solver_runtime = perf_counter() - started
    solver_log = solver.stdout + solver.stderr
    write_text_atomic(log, solver_log)
    solver_unsat = "s UNSATISFIABLE" in solver.stdout
    checker_result: subprocess.CompletedProcess[str] | None = None
    checker_runtime: float | None = None
    independently_checked = False
    if solver_unsat and proof.exists():
        started = perf_counter()
        checker_result = subprocess.run(
            [task.checker, str(cnf), str(proof)],
            capture_output=True,
            text=True,
            check=False,
        )
        checker_runtime = perf_counter() - started
        independently_checked = (
            checker_result.returncode == 0 and "s VERIFIED" in checker_result.stdout
        )
        with log.open("a", encoding="utf-8") as handle:
            handle.write("\n===== INDEPENDENT DRAT-TRIM CHECK =====\n")
            handle.write(checker_result.stdout)
            handle.write(checker_result.stderr)
    status = (
        "certificate-verified"
        if independently_checked
        else "proof-unchecked" if solver_unsat and proof.exists() else "solver-failed"
    )
    record = {
        "certificate_study": "cadical-drat-v1",
        "p": task.p,
        "W": task.width,
        "exact_first_unsat_horizon": task.horizon,
        "status": status,
        "solver": {
            "name": "CaDiCaL",
            "executable": task.cadical,
            "returncode": solver.returncode,
            "runtime_seconds": solver_runtime,
            "reported_unsat": solver_unsat,
        },
        "instance": {
            "path": str(cnf),
            "variables": built.variable_count,
            "clauses": len(built.clauses),
            "sha256": _sha256(cnf),
        },
        "proof": {
            "path": str(proof) if proof.exists() else None,
            "format": "plain DRAT",
            "sha256": _sha256(proof) if proof.exists() else None,
            "independently_checked": independently_checked,
        },
        "checker": {
            "name": "drat-trim",
            "executable": task.checker,
            "returncode": checker_result.returncode if checker_result else None,
            "runtime_seconds": checker_runtime,
            "reported_verified": independently_checked,
        },
        "log_path": str(log),
    }
    write_json_atomic(record_path, record)
    return {"p": task.p, "W": task.width, "new": True, "status": status}


def run_certificates(
    *,
    repository: str | Path,
    cadical: str,
    checker: str,
    jobs: int | None = None,
    force: bool = False,
) -> dict[str, Any]:
    repository = Path(repository).resolve()
    rows = list(csv.DictReader((repository / "results" / "exact_transitions.csv").open()))
    tasks = [
        CertificateTask(
            p=int(row["p"]),
            width=int(row["W"]),
            horizon=int(row["exact_first_unsat_horizon"]),
            repository=str(repository),
            cadical=cadical,
            checker=checker,
            force=force,
        )
        for row in rows
    ]
    workers = jobs or max(1, (os.cpu_count() or 2) - 1)
    counts: Counter[str] = Counter()
    new = completed = 0
    context = multiprocessing.get_context("spawn")
    with context.Pool(processes=workers) as pool:
        for result in pool.imap_unordered(_run_certificate, tasks, chunksize=1):
            completed += 1
            new += int(result["new"])
            counts[result["status"]] += 1
            print(
                f"certificate {completed}/{len(tasks)} p={result['p']} W={result['W']} "
                f"status={result['status']}",
                flush=True,
            )
    compile_certificate_status(repository)
    return {"cases": len(tasks), "new": new, "statuses": dict(counts), "workers": workers}


def compile_certificate_status(repository: str | Path) -> dict[str, int]:
    repository = Path(repository).resolve()
    records = []
    for path in sorted((repository / "results" / "certificates" / "records").glob("*.json")):
        records.append(json.loads(path.read_text(encoding="utf-8")))
    transitions_path = repository / "results" / "exact_transitions.csv"
    transitions = list(csv.DictReader(transitions_path.open()))
    records_by_pair = {(str(record["p"]), str(record["W"])): record for record in records}
    statuses = {pair: record["status"] for pair, record in records_by_pair.items()}
    for row in transitions:
        row["certificate_status"] = statuses.get((row["p"], row["W"]), "not-run")
    with transitions_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(transitions[0]))
        writer.writeheader()
        writer.writerows(transitions)

    manifest_rows: list[dict[str, str | int]] = []
    for transition in transitions:
        record = records_by_pair.get((transition["p"], transition["W"]))
        row: dict[str, str | int] = {
            "p": transition["p"],
            "W": transition["W"],
            "exact_transition_horizon": transition["exact_first_unsat_horizon"],
            "cnf_filename": "",
            "cnf_sha256": "",
            "drat_filename": "",
            "drat_sha256": "",
            "checker_log_filename": "",
            "checker_log_sha256": "",
            "certificate_status": "not-run",
        }
        if record is not None:
            artifacts = (
                ("cnf", record["instance"].get("path")),
                ("drat", record["proof"].get("path")),
                ("checker_log", record.get("log_path")),
            )
            missing = False
            for label, value in artifacts:
                if not value:
                    missing = True
                    continue
                path = Path(value)
                if not path.is_absolute():
                    path = repository / path
                if not path.is_file():
                    missing = True
                    continue
                try:
                    filename = path.resolve().relative_to(repository).as_posix()
                except ValueError:
                    filename = str(path.resolve())
                row[f"{label}_filename"] = filename
                row[f"{label}_sha256"] = _sha256(path)
            row["certificate_status"] = (
                "artifact-missing" if missing else record["status"]
            )
        manifest_rows.append(row)

    manifest_buffer = io.StringIO()
    manifest_writer = csv.DictWriter(manifest_buffer, fieldnames=list(manifest_rows[0]))
    manifest_writer.writeheader()
    manifest_writer.writerows(manifest_rows)
    write_text_atomic(
        repository / "results" / "certificate_manifest.csv", manifest_buffer.getvalue()
    )

    counts = Counter(str(row["certificate_status"]) for row in manifest_rows)

    verified = [record for record in records if record["status"] == "certificate-verified"]
    unchecked = [record for record in records if record["status"] == "proof-unchecked"]
    failed = [record for record in records if record["status"] == "solver-failed"]
    cadical_version = "unknown"
    checker_revision = "unknown"
    if records:
        try:
            cadical_version = subprocess.run(
                [records[0]["solver"]["executable"], "--version"],
                capture_output=True,
                text=True,
                check=True,
            ).stdout.strip()
        except (OSError, subprocess.CalledProcessError):
            pass
        try:
            checker_directory = Path(records[0]["checker"]["executable"]).resolve().parent
            checker_revision = subprocess.run(
                ["git", "-C", str(checker_directory), "rev-parse", "HEAD"],
                capture_output=True,
                text=True,
                check=True,
            ).stdout.strip()
        except (OSError, subprocess.CalledProcessError):
            pass
    lines = [
        "# Independent certificate status",
        "",
        "Each decisive exact UNSAT transition is encoded independently as DIMACS, rerun with CaDiCaL, and checked in a separate process by `drat-trim`. A case is called certificate-verified only when CaDiCaL reports UNSAT and drat-trim returns success with `s VERIFIED`.",
        "",
        f"- Certificate-verified: {counts['certificate-verified']}.",
        f"- Proof produced but not accepted by checker: {counts['proof-unchecked']}.",
        f"- Solver/proof generation failures: {counts['solver-failed']}.",
        f"- Certificate artifacts missing: {counts['artifact-missing']}.",
        f"- Not yet run: {counts['not-run']}.",
        f"- CaDiCaL version: `{cadical_version}`.",
        f"- drat-trim source revision: `{checker_revision}`.",
        "",
        "The checker is independent of Z3 and consumes the saved standard DRAT proof plus the saved DIMACS instance. SHA-256 hashes, runtimes, return codes, and combined logs are stored in `results/certificates/records` and `results/certificates/logs`; the commit-sized index is `results/certificate_manifest.csv`.",
        "",
        "## Unverified or failed cases",
        "",
    ]
    exceptional = unchecked + failed
    lines.extend(
        [
            f"- `(p={record['p']}, W={record['W']}, H={record['exact_first_unsat_horizon']})`: {record['status']}"
            for record in exceptional
        ]
        or ["None."]
    )
    lines.extend(
        [
            "",
            "Certificate verification establishes only each finite CNF UNSAT claim. It does not prove the unbounded Rule 30 conjecture or the candidate linear bound.",
        ]
    )
    write_text_atomic(repository / "results" / "certificate_status.md", "\n".join(lines) + "\n")
    return dict(counts)
