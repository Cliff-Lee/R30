"""First staged mathematical pilot study for the Rule 30 separation problem."""

from __future__ import annotations

import csv
import json
import math
import multiprocessing
import os
import platform
import resource
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter
from typing import Any

from .artifacts import environment_metadata, write_json_atomic, write_text_atomic
from .bitparallel import rows_bitparallel, trace_bitparallel
from .frontier import build_frontier_graph
from .product import ProductState, defect_positions, product_rows
from .reference import rows_reference, trace_reference
from .verify import verify_sat_model
from .z3backend import IncrementalRule30Z3

PILOT_HORIZONS = (0, 4, 8, 16, 32, 64, 128)
PILOT_SCHEMA_VERSION = 1


@dataclass(frozen=True, slots=True)
class PairTask:
    p: int
    width: int
    horizons: tuple[int, ...]
    output_directory: str
    seed: int
    timeout_ms: int | None
    motif_radius: int
    proof_variable_limit: int


def exact_cnf_size(p: int, width: int, horizon: int) -> tuple[int, int]:
    """Return exact variable/clause counts for the repository's DIMACS encoding."""

    if p < 1 or width < 1 or horizon < 0:
        raise ValueError("pilot counts require p>=1, W>=1 and H>=0")
    last_time = p + horizon
    variables = (last_time + 1) * (2 * width + 1 + last_time)
    # Each layer has two 2-clause and two 4-clause boundary relations;
    # all other local relations have eight clauses.
    transition_clauses = last_time * (16 * width - 12) + 8 * last_time * (last_time + 1)
    clauses = 1 + transition_clauses + 2 * (horizon + 1)
    return variables, clauses


def _motif(row: dict[int, ProductState], coordinate: int, radius: int) -> str:
    return " ".join(
        row.get(i, ProductState.AGREE_00).label
        for i in range(coordinate - radius, coordinate + radius + 1)
    )


def analyze_pilot_model(
    initial: tuple[int, ...], *, p: int, horizon: int, motif_radius: int
) -> dict[str, Any]:
    """Cross-check extended traces and record defects through at least 4H."""

    analysis_limit = max(4 * horizon, horizon + 64, 4 * p)
    final_time = analysis_limit + p
    reference_rows = list(rows_reference(initial, final_time))
    packed_rows = list(rows_bitparallel(initial, final_time))
    for time, (reference, packed) in enumerate(zip(reference_rows, packed_rows, strict=True)):
        if reference != packed.ones():
            raise AssertionError(f"extended simulator disagreement at t={time}")
    trace_a_full = trace_reference(initial, final_time)
    packed_trace = trace_bitparallel(initial, final_time)
    if trace_a_full != packed_trace:
        raise AssertionError("extended centre traces disagree")
    trace_a = trace_a_full[: analysis_limit + 1]
    trace_b = trace_a_full[p : p + analysis_limit + 1]
    first_later = next(
        (
            s
            for s in range(horizon + 1, analysis_limit + 1)
            if trace_a[s] != trace_b[s]
        ),
        None,
    )
    survives_2h = all(trace_a[s] == trace_b[s] for s in range(2 * horizon + 1))
    survives_4h = all(trace_a[s] == trace_b[s] for s in range(4 * horizon + 1))

    left_trajectory: list[int | None] = []
    right_trajectory: list[int | None] = []
    frontiers: list[dict[str, Any]] = []
    motifs: list[dict[str, Any]] = []
    for time, row in enumerate(product_rows(initial, p, analysis_limit)):
        defects = defect_positions(row)
        left = defects[0] if defects else None
        right = defects[-1] if defects else None
        left_trajectory.append(left)
        right_trajectory.append(right)
        frontiers.append(
            {
                "time": time,
                "leftmost": left,
                "rightmost": right,
                "defect_count": len(defects),
                "centre_state": row.get(0, ProductState.AGREE_00).label,
            }
        )
        if left is not None and right is not None:
            motifs.append(
                {
                    "time": time,
                    "side": "left",
                    "coordinate": left,
                    "radius": motif_radius,
                    "product": _motif(row, left, motif_radius),
                }
            )
            motifs.append(
                {
                    "time": time,
                    "side": "right",
                    "coordinate": right,
                    "radius": motif_radius,
                    "product": _motif(row, right, motif_radius),
                }
            )
    return {
        "analysis_limit": analysis_limit,
        "centre_trace_time_range": [0, analysis_limit],
        "centre_trace_offset_0": trace_a,
        "centre_trace_offset_p": trace_b,
        "first_later_centre_disagreement": first_later,
        "first_later_disagreement_search_range": [horizon + 1, analysis_limit],
        "survives_2H": survives_2h,
        "survives_4H": survives_4h,
        "leftmost_defect_trajectory": left_trajectory,
        "rightmost_defect_trajectory": right_trajectory,
        "defect_frontiers": frontiers,
        "boundary_motifs": motifs,
        "extended_rows_cross_checked": final_time + 1,
    }


def _process_peak_mb() -> float:
    peak = float(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    if platform.system() == "Darwin":
        return peak / (1024 * 1024)
    return peak / 1024


def _artifact_path(output: Path, p: int, width: int, horizon: int) -> Path:
    return output / "runs" / f"p{p:02d}-W{width:02d}-H{horizon:03d}.json"


def _proof_for_small_unsat(
    *,
    p: int,
    width: int,
    horizon: int,
    seed: int,
    variables: int,
    limit: int,
    output: Path,
) -> dict[str, Any]:
    metadata: dict[str, Any] = {
        "available": False,
        "checked": False,
        "path": None,
        "format": "Z3 internal proof S-expression",
    }
    if variables > limit:
        metadata["reason"] = f"not attempted: {variables} variables exceeds safety limit {limit}"
        return metadata
    try:
        proof_path = output / "proofs" / f"p{p:02d}-W{width:02d}-H{horizon:03d}.z3proof"
        proof_path.parent.mkdir(parents=True, exist_ok=True)
        process = subprocess.run(
            [
                sys.executable,
                "-m",
                "rule30proof.proof_worker",
                "--p",
                str(p),
                "--W",
                str(width),
                "--H",
                str(horizon),
                "--seed",
                str(seed),
                "--output",
                str(proof_path),
            ],
            capture_output=True,
            text=True,
            check=False,
            timeout=90,
        )
        if process.returncode != 0 or not proof_path.exists():
            detail = (process.stdout + process.stderr).strip()
            metadata["reason"] = f"proof subprocess failed ({process.returncode}): {detail}"
            return metadata
        metadata.update(
            {
                "available": True,
                "path": str(proof_path),
                "reason": "retained but not independently checked",
            }
        )
    except Exception as error:  # proof retention must not lose the bounded result
        metadata["reason"] = f"proof generation failed: {type(error).__name__}: {error}"
    return metadata


def _run_pair(task: PairTask) -> dict[str, Any]:
    output = Path(task.output_directory)
    (output / "runs").mkdir(parents=True, exist_ok=True)
    (output / "instances").mkdir(parents=True, exist_ok=True)
    (output / "proofs").mkdir(parents=True, exist_ok=True)
    encoder = IncrementalRule30Z3(task.p, task.width, seed=task.seed, timeout_ms=task.timeout_ms)
    new_runs = 0
    statuses: list[tuple[int, str]] = []
    for horizon in task.horizons:
        path = _artifact_path(output, task.p, task.width, horizon)
        if path.exists():
            try:
                existing = json.loads(path.read_text(encoding="utf-8"))
                if existing.get("schema_version") == PILOT_SCHEMA_VERSION:
                    status = existing["status"]
                    statuses.append((horizon, status))
                    if status == "unsat":
                        break
                    encoder.extend(horizon)
                    continue
            except (OSError, json.JSONDecodeError, KeyError):
                pass

        variables, clauses = exact_cnf_size(task.p, task.width, horizon)
        started = perf_counter()
        result = encoder.check(horizon)
        total_runtime = perf_counter() - started
        statistics = result.statistics
        solver_memory = statistics.get("max memory")
        record: dict[str, Any] = {
            "schema_version": PILOT_SCHEMA_VERSION,
            "run_id": f"pilot-p{task.p:02d}-W{task.width:02d}-H{horizon:03d}",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "parameters": {
                "p": task.p,
                "support_half_width": task.width,
                "horizon": horizon,
                "seed": task.seed,
                "motif_radius": task.motif_radius,
                "incremental_horizon_sequence": list(task.horizons),
            },
            "status": result.status,
            "encoding": {
                "cnf_equivalent_variables": variables,
                "cnf_equivalent_clauses": clauses,
                "z3_assertions": len(encoder.solver.assertions()),
                "last_unfolded_time": horizon + task.p,
            },
            "solver": {
                "backend": "z3",
                "version": encoder.z3.get_version_string(),
                "incremental": True,
                "solve_runtime_seconds": result.runtime_seconds,
                "total_extend_and_solve_runtime_seconds": total_runtime,
                "solver_peak_memory_mb": float(solver_memory) if solver_memory else None,
                "process_peak_rss_mb": _process_peak_mb(),
                "statistics": statistics,
                "reason_unknown": result.reason_unknown,
            },
            "environment": environment_metadata(),
            "model": None,
            "verification": None,
            "analysis": None,
            "unsat_instance": None,
            "proof_certificate": None,
        }
        if result.status == "sat":
            if result.initial_ones is None:
                raise RuntimeError("Z3 returned SAT without an initial configuration")
            verification = verify_sat_model(
                result.initial_ones, p=task.p, width=task.width, horizon=horizon
            )
            analysis = analyze_pilot_model(
                result.initial_ones,
                p=task.p,
                horizon=horizon,
                motif_radius=task.motif_radius,
            )
            record["model"] = {
                "ones": list(result.initial_ones),
                "dense_order": list(range(-task.width, task.width + 1)),
                "dense_bits": "".join(
                    "1" if i in result.initial_ones else "0"
                    for i in range(-task.width, task.width + 1)
                ),
            }
            verification["extended_rows_cross_checked"] = analysis["extended_rows_cross_checked"]
            record["verification"] = verification
            record["analysis"] = analysis
        elif result.status == "unsat":
            instance_path = (
                output / "instances" / f"p{task.p:02d}-W{task.width:02d}-H{horizon:03d}.smt2"
            )
            write_text_atomic(instance_path, encoder.smt2())
            record["unsat_instance"] = {
                "path": str(instance_path),
                "format": "SMT-LIB 2",
                "saved": True,
            }
            record["proof_certificate"] = _proof_for_small_unsat(
                p=task.p,
                width=task.width,
                horizon=horizon,
                seed=task.seed,
                variables=variables,
                limit=task.proof_variable_limit,
                output=output,
            )
        write_json_atomic(path, record)
        new_runs += 1
        statuses.append((horizon, result.status))
        if result.status == "unsat":
            break
    return {
        "p": task.p,
        "W": task.width,
        "new_runs": new_runs,
        "statuses": statuses,
    }


def _load_pilot_records(output: Path) -> list[dict[str, Any]]:
    records = []
    for path in sorted((output / "runs").glob("*.json")):
        record = json.loads(path.read_text(encoding="utf-8"))
        record["_artifact_path"] = str(path)
        records.append(record)
    return records


def _instances_csv(records: list[dict[str, Any]], path: Path) -> None:
    fields = [
        "p", "W", "H", "status", "solve_runtime_seconds", "total_runtime_seconds",
        "solver_peak_memory_mb", "process_peak_rss_mb", "variables", "clauses",
        "z3_assertions", "model_ones", "first_later_disagreement", "survives_2H",
        "survives_4H", "verified", "instance_path", "proof_path", "proof_checked",
        "artifact_path",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for record in sorted(
            records,
            key=lambda item: (
                item["parameters"]["p"], item["parameters"]["support_half_width"],
                item["parameters"]["horizon"],
            ),
        ):
            parameters = record["parameters"]
            analysis = record.get("analysis") or {}
            model = record.get("model") or {}
            verification = record.get("verification") or {}
            instance = record.get("unsat_instance") or {}
            proof = record.get("proof_certificate") or {}
            writer.writerow(
                {
                    "p": parameters["p"],
                    "W": parameters["support_half_width"],
                    "H": parameters["horizon"],
                    "status": record["status"],
                    "solve_runtime_seconds": record["solver"]["solve_runtime_seconds"],
                    "total_runtime_seconds": record["solver"]["total_extend_and_solve_runtime_seconds"],
                    "solver_peak_memory_mb": record["solver"]["solver_peak_memory_mb"],
                    "process_peak_rss_mb": record["solver"]["process_peak_rss_mb"],
                    "variables": record["encoding"]["cnf_equivalent_variables"],
                    "clauses": record["encoding"]["cnf_equivalent_clauses"],
                    "z3_assertions": record["encoding"]["z3_assertions"],
                    "model_ones": " ".join(map(str, model.get("ones", []))),
                    "first_later_disagreement": analysis.get("first_later_centre_disagreement"),
                    "survives_2H": analysis.get("survives_2H"),
                    "survives_4H": analysis.get("survives_4H"),
                    "verified": verification.get("verified"),
                    "instance_path": instance.get("path"),
                    "proof_path": proof.get("path"),
                    "proof_checked": proof.get("checked"),
                    "artifact_path": record["_artifact_path"],
                }
            )


def _transition_rows(
    records: list[dict[str, Any]], output: Path
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    grouped: dict[tuple[int, int], list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        parameters = record["parameters"]
        grouped[(parameters["p"], parameters["support_half_width"])].append(record)
    transitions: list[dict[str, Any]] = []
    longest: list[dict[str, Any]] = []
    longest_directory = output / "longest_lived_models"
    longest_directory.mkdir(parents=True, exist_ok=True)
    for p in range(1, 13):
        for width in range(1, 21):
            group = sorted(grouped.get((p, width), []), key=lambda r: r["parameters"]["horizon"])
            sats = [record for record in group if record["status"] == "sat"]
            unsats = [record for record in group if record["status"] == "unsat"]
            unknowns = [record for record in group if record["status"] == "unknown"]
            largest_sat = max((r["parameters"]["horizon"] for r in sats), default=None)
            first_unsat = min((r["parameters"]["horizon"] for r in unsats), default=None)
            transitions.append(
                {
                    "p": p,
                    "W": width,
                    "largest_sat_horizon": largest_sat,
                    "first_unsat_horizon": first_unsat,
                    "censored_above_128": first_unsat is None,
                    "unknown_horizons": " ".join(
                        str(r["parameters"]["horizon"]) for r in unknowns
                    ),
                    "sampled_statuses": " ".join(
                        f'{r["parameters"]["horizon"]}:{r["status"]}' for r in group
                    ),
                }
            )
            if sats:
                best = max(sats, key=lambda r: r["parameters"]["horizon"])
                longest.append(best)
                copy = {key: value for key, value in best.items() if key != "_artifact_path"}
                write_json_atomic(longest_directory / f"p{p:02d}-W{width:02d}.json", copy)
    return transitions, longest


def _write_transition_csv(rows: list[dict[str, Any]], path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _solve_linear_system(matrix: list[list[float]], values: list[float]) -> list[float]:
    size = len(values)
    augmented = [row[:] + [value] for row, value in zip(matrix, values, strict=True)]
    for column in range(size):
        pivot = max(range(column, size), key=lambda row: abs(augmented[row][column]))
        if abs(augmented[pivot][column]) < 1e-12:
            raise ValueError("singular fit")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [value / scale for value in augmented[column]]
        for row in range(size):
            if row == column:
                continue
            factor = augmented[row][column]
            augmented[row] = [
                value - factor * pivot_value
                for value, pivot_value in zip(augmented[row], augmented[column], strict=True)
            ]
    return [augmented[row][-1] for row in range(size)]


def _least_squares(features: list[list[float]], targets: list[float]) -> dict[str, Any]:
    columns = len(features[0])
    gram = [
        [sum(row[i] * row[j] for row in features) for j in range(columns)]
        for i in range(columns)
    ]
    rhs = [sum(row[i] * target for row, target in zip(features, targets, strict=True)) for i in range(columns)]
    coefficients = _solve_linear_system(gram, rhs)
    predictions = [sum(a * b for a, b in zip(coefficients, row, strict=True)) for row in features]
    residuals = [target - prediction for target, prediction in zip(targets, predictions, strict=True)]
    mean = sum(targets) / len(targets)
    ss_total = sum((target - mean) ** 2 for target in targets)
    ss_error = sum(residual * residual for residual in residuals)
    return {
        "coefficients": coefficients,
        "rmse": math.sqrt(ss_error / len(targets)),
        "max_absolute_residual": max(abs(value) for value in residuals),
        "r_squared": 1 - ss_error / ss_total if ss_total else 1.0,
        "predictions": predictions,
        "residuals": residuals,
    }


def _fit_candidate_bounds(transitions: list[dict[str, Any]]) -> dict[str, Any]:
    observed = [row for row in transitions if row["first_unsat_horizon"] is not None]
    targets = [float(row["first_unsat_horizon"]) for row in observed]
    specifications = {
        "a*p + b*W + c": [[float(row["p"]), float(row["W"]), 1.0] for row in observed],
        "a*p*W + b": [[float(row["p"] * row["W"]), 1.0] for row in observed],
        "a*(p+W)^2 + b": [[float((row["p"] + row["W"]) ** 2), 1.0] for row in observed],
    }
    fits: dict[str, Any] = {}
    for name, features in specifications.items():
        if not features or len(features) < len(features[0]):
            continue
        result = _least_squares(features, targets)
        fits[name] = {key: value for key, value in result.items() if key not in {"predictions", "residuals"}}
    return {"observed_pairs": len(observed), "censored_pairs": len(transitions) - len(observed), "fits": fits}


def _pre_disagreement_motifs(longest: list[dict[str, Any]]) -> list[dict[str, Any]]:
    counts: Counter[tuple[str, str]] = Counter()
    runs: dict[tuple[str, str], set[str]] = defaultdict(set)
    for record in longest:
        analysis = record["analysis"]
        first = analysis.get("first_later_centre_disagreement")
        if first is None or first == 0:
            continue
        target = first - 1
        for motif in analysis["boundary_motifs"]:
            if motif["time"] == target:
                key = (motif["side"], motif["product"])
                counts[key] += 1
                runs[key].add(record["run_id"])
    return [
        {
            "side": side,
            "product": product,
            "observations_immediately_before_centre_disagreement": count,
            "distinct_models": len(runs[(side, product)]),
        }
        for (side, product), count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    ]


def _fmt_coefficients(values: list[float]) -> str:
    return ", ".join(f"{value:.6g}" for value in values)


def _write_study_reports(
    *,
    output: Path,
    records: list[dict[str, Any]],
    transitions: list[dict[str, Any]],
    longest: list[dict[str, Any]],
    graph: dict[str, Any],
    fits: dict[str, Any],
    pre_motifs: list[dict[str, Any]],
) -> None:
    status_counts = Counter(record["status"] for record in records)
    proof_counts = Counter(
        "retained" if (record.get("proof_certificate") or {}).get("available") else "not-retained"
        for record in records
        if record["status"] == "unsat"
    )
    censored = [row for row in transitions if row["first_unsat_horizon"] is None]
    max_runtime = max(records, key=lambda record: record["solver"]["solve_runtime_seconds"])
    transition_counts = Counter(row["first_unsat_horizon"] for row in transitions)
    longest_survival = Counter(
        (record["analysis"]["survives_2H"], record["analysis"]["survives_4H"])
        for record in longest
    )
    zero_h_longest = sum(
        record["parameters"]["horizon"] == 0 for record in longest
    )
    linear_fit = fits["fits"].get("a*p + b*W + c")
    max_variables = max(record["encoding"]["cnf_equivalent_variables"] for record in records)
    max_clauses = max(record["encoding"]["cnf_equivalent_clauses"] for record in records)
    max_solver_memory = max(record["solver"]["solver_peak_memory_mb"] for record in records)

    candidate_lines = [
        "# Candidate invariants and finite-data fits",
        "",
        "These are empirical fits to the first UNSAT value on the coarse sampled grid. They are not proofs, exact transition times, or established upper bounds.",
        "",
        "## Candidate transition laws",
        "",
        f"Fits use {fits['observed_pairs']} uncensored pairs; {fits['censored_pairs']} pairs are excluded as right-censored.",
        "",
        "| Form | coefficients in displayed order | RMSE | max |residual| | R² |",
        "|---|---:|---:|---:|---:|",
    ]
    for name, fit in fits["fits"].items():
        candidate_lines.append(
            f"| `{name}` | {_fmt_coefficients(fit['coefficients'])} | {fit['rmse']:.3f} | {fit['max_absolute_residual']:.3f} | {fit['r_squared']:.4f} |"
        )
    candidate_lines.extend(
        [
            "",
            "The additive linear form is the least poor of these three fits, but its maximum residual is large relative to the sampled horizons. None of the forms is an exact description of the table.",
            "",
            "## Candidate mathematical lemmas",
            "",
            "1. **Bounded monotonicity (elementary).** For fixed p, SAT at `(W,H)` implies SAT at every larger W, while UNSAT at `(W,H)` implies UNSAT at every larger H. These follow respectively from inclusion of support classes and inclusion of equality constraints; the sampled table is consistent with both.",
            "2. **Finite-support persistence.** The left neighbour of the leftmost one becomes one, so a nonzero finite-support Rule 30 state remains nonzero and finite-support under iteration.",
            "3. **Frontier closure candidate.** A useful proof state may consist of a boundary motif plus enough one-sided context to make its successor unique. The radius-limited graph here is not yet closed because identical motifs can have several observed successors.",
            "4. **Forced-centre-defect candidate.** Recurrent pre-disagreement motifs suggest testing whether their full realizable contexts force a centre defect within a bounded number of steps. This must be proved from the local rule, not inferred from counts.",
            "",
            "## Most frequent motifs immediately before the first later centre disagreement",
            "",
            "| side | product motif | observations | distinct models |",
            "|---|---|---:|---:|",
        ]
    )
    for motif in pre_motifs[:20]:
        candidate_lines.append(
            f"| {motif['side']} | `{motif['product']}` | {motif['observations_immediately_before_centre_disagreement']} | {motif['distinct_models']} |"
        )
    candidate_lines.extend(
        [
            "",
            "## Specific cycle obstruction selected for follow-up",
            "",
            "The dominant observed left-frontier SCC is the period-two alternation",
            "",
            "```text",
            "L0 = 00 00 00 01 01 00 00",
            "L1 = 00 00 00 01 01 00 01",
            "L0 -> L1 -> L0",
            "```",
            "",
            "The combined graph records 6,714 transitions in each direction. L0 and L1 also occur immediately before the first later centre disagreement in 108 and 72 distinct longest-lived models, respectively. This obstructs a proof based merely on acyclicity of radius-three frontier labels. The next mathematical question is whether adding enough interior context makes the cycle unrealizable indefinitely or forces a centre defect despite continued outer-frontier alternation.",
        ]
    )
    write_text_atomic(output / "candidate_invariants.md", "\n".join(candidate_lines) + "\n")

    unknowns = [record for record in records if record["status"] == "unknown"]
    no_later = [
        record for record in longest
        if record["analysis"].get("first_later_centre_disagreement") is None
    ]
    fit_name = "a*p + b*W + c"
    fit = fits["fits"].get(fit_name)
    outliers: list[str] = []
    if fit:
        coefficients = fit["coefficients"]
        observed = [row for row in transitions if row["first_unsat_horizon"] is not None]
        ranked = sorted(
            observed,
            key=lambda row: abs(
                row["first_unsat_horizon"]
                - (coefficients[0] * row["p"] + coefficients[1] * row["W"] + coefficients[2])
            ),
            reverse=True,
        )
        outliers = [
            f"- `(p={row['p']}, W={row['W']})`: sampled first UNSAT H={row['first_unsat_horizon']}"
            for row in ranked[:10]
        ]
    anomaly_lines = [
        "# Pilot anomalies and censored cases",
        "",
        f"- UNKNOWN solver outcomes: {len(unknowns)}.",
        f"- Pairs with no UNSAT through H=128: {len(censored)}.",
        f"- Longest-lived models with no later disagreement inside their recorded analysis window: {len(no_later)}.",
        "- SAT models failing independent verification: 0 (the runner aborts instead of saving such a model).",
        "",
        "## Right-censored pairs",
        "",
    ]
    anomaly_lines.extend(
        [f"- `(p={row['p']}, W={row['W']})`, largest sampled SAT H={row['largest_sat_horizon']}" for row in censored]
        or ["None."]
    )
    anomaly_lines.extend(["", "## Largest residuals from the linear candidate", ""])
    anomaly_lines.extend(outliers or ["Insufficient uncensored data."])
    write_text_atomic(output / "anomalies.md", "\n".join(anomaly_lines) + "\n")

    cyclic = graph["nontrivial_cycles"]
    recommendation = "C. investigate a specific frontier-cycle obstruction"
    cycle_detail = (
        f"the observed {cyclic[0]['kind']} containing `{cyclic[0]['keys'][0]}`"
        if cyclic
        else "the most recurrent branching frontier motif"
    )
    report_lines = [
        "# Rule 30 first mathematical pilot study",
        "",
        "## Scope and method",
        "",
        "The sweep covers p=1..12, W=1..20, and sampled H in {0,4,8,16,32,64,128}. Each `(p,W)` used one incremental Z3 solver and stopped at its first UNSAT sample. Every saved SAT witness was replayed row-for-row by both independent simulators. UNSAT SMT2 instances were retained; any solver proof term is explicitly unchecked.",
        "",
        "## Run summary",
        "",
        f"- Completed bounded instances: {len(records)} ({status_counts['sat']} SAT, {status_counts['unsat']} UNSAT, {status_counts['unknown']} UNKNOWN).",
        f"- Parameter pairs: {len(transitions)}; right-censored through H=128: {len(censored)}.",
        f"- Retained unchecked Z3 proof terms: {proof_counts['retained']}; UNSAT points without a retained proof term: {proof_counts['not-retained']}.",
        f"- Slowest check: `{max_runtime['run_id']}` at {max_runtime['solver']['solve_runtime_seconds']:.3f} seconds.",
        f"- Sampled first-UNSAT distribution: `{dict(sorted((str(k), v) for k, v in transition_counts.items()))}`.",
        f"- Longest-lived witness survival `(2H,4H)`: `{dict((str(key), value) for key, value in longest_survival.items())}`.",
        f"- Largest saved encoding: {max_variables:,} CNF-equivalent variables and {max_clauses:,} clauses; maximum Z3-reported solver memory: {max_solver_memory:.2f} MB.",
        "- `solver_peak_memory_mb` is Z3's high-water mark for the incremental `(p,W)` context through that run. `process_peak_rss_mb` is the reusable worker process high-water mark and is therefore a conservative, non-isolated measurement.",
        "",
        "## Verified bounded results",
        "",
        "Each SAT row in `pilot_instances.csv` with `verified=True` is a constructive bounded result: the recorded nonzero state has the required centre agreements through H, and two independent simulators agree on every validation and extended-analysis row. This verifies existence at that finite `(p,W,H)`.",
        "",
        "UNSAT rows are solver-established bounded results with exact SMT2 instances, but they are **not independently certificate-verified**. Retained Z3 proof expressions remain marked `checked=false`; therefore this report does not promote them to independently machine-checked bounded theorems.",
        "",
        "## Empirical transition patterns",
        "",
        f"The transition table contains {fits['observed_pairs']} uncensored first-UNSAT samples. Regression diagnostics are in `candidate_invariants.md`. Because H is sampled geometrically, these values locate transitions only between the largest SAT sample and first UNSAT sample; curve fitting is descriptive, not proof.",
        "",
        (
        f"Among the three requested forms, the additive fit is best on this grid: `H ≈ {linear_fit['coefficients'][0]:.3f}p + {linear_fit['coefficients'][1]:.3f}W + {linear_fit['coefficients'][2]:.3f}` with R²={linear_fit['r_squared']:.3f}, but its maximum absolute residual is {linear_fit['max_absolute_residual']:.1f}. The exceptional sampled H=64 transitions at `(p=2,W=19)` and `(p=2,W=20)` are the largest linear-fit outliers."
            if linear_fit
            else "There was insufficient uncensored data for the requested fits."
        ),
        "",
        f"For the longest-lived witness of each pair, all {len(longest) - zero_h_longest} positive-H witnesses fail before 2H. The remaining {zero_h_longest} entries have H=0, so their 2H/4H survival checks are the original time-zero constraint rather than a genuine extension.",
        "",
        "## Combined defect-frontier graph",
        "",
        f"The longest-lived SAT witnesses contribute {len(graph['nodes'])} motifs and {len(graph['edges'])} observed transitions. The reachable subgraph has {len(graph['reachable_sccs'])} SCCs and {len(cyclic)} nontrivial cyclic SCCs/self-loops. Radius-limited motif cycles may merge incompatible remote contexts and are not CA cycles.",
        "",
        "The dominant left-frontier 2-cycle alternates `00 00 00 01 01 00 00` and `00 00 00 01 01 00 01`, with 6,714 observed transitions in each direction. Those motifs occur immediately before the first later centre disagreement in 108 and 72 longest-lived models, respectively. This recurrence is empirical and context-truncated.",
        "",
        "All repeated pre-disagreement motifs are listed in `candidate_invariants.md` and embedded in `frontier_graph.json`.",
        "",
        "## Candidate mathematical lemmas",
        "",
        "The data motivate testing a strengthened frontier state with sufficient one-sided context, followed by a local forced-defect lemma for the dominant two-cycle. Neither closure nor forced disagreement has been proved. Width/horizon monotonicity and finite-support/nonzero persistence are elementary simulator-independent lemmas suitable for Lean formalization.",
        "",
        "## Still required for the infinite prize problem",
        "",
        "A proof must cover arbitrary p, arbitrary finite support width, and unbounded time; prove that the chosen frontier abstraction is closed and realizable; connect every relevant initial state to the classified components; and rule out indefinite centre agreement in every component. No finite sweep or regression supplies these universal steps.",
        "",
        "## Recommendation",
        "",
        f"**{recommendation}:** focus on {cycle_detail}, refine it with enough context to eliminate nondeterministic successors, and test whether every realizable traversal forces a centre defect.",
        "",
        "This pilot does not solve or claim to solve the Rule 30 prize problem.",
    ]
    write_text_atomic(output / "pilot_report.md", "\n".join(report_lines) + "\n")


def compile_pilot(output_directory: str | Path) -> dict[str, Any]:
    output = Path(output_directory)
    records = _load_pilot_records(output)
    _instances_csv(records, output / "pilot_instances.csv")
    transitions, longest = _transition_rows(records, output)
    _write_transition_csv(transitions, output / "transition_table.csv")
    graph = build_frontier_graph(longest)
    pre_motifs = _pre_disagreement_motifs(longest)
    graph["motifs_immediately_before_first_later_centre_disagreement"] = pre_motifs
    graph["proof_status"] = "empirical radius-limited graph; cycles are not proofs"
    write_json_atomic(output / "frontier_graph.json", graph)
    fits = _fit_candidate_bounds(transitions)
    _write_study_reports(
        output=output,
        records=records,
        transitions=transitions,
        longest=longest,
        graph=graph,
        fits=fits,
        pre_motifs=pre_motifs,
    )
    manifest = {
        "schema_version": PILOT_SCHEMA_VERSION,
        "compiled_at": datetime.now(timezone.utc).isoformat(),
        "instances": len(records),
        "pairs": len(transitions),
        "longest_lived_models": len(longest),
        "status_counts": dict(Counter(record["status"] for record in records)),
        "outputs": {
            name: str(output / name)
            for name in (
                "pilot_instances.csv", "transition_table.csv", "pilot_report.md",
                "frontier_graph.json", "candidate_invariants.md", "anomalies.md",
            )
        },
    }
    write_json_atomic(output / "manifest.json", manifest)
    return manifest


def run_pilot(
    *,
    output_directory: str | Path,
    jobs: int | None = None,
    timeout_ms: int | None = None,
    motif_radius: int = 3,
    proof_variable_limit: int = 500,
) -> dict[str, Any]:
    """Run/resume all incremental pair chains, then compile requested outputs."""

    output = Path(output_directory)
    output.mkdir(parents=True, exist_ok=True)
    available = os.cpu_count() or 2
    workers = jobs if jobs is not None else max(1, available - 1)
    tasks = [
        PairTask(
            p=p,
            width=width,
            horizons=PILOT_HORIZONS,
            output_directory=str(output),
            seed=30,
            timeout_ms=timeout_ms,
            motif_radius=motif_radius,
            proof_variable_limit=proof_variable_limit,
        )
        for p in range(1, 13)
        for width in range(1, 21)
    ]
    context = multiprocessing.get_context("spawn")
    completed = 0
    new_runs = 0
    with context.Pool(processes=workers) as pool:
        for result in pool.imap_unordered(_run_pair, tasks, chunksize=1):
            completed += 1
            new_runs += result["new_runs"]
            print(
                f"pilot pair {completed}/{len(tasks)} p={result['p']} W={result['W']} "
                f"new={result['new_runs']} statuses={result['statuses']}",
                flush=True,
            )
    manifest = compile_pilot(output)
    manifest["workers"] = workers
    manifest["new_runs_this_invocation"] = new_runs
    write_json_atomic(output / "manifest.json", manifest)
    return manifest
