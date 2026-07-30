# Dependency-free Phase-1 experiment plan

## Questions

`UNKNOWN.` Does the fixed-edge causal-path conjecture fail on a small orbit
that was absent from the inherited SAT-selected witness set?

`UNKNOWN.` Do maximal witnesses expose a boundary motif, sensitivity class,
or support-width reduction that recurs across periods?

`CONJECTURED.` The inherited inequality \(M(p,W)\leq2W+3\) may remain valid,
but Phase 1 treats it as a counterexample-search target, not an assumption.

## Bounded runs

1. `PROVED_BOUNDED` exhaustive enumeration for \(p=1,\ldots,6\),
   \(W=1,\ldots,8\), retaining every extremizer.
2. `PROVED_BOUNDED` minimum-cost paths through the full layered defect DAG for
   every nonzero row through \(W=7\).
3. `OBSERVED` deterministic random path tests for \(W=9,\ldots,12\).
4. `PROVED_BOUNDED` exhaustive asymmetric intervals with at most ten initial
   variables and a comparison cap of 48.
5. Local 64-case derivation and testing of the nonlinear disagreement rule.
6. Period-class and table analysis over the inherited \(p\leq12,W\leq20\)
   grid, explicitly labelled as reanalysis of inherited certified metadata.

## Gate criteria

The causal-path direction survives Phase 1 only if:

- every centre defect has a path in the literal defect DAG;
- minimum non-inward cost never exceeds \(W\) on the exhaustive domain;
- local events forcing a cost step admit a description tied to the original
  support, rather than only to the current row.

A width-induction direction survives only if maximal witnesses exhibit an
explicit transformation, implication, or nested dependency object. Bounded
first differences alone are insufficient.

`SOURCE.` No optional mathematics package will be installed during Phase 1.
SCCs, reachability, topological sorting, and layered shortest paths are
implemented dependency-free and unit-tested. At the Phase-1 gate, a package
will be recommended only if it performs a concrete missing operation for the
strongest surviving proof direction.

