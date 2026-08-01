# Final proof audit

Date: 2026-08-01.  Verdict: the eight-rule period-one theorem and exact
constant-fibre classification close.  The result warrants Outcome B, a
specialist elementary classification note; it does not warrant a general
structural theorem beyond elementary rules.

## Definitions and indexing

- Coordinates increase rightward; a local neighbourhood is `(i-1,i,i+1)` and
  its Wolfram bit index is `4a+2b+c`.
- The enclosing box is exactly `[-ell,r]`.  Its endpoints and the origin need
  not be occupied; only the zero row is excluded.
- Trace time zero is the initial centre bit.  Horizon `H` comprises the
  comparisons at `t=0,...,H`, so the trace is constant at `H+2` times and a
  first failure at `tau` gives `H=tau-1`.
- The family paper explicitly adds `sup(empty)=-1` and `infinity` for an
  unbounded supremum.  These conventions are not silently attributed to the
  final asymmetric baseline source.
- The baseline Rule 30 theorem was copied without a symmetric-width
  reparameterization.  Its exact formula and enclosing-box population agree
  with Theorem `thm:asymmetric` in `paper/final_pierre/main.tex`.

## Local rules and independent implementations

- The Wolfram evaluator, independent `a+g(b,c)` evaluator, and ANF evaluator
  agree on all eight neighbourhoods for all eight rules.
- The family is derived by iterating the 256 truth tables, not accepted as a
  hard-coded input.
- Sparse row evolution and recursive light-cone evaluation independently
  agree on the retained witnesses.
- The universal right-edge formula uses `f(1,0,0)=1`; it proves nonextinction,
  so the eventual-to-exact time shift never lands on the excluded zero row.

## Forced columns

- The direct boundary engine fixes the centre at one and starts every positive
  site at zero.  Its time-zero output is therefore `C_1(0)=0`.
- Rules 90 and 150 use explicit formal-series equations and recurrences, not
  prefix recognition.  Rule 180 uses the restricted morphic language and an
  exact two-step intertwining identity.
- Rule 120's graph starts from the phase-zero all-zero six-cell prefix and
  closes under both arbitrary labels at site seven.  Therefore every actual
  infinite tail path is represented.  The graph has 26 phase-labelled states,
  52 labelled edges, phase counts `(5,7,6,4,4)`, and no bad state.
- Widths one through five each have a reachable bad state.  The manuscript
  limits “minimal” to this arbitrary-tail certificate template.

## Rule 120 fibre

- Literal inversion is
  `u_(t,j-1)=u_(t+1,j)+u_(t,j)u_(t,j+1)`.
- Five temporal bits are phase-labelled; cyclic rotations are not identified.
- The first repeated ordered pair is the state at reconstruction depths 6 and
  11.  Determinism, rather than a long replay, proves every later period-five
  column.
- Phase zero gives ones at distances `0,1,2,3` and at all positive multiples
  of five, and zero otherwise.  Hence the left tail is nonzero and there is no
  exceptional finite fibre when the initial right tail is zero.
- A second literal triangular implementation, without periodic wraparound,
  agrees through depth 40 and checks the phase-zero formula through depth 80.

## Constant fibres and horizons

- The triangular coefficient of `x_-k` in the time-`k` centre is one by left
  permutivity.  Thus each target trace fixes the initial left prefix uniquely.
- The all-zero target fixes the zero prefix.  The first nonzero bit outside
  `[-ell,0]` in the constant-one fibre changes the trace at that time, giving
  horizon `K-2`, not `K-1`.
- Rule 90's right-axis transfer uses reflection only because Rule 90 itself is
  reflection-invariant.  No reflection transfer is used for another rule.
- Rule 210's right-axis proof distinguishes centre one (the first comparison
  fails) from centre zero (the exact left edge reaches the centre at time
  `L`).
- The Rule 90 and 150 finite-fibre classifications follow from explicit
  additive trace series and injectivity of substitution by a series of
  valuation one.
- For Rule 210, the parity filter `D` has one-parity output and satisfies
  `D P_210=F_90 D`.  Reflecting this filtered half-word gives the unique
  negative half of every finite zero fibre.  The displayed Boolean induction
  is independently checked on all words through length 12.
- Rules 120 and 180 exclude finite constant-one rows by stabilization of their
  nondecreasing left edge and a two-cell local contradiction.  Rule 210 forces
  an infinite left tail; Rule 240 reads the entire initial left ray.
- The seven eternal witnesses have symbolic all-time proofs.  Finite replay
  through time 64 is used only to audit rule orientation and indexing.

## Corrected false claims

- `B` does not preserve every Rule 180 no-`00` word:
  `B(1011)=11001`.  Every use of the morphism is restricted to `phi(x)` and
  `B phi(x)`, where the no-`00` statement is proved locally.
- The Rule 180 singleton witness does not fill an interval.  It is `e_(t+1)`
  at even times and `e_t+e_(t+1)` at odd times.
- Rule 60 is infinite in every box, because `e_0` has constant-one trace.
- Rapid left expansivity and width-two aperiodicity do not imply aperiodicity
  of the single centre column.

## Test record

- Campaign discovery and proof audit: 41 passed.
- Manuscript claim tests: 4 passed.
- Preserved p=1 research claims: 5 passed with `PYTHONPATH=src`.
- Preserved final-manuscript claims: 3 passed with `PYTHONPATH=src`.
- An initial inherited invocation without `PYTHONPATH=src` failed to import
  `rule30proof`; rerunning with the repository source path passed.  Direct
  `unittest` discovery reports zero for the two inherited files because they
  contain pytest-style functions, so a small import-and-call harness executed
  every such function explicitly.
- `git diff --check` passed before manuscript drafting.
- Generated `__pycache__` directories are ignored by repository policy and are
  excluded from the campaign diff; they were not deleted.

## Literature and novelty boundary

The theorem-level matrix found no inspected primary result that supplies this
box-dependent horizon table or the finite-fibre parametrizations.  Jen's
column results, Kopra's wider-trace rapid-left-expansivity theorem, and the
traceability literature constrain parts of the problem but do not imply it.
The defensible claim is a complete classification of these eight elementary
rules.  No priority claim is made for a general rapidly left-expansive theorem.

## Paper decision

Outcome B.  The exact family table, finite fibres, forced-column dichotomy,
and preserved sharp Rule 30 corollary support a short specialist
classification note.  The hypothesis matrix does not support advertising a
broader structural necessary-and-sufficient theorem.

## Hostile-review revision audit

The final referee pass did not change the theorem table.  It strengthened the
Rule 180 endpoint definitions, the Rule 210 Boolean induction, and the Rule
120 finite-certificate presentation.  The displayed Rule 120 transition was
checked independently against every one of the 26 printed phase-states and 52
labelled edges.  The rebuilt PDF has 16 pages.  Its final log contains no
LaTeX warning, unresolved reference, citation error, or box warning, and all
16 rerendered pages passed visual inspection.

One rendering defect was found during that visual pass: labels placed in two
unnumbered Rule 210 displays inherited the section counter.  Both displays are
now numbered equations (10) and (11), and their prose references were checked
in extracted PDF text.  This was a typesetting/reference defect, not a change
to the parity-filter identity.
