# Campaign status

Last updated: 2026-08-01 (Asia/Shanghai)

## Phase 1 — repository and manuscript audit

Status: complete.

Completed tasks:

- Audited the launch directory, actual Git repository, branches, tags, remotes,
  worktrees, and uncommitted work.
- Confirmed that no applicable `AGENTS.md` exists in the Rule 30 worktrees.
- Preserved the dirty p=2 worktree without reading it for mathematical input or
  modifying any of its files.
- Created isolated branch `research/p1-left-permutive-family` and worktree from
  the newest clean complete p=1 manuscript commit `c34c5be`.
- Recorded the repository state in `notes/repository_snapshot.md`.
- Read the final asymmetric manuscript, the longer p=1 proof, the proof and
  notation audits, and the relevant verification code.
- Reconstructed the exact definitions and theorem in
  `notes/exact_problem_definition.md`.
- Replayed the independent asymmetric audit (36 boxes, 7,902 nonzero rows), the
  p=1 Boolean/reconstruction checker, and 8 focused tests.

Proved claims confirmed:

- The baseline function is the inclusive asymmetric horizon
  `M_p(ell,r)`, not a primary symmetric-width function.
- The Rule 30 formula is exactly
  \[
  M_1(\ell,r)=
  \begin{cases}
  \ell,&r=0,\ \ell\text{ even},\\
  \ell-1,&r=0,\ \ell\text{ odd},\\
  \max\{\ell,r-2\},&r\ge1.
  \end{cases}
  \]
- The theorem covers every nonzero row supported within the enclosing box;
  endpoints and centre need not be occupied.
- The unbounded proof depends on left reconstruction plus a
  Rule-30-specific prefix-OR identity, not on finite enumeration.

False conjectures or corrected assumptions:

- `M_1(ell,r)=ell` for all asymmetric boxes is false; the right extent matters.
- The final manuscript does not define a preperiod parameter and does not make
  `M_1` an eventual-agreement maximum. It measures agreement from time zero.
- “Zero boundary” is an initial zero-tail condition, not a stationary temporal
  boundary for Rule 30.

Current blockers:

- None for beginning the targeted literature audit.

Exact next step:

- Derive the eight quiescent left-permutive elementary rules independently from
  the Wolfram truth-table convention and build the rule catalogue, separating
  proofs from preliminary observations.

## Phase 2 — targeted primary-source literature audit

Status: complete.

Completed tasks:

- Inspected theorem statements in primary sources on rapid left expansivity,
  temporal columns, trace subshifts, additive rules, nilpotency, blocking words,
  left closing, and travelling patterns.
- Recorded each result's hypotheses, conclusion, direct overlap, and remaining
  work in `notes/literature_matrix.md`.
- Added `references.bib` for the campaign.

Proved claims confirmed or audited:

- No inspected result directly implies the proposed exact asymmetric family
  classification.
- Rapid left expansivity alone cannot be the desired width-one criterion:
  Kopra explicitly records Rule 90 as rapidly left expansive despite an
  eventually periodic single column.
- Known permutive reconstruction should be separated from the new finite-tail
  obstruction, and additive cases should use exact linear algebra.

False conjectures or corrected assumptions:

- Width-two trace aperiodicity does not imply width-one trace aperiodicity.
- Positive expansivity does not exclude exceptional constant centre columns.
- General traceability and nilpotency theorems do not specialize automatically
  to the fixed-rule, finite-zero-background horizon `M_1(ell,r)`.

Current blockers:

- None. A final priority/novelty claim remains intentionally pending until the
  exact family theorem is proved and searched in its final form.

Exact next step:

- Build the generic, independently checked experiment framework and compute a
  modest exact rectangle before proposing formulas for the remaining boxes.

## Phase 3 — eight-rule catalogue

Status: complete.

Completed tasks:

- Derived all eight rules from `f(a,b,c)=a+g(b,c)` and `g(0,0)=0` using the
  Wolfram truth-table convention.
- Recorded full truth tables, algebraic normal forms, dependency/permutivity
  classes, quiescent states, and reflection/complement/conjugacy transforms in
  `notes/rule_catalogue.md`.
- Proved the universal right-edge law and the four-rule invariant-zero-half-line
  law.
- Classified all finite one-step rigid `+1` translators in the family.
- Gave explicit unbounded constant-trace mechanisms for every rule except 30.

Proved claims:

- The quiescent left-permutive family is exactly
  `{30,60,90,120,150,180,210,240}`.
- Rule 30 is the unique member whose period-one horizon is finite for every
  asymmetric support box.
- Rule 120 has exactly the finite no-adjacent-one right-moving patterns; Rule
  240 translates every finite pattern; the other six have no nonzero finite
  one-step rigid translator.

False conjectures or corrected assumptions:

- Left permutivity and quiescent zero alone are far from sufficient.
- Positive/bipermutive behaviour is not sufficient: Rules 90 and 150 have
  explicit constant centre traces.
- Absence of finite stationary patterns or one-step rigid translators is not sufficient:
  Rule 60 has neither, but has a one-sided invisible region.

Current blockers:

- Exact finite values in the boundary boxes not covered by the infinite
  witnesses are still unknown.
- The first bounded run found and resolved a catalogue omission: Rule 60's
  singleton at the origin has an identically one trace, so Rule 60 is infinite
  in every box, not only when `r>=1`.

Exact next step:

- Phase 4: implement two independent evaluators and bounded exact enumeration,
  including witness replay and indexing tests, then inspect the smallest
  extremizers before attempting formulas.

## Phase 4a — interruption recovery and `C_1` finite local classification

Status: complete.

Recovered completed work:

- Audited the isolated worktree, commit, untracked campaign tree, recent diff,
  artifact hashes, and running processes after the interrupted turn; details
  are in `notes/interruption_recovery_audit.md`.
- Confirmed that no Python or test process survived and that the interruption
  occurred after the last read-only boundary-column diagnostic completed.
- Preserved the repository/manuscript/literature audits, eight-rule catalogue,
  first bounded rectangle, generic experiment framework, and Rule 60
  correction without recreating them.
- Confirmed that the separate p=2 worktree was not modified.

Tests run:

- Campaign test discovery: 16 passed.
- Preserved final-manuscript claim tests: 3 passed.
- All seven newly recorded infinite witnesses replayed through time 64 in both
  the sparse spacetime and recursive light-cone engines.
- The Rule 120 certificate has exactly 26 phase-states and 52 labelled edges,
  with phase counts `(5,7,6,4,4)` and no bad state.
- All 143 Rule 180 no-`00` words through length 10 passed the independent
  two-step intertwining audit.  The unbounded proof is the displayed local
  algebra, not this bounded count.

Established claims:

- The forced constant-one boundary column `C_1^F` is now exactly classified
  for all eight rules; see `notes/c1_periodicity_classification.md`.
- Exactly Rules 30, 60, 120, 210, and 240 have ultimately periodic `C_1`;
  Rules 90, 150, and 180 do not.
- Rule 120 has the pure period-five column `(01101)^infinity`, proved by a
  closed six-cell arbitrary-tail graph (`FINITE-CASE PROVED`).
- Rule 90 and Rule 150 have exact 2-automatic columns derived by formal power
  series; Rule 180 has an exact doubling recurrence derived from
  `phi(0)=01`, `phi(1)=11`.
- The Rule 60 correction is valid: `{0}` has identically one trace and gives
  infinite horizon in every Rule 60 box.
- `notes/claim_register.md` now records the proof status of every strong claim
  reached so far.

Counterexamples and corrected assumptions:

- A short apparently repeating prefix is not evidence of temporal
  periodicity: the Rule 90, 150, and 180 columns have exact nonperiodic
  doubling recurrences.
- Prefix widths one through five do not certify Rule 120 against an arbitrary
  tail; each has a reachable spurious bad state.  Width six is the first width
  that closes for this proof template.
- The tempting Rule 180 claim that `B` preserves the entire no-`00` language
  is false: `B(1011)=11001`.  The corrected proof uses only the true statements
  that `phi(x)` and `B phi(x)` have no `00`, together with the local identity
  `B^2 phi=phi B` on no-`00` inputs.
- The earlier Rule 60 statement restricted infinity to `r>=1`; its singleton
  counterexample shows infinity in every box.

Current blocker:

- The `C_1` problem is resolved.  The complete box theorem still needs the
  constant-trace fibres obtained by reconstructing columns to the left.  The
  smallest unresolved fibre is Rule 120: its period-five `C_1` must be fed
  through the left-reconstruction map and the resulting short column cycle
  certified before the conjectured one-axis horizon formula can be promoted.

Exact next step:

- Compute **only** the Rule 120 reconstruction orbit of the adjacent
  period-five columns, identify its first repeated ordered pair, and turn that
  finite cycle into a human-readable lemma for the forced initial left word.
  Do not enlarge the `(ell,r)` sweep.

## Phase 4b — Rule 120 fibre closure and eternal witnesses

Status: complete.

Recovered completed work:

- Reconfirmed the isolated worktree, branch, base commit, untracked campaign
  tree, worktree list, clean tracked diff, and absence of active research
  Python, test, search, or LaTeX compilation processes.
- Located the interruption after the Rule 120 ordered reconstruction had
  completed and after the Rule 180 witness note had been corrected, but before
  the corrected Rule 180 focused test had been rerun.
- Preserved every completed note, program, and test.  The preserved Rule 30
  manuscript and the separate p=2 worktree remain untouched.

Tests run:

- Campaign test discovery at the recovered checkpoint: 16 passed.
- Preserved p=1/final-manuscript claim tests: 8 passed (5 plus 3).
- New Rule 120 fibre tests: 4 passed.
- New eternal-witness identity and replay tests: 7 passed after correcting the
  Rule 180 support description.
- `git diff --check` passed before the new notes were recorded.

Established claims:

- In literal Rule 120 coordinates, left reconstruction is
  `u_(t,j-1)=u_(t+1,j)+u_(t,j)u_(t,j+1)`.
- Starting with the phase-labelled pair
  `(C_0,C_1)=(11111,01101)`, the first repeated ordered pair occurs at
  reconstruction depths 6 and 11.  Determinism gives an exact spatial
  five-cycle thereafter.
- The forced phase-zero left fibre has ones at distances `0,1,2,3`, zero at
  distance 4, and thereafter a one exactly at multiples of five.  It therefore
  has a nonzero infinite left tail, and there is no exceptional finite fibre
  with zero initial right tail and constant-one centre trace.
- Rules 60, 90, 120, 150, 180, 210, and 240 each now have a human-readable
  all-time proof for the finite-support constant-trace witness recorded in
  `notes/eternal_witnesses.md`.

Counterexamples and corrected assumptions:

- The Rule 180 singleton witness does not fill the interval `[1,1+t]`.
  Its exact orbit is `e_(t+1)` at even times and `e_t+e_(t+1)` at odd times,
  from `F(e_j)=e_j+e_(j+1)` and
  `F(e_j+e_(j+1))=e_(j+2)`.
- A replay through time 64 remains an indexing audit; none of the eternal
  conclusions relies on it.

Current blocker:

- The finite-support bridge is not yet complete.  It must classify both
  constant values, handle time shifts without changing the quiescent rule,
  and derive the finite boundary-box horizons from unique one-sided fibres.

Exact next step:

- Prove the universal triangular one-sided reconstruction lemma and derive the
  exact forced constant-zero and constant-one initial fibres for all eight
  rules.  This is a finite local calculation, not a support sweep.

## Phase 5 — exact family theorem and structural comparison

Status: complete.

Completed tasks:

- Proved the universal triangular one-sided reconstruction lemma.
- Derived the eight exact constant-one zero-right-tail initial fibres by
  human-readable recurrences, additive formal series, the Rule 120 ordered
  cycle, and a Rule 180 symmetrized morphic boundary construction.
- Derived every exact finite left-axis horizon from the first forced occupied
  cell beyond `-ell`.
- Completed the other boundary cases by Rule 90 reflection and the exact Rule
  210 left-edge arrival argument.
- Proved the complete eight-rule `M_1^F(ell,r)` table in
  `notes/family_horizon_theorem.md`.
- Proved the nonextinction/time-shift bridge and classified the possible
  eventual constant values for every rule.
- Audited the candidate structural hypotheses across all eight rules in
  `notes/hypothesis_matrix.md`.

Tests run:

- One-sided fibres: 3 passed, including two independent reconstructions
  through depth 48 and an independent Rule 180 symmetrization identity.
- Family-horizon focused tests: 3 passed.
- Full campaign discovery after these additions: 33 passed.

Established claims:

- The exact family theorem is now proved.  Rule 30 is the unique family member
  with finite `M_1^F(ell,r)` in every box.
- The possible eventual constants are: none for Rule 30; both zero and one for
  Rules 60 and 150; zero only for Rules 90, 120, 180, 210, and 240.
- The time-shift bridge is valid for the entire family because the universal
  right-edge law prevents a nonzero finite row from becoming zero.
- The exact Rule 30 asymmetric formula is retained without reparameterization.

Counterexamples and corrected assumptions:

- Rapid left expansivity, bipermutivity, nonlinearity, dependence on both
  non-left variables, absence of one-step rigid translators, and ultimate periodicity
  of the forced first column are each insufficient to characterize rigidity.
- The local condition `g(0,1)=g(1,1)=1` is an if-and-only-if filter only within
  the eight elementary truth tables; it is not promoted to a general theorem.

Current blocker:

- No mathematical classification case is open.  A hostile proof audit must
  still check every indexing convention, finite certificate, additive-series
  argument, Rule 120 phase, and Rule 180 restricted morphism before a paper
  decision.

Exact next step:

- Conduct Phase 6 independent proof audit and choose Outcome B unless that
  audit exposes a gap.  The current result is a complete elementary
  classification but does not supply a convincing broader structural
  necessary-and-sufficient theorem.

## Phase 6 — independent proof audit

Status: complete.

Completed tasks:

- Audited indexing, asymmetric boxes, time shifts, arbitrary versus zero
  tails, graph reachability, additive substitutions, Rule 120 phase labels,
  and the Rule 180 restricted morphism.
- Closed the last full-fibre scope issue by deriving the Rule 210 parity filter
  `D` and proving `D P_210=F_90 D`.
- Added `notes/final_proof_audit.md` with the hostile audit and test record.
- Confirmed that no complement or state conjugacy is used to transfer a
  zero-background theorem between rules.

Tests run:

- Full campaign suite after the fibre closure: 39 passed.
- Rule 210 filter focused tests: 2 passed, including all binary words through
  length 12 for the intertwining audit.
- Preserved p=1 claims: 5 passed with `PYTHONPATH=src`.
- Preserved final-manuscript claims: 3 passed with `PYTHONPATH=src`.

Established claims:

- Every exact finite constant-zero and constant-one fibre is now
  parametrized.
- The eventually constant classification follows by orbit entry into those
  fibres because nonextinction is universal in the family.

Current blockers:

- None for a classification note.  The audit does not justify a broader
  structural necessary-and-sufficient theorem.

Exact next step:

- Choose Outcome B and prepare the new paper without modifying the preserved
  Rule 30 manuscript.

## Phases 7--9 — paper decision and manuscript preparation

Status: complete, pending only final repository validation and commit.

Paper decision:

- Outcome B: a complete specialist classification note.  The supported
  publication assessment is not a general structural paper.

Completed tasks:

- Created the new 15-page manuscript under `paper/`, including all requested
  sections, appendices, bibliography, README, claim tests, and compiled PDF.
- Kept the sharp Rule 30 asymmetric theorem unchanged and included an
  economical self-contained proof.
- Created `notes/response_to_pierre.md` and `notes/revision_memo.md`.
- Updated the literature matrix with the final narrow novelty comparison.
- Built the PDF from a clean TeX state with no unresolved references or
  overfull boxes after the Rule 120 table was split.
- Rendered all 15 pages and inspected the complete contact sheets plus the
  dense theorem/table pages at full resolution.  No clipping, overlap, broken
  glyph, or unreadable table was found.

Tests run:

- Manuscript claim tests: 3 passed.
- `git diff --check`: passed before the final audit.

Current blockers:

- None.

Exact next step:

- Run the complete final validation, exclude generated intermediates, review
  the staged campaign-only diff, commit, and report without pushing.

## Phase 10 — final repository audit

Status: complete.

Completed tasks:

- Ran the full campaign, manuscript, and inherited p=1 claim suites.
- Regenerated the Rule 120 certificate/cycle and Rule 210 finite filter through
  their tests, and independently replayed all published witnesses.
- Rebuilt the manuscript from a fully clean TeX state.  The final log has no
  warning, unresolved reference, overfull/underfull box, or citation error.
- Extracted the final PDF text and checked for unresolved markers.
- Rendered and visually inspected every page, then removed the temporary PNG
  and text-extraction artifacts.
- Confirmed no Python, test, search, or TeX compilation process remains.
- Confirmed the only repository changes are under
  `research/p1_left_permutive_family/`; the preserved Rule 30 manuscript and
  p=2 worktree have no campaign diff.
- Added paper-local ignore rules for TeX intermediates while retaining
  `main.pdf`, consistent with the repository's existing manuscript convention.

Final test record:

- Campaign tests: 39 passed.
- New manuscript claim tests: 3 passed.
- Preserved p=1 research claims: 5 passed.
- Preserved final-manuscript claims: 3 passed.
- Clean PDF: 15 pages; all citations and cross-references resolved.
- `git diff --check`: passed before staging; the staged diff is checked again
  immediately before commit.

Established publication outcome:

- Suitable for a short specialist classification note.
- The new paper should be sent to Pierre for feedback as a companion or
  possible successor, not used to discard the preserved Rule 30 manuscript.

Current blockers:

- None.

Exact next step:

- Send the classification-note PDF and the cautious cover response to Pierre
  for expert feedback; do not begin a broader-radius generalization first.

## Phase 11 — hostile-review revision

Status: complete.

Recovered completed work:

- Preserved the revised title and scope, the explicit `p >= 2` disclaimer,
  the asymmetric-box example, the `qquad` repair, the corrected Rule 180
  translating-pattern terminology, and the Rule 120 phase-state tests.
- Confirmed that the interrupted session left no syntactically broken source
  and no Python, test, TeX, or search process running.

Proof and presentation repairs:

- Defined the Rule 180 word map, fixed its endpoint convention, and expanded
  the restricted morphism and symmetrized-fibre arguments.
- Expanded the Rule 210 parity-filter proof through the new right edge and
  stated explicitly that injectivity of the filter is neither claimed nor
  needed.
- Printed the Rule 120 six-cell transition formula and checked every displayed
  phase-state and all 52 labelled edges with an independent literal evaluator.
- Corrected two Rule 210 equation labels that had been attached to unnumbered
  displays, and replaced the last informal `zero shield` phrase in the paper.
- Corrected the Rule 30 lemma cross-reference type and the Kopra bibliography
  title; added the primary travelling-pattern reference used for terminology.

Final validation:

- Campaign tests: 41 passed.
- Manuscript claim tests: 4 passed.
- Preserved p=1 research claims: 5 passed.
- Preserved Rule 30 manuscript claims: 3 passed.
- Rule 120 certificate regenerated with 26 states, 52 edges, and SHA-256
  `6a196eae886b00351e62074f2d249d6568f074b0a68e2e133767180a84074a62`.
- The final 16-page PDF builds without warnings, unresolved references,
  citation errors, or overfull/underfull boxes.
- Every page was rerendered after the last source change and inspected; no
  clipping, collision, malformed glyph, or unreadable table was found.

Established claims and counterexamples:

- The family theorem and Rule 30 sharp asymmetric formula are unchanged.
- The Rule 180 overstatement remains false: `B(1011)=11001`; the paper uses
  only the proved restricted morphic family.
- No reviewed objection produced a counterexample to the classification.

Current blocker:

- None.  The result remains a complete elementary classification note, not a
  general theorem for rapidly left-expansive cellular automata.

Exact next step:

- Send the revised PDF together with the reproducible supplement for external
  mathematical review.
