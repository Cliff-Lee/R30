# Period-two obstruction integration audit

## Integration boundary

- Integration branch: `paper/rule30-obstruction-integration`.
- Seven-page baseline: `paper/original_rule30_revision` at
  `3a3647f3f0abc213d030349b75f375835048cdc9`.
- Campaign source: `research/p_block_lifting-final-campaign` at
  `6c12779208b3f42757c70436d3cce01699f1e621`.
- No merge, rebase, or cherry-pick from the campaign branch was used.  The
  campaign evidence was read directly with `git show`.
- The requested path
  `research/p_block_lifting/final_campaign/methods.md` does not exist in the
  pinned campaign commit.  Method details were instead verified in the
  campaign `README.md`, `reproducibility_manifest.json`, checker, tests, and
  machine-readable report.  No missing file was silently substituted.

The original manuscript was read end to end.  The audit also inspected the
pre-existing left-inverse and completion notes, including
`research/p_block_lifting/original_proof_reconstruction.md` on the manuscript
baseline and `research/p_block_lifting/notes/right_half_completion.md`.

## New-claim ledger

| New manuscript claim | Exact scope | Proof or checker source |
|---|---|---|
| Full shift, spatial periodicity, finite support, eventual-zero tails, and finite-height patches are distinct notions. | Terminology only; a repeated nonzero ring word is a full-shift configuration, not a finite-support row. | Definitions in `paper/original_rule30_revision/main.tex`; campaign `ring_witness_scope.md`. |
| A genuine centre/right width-two trace reconstructs every column to its left. | Uniqueness to the left only; no rightward reconstruction and no existence assertion for arbitrary sequence pairs. | Literal identity `x_{i-1}^t=x_i^{t+1}\oplus(x_i^t\lor x_{i+1}^t)` and induction in Proposition 6; all eight truth-table rows checked by `support/verify_period_two_obstruction.py`.  Campaign sources: `theorem_candidates.md` and `hostile_review.md`. |
| Every prescribed centre trace has continuum many full-shift completions. | Full shift only; no finite-support or zero-tail cardinality claim. | Right-half construction in Proposition 7 and `research/p_block_lifting/notes/right_half_completion.md`; injectivity comes from distinct time-zero right halves, and the full shift gives the matching upper bound. |
| `1111101 -> 0000001 -> 1000011 -> 0100110 -> 1111101` is a Rule 30 ring cycle. | Words list residues `0,...,6` left to right and use cyclic neighbours. | Direct displayed truth-table calculation; `support/verify_period_two_obstruction.py`; test `test_explicit_witness_transitions`. |
| Periodic repetition of the ring cycle is an exact infinite full-shift orbit. | Spatial period seven; not merely a finite-height patch. | Radius-one neighbourhoods are preserved modulo seven; campaign `ring_witness_scope.md`; the retained checker verifies every displayed ring transition. |
| The centre at residue 0 has least temporal period two. | Trace is `1010`: it alternates and is nonconstant. | Proposition 8; report field `centre_least_period`; test `test_centre_has_exact_period_two`. |
| The right neighbour at residue 1 has least temporal period four. | Trace is `1001`: the orbit repeats after four, while periods one and two fail. | Proposition 8; report field `right_least_period`; test `test_right_neighbour_has_exact_period_four`. |
| A period-two centre does not force its adjacent trace to be eventually period two on the unrestricted full shift. | Refutes only this unrestricted width-one-to-width-two forcing statement. | The pure period-four neighbour has recurring disagreements at temporal shift two.  Proposition 8 and campaign `hostile_review.md`. |
| The witness has neither finite support nor eventual-zero tails. | It repeats a nonzero word in both spatial directions.  The finite-support period-two problem remains open. | Scope paragraph immediately after Proposition 8; campaign `ring_witness_scope.md` and `final_decision.md`. |
| Seven is minimal for the stated ring property. | On an eventual ring cycle, site 0 has least period two and site 1 is not invariant under temporal shift two.  This is not a classification of all smaller-ring dynamics. | Exhaustion of every binary state for ring sizes 1--6; the size-seven displayed witness; two campaign local-rule implementations; independent checker report and `test_stated_property_is_absent_below_ring_size_seven`. |
| Known propagation results require width-two or a full predecessor neighbourhood. | Literature scope only; no novelty is claimed for the inverse mechanism. | Wolfram citation in the manuscript; campaign `kopra_width2_audit.md`, `jen_rule30_audit.md`, `rowland_periodicity_propagation.md`, and `literature_scope_table.md`. |
| The asymmetric period-one theorem remains the principal positive contribution. | Novelty remains subject to specialist confirmation; no unconditional priority claim is made. | Abstract and introduction lead with Theorem 3; related-work qualification uses “to the best of our literature audit.” |

## Hostile-review checklist

- **Left/right convention:** coordinates increase rightward; residue 1 is the
  right neighbour of centre residue 0.  The inverse reconstructs residue
  `i-1`, not `i+1`, and is checked on all eight truth-table rows.
- **Temporal phase:** the chosen phase starts from `1111101`, producing
  centre word `1010`.  A time shift would not change either least period.
- **Least periods:** the proof does not merely show divisibility.  The centre
  is nonconstant, and the neighbour fails both periods one and two.
- **Ring versus line:** periodic lifting is justified locally modulo seven;
  the manuscript never calls the witness finite support.
- **Width-two compatibility:** Proposition 6 assumes a genuine compatible
  Rule 30 spacetime and does not claim that every arbitrary sequence pair is
  realizable.
- **Continuum cardinality:** the right-half construction is complete and
  manuscript-sized, so the stronger proved statement was retained.  It is
  not transferred to finite-support completions.
- **Minimality scope:** the exhaustive property in the checker and the
  proposition are worded identically.  The result is labelled a finite
  computer-assisted proof.
- **Finite-support limitation:** the scope paragraph and limitations section
  both state that the two-sided finite-support `p=2` problem is open.
- **SAT status:** the depth-200 SAT campaign, timeouts, bracket, CNFs, DRAT
  files, and certificate paths are absent from the manuscript.  No timeout
  is described as UNSAT.
- **Abstract balance:** the exact asymmetric period-one theorem and complete
  extremizer classification lead; the obstruction is secondary and ends
  with its finite-support limitation.

## Reproducibility and presentation

- Independent report:
  `paper/original_rule30_revision/support/period_two_obstruction_report.json`.
- Independent checker:
  `paper/original_rule30_revision/support/verify_period_two_obstruction.py`.
- Focused tests:
  `paper/original_rule30_revision/support/tests/test_period_two_obstruction.py`.
- The revised PDF is nine pages, compared with seven at baseline.
- Tectonic reports no LaTeX errors, undefined references, missing citations,
  overfull boxes, or underfull boxes.
- The exact asymmetric theorem remains before the obstruction section and is
  visually the main displayed result.  The four-state orbit and coordinate
  table are legible without a decorative figure.
