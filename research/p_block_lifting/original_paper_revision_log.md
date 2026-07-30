# Original Rule 30 paper revision log

## Startup

- Starting repository commit:
  `2788571a6533667e40b4fdf7921888cf2adcc2cc`.
- Starting branch: `research/p_block_lifting`.
- Revision branch: `paper/original_rule30_revision`.
- Original manuscript: `paper/main.tex` with sections under
  `paper/sections/`, bibliography `paper/references.bib`, generated tables
  under `paper/tables/`, and figures under `paper/figures/`.
- Original build: `cd paper && make check-data && make assets && make pdf`.
- Authoritative standalone period-one proof:
  `research/p1_exact/theorem_p1_exact.tex`.
- Relevant integration commits: `0fe7c6b`, `c5d0fea`, `c605c33`, and
  `83d77bb`.

The original manuscript is preserved unchanged.  The revision is developed
separately in `paper/original_rule30_revision/`.

## Initial state

At startup the tracked worktree was clean.  Intentionally ignored local
artifacts included the depth-200 p=2 DRAT files, witnesses, temporary
reports, Python caches, `.pytest_cache`, and `.venv`; these were preserved.
No ignored file is part of the manuscript revision.

## Manuscript identification

Repository history and content identify `paper/main.tex`, rather than a
research fragment or result note, as the intended original paper:

1. it has the complete author/title/abstract/bibliography structure;
2. it includes the exact theorem and all certified-computation sections;
3. `paper/README.md` and `paper/Makefile` give the build procedure;
4. commit `83d77bb` explicitly prepared it for external review.

The paper's original headline result is
\[
M(1,W)=W\qquad(W\geq0),
\]
with exact symmetric extremizer count
\[
N_W=2^W\quad(W\ {\rm even}),\qquad
N_W=2^W-1\quad(W\ {\rm odd}).
\]

## Revision decisions

- Preserve the exact symmetric theorem as the anchor and corollary.
- Strengthen it to arbitrary asymmetric support intervals `[-L,R]`.
- Retain the constant-trace reconstruction formulas because they are the
  proof mechanism and the source of the strengthening.
- Treat sideways completion as standard left-permutive background.
- Remove the large higher-shift computational survey from the revised
  theorem paper.  It remains available in the original manuscript and
  archive but is not needed for the strengthened theorem.
- Mention the p=2 completion-map work only to delimit the open boundary:
  the two-sided finite-support alternating-trace problem remains open.

## Build and verification result

- Revised source: `paper/original_rule30_revision/main.tex`.
- Revised PDF: `paper/original_rule30_revision/main.pdf`.
- Engine used on this host: official standalone Tectonic 0.16.9 with its
  cache under `/tmp`.
- Final build: successful, seven pages, no undefined references, citation
  warnings, overfull boxes, or underfull boxes.
- TeX auxiliary files were removed; the PDF was retained.
- The asymmetric horizon and count formulas were exhaustively checked for
  every \(0\leq L,R\leq5\) using a standalone literal Rule 30 table.
- The complete p=2 test suite, syntax checks, and repository diff checks are
  rerun at the final gate.
- Final test results: 26 p-block-lifting tests passed; the repository suite
  passed 26 tests with two Z3-dependent tests skipped because Z3 was not
  installed; the three directly relevant legacy groups passed 13 tests when
  run with `PYTHONPATH=src`.
