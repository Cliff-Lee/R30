# Audit of weaker sufficient routes

## Normalized target

The cutoff theorem requires only a function \(G(p,W)<\infty\) and, for each
admissible cutoff, some real path with at most \(G(p,W)\) charged arrivals.
Then

\[
H\leq W+p+2G(p,W).
\]

Everything below is evaluated against that requirement.

## W1: ignore harmless empty/full repetitions

`REFUTED.` Empty and full repetitions can occur at charged arrivals on real
finite-support paths.  The explicit witnesses in
`data/local-collision-cycle-witnesses.json` establish this directly.

`UNKNOWN.` They have not occurred on the deterministic selector.  There is
no proof that every selector repetition of an empty or full label can be
deleted without changing the real ancestry or increasing the charge count.

## W2: bounded multiplicity

`OBSERVED.` Every inherited and closure-audit selector path has multiplicity
one.

`UNKNOWN.` No unbounded bound \(1\), \(2\), \(p\), or \(2p\) has been proved.
The nonselected outer-ray witnesses have multiplicity growing like \(H/p\),
so any proof must use terminal target order.  They refute a bound for
arbitrary real causal paths, not for the selector.

## W3: one certified target switch

The positive fallback does not need a switch:

\[
H\leq W-p-1
\]

there by the proved left-extreme lemma.

For a negative target, a ballistic selector segment locally forces a closer
defect, but the closer negative frontier may reach the \(-1\) gate and cease
being a negative competitor before time \(H\).

`UNKNOWN.` No bound on the number of such gates or target switches is known.
A switch count without a charge bound would not suffice anyway.

## W4: two-path certificate

`REFUTED.` Permanent left and right extreme paths are not useful certificates:
both move outward forever, so their charged cone-phase multiplicities grow
without bound.

`UNKNOWN.` No theorem shows that the closest-negative ancestry and a forced
positive gate ancestry have bounded combined charge or that one is
collision-free.

## W5: a potential

The clipped-cone endpoints are monotone:

\[
L_{t+1}\leq L_t,\qquad R_{t+1}\geq R_t.
\]

`REFUTED.` They do not strictly change on ballistic charged steps.  Empty,
full, and proper outer rays give genuine finite-support cycles at constant
clipped cone and phase.

Adding side and local product/parent state also fails locally because the
singleton extreme rays repeat those data.  Absolute time would make the
state count unbounded and is inadmissible.

`UNKNOWN.` A global potential involving the rank of the selected target among
same-time defects has no proved recurrence through a \(-1\) gate.

## W6: direct long-horizon exclusion

`PROVED.` Positive-fallback horizons are directly bounded by \(W-p-1\).

`UNKNOWN.` In the negative-target branch, no direct bound on empty, full, or
C- collision episodes has been obtained.  Each closest-negative frontier
flight is deterministic and uncharged, but the outward selector may
backtrack behind that frontier and gate episodes may repeat.

## Density fallbacks

Any inequality

\[
n(P)\leq G(p,W)+\alpha H
\]

combines with

\[
n(P)\geq\left\lceil\frac{\max(0,H-W-p)}2\right\rceil.
\]

If \(\alpha<1/2\), then ignoring ceilings gives

\[
H\leq \frac{W+p+2G(p,W)}{1-2\alpha}.
\]

`UNKNOWN.` No such strict-density bound is proved.  The forced-flight lemma
suggests long uncharged intervals, but local outer rays have charge density
one and show that terminal target order must again enter.

## Terminal assessment of weakenings

The only new sufficient branch theorem is the positive-fallback horizon
bound.  It reduces the remaining problem to the negative closest-target
selector but does not bound that branch.

The weakest surviving lemma is:

> `UNKNOWN.` For every admissible negative-target cutoff, some real path has
> an \(H\)-independent charged-arrival bound; in particular it would suffice
> to prove this for the deterministic negative outward-parent path.

No motivated W1--W6 replacement currently closes that lemma.
