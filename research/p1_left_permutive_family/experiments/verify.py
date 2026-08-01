"""One-command verification for the paper and its computational supplement."""

from __future__ import annotations

import hashlib
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import time
import unittest


REPOSITORY = Path(__file__).resolve().parents[3]
CAMPAIGN = REPOSITORY / "research" / "p1_left_permutive_family"


def run_suite(path: Path, label: str) -> int:
    print(f"\n== {label} ==", flush=True)
    suite = unittest.defaultTestLoader.discover(str(path))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    return result.testsRun


def run_function_tests(path: Path, label: str) -> int:
    print(f"\n== {label} ==", flush=True)
    specification = importlib.util.spec_from_file_location(path.stem, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    tests = sorted(
        (name, value)
        for name, value in vars(module).items()
        if name.startswith("test_") and callable(value)
    )
    for name, test in tests:
        test()
        print(f"{name} ... ok", flush=True)
    return len(tests)


def certificate_summary() -> tuple[int, int, str]:
    from research.p1_left_permutive_family.experiments.c1_periodicity import (
        rule120_certificate,
    )

    certificate = rule120_certificate(6)
    payload = repr(
        (sorted(certificate.states), sorted(certificate.edges))
    ).encode("ascii")
    return (
        len(certificate.states),
        len(certificate.edges),
        hashlib.sha256(payload).hexdigest(),
    )


def main() -> None:
    started = time.perf_counter()
    os.chdir(REPOSITORY)
    sys.path.insert(0, str(REPOSITORY))
    sys.path.insert(0, str(REPOSITORY / "src"))

    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=REPOSITORY,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    print(f"Python: {sys.version.split()[0]}")
    print(f"Repository commit: {commit}")

    counts = {
        "campaign": run_suite(CAMPAIGN / "experiments" / "tests", "campaign tests"),
        "manuscript": run_suite(CAMPAIGN / "paper" / "tests", "manuscript tests"),
        "preserved research": run_function_tests(
            REPOSITORY / "tests" / "test_p1_exact_research.py",
            "preserved p=1 research claims",
        ),
        "preserved manuscript": run_function_tests(
            REPOSITORY
            / "research"
            / "paper_final_pierre"
            / "tests"
            / "test_final_manuscript_claims.py",
            "preserved Rule 30 manuscript claims",
        ),
    }
    states, edges, digest = certificate_summary()
    print("\n== certificate summary ==")
    print(f"Rule 120: {states} states, {edges} edges")
    print(f"Rule 120 SHA-256: {digest}")
    print(f"Test counts: {counts}")
    print(f"Elapsed seconds: {time.perf_counter() - started:.3f}")


if __name__ == "__main__":
    main()
