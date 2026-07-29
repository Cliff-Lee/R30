# Rule 30 \(p=2\) block-lifting research

This directory is an isolated, exploratory proof stage.  It does not modify
the manuscript or the certified \(p=1\) artifacts.

The mathematical baseline is in `problem_reformulation.md` and `notes/`.
Executable checks are in `experiments/`, regression tests in `tests/`, and
checkable bounded-search artifacts in `certs/`.  The current computational
frontier is summarized in `stage_summary.md`.  The focused structural notes
are `notes/reconstructed_left_word.md`, `notes/right_half_completion.md`,
`notes/complementary_parity.md`, and
`notes/completion_map_finite_support.md`; theorem status is collected in
`theorem_candidates.md`.

Status labels have their literal meanings:

- **SOURCE:** a statement extracted from a cited source;
- **OBSERVED:** a reproducible finite computation;
- **CONJECTURED:** an extrapolation or proposed lemma;
- **OPEN:** a precise question for which neither direction is established;
- **PROVED:** a mathematical derivation or independently checked finite
  certificate within its stated scope;
- **REFUTED:** a claim with a verified counterexample.

No bounded cone result in this directory is an assertion about an infinite
eventually-zero tail.

The current principal question is whether an eventually-zero right input can
have an eventually-zero image under either alternating completion map.
Phase transfer proves that finite-support existence is phase-independent.
No configuration supported only on the nonnegative half-line can work, but
the two-sided finite-support question remains **OPEN**.

The final attempt on the present invariant/finite-memory route is documented
in `notes/final_p2_attack.md`; its stopping decision is
`final_decision.md`.
