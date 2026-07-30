# Final assessment

## Primary decision

```text
UNKNOWN_WITH_EXHAUSTED_CURRENT_ROUTES
```

The deterministic outward selector has survived every bounded audit but has
not been proved.  It has not been refuted.  Local versions of every collision
exclusion are false on explicit finite-support paths, leaving one genuinely
global target-order obligation.

This is outcome D, not outcome E: the selector itself remains viable, so the
approach is not mathematically refuted.  The currently motivated local and
bounded routes are exhausted.

## Strongest new results

### `PROVED`: positive-fallback horizon bound

If the time-\(H\) defect layer has no negative defect, then

\[
H\leq L-p-1\leq W-p-1,
\]

where \(L\) is the actual leftmost initial one.

Thus every hypothetical unbounded family at fixed \(p,W\) eventually lies in
the negative closest-target branch.

### `PROVED`: corrected collision normal form

The geometric empty/full/proper classification is exhaustive, but the proper
case has two algebraically distinct orientations:

* negative C-: ballistic `001`, forced parent-layer `00`;
* positive C+: ballistic `100`, no forced zero.

Rule 30 reflection does not identify them.

### `REFUTED`: local finite-support collision exclusion

Explicit finite-support time-shift products realize charged collisions on
nonselected paths in all four literal forms:

* empty;
* full;
* negative proper `001`/`00`;
* positive proper `100`.

These examples refute local exclusion, not the selector.

## Bounded audit

The closure audit tested 2,894,188 admissible cutoffs:

* exhaustive \(7\le p\le10,\ 0\le W\le8\);
* exhaustive \(11\le p\le12,\ 0\le W\le7\);
* exhaustive \(p=2,W=10\);
* targeted wide-support samples for \(p=2,3\) and
  \(W=12,16,20\).

Selector collisions: zero.

This is `PROVED_BOUNDED` evidence only.

## Status questions

1. **Deterministic selector proved?** `UNKNOWN`.
2. **Deterministic selector refuted?** No.
3. **Empty selector collisions excluded?** `UNKNOWN`; local exclusion
   `REFUTED`.
4. **Full selector collisions excluded?** `UNKNOWN`; local exclusion
   `REFUTED`.
5. **Ballistic selector collision excluded?** `UNKNOWN`; local C- and C+
   exclusions `REFUTED`.
6. **Weaker sufficient theorem proved?** Only the positive-fallback branch
   bound; no theorem covers negative targets.
7. **Does this prove \(M(p,W)<\infty\) for all \(p,W\)?** No.
8. **Does this solve the eventual-periodicity problem?** No.
9. **Did bounded multiplicity \(k(p)\) or \(k(p,W)\) emerge?** It remains
   `OBSERVED` as one and `UNKNOWN` unboundedly.
10. **Did target switching close the gap?** No; no bound on \(-1\)-gate
    episodes was found.
11. **Did a potential close the gap?** No; every local potential considered
    cycles on a genuine singleton extreme ray.
12. **Is a fixed \(p>1\) solved for every \(W\)?** No.
13. **Is an infinite family of periods solved?** No.
14. **Strongest new `PROVED` theorem?** The positive-fallback bound.
15. **Strongest new `REFUTED` claim?** Finite support and zero tails locally
    exclude charged collision cycles.
16. **Publishable result?** Not as a solution.  The corrected normal form,
    positive-fallback lemma, and explicit impossibility of local exclusion
    form a potentially useful methodological note after external review.
17. **Single remaining lemma?** Terminal shielding: a collision on the
    negative selected ancestry forces a closer negative defect at time \(H\).

## Why current routes stop

* Geometry gives one empty threshold but not a time bound.
* Full clipping discards coordinate and product state.
* The forced zero diagonal is compatible with a finite-support extreme ray.
* Pumping a ballistic strip does not force infinite initial support.
* Local automata contain genuine reachable collision cycles.
* Simple target switches have no proved finite gate count.
* Two permanent extreme paths have charge density one.
* Broader enumeration cannot establish terminal shielding.

No optional graph, BDD, Gröbner, SAT, or proof-assistant package would
materially improve this exact global obligation at present.

## Repository conclusion

No main manuscript file was modified.  New work is isolated under
`research/cutoff_path_final_closure/`.

The recommendation is to close this campaign and not begin another
enumeration phase.
