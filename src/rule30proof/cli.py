"""Command-line interface for exact experiments and artifact production."""

from __future__ import annotations

import argparse
import glob
import json
from pathlib import Path
from typing import Any

from .artifacts import run_id, solve_run, write_json_atomic, write_text_atomic
from .certificates import compile_certificate_status, run_certificates
from .crosscheck import randomized_crosscheck
from .dimacs import write_dimacs
from .frontier import build_frontier_graph, graph_to_dot, load_records
from .exact_study import compile_exact_transitions, generate_longest_diagrams, run_exact_search
from .mathematical_analysis import write_mathematical_reports
from .pilot import compile_pilot, run_pilot
from .sweep import parse_int_set, run_sweep


def _positive(value: str) -> int:
    result = int(value)
    if result < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return result


def _nonnegative(value: str) -> int:
    result = int(value)
    if result < 0:
        raise argparse.ArgumentTypeError("must be nonnegative")
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="rule30-proof")
    commands = parser.add_subparsers(dest="command", required=True)

    cross = commands.add_parser("cross-check", help="randomly cross-check both simulators")
    cross.add_argument("--trials", type=_nonnegative, default=100)
    cross.add_argument("--half-width", type=_nonnegative, default=20)
    cross.add_argument("--steps", type=_nonnegative, default=50)
    cross.add_argument("--seed", type=int, default=30)

    dimacs = commands.add_parser("dimacs", help="write an exact CaDiCaL DIMACS instance")
    dimacs.add_argument("--p", type=_positive, required=True)
    dimacs.add_argument("--W", type=_nonnegative, required=True)
    dimacs.add_argument("--H", type=_nonnegative, required=True)
    dimacs.add_argument("--output", type=Path, required=True)

    solve = commands.add_parser("solve", help="solve, verify, analyze, and save one instance")
    solve.add_argument("--p", type=_positive, required=True)
    solve.add_argument("--W", type=_nonnegative, required=True)
    solve.add_argument("--H", type=_nonnegative, required=True)
    solve.add_argument("--backend", choices=("z3", "cadical"), default="z3")
    solve.add_argument("--seed", type=int, default=30)
    solve.add_argument("--timeout-ms", type=_positive)
    solve.add_argument("--motif-radius", type=_nonnegative, default=3)
    solve.add_argument("--output", type=Path)
    solve.add_argument("--smt2", type=Path, help="also save Z3 assertions as SMT-LIB")
    solve.add_argument("--dimacs", type=Path, help="DIMACS path for the CaDiCaL backend")
    solve.add_argument("--cadical", default="cadical", help="CaDiCaL executable")
    solve.add_argument("--proof", type=Path, help="optional CaDiCaL proof-certificate output")

    sweep = commands.add_parser("sweep", help="resumable deterministic Z3 sweep")
    sweep.add_argument("--p", required=True, help="e.g. 1-8 or 1,3,5")
    sweep.add_argument("--W", required=True)
    sweep.add_argument("--H", required=True)
    sweep.add_argument("--output-dir", type=Path, required=True)
    sweep.add_argument("--jobs", type=_positive, default=1)
    sweep.add_argument("--base-seed", type=int, default=30)
    sweep.add_argument("--timeout-ms", type=_positive)
    sweep.add_argument("--motif-radius", type=_nonnegative, default=3)
    sweep.add_argument("--no-resume", action="store_true")

    graph = commands.add_parser("frontier-graph", help="graph observed boundary motif transitions")
    graph.add_argument("inputs", nargs="+", help="artifact paths or glob patterns")
    graph.add_argument("--output", type=Path, required=True)
    graph.add_argument("--dot", type=Path)

    pilot = commands.add_parser("pilot", help="run/resume the fixed first mathematical pilot")
    pilot.add_argument("--output-dir", type=Path, default=Path("results/pilot"))
    pilot.add_argument("--jobs", type=_positive)
    pilot.add_argument("--timeout-ms", type=_positive)
    pilot.add_argument("--motif-radius", type=_nonnegative, default=3)
    pilot.add_argument("--proof-variable-limit", type=_nonnegative, default=500)
    pilot.add_argument("--compile-only", action="store_true")

    exact = commands.add_parser("exact-transitions", help="run/resume exact integer transition searches")
    exact.add_argument("--repository", type=Path, default=Path.cwd())
    exact.add_argument("--p", default="1-12")
    exact.add_argument("--jobs", type=_positive)
    exact.add_argument("--compile-only", action="store_true")
    exact.add_argument("--diagrams", action="store_true")

    commands.add_parser("analyze-exact", help="write exact-transition mathematical reports")

    certificates = commands.add_parser("certificates", help="rerun exact UNSAT cases and check DRAT proofs")
    certificates.add_argument("--repository", type=Path, default=Path.cwd())
    certificates.add_argument("--cadical", required=True)
    certificates.add_argument("--checker", required=True)
    certificates.add_argument("--jobs", type=_positive)
    certificates.add_argument("--compile-only", action="store_true")
    certificates.add_argument(
        "--force", action="store_true", help="rerun solver and checker even when a record exists"
    )
    return parser


def _expand_inputs(patterns: list[str]) -> list[str]:
    paths: set[str] = set()
    for pattern in patterns:
        matches = glob.glob(pattern)
        paths.update(matches if matches else [pattern])
    return sorted(paths)


def main(argv: list[str] | None = None) -> int:
    arguments = build_parser().parse_args(argv)
    if arguments.command == "cross-check":
        randomized_crosscheck(
            trials=arguments.trials,
            half_width=arguments.half_width,
            steps=arguments.steps,
            seed=arguments.seed,
        )
        print(json.dumps({"status": "ok", "trials": arguments.trials, "seed": arguments.seed}))
        return 0
    if arguments.command == "dimacs":
        cnf = write_dimacs(
            arguments.output, p=arguments.p, width=arguments.W, horizon=arguments.H
        )
        print(json.dumps({
            "output": str(arguments.output),
            "variables": cnf.variable_count,
            "clauses": len(cnf.clauses),
        }))
        return 0
    if arguments.command == "solve":
        identifier = run_id(
            p=arguments.p, width=arguments.W, horizon=arguments.H,
            backend=arguments.backend, seed=arguments.seed,
        )
        output = arguments.output or Path("results") / f"{identifier}.json"
        dimacs_path = arguments.dimacs
        if arguments.backend == "cadical" and dimacs_path is None:
            dimacs_path = output.with_suffix(".cnf")
        record, smt2 = solve_run(
            p=arguments.p,
            width=arguments.W,
            horizon=arguments.H,
            backend=arguments.backend,
            seed=arguments.seed,
            timeout_ms=arguments.timeout_ms,
            motif_radius=arguments.motif_radius,
            dimacs_path=dimacs_path,
            cadical_executable=arguments.cadical,
            proof_path=arguments.proof,
        )
        write_json_atomic(output, record)
        if arguments.smt2 is not None:
            if smt2 is None:
                raise SystemExit("--smt2 is only available with --backend z3")
            write_text_atomic(arguments.smt2, smt2)
        print(json.dumps({
            "status": record["status"], "run_id": record["run_id"], "artifact": str(output)
        }))
        return 0 if record["status"] in {"sat", "unsat"} else 2
    if arguments.command == "sweep":
        manifest = run_sweep(
            p_values=parse_int_set(arguments.p),
            width_values=parse_int_set(arguments.W),
            horizon_values=parse_int_set(arguments.H),
            output_directory=arguments.output_dir,
            jobs=arguments.jobs,
            base_seed=arguments.base_seed,
            timeout_ms=arguments.timeout_ms,
            motif_radius=arguments.motif_radius,
            resume=not arguments.no_resume,
        )
        print(json.dumps(manifest, sort_keys=True))
        return 0
    if arguments.command == "frontier-graph":
        records = load_records(_expand_inputs(arguments.inputs))
        graph = build_frontier_graph(records)
        write_json_atomic(arguments.output, graph)
        if arguments.dot:
            write_text_atomic(arguments.dot, graph_to_dot(graph))
        print(json.dumps({
            "nodes": len(graph["nodes"]),
            "edges": len(graph["edges"]),
            "cycles": len(graph["nontrivial_cycles"]),
            "output": str(arguments.output),
        }))
        return 0
    if arguments.command == "pilot":
        if arguments.compile_only:
            manifest = compile_pilot(arguments.output_dir)
        else:
            manifest = run_pilot(
                output_directory=arguments.output_dir,
                jobs=arguments.jobs,
                timeout_ms=arguments.timeout_ms,
                motif_radius=arguments.motif_radius,
                proof_variable_limit=arguments.proof_variable_limit,
            )
        print(json.dumps(manifest, sort_keys=True))
        return 0
    if arguments.command == "exact-transitions":
        result: dict[str, Any] = {}
        if not arguments.compile_only:
            result["search"] = run_exact_search(
                repository=arguments.repository,
                p_values=parse_int_set(arguments.p),
                jobs=arguments.jobs,
            )
        rows = compile_exact_transitions(arguments.repository)
        result["complete_pairs"] = sum(row["exact_search_complete"] for row in rows)
        if arguments.diagrams:
            result["diagrams"] = len(generate_longest_diagrams(arguments.repository))
        print(json.dumps(result, sort_keys=True))
        return 0
    if arguments.command == "analyze-exact":
        print(json.dumps(write_mathematical_reports(Path.cwd()), sort_keys=True))
        return 0
    if arguments.command == "certificates":
        if arguments.compile_only:
            result = compile_certificate_status(arguments.repository)
        else:
            result = run_certificates(
                repository=arguments.repository,
                cadical=arguments.cadical,
                checker=arguments.checker,
                jobs=arguments.jobs,
                force=arguments.force,
            )
        print(json.dumps(result, sort_keys=True))
        return 0
    raise AssertionError(f"unhandled command: {arguments.command}")


if __name__ == "__main__":
    raise SystemExit(main())
