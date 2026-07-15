"""Fresh-process Z3 proof extraction used only by the bounded pilot."""

from __future__ import annotations

import argparse
import os
import tempfile
from pathlib import Path

import z3  # type: ignore[import-not-found]

# Proof production must be enabled before a solver/context is constructed.
z3.set_param(proof=True)

from .z3backend import IncrementalRule30Z3  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, required=True)
    parser.add_argument("--W", type=int, required=True)
    parser.add_argument("--H", type=int, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    solver = IncrementalRule30Z3(
        arguments.p, arguments.W, seed=arguments.seed, timeout_ms=60_000
    )
    result = solver.check(arguments.H)
    if result.status != "unsat":
        print(f"proof rerun returned {result.status}")
        return 2
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        "w",
        encoding="utf-8",
        dir=arguments.output.parent,
        delete=False,
        prefix=f".{arguments.output.name}.",
    ) as handle:
        handle.write(solver.solver.proof().sexpr())
        handle.write("\n")
        temporary = handle.name
    os.replace(temporary, arguments.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
