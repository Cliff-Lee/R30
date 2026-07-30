# The fixed-width principle

## The quantifier that matters

`SOURCE.` The completed width-two campaign proved equality of finite trace
prefix languages in the following sense: every finite spacetime pattern that
is compatible with Rule 30 on the unrestricted full shift can be realized by
some finite-support initial configuration after making the support wide
enough for that finite horizon.

These two assertions therefore have different quantifier order:

\[
\begin{aligned}
&\forall H\ \exists x_H\text{ of finite support satisfying the first }H
\text{ constraints};\\
&\exists x\text{ of finite support}\ \forall H\ x\text{ satisfies the first }
H\text{ constraints}.
\end{aligned}
\]

`PROVED.` The first assertion does not imply the second. The witnesses
\(x_H\) may require support radii tending to infinity and need not agree on
any fixed initial coordinate set.

`SOURCE.` Consequently, a proof based only on a prescribed periodic centre
word, a fixed-radius local spacetime window, a neighbour transducer, or
arbitrary finite-prefix compatibility cannot distinguish the desired
finite-support orbit from full-shift behaviour.

## Admissibility test for proposed proofs

Every proposed boundary state, defect, or potential in this campaign must
answer all four questions below.

1. **Initial anchoring.** Which datum is computed from the one original row
   supported in \([-W,W]\)?
2. **Persistent identity.** How is the same datum followed through all later
   times without replacing the initial configuration?
3. **Width bound.** Why is its range or height bounded as a function of the
   original \(W\), rather than the observed horizon \(H\)?
4. **Sound transition.** Why does each transition follow from literal Rule 30
   for that same orbit?

`PROVED.` A candidate that cannot answer question 3 cannot yield
\(M(p,W)<\infty\): its resource may be replenished simply by moving the
unobserved boundary farther away as \(H\) grows.

## What remains fixed and what does not

`PROVED.` Starting from support in \([-W,W]\), the state at time \(t\) is
supported in \([-W-t,W+t]\). Thus the *current* nonzero region grows and is
not itself a bounded state.

`PROVED.` In contrast, the original row contains only \(2W+1\) variable bits,
with every exterior bit fixed to zero for all constraints. A valid countdown
may use:

- identities of original variables or support-edge positions;
- dependency paths terminating at the fixed initial row;
- an elimination order on the \(2W+1\) initial bits;
- a boundary word obtained by transporting one original zero tail;
- a disagreement resource whose ancestry is injectively charged to fixed
  initial sites.

`UNKNOWN.` It is not yet known which, if any, of these summaries remains
small enough and monotone enough to prove rigidity.

## Rejection examples

`SOURCE.` For every nonzero periodic centre word, the inherited local
phase/bit neighbour transducer has non-eventually-periodic infinite paths.
It omits the original zero tails and is therefore not a fixed-width state.

`SOURCE.` Sideways reconstruction of longer and longer finite prefixes can
produce longer finite zero suffixes that later revive. A zero suffix at one
finite reconstruction depth is not a persistent fixed boundary.

`SOURCE.` In the period-two edge-frame formulation, every fixed edge
coordinate is eventually periodic under a dyadic mechanism, while the
centre trace samples a coordinate whose offset grows with time. Treating that
moving diagonal as a fixed finite-state coordinate silently discards the
fixed-width requirement.

`REFUTED.` The general proof schema

> “Every compatible finite prefix lies in a finite local state graph, so an
> infinite trace must eventually cycle”

is invalid here. The state graph either omits the two fixed zero tails or its
required memory grows with the prefix horizon.

## Product/disagreement formulation

For a fixed initial configuration \(x\), define

\[
u_i(t)=F^t(x)_i,\qquad v_i(t)=F^{t+p}(x)_i,\qquad
d_i(t)=u_i(t)\oplus v_i(t).
\]

`PROVED.` This compares two time slices of the *same orbit*. The centre
periodicity constraints are exactly \(d_0(t)=0\). The initial product row
\((x,F^p(x))\) is completely determined by the \(2W+1\) original bits and
the exterior zeros, so disagreement ancestry is properly anchored to the
fixed support.

`PROVED.` This anchoring alone does not give a countdown. The later product
row expands, defects may branch or annihilate, and the two components have
different support hulls. A valid proof still needs an injective charge,
well-founded boundary order, or bounded fixed-edge state.

## Phase-1 falsification rule

`SOURCE.` Phase 1 will reject a candidate invariant as soon as a literal
small fixed-support orbit violates it. A survivor will be reported only as
`OBSERVED` unless every relevant local transition has been exhaustively
checked and the global fixed-width bound has a symbolic proof.

`PROVED_BOUNDED.` Exhaustive enumeration over stated \((p,W,H)\) ranges can
prove a bounded statement for exactly those ranges. It cannot be relabelled
as an unbounded theorem in \(W\) or \(p\).

