# Rule 30 first mathematical pilot study

## Scope and method

The sweep covers p=1..12, W=1..20, and sampled H in {0,4,8,16,32,64,128}. Each `(p,W)` used one incremental Z3 solver and stopped at its first UNSAT sample. Every saved SAT witness was replayed row-for-row by both independent simulators. UNSAT SMT2 instances were retained; any solver proof term is explicitly unchecked.

## Run summary

- Completed bounded instances: 986 (746 SAT, 240 UNSAT, 0 UNKNOWN).
- Parameter pairs: 240; right-censored through H=128: 0.
- Retained unchecked Z3 proof terms: 52; UNSAT points without a retained proof term: 188.
- Slowest check: `pilot-p12-W20-H032` at 117.991 seconds.
- Sampled first-UNSAT distribution: `{'16': 69, '32': 107, '4': 23, '64': 2, '8': 39}`.
- Longest-lived witness survival `(2H,4H)`: `{'(True, True)': 23, '(False, False)': 217}`.
- Largest saved encoding: 7,169 CNF-equivalent variables and 55,835 clauses; maximum Z3-reported solver memory: 41.53 MB.
- `solver_peak_memory_mb` is Z3's high-water mark for the incremental `(p,W)` context through that run. `process_peak_rss_mb` is the reusable worker process high-water mark and is therefore a conservative, non-isolated measurement.

## Verified bounded results

Each SAT row in `pilot_instances.csv` with `verified=True` is a constructive bounded result: the recorded nonzero state has the required centre agreements through H, and two independent simulators agree on every validation and extended-analysis row. This verifies existence at that finite `(p,W,H)`.

UNSAT rows are solver-established bounded results with exact SMT2 instances, but they are **not independently certificate-verified**. Retained Z3 proof expressions remain marked `checked=false`; therefore this report does not promote them to independently machine-checked bounded theorems.

## Empirical transition patterns

The transition table contains 240 uncensored first-UNSAT samples. Regression diagnostics are in `candidate_invariants.md`. Because H is sampled geometrically, these values locate transitions only between the largest SAT sample and first UNSAT sample; curve fitting is descriptive, not proof.

Among the three requested forms, the additive fit is best on this grid: `H ≈ 0.259p + 1.766W + 0.852` with R²=0.794, but its maximum absolute residual is 29.1. The exceptional sampled H=64 transitions at `(p=2,W=19)` and `(p=2,W=20)` are the largest linear-fit outliers.

For the longest-lived witness of each pair, all 217 positive-H witnesses fail before 2H. The remaining 23 entries have H=0, so their 2H/4H survival checks are the original time-zero constraint rather than a genuine extension.

## Combined defect-frontier graph

The longest-lived SAT witnesses contribute 42 motifs and 42 observed transitions. The reachable subgraph has 19 SCCs and 15 nontrivial cyclic SCCs/self-loops. Radius-limited motif cycles may merge incompatible remote contexts and are not CA cycles.

The dominant left-frontier 2-cycle alternates `00 00 00 01 01 00 00` and `00 00 00 01 01 00 01`, with 6,714 observed transitions in each direction. Those motifs occur immediately before the first later centre disagreement in 108 and 72 longest-lived models, respectively. This recurrence is empirical and context-truncated.

All repeated pre-disagreement motifs are listed in `candidate_invariants.md` and embedded in `frontier_graph.json`.

## Candidate mathematical lemmas

The data motivate testing a strengthened frontier state with sufficient one-sided context, followed by a local forced-defect lemma for the dominant two-cycle. Neither closure nor forced disagreement has been proved. Width/horizon monotonicity and finite-support/nonzero persistence are elementary simulator-independent lemmas suitable for Lean formalization.

## Still required for the infinite prize problem

A proof must cover arbitrary p, arbitrary finite support width, and unbounded time; prove that the chosen frontier abstraction is closed and realizable; connect every relevant initial state to the classified components; and rule out indefinite centre agreement in every component. No finite sweep or regression supplies these universal steps.

## Recommendation

**C. investigate a specific frontier-cycle obstruction:** focus on the observed multi-node-scc containing `left|00 00 00 01 01 00 00`, refine it with enough context to eliminate nondeterministic successors, and test whether every realizable traversal forces a centre defect.

This pilot does not solve or claim to solve the Rule 30 prize problem.
