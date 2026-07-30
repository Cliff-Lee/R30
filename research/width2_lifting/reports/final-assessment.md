# Final assessment of the initial campaign

## Direct answers

### 1. Was any finite-support counterexample found?

`UNKNOWN` for the infinite theorem; `OBSERVED` no such counterexample was
found. The SAT witnesses are finite prefixes only. There are 2813
replay-verified witnesses in the largest short grid, but each may lose centre
periodicity or acquire a tested pair period later.

### 2. Does same-period lifting fail?

`REFUTED` on spatially periodic and arbitrary bi-infinite configurations. The
period-seven orbit has centre period 2 and adjacent-pair period 4.

`UNKNOWN` for finite-support configurations satisfying an infinite centre
hypothesis, because no such configuration is known.

### 3. Does period-multiplying lifting remain plausible?

`CONJECTURED` plausible but unsupported by a mechanism. The period-seven
example is compatible with it, and Jen/Kopra require only some finite pair
period. The local transducer's nonperiodic paths show that periodicity does
not follow from local phase information alone.

### 4. Is there evidence for a bound \(f(p)\)?

`OBSERVED` weak ring evidence only: through spatial size 12, the sole
neighbour-period inflation was \(2\mapsto4\). Thus an unrestricted bound would
need \(f(2)\ge4\).

`UNKNOWN` in general. The finite-support prefix grids cannot test an eventual
period bound, and no uniform \(f(p)\) was derived.

### 5. Can the neighbour process be represented by a finite-state system?

`PROVED` locally: the single column-one equation has a \(2p\)-state
phase/bit transducer.

`REFUTED` that this local graph is sufficient: every nonzero periodic centre
gives recurrent branching and non-eventually-periodic local paths.

`UNKNOWN` for a sound and complete finite-support system independent of
support width. Such a system must encode a persistent global boundary
witness.

### 6. What role do the left and right zero tails play?

`PROVED` no role in any fixed finite trace language when their locations are
allowed to recede with the horizon: light-cone truncation realizes every
full-shift prefix with two zero tails.

`OBSERVED` a strong asymmetric role when a boundary is fixed at the origin.
Small exhaustive counts show the left-zero and right-zero models prune
different neighbour languages. This does not extend to an arbitrarily distant
support edge without a propagation lemma.

### 7. Did any invariant survive testing?

`PROVED` only causal facts survived: radius-one dependency and unit-speed
disagreement fronts.

`REFUTED` local branching count as a decreasing invariant and phase/bit state
as sufficient.

`UNKNOWN` for boundary displacement, lexicographic boundary words, parity,
and the pre-existing defect-ancestry cost. No new monotone zero-tail invariant
was proved.

### 8. Did the \(M(p,W)\) data suggest a provable general bound?

`OBSERVED` yes: all \(1\le p\le12,\ 1\le W\le20\) satisfy
\(M(p,W)\le2W+3\), and a held-out width test had no failure.

`REFUTED` simple exact affine formulas for every \(p\ge2\) on this range:
the tables contain plateaus and jumps, including a jump of 10 for \(p=2\).

`UNKNOWN` whether \(2W+3\), \(C_pW+D_p\), or any displayed candidate holds
generally.

### 9. What is the strongest new `PROVED` result?

`PROVED.` Finite-prefix indistinguishability: for any finite columns and
horizon, the arbitrary full-shift and finite-support Rule 30 trace languages
are identical. This is general for every finite-radius cellular automaton.

`PROVED.` A complementary Rule 30-specific result completely classifies the
local neighbour transducer: it supports non-eventually-periodic paths exactly
when the prescribed periodic centre word is nonzero.

### 10. What is the strongest new `REFUTED` conjecture?

`REFUTED.` A finite-state argument based only on phase and bounded temporal
trace data cannot obtain zero-tail rigidity. The local graph branches
recurrently, and finite-support cannot be recognized from finite trace
prefixes when support width is unbounded.

### 11. What single lemma now appears most likely to solve the problem?

`CONJECTURED.` A persistent-boundary consumption lemma:

> In a genuine Rule 30 spacetime with a fixed nonzero periodic centre, each
> recurrent branch choice in the adjacent-neighbour transducer requires fresh
> dependency on a previously unused initial site farther toward at least one
> spatial tail.

`PROVED.` Such a lemma would allow only finitely many branch choices for a
fixed finite-support row. The remaining finite phase/state evolution would be
eventually deterministic and periodic, contradicting Jen/Kopra.

`UNKNOWN.` The correct formal notion of “fresh dependency” is the core open
task.

### 12. Is there a publishable intermediate result?

`UNKNOWN.` The truncation lemma is elementary and the local-transducer
classification is short, so neither alone is clearly a paper. Together they
form a reusable negative result that sharply constrains any valid proof
strategy. A publishable result would likely require adding the persistent
boundary lemma, a general \(M(p,W)\) bound, or a sound boundary-state
presentation.

## Overall conclusion

`UNKNOWN.` The Rule 30 centre-column problem remains open.

`PROVED.` The desired contradiction after width-two lifting is now pinned down
exactly: either neighbour may have any finite eventual period; Jen Proposition
3 or Kopra Corollary 3.7 then finishes the argument.

`PROVED.` The campaign eliminated two tempting but invalid shortcuts:
finite-prefix zero-tail tests and the bare \(2p\)-state neighbour transducer.

`SOURCE.` The next campaign should spend proof effort on persistent support
edges, not larger unstructured SAT horizons.

## Reproduction and handoff

`SOURCE.` All important commands are in
`experiments/experiment-plan.md`; data hashes are in `data/README.md`;
certificate commands are in `certificates/README.md`; exact source claims and
limitations are in the theory and literature documents.
