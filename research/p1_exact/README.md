# Exact one-step centre agreement for Rule 30

## Status

This directory contains an isolated proof and computational audit of

\[
M(1,W)=W\qquad(W\in\mathbb N_0).
\]

The proof is complete in `theorem_p1_exact.tex` and expanded in
`proof_attempt.md`.  It has **not** been inserted into the manuscript; it should
receive an independent mathematical audit first.  Nothing here changes the
certified transition table, CNFs, DRAT certificates, manifests, hashes, or the
completed encoding-correctness milestone.

## Exact convention

The project defines

\[
\mathcal X_W=\{x:\mathbb Z\to\{0,1\}:x\ne0,
\operatorname{supp}(x)\subseteq[-W,W]\}
\]

and

\[
\mathcal E(1,W,H)\iff
\exists x\in\mathcal X_W\ \forall s\in\{0,\ldots,H\}:
F^s(x)_0=F^{s+1}(x)_0.
\]

The interval and horizon are inclusive: horizon `H` imposes `H+1`
equalities and makes the centre column constant at times `0,...,H+1`.
Then

\[
M(1,W)=\sup\{H\in\mathbb N_0:\mathcal E(1,W,H)\},
\]

with the project's `-1` and infinity conventions.  Thus the theorem says that
there is a witness at `H=W`, while `H=W+1` is impossible.  The certified study
starts at `W=1`; the proof also covers the software-admissible base case `W=0`.

Coordinates increase to the right and

\[
f(\ell,c,r)=\ell\mathbin{\mathrm{xor}}(c\mathbin{\mathrm{or}}r),
\qquad F(x)_j=f(x_{j-1},x_j,x_{j+1}).
\]

## Main result and proof dependencies

The lower-bound witness is

\[
\operatorname{supp}(x^{(W)})=
\{-W,-W+2,-W+4,\ldots\}\cap(-\infty,1].
\]

It has centre value one for even `W` and zero for odd `W`, unchanged through
time `W+1`.  A semi-infinite alternating wall proves this without relying on
experimentation.

The upper bound reconstructs the initial row to the left from a constant
centre trace.  A constant-one trace forces alternating constant columns to the
left.  For a constant-zero trace, the forced initial value at `-k` is

\[
P_k(r_1,\ldots,r_k)=
\begin{cases}
0,&k=0,\\
\bigvee_{i=1}^k r_i,&k\text{ odd},\\
r_k\wedge\bigwedge_{i=1}^{k-1}\neg r_i,&k>0\text{ even},
\end{cases}
\]

where `r_i=x_i`.  Choosing an odd `k` just outside `[-W,W]` forces the entire
right half, hence the reconstructed left half, to be zero.  The constant-one
case instead forces a one at one of the first two sites outside the left
boundary.  Both contradict a nonzero counterexample at `H=W+1`.

See `proof_dependencies.md` for the lemma graph and `local_constraints.md` for
all eight local cases.

## Evidence audit

`results/exact_transitions.csv` contains the 20 certified rows `p=1`,
`1<=W<=20`; every row records maximum horizon `W`, first UNSAT horizon `W+1`,
and `certificate-verified`.  This was checked independently by parsing the CSV,
not inferred from the paper's prose.

Endpoint witnesses come from:

- `results/exact_search_runs/p01-W*-H*.json` when the exact incremental search
  stored the endpoint SAT model;
- the pilot endpoint model for `W=4,8,16`, where the exact search began at the
  already-known endpoint and therefore stored no duplicate SAT record;
- `results/longest_lived_diagrams/`, which contains the corresponding
  spacetime, defect, and analysis artifacts;
- `results/certificates/` and `results/exact_unsat_instances/`, which contain
  the first-UNSAT artifacts.

Implementation audit references (line numbers at this branch state):

- `src/rule30proof/exact_study.py:44-121`: incremental endpoint search, model
  extraction, and independent witness verification;
- `src/rule30proof/exact_study.py:180-226`: `first_unsat - 1` endpoint
  convention in `compile_exact_transitions`;
- `src/rule30proof/exact_study.py:229-239`: exact-model/pilot-model fallback;
- `src/rule30proof/exact_study.py:340-379`: diagram generation and replay;
- `src/rule30proof/reference.py:22-27`: project truth-table implementation;
- `src/rule30proof/reference.py:44-59`: inclusive row and trace endpoints;
- `paper/sections/definitions.tex:4-42`: mathematical orientation, support,
  inclusive horizon, and definition of `M`.

The solver-selected endpoint models are not a canonical family.  The new CSV
records all 20 archived endpoint models alongside the closed-form family
through `W=64`.  The latter rows are exploratory and do not alter certified
results.

## Reproduction

From the repository root:

```bash
python research/p1_exact/check_lemmas.py \
  --max-trace 10 --max-exhaustive-width 10 --max-construction-width 256
python research/p1_exact/enumerate_witnesses.py \
  --max-width 64 --exhaustive-width 10
python -m pytest tests/test_p1_exact_research.py
make test
make -C paper check-data
make -C paper pdf
```

`check_lemmas.py` exhaustively checks the truth table, every finite Boolean
case in the prefix and trace-reconstruction lemmas through size 10, the full
configuration classification for `W=0,...,10`, absence of a witness at
`H=W+1` in those widths, and the construction through `W=256`.

## Files

- `witnesses.csv`: closed-form witnesses through `W=64` and all archived
  solver-selected `p=1` endpoint witnesses through `W=20`.
- `witness_analysis.md`: exhaustive counts, triangles, pattern analysis, and
  rejected visual conjectures.
- `local_constraints.md`: truth table, implication table, Boolean identities,
  and trace reconstruction.
- `proof_attempt.md`: detailed proof development and classification corollary.
- `theorem_p1_exact.tex`: publication-ready theorem and proof, held outside the
  manuscript pending audit.
- `proof_dependencies.md`: dependency outline and audit checklist.
- `open_cases.md`: remaining assurance work and deliberately unpursued routes.
- `p1_tools.py`, `enumerate_witnesses.py`, `check_lemmas.py`: isolated research
  code; `tests/test_p1_exact_research.py` supplies project-level tests.
