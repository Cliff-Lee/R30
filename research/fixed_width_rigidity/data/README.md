# Phase-1 data

## `phase1-results.json`

`PROVED_BOUNDED.` The `symmetric_exhaustive` section enumerates every nonzero
binary initial row supported in \([-W,W]\) for

\[
1\leq p\leq6,\qquad 1\leq W\leq8.
\]

It checks centre comparisons through the inherited first-UNSAT horizon,
finds no unresolved row, independently recovers all 48 inherited maxima, and
stores every extremizer on this domain. Evolution uses the campaign's packed
implementation, which the tests compare exhaustively with a separately
written literal set-of-cells simulator and with the repository reference
implementation.

`PROVED_BOUNDED.` On every nonzero row for \(1\leq p\leq6\),
\(1\leq W\leq7\), the layered disagreement graph contains a path to the first
centre defect and its minimum number of non-inward steps is at most \(W\).
This is 43,681 initial configurations for each of six periods, or 262,086
configuration-period tests.

`OBSERVED.` A seeded sample adds 48,000 causal-path tests at
\(9\leq W\leq12\), with no violation. Seed: `20260730`.

`PROVED_BOUNDED.` Four asymmetric intervals are exhausted through comparison
time 48:

- \([0,8]\);
- \([-8,0]\);
- \([-3,6]\);
- \([-6,3]\).

Every row fails before the cap in all periods \(1\leq p\leq6\), so the stored
asymmetric maxima are exact for those intervals.

`SOURCE.` The inherited table and certificate manifest both contain
historical status `certificate-verified` for 240 cases. The raw CNF, DRAT,
and checker-log artifacts are absent locally, so this campaign did not rerun
those certificate checks. Structural metadata checks and the exhaustive
small-domain replay are separate from certificate verification.

Reproduce:

```bash
python3 research/fixed_width_rigidity/scripts/phase1.py
.venv/bin/python -m pytest -q research/fixed_width_rigidity/tests
```

The generator writes through a temporary file and replaces the result only
after successful completion.

