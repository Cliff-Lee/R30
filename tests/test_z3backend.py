from __future__ import annotations

import pytest

pytest.importorskip("z3")

from rule30proof.verify import verify_sat_model
from rule30proof.z3backend import IncrementalRule30Z3


def test_incremental_models_verify_at_each_horizon() -> None:
    encoder = IncrementalRule30Z3(p=2, width=2, seed=7)
    for horizon in (0, 2, 5, 8):
        result = encoder.check(horizon)
        assert result.status in {"sat", "unsat"}
        if result.status == "sat":
            assert result.initial_ones is not None
            report = verify_sat_model(
                result.initial_ones, p=2, width=2, horizon=horizon
            )
            assert report["verified"]
        else:
            break


def test_incremental_does_not_shrink() -> None:
    encoder = IncrementalRule30Z3(p=1, width=1)
    encoder.extend(4)
    assertions = len(encoder.solver.assertions())
    encoder.extend(2)
    assert encoder.horizon == 4
    assert len(encoder.solver.assertions()) == assertions
    with pytest.raises(ValueError):
        encoder.check(2)
