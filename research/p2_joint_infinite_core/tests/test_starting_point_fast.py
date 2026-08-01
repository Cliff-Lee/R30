from __future__ import annotations

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "verify_starting_point_fast.py"
SPEC = importlib.util.spec_from_file_location("verify_starting_point_fast", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_fast_starting_point_audit() -> None:
    assert MODULE.main() == 0


def test_block_inverse_exhaustively() -> None:
    for centre in range(4):
        for right in range(4):
            for output in range(4):
                assert MODULE.h(MODULE.lam(centre, right, output), centre, right) == output


def test_block_rule_is_literal_f_squared() -> None:
    for left in range(4):
        for centre in range(4):
            for right in range(4):
                assert MODULE.h(left, centre, right) == MODULE.literal_f2_central_block(
                    left, centre, right
                )


def test_nonempty_staircase_semigroup() -> None:
    assert (
        MODULE.nonempty_transformation_semigroup()
        == MODULE.EXPECTED_NONEMPTY_STAIRCASE_SEMIGROUP
    )
