# Weakest sufficient selector statement

## Exact answer

The weakest directly sufficient statement found in this proof architecture is:

> **Charged-arrival bound.**
> There exists a finite function \(G(p,W)\) such that, for every admissible
> cutoff \((x,p,W,H)\), some real off-centre causal defect path through
> time \(H\) has at most \(G(p,W)\) charged arrivals.

This statement is `UNKNOWN`.

If proved, it gives

\[
\boxed{H\leq W+p+2G(p,W)}
\]

and hence \(M(p,W)<\infty\).

No deterministic selector, cone label, or path optimality is part of the
weakest statement.

## Audit of proposed strengths

### A. No repeated labels at all

Too strong.  Uncharged vertices need no labels and do not contribute to the
radial bound.  Repetitions at uncharged vertices are irrelevant.

### B. No repeated labels only at charged arrivals

Sufficient, with

\[
G(p,W)=p(2W+2).
\]

This is the deterministic-selector conjecture.  It is `CONJECTURED`, not
proved.

### C. Multiplicity bounded by a function of \(p\)

Sufficient.  If the multiplicity is at most \(k(p)\), then

\[
G(p,W)=k(p)p(2W+2).
\]

### D. Multiplicity bounded by a universal constant

Sufficient but stronger than C.

### E. Only a bound on charged arrivals

Sufficient and strictly closest to the actual cutoff theorem.  This is the
weakest normalized target above.

### F. Only a monotone potential

Sufficient when converted into an explicit charged-arrival bound.  For
example, if a nonnegative integer potential starts at at most \(R(p,W)\) and
decreases after at most \(b(p,W)\) charged arrivals, then

\[
G(p,W)\leq b(p,W)(R(p,W)+1).
\]

Merely monotone without a quantitative decrease frequency is not sufficient.

## Further valid weakenings

`PROVED.` A multiplicity bound may depend on both \(p\) and \(W\):

\[
m_\lambda(P)\leq k(p,W)<\infty.
\]

Although weaker than the requested \(k(p)\), it still proves finiteness for
each fixed pair:

\[
H\leq W+p+2k(p,W)p(2W+2).
\]

`PROVED.` One may use two or more paths if their analysis guarantees that at
least one has at most \(G(p,W)\) charges.  A bound only on the sum of their
charges is also sufficient because the smaller charge is at most the
average.

`PROVED.` Target switching is sufficient if it outputs one real path and the
total number of charged arrivals, including all switched segments, is bounded
by \(G(p,W)\).  A bounded number of switches alone is not sufficient.

`PROVED.` It is enough that a positive fraction of charged arrivals use fresh
labels only when the remaining repeated arrivals are separately bounded.
An asymptotic density statement with no \(H\)-independent remainder does not
close the horizon inequality.

## What the three collision exclusions would prove

If repeated empty, full, and proper labels are all excluded for the
outward-parent selector, then charged labels are injective and

\[
G(p,W)=p(2W+2).
\]

The resulting explicit bound is

\[
H\leq(4p+1)W+5p,\qquad
M(p,W)\leq(4p+1)W+5p-1.
\]

This implication is `CONDITIONAL` on the three exclusions.
