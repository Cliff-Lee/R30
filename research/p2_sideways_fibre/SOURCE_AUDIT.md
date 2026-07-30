# Source audit

`SOURCE`: This audit records the materials read before new state discovery.
The audit was performed at base commit `c34c5be72240554b0fdd16eec9bf283194cc6716`
on 2026-07-30. The source worktree was clean. No `AGENTS.md` file exists
under the repository root.

## Repository and branch boundary

* Current source branch at audit: `rule30-paper-final-pierre`.
* Prior p=2 branch: `research/p_block_lifting`.
* New branch/worktree: `research/p2_sideways_fibre` at
  `research/p2_sideways_fibre/`.
* Other relevant prior branches: `research/p_block_lifting-final-campaign`,
  `rule30-width2-lifting`, `rule30-fixed-width-rigidity`, and
  `paper/original_rule30_revision`.

## Exact definitions and conventions

`PROVED`: Coordinates increase to the right, Rule 30 is

\[
f(l,c,r)=l\mathbin{\oplus}(c\mathbin{\lor}r),
\qquad F(x)_j=f(x_{j-1},x_j,x_{j+1}).
\]

`PROVED`: A centre trace equality at inclusive horizon `H` imposes equalities
for times `0,...,H`, hence fixes the centre values through time `H+1`.

`PROVED`: The finite-cone radius-one dependence and left inverse are

\[
F^t(x)_0\text{ depends only on }x_{-t},\ldots,x_t,
\qquad
u_{t,j-1}=u_{t+1,j}\oplus(u_{t,j}\lor u_{t,j+1}).
\]

`PROVED`: In the p=1 source, `W` denotes the symmetric support box
`[-W,W]`; all intervals are inclusive and the zero configuration is excluded.
The new campaign uses the asymmetric box `[-ell,r]` and the same orientation.

## Primary proved inputs

1. `research/p1_exact/theorem_p1_exact.tex`, definitions, Lemma
   `Finite-cone trace reconstruction`, and Theorem `Exact one-step
   centre-agreement horizon`. The constant-one fibre is alternating on the
   negative side; the constant-zero fibre uses the prefix-OR/first-one formula
   `P_k`.
2. `paper/sections/trace_reconstruction.tex`, the manuscript version of the
   finite-cone lemma and its extension-independence proof.
3. `paper/sections/period_one.tex`, the manuscript period-one proof. It is
   protected and is not edited by this campaign.
4. `research/p1_exact/proof_dependencies.md` and `local_constraints.md`,
   which record the induction dependencies and finite local audits.
5. `paper/claim_ledger.md` and
   `research/paper_final_pierre/reports/theorem-status-ledger.md`, which
   distinguish unbounded proofs from bounded certificate results and open
   p>1 statements.

## Prior p=2 sideways and completion material

`SOURCE`: `research/p_block_lifting/experiments/p2_common.py` contains reusable
Rule 30, finite-support simulation, left-column inversion, and finite-height
triple helpers. It is prior code, not trusted without independent tests.

`SOURCE`: `research/p_block_lifting/experiments/p2_reconstruction_check.py`
checks short hand-derived alternating formulas for both phases.

`SOURCE`: `research/p_block_lifting/experiments/reconstructed_left_word.py`
constructs a shrinking right half, reconstructs the left word, checks literal
completion, and records long finite zero runs. Its `01`/`10` labels are useful
regression data but its finite examples do not settle infinite tails.

`SOURCE`: `research/p_block_lifting/notes/p2_reconstruction.tex`,
`notes/right_half_completion.md`, and `notes/reconstructed_left_word.md`
contain the prior finite-cone and alternating reconstruction calculations.

`SOURCE`: `research/p_block_lifting/notes/completion_map_finite_support.md`
and `notes/block_transducer_spec.md` formulate earlier completion/transducer
ideas. They do not supply an exact finite-index theorem.

## Prior p=2 reductions and negative results

`SOURCE`: `research/p_block_lifting/final_campaign/hostile_review.md`,
`final_decision.md`, `final_campaign/final_decision.md`, and
`final_campaign/theorem_candidates.md` report that the same-period neighbour
lifting shortcut is invalid or insufficient, that finite-prefix truncation
cannot recognize a fixed support tail, and that the global shielding or
bounded-multiplicity step remains open.

`SOURCE`: `research/width2_lifting/theory/obstruction-analysis.md`,
`boundary-state-analysis.md`, `theory/neighbour-transducer.md`, and
`reports/final-assessment.md` record the seven-site/unrestricted obstruction,
width-two reconstruction, and local-neighbour transducer limitations.

`REFUTED`: A period-two centre on the unrestricted full shift need not lift to
a period-two neighbour; prior period-seven ring data gives a centre period two
with neighbour period four.

`PROVED`: Finite-prefix light-cone truncation can realize arbitrary finite
trace prefixes with finite support when the support box is allowed to grow.
This does not imply the fixed-box theorem.

`UNKNOWN`: No prior source proves that an eventually-zero right input has a
non-eventually-zero alternating completion.

## Reviews and final decision notes

`SOURCE`: `research/paper_final_pierre/reports/proof-audit.md`,
`reports/referee-review.md`, `reports/final-readiness.md`, and
`reports/theorem-status-ledger.md` confirm the period-one proof audit and keep
the all-period statement open.

`SOURCE`: `research/fixed_width_rigidity/` and
`research/cutoff_path_final_closure/` contain later defect/frontier audits.
They identify causal facts and local collision lemmas, but leave selector
injectivity, terminal shielding, or an equivalent global boundary statement
open. They are secondary diagnostics for this campaign.

## Reusable code and tests

* `research/p1_exact/p1_tools.py`, `check_lemmas.py`, and
  `enumerate_witnesses.py` for p=1 regression ideas.
* `research/p_block_lifting/experiments/p2_common.py`,
  `p2_reconstruction_check.py`, and `reconstructed_left_word.py` for
  comparison only.
* `tests/test_p1_exact_research.py`, prior p=2 reconstruction tests, and
  `research/width2_lifting/tests/test_neighbour_transducer.py` as external
  regression references.
* `src/rule30proof/reference.py` and `tests/test_simulators.py` for the
  repository's existing literal/bit-parallel conventions.

The new implementation is independent and will not import the prior p=2
research module as its reference oracle.

## Bounded observations versus proved inputs

`OBSERVED`: Prior finite searches found long but finite reconstructed zero
runs and recurrent branching in local neighbour descriptions.

`OBSERVED`: Bounded residual or local-state stabilization in prior work was
not accompanied by an analytic finite-index proof.

`UNKNOWN`: Whether the exact paired residual quotient is finite, countably
parametric, or has a different structure.

## Protected artifacts

The following remain untouched:

* `research/p1_exact/` proof and data;
* `research/p_block_lifting/` prior branch and reports;
* `research/width2_lifting/certificates/` CNF/DRAT artifacts;
* all `results/` certificate data and manifests;
* `paper/` and `paper/final_pierre/` manuscript sources and compiled files.

No new SAT campaign is planned. Exact computations in this worktree are
small, restartable, and directed at the paired sideways fibre.
