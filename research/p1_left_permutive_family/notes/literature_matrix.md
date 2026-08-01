# Targeted primary-source literature audit

Status: `AUDITED, NOVELTY NOT YET CLAIMED`
Audit date: 2026-08-01
Scope: period-one (constant) centre traces of finite-support configurations, with the asymmetric support convention reconstructed in `exact_problem_definition.md`.

## Audit method and limits

This audit was performed before the eight-rule classification was asserted. The items below were checked in the primary paper, not inferred from an abstract or introduction. It is a targeted audit, not proof that no earlier result exists; priority must be checked again after the final theorem is known and before submission.

The baseline paper's literature audit, manuscript, bibliography, correspondence, and earlier novelty report were also reviewed. Searches covered permutivity, left closing, one-sided and rapid left expansivity, traces and ultimate traces, finite configurations, blocking words, nilpotency and erosion, additive elementary cellular automata, temporal column periodicity, travelling patterns, and exact ECA classifications.

## Theorem matrix

| Primary source | Exact result inspected | Hypotheses and conclusion | Direct application and remaining work |
|---|---|---|---|
| Kopra, *Rapid Left Expansivity, a Commonality Between Wolfram's Rule 30 and Powers of p/q*, TCS 946 (2023), [doi:10.1016/j.tcs.2022.12.018](https://doi.org/10.1016/j.tcs.2022.12.018) | Definitions 2.4, 3.3, 3.4; Theorem 3.5; Corollaries 3.6, 3.7; Remark 3.9; Problem 3.10 | For a rapidly left-expansive CA of width `w`, every width-`w` trace of a nonzero configuration left-asymptotic to zero is not eventually periodic. Corollary 3.7 specializes to width two for a left-permutive, left-spreading ECA. | It constrains some family members but gives neither a width-one conclusion nor a quantitative finite-support prefix bound. The paper explicitly notes that Rule 90 is rapidly left expansive while its single-seed centre column is eventually periodic, so rapid left expansivity alone cannot settle this question. |
| Jen, *Aperiodicity in One-Dimensional Cellular Automata*, Physica D 45 (1990), [doi:10.1016/0167-2789(90)90169-P](https://doi.org/10.1016/0167-2789(90)90169-P) | Propositions 2 and 3; “periodic” includes a transient | For Rule 90 every temporal sequence from a finite seed is aperiodic except a zero centre trace from an odd-length symmetric seed. Under the stated extreme-input injectivity and `100 -> 1` (or reflected `001 -> 1`) condition, a finite seed has at most one periodic temporal column. The listed rules include 30, 56, 90, 150, 134, and 210. | Gives a decisive Rule 90 counterexample and restricts eventual periodicity for Rules 30, 90, 150, and 210. “At most one” is not “none,” and there is no box-dependent prefix formula. |
| Wolfram, *Random Sequence Generation by Cellular Automata*, Adv. Appl. Math. 7 (1986), [doi:10.1016/0196-8858(86)90028-X](https://doi.org/10.1016/0196-8858(86)90028-X) | Equation (3.3); Section 7 and Table 7.2 | Equation (3.3) is the Rule 30 inverse. The all-one temporal sequence at one site determines a triangular region independently of the adjacent column; Table 7.2 records finite Boolean-dependency statistics. | Supplies a known reconstruction ingredient. The baseline's zero-tail fibre identity and exact asymmetric stopping time are not stated there. |
| Goles, Guillon, and Rapaport, *Traced Communication Complexity of Cellular Automata*, TCS 412 (2011), [doi:10.1016/j.tcs.2011.02.025](https://doi.org/10.1016/j.tcs.2011.02.025) | Section 4, before the communication-complexity propositions | For a right-permutive rule and a fixed finite word on one side, the finite trace map is a bijection; the left-permutive case is symmetric. | Establishes general finite-word reconstruction. It neither imposes finite zero tails on both sides nor bounds a constant single-column prefix. |
| Cervelle, Formenti, and Guillon, *Sofic Trace Subshift of a Cellular Automaton*, CiE 2007, [doi:10.1007/978-3-540-73001-9_16](https://doi.org/10.1007/978-3-540-73001-9_16) | Proposition 2; Theorems 3, 4, 7, 8 | Gives closure and sofic/(poly/k-)traceability constructions for trace subshifts over the full configuration space. | Relevant terminology, but fixed-rule fibres from finite-support seeds and quantitative horizons are outside these results. |
| Cervelle, Formenti, and Guillon, *Ultimate Traces of Cellular Automata*, STACS 2010, [doi:10.4230/LIPIcs.STACS.2010.2451](https://doi.org/10.4230/LIPIcs.STACS.2010.2451) | Definition 4.1; Proposition 4.5; Corollary 4.6; Theorems 5.1, 5.6 | Provides sufficient conditions for ultimate traceability and undecidability of broad trace properties, with spreading-state nilpotency in the reduction. | Does not decide eventual constancy for finite seeds of a specified rule and does not imply the eight-rule classification. |
| Martin, Odlyzko, and Wolfram, *Algebraic Properties of Cellular Automata*, CMP 93 (1984), [doi:10.1007/BF01223745](https://doi.org/10.1007/BF01223745) | Equations (2.3)--(2.5); Theorems 3.1--3.5, 4.1--4.8 | Develops superposition/Laurent-polynomial dynamics and exact cycle/preperiod algebra for additive rules, chiefly on finite periodic rings in the cited cycle theorems. | Supplies the correct proof language for Rules 60, 90, and 150. The finite-ring cycle results do not classify an infinite zero-background centre trace. |
| Salo, *On Nilpotency and Asymptotic Nilpotency of Cellular Automata*, EPTCS 90 (2012), [doi:10.4204/EPTCS.90.7](https://doi.org/10.4204/EPTCS.90.7) | Proposition 1; Theorems 1--4; Corollary 1 | In the stated full-shift/SFT settings, weak or asymptotic nilpotency collapses to nilpotency. | Shows that “erosion” here must not be conflated with asymptotic nilpotency. Left-permutive CAs are surjective and not nilpotent; the present single-column condition is much weaker. |
| Schüle and Stoop, *A Full Computation-Relevant Topological Dynamics Classification of Elementary Cellular Automata*, Chaos 22 (2012), [doi:10.1063/1.4771662](https://doi.org/10.1063/1.4771662) | Proposition 3; Propositions 12, 13; Table I | Positively expansive ECAs are exactly Rules 90, 105, and 150, equivalently the bipermutive rules; almost equicontinuity has a short blocking-word test. | Supplies topological labels. Positive expansivity does not prevent a constant centre trace from a specially symmetric finite seed, so it cannot be the desired criterion. |
| Coven, Pivato, and Yassawi, *Prevalence of Odometers in Cellular Automata*, Proc. AMS 135 (2007), [doi:10.1090/S0002-9939-06-08754-5](https://doi.org/10.1090/S0002-9939-06-08754-5) | Theorems 1--3 | For left-permutive no-memory CAs, identifies odometer orbit closures under equicontinuity/infinite-orbit or genericity hypotheses. | General left-permutive context; it concerns global orbit closures, not finite-support trace fibres. |
| Kari, Salo, and Worsch, *Sequentializing Cellular Automata*, Natural Computing 19 (2020), [doi:10.1007/s11047-019-09745-7](https://doi.org/10.1007/s11047-019-09745-7) | Theorems 1, 2; Section 4 | Characterizes slider sequentialization by left closing plus a finite stair-set divisibility/valuation condition and gives a decision procedure. | Shows finite stair/transducer methods are possible for a related boundary property. The slider theorem is not a trace-rigidity theorem; an adaptation needs a new proof. |
| Urías, Salazar-Anaya, Ugalde, and Enciso, *Traveling Patterns in Cellular Automata*, Chaos 6 (1996), [doi:10.1063/1.166190](https://doi.org/10.1063/1.166190) | Equations (2)--(4); Lemmas 1, 5; finite transducer construction | Encodes configurations satisfying `F(x)=sigma^v(x)` by a finite labelled graph and relates temporal and spatial periodicity. | Suggests a graph test for stationary/travelling obstructions, but does not classify finite-support homoclinic patterns for these eight rules or connect their absence to an exact trace bound. |
| Rowland, *Local Nested Structure in Rule 30*, Complex Systems 16 (2006), [doi:10.25088/ComplexSystems.16.3.239](https://doi.org/10.25088/ComplexSystems.16.3.239) | Theorem 1; Proposition 2 | Proves nested-rescaling convergence/periodicity for right-bijective rules with an infinite rightful history and a Rule 30 diagonal period-doubling property. | Relevant Rule 30 column context, not finite-support zero-boundary constant-prefix extremizers. |

## Direct answer to the novelty question

**Question.** Is the proposed family theorem already implied by known expansivity, trace, or finite-configuration results?

**Audit answer.** No inspected theorem directly implies the proposed exact family classification or an asymmetric quantitative bound. Three overlaps must nevertheless be credited and used:

1. left permutivity supplies a known finite trace-reconstruction bijection;
2. Jen and Kopra give strong aperiodicity results for wider traces and restrictions on eventual temporal periodicity;
3. additive rules have a mature polynomial/linear-algebra theory.

None converts by itself into the manuscript's `M_1(ell,r)`: a width-two trace can be aperiodic while its centre column is constant; positive or rapid left expansivity allows exceptional constant single columns; general traceability ranges over all configurations rather than a fixed finite zero background; nilpotency is much stronger; and finite-ring additive cycle results are not the infinite zero-background problem.

## Final theorem comparison

The final campaign theorem gives the exact asymmetric horizon and every finite
constant fibre for the eight quiescent binary left-permutive elementary rules.
No theorem in the matrix supplies that statement.  Jen's propositions overlap
with the Rule 90 exceptional zero column and restrict periodic columns for
several rules; Kopra's theorem explains width-two aperiodicity for the
left-spreading subfamily; the additive literature supplies techniques rather
than the anchored finite-box classification.  Accordingly the manuscript
uses the narrow novelty formulation “a complete classification for the eight
elementary rules” and makes no claim to a first general rapid-left-expansivity
theorem.

This establishes **non-redundancy relative to the inspected results**, not priority. A novelty claim remains `PENDING` until the exact eight-rule theorem and structural formulation are proved, then searched in their final form.

## Consequences for the campaign

- Rapid left expansivity cannot be asserted as a sufficient width-one criterion without an additional boundary hypothesis.
- Positive expansivity is insufficient: Rule 90 has a symmetric finite seed with an identically zero centre trace.
- A proof should separate known left-permutive reconstruction from the new finite-zero-tail obstruction.
- Additive rules should use Laurent-polynomial/parity arguments, not generic enumeration.
- A finite transducer criterion is plausible, but the cited trace, slider, and travelling-pattern algorithms do not prove the desired equivalence.

## Primary-source access log

The passages above were text-extracted and, where equation numbering or layout mattered, visually inspected in the primary PDF or publisher/author full text. Temporary downloads and rendered pages were kept outside the repository. Bibliographic metadata is in `../references.bib`.
