# Progress report: Phase 1 gate

## Outcome

Phase 1 is complete and remains proof-oriented.

`PROVED.` The exact nonlinear disagreement rule, centre gate, defect-parent
property, nested fixed-support cone, path geometry, local transition
catalogue, and conditional cone-label bound have symbolic proofs.

`PROVED_BOUNDED.` The inherited maxima were independently recovered for
\(p\leq6,W\leq9\). The minimum-charge causal bound was checked in 1,048,512
cases through \(W=8\). Every new simulator and graph routine has independent
tests.

`REFUTED.` Position injectivity, initial-weight charging, blockwise backbone
growth, every-\(p\)-block model shrinkage, local-transition acyclicity, and
injectivity of \(A\)-cone/phase on every minimum path all fail.

`CONJECTURED.` Whenever a first centre defect exists, some minimum-charge path
to it has distinct \(A\)-cone/phase labels.

`UNKNOWN.` The campaign has not proved that a first centre defect must exist.
That path-production gap is logically necessary before any conditional
first-failure bound proves \(M(p,W)<\infty\).

## Computational record

The main bounded results are:

- 699,039 initial rows exhaustively tested against \(p=1,\ldots,6\) through
  \(W=9\), reproducing 54 inherited maxima;
- 1,048,512 canonical minimum-path label tests at \(p\leq6,W\leq8\);
- 16,338 independent all-minimum-path checks at \(p\leq6,W\leq5\);
- 638,374 hostile cone-label tests, including all \(p=2,W=9\) rows and exact
  larger-period small-width cases;
- 30 exact constraint/backbone/ANF cases with ANF through \(W=5\);
- four asymmetric intervals exhausted through comparison time 48.

No run was unresolved at its inherited first-UNSAT bound.

The interrupted multiplicity artifacts were recovered without regeneration.
All JSON files parsed, all embedded source hashes matched, and the complete
test suite passed. Exact artifact and source hashes are recorded in
`theory/a-cone-phase-analysis.md`.

## Decision gate

The campaign is closest to **Gate A: candidate monotone/invariant found**, but
has not passed it as a theorem.

The useful state is not a scalar local potential. It is the nested
fixed-support \(A\)-cone plus phase, combined with global selection in the
minimum-charge defect DAG. The exact next question is a rainbow-path
selection lemma:

> Does every minimum-charge DAG to a first centre defect contain a path whose
> charged arrivals have distinct \(A\)-cone/phase labels?

The all-minimum version is false; the existential version survived all tests.

Even a proof of that lemma gives only the conditional bound

\[
\tau\leq(4p+1)W+5p.
\]

A second lemma must produce an appropriate path from an arbitrary long
centre-agreement interval, including the hypothetical infinite-agreement
case.

## Package assessment

`OBSERVED.` No missing optional package would materially improve the
strongest proof direction at this gate.

The needed operations—literal evolution, layered shortest paths, reachability,
SCCs, coloured-path collision detection, and collision-free path search—are
implemented dependency-free and complete the current bounded cases in
seconds. The remaining obstacle is a structural Rule 30 rerouting theorem,
not computational scale or unavailable algebra.

If a later concrete need arises, a BDD package such as `dd` could compress
families of coloured minimum paths at larger \(W\). Phase 1 provides no
evidence that installing it now would resolve the symbolic selection or
path-production gaps, so no package installation is recommended.

## Reproduction

```bash
python3 research/fixed_width_rigidity/scripts/phase1.py \
  --maximum-width 9 --causal-width 8
python3 research/fixed_width_rigidity/scripts/structure.py
python3 research/fixed_width_rigidity/scripts/defect_analysis.py
python3 research/fixed_width_rigidity/scripts/causal_label_audit.py
python3 research/fixed_width_rigidity/scripts/verify_a_cone_phase.py
python3 research/fixed_width_rigidity/scripts/search_a_cone_phase.py
python3 research/fixed_width_rigidity/scripts/render_examples.py
.venv/bin/python -m pytest -q research/fixed_width_rigidity/tests
python3 -m py_compile research/fixed_width_rigidity/scripts/*.py
```
