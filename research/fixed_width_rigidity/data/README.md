# Phase-1 data

## `phase1-results.json`

`PROVED_BOUNDED.` The `symmetric_exhaustive` section enumerates every nonzero
binary initial row supported in \([-W,W]\) for

\[
1\leq p\leq6,\qquad 1\leq W\leq9.
\]

It checks centre comparisons through the inherited first-UNSAT horizon,
finds no unresolved row, independently recovers all 54 inherited maxima, and
stores every extremizer on this domain. This is 699,039 initial rows, each
tested against all six periods. Evolution uses the campaign's packed
implementation, which the tests compare exhaustively with a separately
written literal set-of-cells simulator and with the repository reference
implementation.

`PROVED_BOUNDED.` On every nonzero row for \(1\leq p\leq6\),
\(1\leq W\leq8\), the layered disagreement graph contains a path to the first
centre defect and its minimum number of non-inward steps is at most \(W\).
This is 174,752 initial configurations for each of six periods, or 1,048,512
configuration-period tests.

`OBSERVED.` A seeded sample adds 36,000 causal-path tests at
\(10\leq W\leq12\), with no violation. Seed: `20260730`.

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

## Label-audit artifacts

`PROVED_BOUNDED.` `causal-label-audit.json` contains 1,048,512 canonical
minimum-path label tests on \(p\leq6,W\leq8\), all 842 extremizers in that
domain, exact local transition catalogues, all-path checks for the smallest
canonical obstructions, and cycle-deletion attempts.

`PROVED_BOUNDED.` `a-cone-phase-independent-small.json` is produced by a
second literal simulator which imports none of the campaign's other analysis
modules. It checks every minimum-charge path in 16,338 cases with
\(p\leq6,W\leq5\).

`PROVED_BOUNDED` / `OBSERVED.` `a-cone-phase-hostile-search.json` contains
638,374 discriminating tests beyond that domain. It records the first
\(A\)-cone/phase collision, at \(p=2,W=9\), on one noncanonical minimum path;
a collision-free minimum path exists for every tested row.

Reproduce these artifacts:

```bash
python3 research/fixed_width_rigidity/scripts/causal_label_audit.py
python3 research/fixed_width_rigidity/scripts/verify_a_cone_phase.py
python3 research/fixed_width_rigidity/scripts/search_a_cone_phase.py
```

## `finite-horizon-path-audit.json`

`PROVED_BOUNDED.` This Phase-2 artifact compares virtual-target,
occupied-boundary, real-cutoff, compactness, and nested-path constructions
without extending the general \(M(p,W)\) grid.

It exhausts 10,492 rows and 5,032 admissible agreement cutoffs only in

\[
(p,W)=(1,3),(2,3),(4,5),(2,6),
\]

and replays the five stored extremizers at \((2,8)\) and \((4,5)\).

There were no violations of the proved finite-horizon charge lower bound, no
canonical nearest-target \(A\)-cone/phase collisions, and no tested
minimum-path DAG without an injectively labelled path.

`REFUTED.` The artifact also stores admissible counterexamples to the virtual
target, occupied-boundary, and arbitrary outer-defect constructions.

Reproduce:

```bash
python3 research/fixed_width_rigidity/scripts/finite_horizon_paths.py
```
