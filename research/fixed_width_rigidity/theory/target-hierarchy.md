# Target hierarchy

## Definitions and convention

`SOURCE.` Rule 30 is used in the repository coordinate convention

\[
F(x)_i=x_{i-1}\oplus(x_i\lor x_{i+1}).
\]

For \(p\geq1\), \(W\geq0\), and a nonzero configuration \(x\) supported in
\([-W,W]\), write \(P_{p,H}(x)\) for

\[
F^t(x)_0=F^{t+p}(x)_0\qquad(0\leq t\leq H).
\]

The horizon is inclusive and the period is allowed to divide \(p\). Define

\[
M(p,W)=\max\{H:\text{some such }x\text{ satisfies }P_{p,H}(x)\}.
\]

If the set is empty at time zero, the natural value would be \(-1\); all
tables and targets below retain that convention when necessary. Exact
least-period variants will always be labelled separately.

`SOURCE.` The inherited theorem is \(M(1,W)=W\). The inherited certified
finite table is evidence only until independently checked in this campaign.

## Target A: period two

`UNKNOWN.` Prove, for every \(W\geq0\),

\[
M(2,W)<\infty.
\]

An explicit non-sharp bound is sufficient. This would rule out an eventually
period-two centre for every finite-support initial condition: after the
transient, replace the initial condition by its finite-support state at the
start of the transient and enlarge \(W\) if needed.

`SOURCE.` The earlier period-two diagonal reconstruction is triangular, but
its sampled coordinate recedes from a fixed spatial edge. It therefore does
not establish Target A.

## Target B: one other fixed period

`UNKNOWN.` For at least one fixed \(p>1\), prove \(M(p,W)<\infty\) for every
\(W\).

This is deliberately not subordinated to \(p=2\). A proof for \(p=3\), for
example, would give the first nontrivial fixed-period rigidity theorem beyond
the exact period-one result and could expose a period-class mechanism hidden
by powers of two.

## Target C: an infinite family

`UNKNOWN.` Prove finiteness for an infinite, explicitly characterized family
of periods, such as all odd periods or all periods of fixed 2-adic valuation.

The statement must cover every support radius for each period in the family.
A finite grid over many periods is not Target C.

`UNKNOWN.` A possible reduction through divisors must distinguish:

1. a trace whose period merely divides \(p\);
2. a trace whose least period is exactly \(p\).

A theorem for divisor-period constraints automatically includes all proper
divisors; the converse does not follow.

## Target D: a uniform linear bound

`CONJECTURED.` A particularly strong candidate is

\[
M(p,W)\leq 2W+3
\]

for all \(p,W\). The inherited \(1\leq p\leq12\), \(1\leq W\leq20\) table is
compatible with this bound, but that is only bounded evidence.

`UNKNOWN.` More generally, prove for each fixed \(p\)

\[
M(p,W)\leq C_pW+D_p
\]

with finite explicit constants. Any such bound implies the full
eventual-periodicity obstruction for that fixed \(p\).

## Target E: boundary countdown

`UNKNOWN.` Find a resource \(R_{p,W}\), determined by the same initial support,
and prove that every block of \(p\) time steps either:

1. produces a centre disagreement \(F^t(x)_0\ne F^{t+p}(x)_0\); or
2. strictly decreases the resource in a well-founded order.

The initial resource must be bounded as a function of the original \(W\), not
of the requested horizon. A decrease may be scalar, lexicographic, or a
strict transition in a finite acyclic state graph.

`PROVED.` If such a resource has height at most \(B(p,W)\), then centre
agreement cannot persist for more than \(p(B(p,W)+1)-1\) comparison times.
Indeed, each complete agreement block consumes one level, so more than
\(B(p,W)\) complete blocks is impossible.

## Candidate intermediate theorems

`CONJECTURED.` **Fixed-edge ancestry bound.** If \(\tau\) is the first centre
disagreement between \(F^t(x)\) and \(F^{t+p}(x)\), then the disagreement
ancestry directed acyclic graph contains a path from time zero to
\((0,\tau)\) with at most \(W\) forward steps that do not move strictly
toward the centre.

`PROVED.` The conjectured ancestry bound would imply

\[
\tau\leq 3W+p,\qquad M(p,W)\leq3W+p-1.
\]

To see this, an initial disagreement lies in
\([-W-p,W+p]\). A nearest-neighbour path ending at the centre has at most
\(W+p\) net inward displacement. If \(n\leq W\) steps are not inward, at
most \(n\) additional inward steps are needed to cancel outward displacement;
hence its length is at most \(W+p+2n\leq3W+p\).

`UNKNOWN.` The ancestry premise, not this arithmetic implication, is the
missing theorem. Phase 1 will test it on every configuration in small fixed
supports and classify the local events that force a non-inward step.

`CONJECTURED.` **Width recurrence.** For a fixed \(p\), there is a finite
\(C_p\) such that

\[
M(p,W)\leq M(p,W-1)+C_p.
\]

Such a recurrence plus finitely many base cases proves Target A or B for that
period. It must arise from an explicit map or implication between fixed-width
witnesses; numerical first differences alone do not prove it.

## Implication map

`PROVED.` Target D for every fixed \(p\) implies the full target
\(M(p,W)<\infty\) for all \(p,W\).

`PROVED.` Target E with a finite resource implies Target D if the resource
height is \(O(W)\), and at least implies finiteness if its height is finite.

`PROVED.` Any one of Targets A, B, or C excludes eventual centre periodicity
for the corresponding periods and all finite-support initial conditions,
including the single-seed orbit.

`UNKNOWN.` No implication from local width-one or width-two trace
compatibility alone can furnish these targets; the fixed support must enter
the hypotheses, as made explicit in `fixed-width-principle.md`.

