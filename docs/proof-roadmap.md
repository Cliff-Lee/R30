# What an arbitrary-p proof still requires

The computational framework can reveal and falsify candidate invariants, but an
unbounded proof needs a finite or inductive structure that covers all widths,
shifts, and times. Plausible milestones are:

1. Formalize support expansion and nonzero preservation in Lean.
2. Prove the product automaton exactly represents a time-shifted pair.
3. Define a frontier state rich enough that its transitions are closed and do
   not depend on discarded remote context.
4. Prove every nonzero finite-support initial configuration reaches one of the
   classified frontier regimes for each `p`.
5. Rule out indefinite centre agreement in every reachable regime, perhaps via
   a monotone quantity, forced defect propagation, or a complete certified
   finite-state argument whose size is controlled uniformly in `p`.
6. Connect the separation theorem to non-eventual-periodicity using finite
   support and nonzero preservation under time shifts.

An increasing table of UNSAT bounds cannot replace steps 3–5. Conversely, long
SAT witnesses are useful because they expose exactly where a proposed invariant
is too weak and provide frontier motifs for the next conjecture.

