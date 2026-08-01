# FINAL DECISION

## NOT PROVED — exact reverse-tree rank grammar found, joint infinite core unresolved

Campaign 1 completed the two unresolved age-33 cores and derived the exact predecessor grammar of all delayed right-window removals:

\[
\rho(u)=1+\max\{\rho(0u),\rho(1u)\}.
\]

This is the precise recursive structure behind the delayed polarity waves. Record removals through age 34 descend along a small number of long active spines.

The campaign also proved that alternating interface words have infinite reverse-tree rank, using the spatial period-seven Rule 30 orbit. Their unique left completions are spatially periodic and not eventually zero, so they cannot be finite-support p=2 counterexamples.

However, the rank-one root language is not finite or confined to the record spines: it has 306 words at length 26 and a branching right-extension tree. The longest bounded left-zero-tail survivors are not exclusively rooted in one spine. No theorem yet classifies every infinite-rank branch compatible with the left zero tail.

Therefore Campaign 1 did not produce a complete finite or parametric obstruction cover.

## Strongest exact theorems

1. The age-indexed right hierarchy is the leaf-pruning filtration of the reverse trace tree.
2. Every finite-rank word obeys the exact max-parent rank recurrence.
3. Both alternating branches have infinite rank but uniquely reconstruct to non-finite periodic left halves.

## Smallest missing lemma

**Joint infinite-core lemma.** Every infinite-rank right-interface branch has a unique left completion that is not eventually zero; it would suffice to prove the weaker statement that every infinite-rank branch with an eventually-zero left completion is alternating.

Equivalently, for every infinite left-zero-tail forced sequence `s`, there must exist `d,L` with

\[
\rho(s_d\cdots s_{d+L-1})\le d.
\]

unless `s` is alternating, which is already excluded.

## Best next campaign

Build the exact **joint reverse tree** rather than extending delay or support bounds separately. States must retain the complete left anti-diagonal and the exact active right-parent spine. The first calculation should use the already certified age-36, length-10 core and determine whether every joint-core survivor is alternating or whether a nonalternating infinite-core family appears.
