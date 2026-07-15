"""Exact transition searches and mathematical analysis after the coarse pilot."""

from __future__ import annotations

import csv
import html
import json
import multiprocessing
import os
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter
from typing import Any

from .artifacts import write_json_atomic, write_text_atomic
from .bitparallel import rows_bitparallel
from .frontier import strongly_connected_components
from .pilot import analyze_pilot_model, exact_cnf_size
from .product import ProductState, defect_positions, product_local, product_rows
from .reference import rows_reference
from .verify import verify_sat_model
from .z3backend import IncrementalRule30Z3


@dataclass(frozen=True, slots=True)
class ExactTask:
    p: int
    width: int
    lower_sat: int
    upper_unsat: int
    repository: str
    seed: int = 30


def _exact_run_path(repository: Path, p: int, width: int, horizon: int) -> Path:
    return repository / "results" / "exact_search_runs" / f"p{p:02d}-W{width:02d}-H{horizon:03d}.json"


def _exact_instance_path(repository: Path, p: int, width: int, horizon: int) -> Path:
    return repository / "results" / "exact_unsat_instances" / f"p{p:02d}-W{width:02d}-H{horizon:03d}.smt2"


def _run_exact_pair(task: ExactTask) -> dict[str, Any]:
    repository = Path(task.repository)
    (repository / "results" / "exact_search_runs").mkdir(parents=True, exist_ok=True)
    (repository / "results" / "exact_unsat_instances").mkdir(parents=True, exist_ok=True)
    encoder = IncrementalRule30Z3(task.p, task.width, seed=task.seed)
    encoder.extend(task.lower_sat)
    statuses: list[tuple[int, str]] = []
    new_runs = 0
    first_unsat: int | None = None
    for horizon in range(task.lower_sat + 1, task.upper_unsat + 1):
        path = _exact_run_path(repository, task.p, task.width, horizon)
        if path.exists():
            try:
                record = json.loads(path.read_text(encoding="utf-8"))
                if record.get("study") == "exact-transitions-v1":
                    status = record["status"]
                    statuses.append((horizon, status))
                    if status == "unsat":
                        first_unsat = horizon
                        break
                    encoder.extend(horizon)
                    continue
            except (OSError, json.JSONDecodeError, KeyError):
                pass
        started = perf_counter()
        result = encoder.check(horizon)
        total_runtime = perf_counter() - started
        variables, clauses = exact_cnf_size(task.p, task.width, horizon)
        solver_memory = result.statistics.get("max memory")
        record: dict[str, Any] = {
            "study": "exact-transitions-v1",
            "run_id": f"exact-p{task.p:02d}-W{task.width:02d}-H{horizon:03d}",
            "parameters": {"p": task.p, "support_half_width": task.width, "horizon": horizon},
            "pilot_bracket": {"largest_sat": task.lower_sat, "first_unsat": task.upper_unsat},
            "status": result.status,
            "solver": {
                "backend": "z3",
                "version": encoder.z3.get_version_string(),
                "incremental": True,
                "solve_runtime_seconds": result.runtime_seconds,
                "extend_and_solve_runtime_seconds": total_runtime,
                "solver_peak_memory_mb": float(solver_memory) if solver_memory else None,
                "statistics": result.statistics,
                "reason_unknown": result.reason_unknown,
            },
            "encoding": {
                "cnf_equivalent_variables": variables,
                "cnf_equivalent_clauses": clauses,
                "z3_assertions": len(encoder.solver.assertions()),
            },
            "model": None,
            "verification": None,
            "unsat_instance": None,
        }
        if result.status == "sat":
            if result.initial_ones is None:
                raise RuntimeError("SAT without a model")
            verification = verify_sat_model(
                result.initial_ones, p=task.p, width=task.width, horizon=horizon
            )
            record["model"] = {
                "ones": list(result.initial_ones),
                "dense_bits": "".join(
                    "1" if i in result.initial_ones else "0"
                    for i in range(-task.width, task.width + 1)
                ),
            }
            record["verification"] = verification
        elif result.status == "unsat":
            instance = _exact_instance_path(repository, task.p, task.width, horizon)
            write_text_atomic(instance, encoder.smt2())
            record["unsat_instance"] = {"path": str(instance), "format": "SMT-LIB 2"}
            first_unsat = horizon
        write_json_atomic(path, record)
        statuses.append((horizon, result.status))
        new_runs += 1
        if result.status == "unsat":
            break
    return {
        "p": task.p,
        "W": task.width,
        "new_runs": new_runs,
        "statuses": statuses,
        "first_unsat": first_unsat,
    }


def _pilot_brackets(repository: Path) -> list[dict[str, int]]:
    path = repository / "results" / "pilot" / "transition_table.csv"
    rows: list[dict[str, int]] = []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            rows.append(
                {
                    "p": int(row["p"]),
                    "W": int(row["W"]),
                    "lower": int(row["largest_sat_horizon"]),
                    "upper": int(row["first_unsat_horizon"]),
                }
            )
    return rows


def run_exact_search(
    *, repository: str | Path, p_values: list[int], jobs: int | None = None
) -> dict[str, Any]:
    repository = Path(repository).resolve()
    selected = [row for row in _pilot_brackets(repository) if row["p"] in set(p_values)]
    tasks = [
        ExactTask(row["p"], row["W"], row["lower"], row["upper"], str(repository))
        for row in selected
    ]
    workers = jobs or max(1, (os.cpu_count() or 2) - 1)
    completed = 0
    new_runs = 0
    context = multiprocessing.get_context("spawn")
    with context.Pool(processes=workers) as pool:
        for result in pool.imap_unordered(_run_exact_pair, tasks, chunksize=1):
            completed += 1
            new_runs += result["new_runs"]
            print(
                f"exact pair {completed}/{len(tasks)} p={result['p']} W={result['W']} "
                f"new={result['new_runs']} first_unsat={result['first_unsat']}",
                flush=True,
            )
    return {"pairs": len(tasks), "workers": workers, "new_runs": new_runs}


def _exact_records_for_pair(repository: Path, p: int, width: int) -> list[dict[str, Any]]:
    records = []
    pattern = f"p{p:02d}-W{width:02d}-H*.json"
    for path in sorted((repository / "results" / "exact_search_runs").glob(pattern)):
        records.append(json.loads(path.read_text(encoding="utf-8")))
    return records


def compile_exact_transitions(repository: str | Path) -> list[dict[str, Any]]:
    repository = Path(repository).resolve()
    rows: list[dict[str, Any]] = []
    for bracket in _pilot_brackets(repository):
        p, width = bracket["p"], bracket["W"]
        records = _exact_records_for_pair(repository, p, width)
        unsats = [record for record in records if record["status"] == "unsat"]
        sats = [record for record in records if record["status"] == "sat"]
        first_unsat = min(
            (record["parameters"]["horizon"] for record in unsats), default=None
        )
        exact_max = first_unsat - 1 if first_unsat is not None else None
        decisive = next(
            (record for record in unsats if record["parameters"]["horizon"] == first_unsat),
            None,
        )
        rows.append(
            {
                "p": p,
                "W": width,
                "pilot_largest_sat_horizon": bracket["lower"],
                "pilot_first_unsat_horizon": bracket["upper"],
                "exact_maximum_agreement_horizon": exact_max,
                "exact_first_unsat_horizon": first_unsat,
                "exact_search_complete": first_unsat is not None,
                "new_sat_horizons": " ".join(
                    str(record["parameters"]["horizon"])
                    for record in sorted(sats, key=lambda item: item["parameters"]["horizon"])
                ),
                "decisive_runtime_seconds": (
                    decisive["solver"]["solve_runtime_seconds"] if decisive else None
                ),
                "decisive_variables": (
                    decisive["encoding"]["cnf_equivalent_variables"] if decisive else None
                ),
                "decisive_clauses": (
                    decisive["encoding"]["cnf_equivalent_clauses"] if decisive else None
                ),
                "certificate_status": "not-run",
            }
        )
    path = repository / "results" / "exact_transitions.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return rows


def _load_exact_longest_model(repository: Path, row: dict[str, Any]) -> dict[str, Any]:
    p, width, horizon = int(row["p"]), int(row["W"]), int(row["exact_maximum_agreement_horizon"])
    exact_path = _exact_run_path(repository, p, width, horizon)
    if exact_path.exists():
        record = json.loads(exact_path.read_text(encoding="utf-8"))
    else:
        pilot_path = repository / "results" / "pilot" / "longest_lived_models" / f"p{p:02d}-W{width:02d}.json"
        record = json.loads(pilot_path.read_text(encoding="utf-8"))
    if record["status"] != "sat" or not record["model"]:
        raise RuntimeError(f"missing longest SAT model for p={p}, W={width}, H={horizon}")
    return record


def _svg_header(width: int, height: int, title: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f"<title>{html.escape(title)}</title>",
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<style>text{font-family:ui-monospace,monospace;font-size:10px;fill:#111} .axis{stroke:#999;stroke-width:.6}</style>',
    ]


def _space_time_svg(initial: tuple[int, ...], p: int, horizon: int) -> str:
    times = horizon + 2
    rows = list(rows_reference(initial, horizon + p + 1))
    lo = min(min(row) for row in rows if row) - 1
    hi = max(max(row) for row in rows if row) + 1
    cell = 4
    panel_width = (hi - lo + 1) * cell
    gap = 34
    left_x = 42
    right_x = left_x + panel_width + gap
    height = 34 + times * cell + 20
    width = right_x + panel_width + 16
    parts = _svg_header(width, height, f"Rule 30 paired space-time p={p}, Hmax={horizon}")
    parts.extend(
        [
            f'<text x="{left_x}" y="15">F^t(x)</text>',
            f'<text x="{right_x}" y="15">F^(t+{p})(x)</text>',
            f'<line class="axis" x1="{left_x + (0-lo)*cell}" y1="20" x2="{left_x + (0-lo)*cell}" y2="{20+times*cell}"/>',
            f'<line class="axis" x1="{right_x + (0-lo)*cell}" y1="20" x2="{right_x + (0-lo)*cell}" y2="{20+times*cell}"/>',
        ]
    )
    for time in range(times):
        y = 20 + time * cell
        for panel_x, row in ((left_x, rows[time]), (right_x, rows[time + p])):
            for coordinate in row:
                if lo <= coordinate <= hi:
                    x = panel_x + (coordinate - lo) * cell
                    parts.append(
                        f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#111111"/>'
                    )
    parts.append(f'<text x="4" y="{20+cell}">t=0</text>')
    parts.append(f'<text x="4" y="{20+(times-1)*cell}">t={times-1}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def _defect_svg(initial: tuple[int, ...], p: int, horizon: int) -> str:
    products = list(product_rows(initial, p, horizon + 1))
    coordinates = [coordinate for row in products for coordinate in row]
    lo, hi = min(coordinates) - 1, max(coordinates) + 1
    cell = 4
    left_x = 54
    height = 46 + len(products) * cell
    width = left_x + (hi - lo + 1) * cell + 16
    colors = {"11": "#555555", "01": "#2367c9", "10": "#d33a2c"}
    parts = _svg_header(width, height, f"Rule 30 four-state defect diagram p={p}, Hmax={horizon}")
    parts.extend(
        [
            '<text x="4" y="14">00 background; 11 gray; 01 blue; 10 red</text>',
            f'<line class="axis" x1="{left_x+(0-lo)*cell}" y1="20" x2="{left_x+(0-lo)*cell}" y2="{20+len(products)*cell}"/>',
        ]
    )
    for time, row in enumerate(products):
        y = 20 + time * cell
        for coordinate, state in row.items():
            if state.label == "00":
                continue
            x = left_x + (coordinate - lo) * cell
            parts.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{colors[state.label]}"/>'
            )
    parts.append(f'<text x="4" y="{20+cell}">t=0</text>')
    parts.append(f'<text x="4" y="{20+(len(products)-1)*cell}">t={len(products)-1}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def _forcing_data(initial: tuple[int, ...], p: int, horizon: int) -> dict[str, Any]:
    products = list(product_rows(initial, p, horizon + 1))
    previous = products[horizon]
    current = products[horizon + 1]
    triple = [previous.get(i, ProductState.AGREE_00) for i in (-1, 0, 1)]
    output = product_local(*triple)
    if not output.is_defect or current.get(0, ProductState.AGREE_00) != output:
        raise AssertionError("exact maximal model did not disagree at H+1")
    return {
        "forced_at_time": horizon + 1,
        "forced_coordinate": 0,
        "predecessor_coordinates": [-1, 0, 1],
        "predecessor_product_states": [state.label for state in triple],
        "a_neighborhood": [state.a for state in triple],
        "b_neighborhood": [state.b for state in triple],
        "a_output": output.a,
        "b_output": output.b,
        "product_output": output.label,
        "explanation": "the radius-one product neighborhood uniquely determines the centre defect",
    }


def generate_longest_diagrams(repository: str | Path) -> list[dict[str, Any]]:
    repository = Path(repository).resolve()
    transitions = list(csv.DictReader((repository / "results" / "exact_transitions.csv").open()))
    if any(row["exact_search_complete"] != "True" for row in transitions):
        raise RuntimeError("exact transition table is incomplete")
    output = repository / "results" / "longest_lived_diagrams"
    output.mkdir(parents=True, exist_ok=True)
    summaries: list[dict[str, Any]] = []
    for row in transitions:
        p, width = int(row["p"]), int(row["W"])
        horizon = int(row["exact_maximum_agreement_horizon"])
        record = _load_exact_longest_model(repository, row)
        initial = tuple(record["model"]["ones"])
        verification = verify_sat_model(initial, p=p, width=width, horizon=horizon)
        analysis = analyze_pilot_model(initial, p=p, horizon=horizon, motif_radius=3)
        forcing = _forcing_data(initial, p, horizon)
        prefix = f"p{p:02d}-W{width:02d}-H{horizon:03d}"
        space_path = output / f"{prefix}-space-time.svg"
        defect_path = output / f"{prefix}-defects.svg"
        data_path = output / f"{prefix}-analysis.json"
        write_text_atomic(space_path, _space_time_svg(initial, p, horizon))
        write_text_atomic(defect_path, _defect_svg(initial, p, horizon))
        data = {
            "p": p,
            "W": width,
            "exact_maximum_agreement_horizon": horizon,
            "initial_ones": list(initial),
            "verification": verification,
            "first_centre_disagreement": horizon + 1,
            "forcing": forcing,
            "leftmost_defect_trajectory": analysis["leftmost_defect_trajectory"][: horizon + 2],
            "rightmost_defect_trajectory": analysis["rightmost_defect_trajectory"][: horizon + 2],
            "boundary_motifs": [
                motif for motif in analysis["boundary_motifs"] if motif["time"] <= horizon + 1
            ],
            "space_time_diagram": str(space_path),
            "defect_diagram": str(defect_path),
        }
        write_json_atomic(data_path, data)
        summaries.append(data)
    motif_widths: dict[tuple[int, str, str], set[int]] = defaultdict(set)
    motif_observations: Counter[tuple[int, str, str]] = Counter()
    for data in summaries:
        for motif in data["boundary_motifs"]:
            key = (data["p"], motif["side"], motif["product"])
            motif_widths[key].add(data["W"])
            motif_observations[key] += 1
    shared_motifs = [
        {
            "p": key[0],
            "side": key[1],
            "product": key[2],
            "width_count": len(widths),
            "widths": sorted(widths),
            "observations": motif_observations[key],
        }
        for key, widths in sorted(
            motif_widths.items(),
            key=lambda item: (
                item[0][0],
                -len(item[1]),
                -motif_observations[item[0]],
                item[0][1:],
            ),
        )
        if len(widths) >= 2
    ]
    write_json_atomic(output / "shared_motifs.json", shared_motifs)
    return summaries


def candidate_linear_bounds(rows: list[dict[str, Any]]) -> dict[str, Any]:
    complete = [row for row in rows if row["exact_search_complete"] in {True, "True"}]
    result: dict[str, Any] = {"per_p": {}, "uniform": {}}
    for slope in (2, 3, 4):
        uniform_c = max(
            int(row["exact_maximum_agreement_horizon"]) - slope * int(row["W"])
            for row in complete
        )
        tight = [
            [int(row["p"]), int(row["W"])]
            for row in complete
            if int(row["exact_maximum_agreement_horizon"]) - slope * int(row["W"]) == uniform_c
        ]
        result["uniform"][str(slope)] = {"c": uniform_c, "tight_pairs": tight}
        for p in range(1, 13):
            group = [row for row in complete if int(row["p"]) == p]
            if not group:
                continue
            c = max(
                int(row["exact_maximum_agreement_horizon"]) - slope * int(row["W"])
                for row in group
            )
            result["per_p"].setdefault(str(p), {})[str(slope)] = {
                "c": c,
                "tight_widths": [
                    int(row["W"])
                    for row in group
                    if int(row["exact_maximum_agreement_horizon"]) - slope * int(row["W"]) == c
                ],
            }
    return result
