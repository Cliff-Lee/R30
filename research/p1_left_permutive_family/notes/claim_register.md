# Claim register

Last updated: 2026-08-01.

| ID | Claim | Status | Proof or evidence |
|---|---|---|---|
| P1-BASE | The preserved asymmetric Rule 30 formula for `M_1(ell,r)` is the exact piecewise formula recorded in `exact_problem_definition.md`. | `PROVED` | Preserved manuscript proof; independent baseline checkers replayed. |
| FAMILY-8 | The zero-quiescent binary radius-one left-permutive rules are exactly 30, 60, 90, 120, 150, 180, 210, 240. | `PROVED` | Three free truth-table bits and direct Wolfram-number derivation. |
| UNIQUE-30 | Rule 30 is the unique family member for which the horizon is finite in every asymmetric box. | `PROVED` | Baseline theorem plus exact constant-trace witnesses for each other rule. |
| TRAVEL | Rule 120's nonzero finite one-step rigid `+1` translators are exactly the no-adjacent-one rows; every Rule 240 row is such a translator; the other six have none. Rule 180 nevertheless has a two-phase translating singleton. | `PROVED` | Universal right-edge law, the four-pair condition `g(x_i,x_(i+1))=0`, and the explicit Rule 180 orbit. |
| R60-CORR | The Rule 60 singleton at the origin has constant-one trace, so every Rule 60 box has infinite horizon. | `PROVED` | Invariant zero left half-line and `f_60(0,1,c)=1`; two-engine replay is an audit. |
| C1-CLASS | The eight forced constant-one boundary columns have the exact forms in `c1_periodicity_classification.md`. | `PROVED` | Direct local recurrences; additive formal series; Rule 180 morphism. |
| C1-120 | Rule 120 has `C_1=(01101)^infinity`. | `FINITE-CASE PROVED` | Closed arbitrary-tail graph: width 6, 26 phase-states, 52 labelled edges, no bad state. |
| C1-120-MIN | Width 6 is minimal for the stated arbitrary-tail prefix-certificate template. | `FINITE-CASE PROVED` | Widths 1--5 each have a reachable bad state. This is not minimality among all proofs. |
| FIBRE-120 | With zero initial right tail and constant-one centre, the unique Rule 120 left fibre is eventually spatially period five and is not finitely supported. | `PROVED` | Literal inverse recurrence; the first repeated phase-labelled ordered pair is at depths 6 and 11. A second triangular implementation audits the orbit. |
| WITNESSES-7 | Every non-Rule-30 family member has the finite-support eternal witness and infinite-box region stated in `eternal_witnesses.md`. | `PROVED` | Seven symbolic recurrences, reflection/cancellation identities, invariant half-lines, or translations. Two-engine replay is audit evidence only. |
| R180-WITNESS | The Rule 180 witness `e_1` alternates between `e_(t+1)` at even times and `e_t+e_(t+1)` at odd times. | `PROVED` | The two displayed local identities give the orbit by induction. |
| AXIS-FIBRES | The eight constant-one zero-right-tail initial fibres and every exact value of `M_1^F(ell,0)` are those in `one_sided_fibres.md`. | `PROVED` | Universal triangular uniqueness; additive series for Rule 90; Rule 120 ordered cycle; Rule 180 symmetrized morphic boundary; direct recurrences for the other rules. |
| FAMILY-M1 | The complete exact eight-rule table for `M_1^F(ell,r)` is the theorem in `family_horizon_theorem.md`. | `PROVED` | Axis-fibre theorem, Rule 90 reflection, Rule 210 edge argument, seven eternal witnesses, and the preserved Rule 30 theorem exhaust all boxes. |
| EVENTUAL-VALUES | The possible eventual constants are none for Rule 30; both zero and one for Rules 60 and 150; and zero only for Rules 90, 120, 180, 210, and 240. | `PROVED` | Universal nonextinction/time-shift bridge, explicit witnesses, additive trace series, stable-left-edge contradictions, left reconstruction, and the shift formula. |
| FINITE-FIBRES | Every nonzero finite constant-zero and constant-one fibre is parametrized by the table in `forced_boundary_reduction.md`. | `PROVED` | Zero shields; additive trace series; Rule 210 parity filter `DP_210=F_90D`; constant-one exclusion lemmas. |
| STRUCT-MATRIX | No standard property tested in `hypothesis_matrix.md` is sufficient by itself for Rule 30 rigidity beyond the elementary table. | `PROVED/AUDITED` | Complete eight-row truth-table/witness matrix; Kopra's checked definition and corollary for the rapid-left-expansive column. |
| RECT-4 | The first family rectangle `0<=ell,r<=4`, comparison limit 16, has the values printed by the completed run. | `COMPUTATIONALLY VERIFIED TO BOUND` | Direct sparse enumeration; retained rows replayed recursively. The later unbounded formulas are proved independently and do not rely on this rectangle. |
| AXIS-PATTERNS | The preliminary one-axis sequences seen after the rectangle have been replaced by the proved formulas in `AXIS-FIBRES`. | `PROVED` | See `one_sided_fibres.md`; the old bounded observation is no longer used as evidence. |
| STRUCT-CRIT | `g(0,1)=g(1,1)=1` characterizes all-box finiteness within the eight-rule family. | `FINITE-CASE PROVED` | The truth-table condition selects Rule 30 alone; Rule 30 is proved. No broader structural sufficiency is claimed. |
| NOVELTY | No inspected primary theorem directly implies the exact asymmetric eight-rule horizon and finite-fibre theorem. | `AUDITED; NARROW CLAIM ONLY` | Theorem-level matrix and final comparison in `literature_matrix.md`. No general rapid-left-expansivity priority claim is made. |
| PAPER | The new manuscript states only claims at the statuses recorded here and preserves the baseline Rule 30 formula exactly. | `PROVED/AUDITED` | Four manuscript claim tests; clean 16-page TeX build; complete rerendered-page inspection. |

No claim in this register may be upgraded from `CONJECTURE` or bounded
verification without an explicit proof entry or a stated finite reduction.
