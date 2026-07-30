# Disagreement dynamics

## Product rule

For one fixed finite-support orbit and one period \(p\), set

\[
u_i(t)=F^t(x)_i,\quad v_i(t)=F^{t+p}(x)_i,\quad
d_i(t)=u_i(t)\oplus v_i(t).
\]

`PROVED.` The pair \((u,v)\) evolves under the direct product of two literal
Rule 30 maps. Writing \(x\) for the \(u\)-component in one neighbourhood,
the exact algebraic-normal-form rule for the disagreement is

\[
\begin{aligned}
d_i(t+1)={}&d_{i-1}(t)\oplus d_i(t)\oplus d_{i+1}(t)\\
&\oplus u_i(t)d_{i+1}(t)
\oplus u_{i+1}(t)d_i(t)
\oplus d_i(t)d_{i+1}(t).
\end{aligned}
\]

This was derived from
\(a\lor b=a\oplus b\oplus ab\) and verified against all 64 pairs of binary
neighbourhoods.

`PROVED.` Every child defect has at least one defect parent. If all three
parent disagreements vanished, the component neighbourhoods would be equal
and so would their Rule 30 outputs.

## The centre gate

When the centre currently agrees, \(d_0(t)=0\), the formula reduces to

\[
d_0(t+1)
=d_{-1}(t)\oplus(1\oplus u_0(t))d_1(t).
\]

Therefore maintaining centre agreement for the next step imposes:

- if \(u_0(t)=0\), then \(d_{-1}(t)=d_1(t)\);
- if \(u_0(t)=1\), then \(d_{-1}(t)=0\), while \(d_1(t)\) is unrestricted by
  this equation.

`PROVED.` This is a genuine Rule 30 asymmetry, not a reflection convention.
It explains why left- and right-side charged transition catalogues differ.

`UNKNOWN.` The gate alone does not bound how often a defect may bounce near
the centre. The \(p=2,W=8\) extremizer has a minimum path alternating between
coordinates 1 and 2 for twelve steps before entering the centre.

## Fixed support and outer fronts

Let the actual initial hull be \([L,R]\). If \(x\ne0\), then

\[
\operatorname{hull}(F^t(x))=[L-t,R+t]
\]

and both extreme cells equal one. This follows inductively from the
neighbourhoods 001 at the new left edge and 100 at the new right edge.

`PROVED.` In the product \((F^t(x),F^{t+p}(x))\), the coordinates
\(L-p-t\) and \(R+p+t\) are permanent outer defects. They move away from the
centre. Hence the total number of defects, the existence of an infinite
defect path, and raw defect support width are not finite resources.

`REFUTED.` An invariant that charges every outward defect step to an
\(A\)-cone/phase label fails on this outer ray: the fixed-support cone is
empty and the phase repeats.

## Paths to a first centre defect

Assume a first centre defect exists at time \(\tau\). A defect-parent path to
it exists by backward choice. If \(I,O,S\) count its inward, outward, and
stationary steps and \(r=|i_0|\), then

\[
I-O=r,\qquad
\tau=r+2O+S.
\]

The path cannot pass through the centre earlier, by minimality of \(\tau\).
If \(n=O+S\) is the charged-step count, then

\[
\tau\leq r+2n\leq W+p+2n.
\]

`PROVED_BOUNDED.` On every nonzero row with
\(1\leq p\leq6,\ 1\leq W\leq8\), the minimum possible \(n\) is at most the
actual occupied radius, hence at most \(W\). There were 1,048,512
configuration-period checks and no violation.

`CONJECTURED.` The same inequality holds for arbitrary \(p,W\), conditional
on existence of a first centre defect.

`REFUTED.` Charged events cannot be injected into path coordinates. The
smallest exhaustive obstruction is \(p=2,W=3\), and the tight
\(p=4,W=5\) obstruction revisits only coordinates 1 and 2 while accumulating
five charges. Initial Hamming weight also fails as a resource: the singleton
at coordinate \(-2\) for \(p=5,W=2\) has minimum charge two.

## Fixed-cone label direction

`OBSERVED.` The simplest surviving canonical-path label is

\[
\left([i_t-t,i_t+t]\cap[-W,W],\ t\bmod p\right).
\]

It has multiplicity one on every canonical minimum path in the primary
\(p\leq6,W\leq8\) grid and in all hostile canonical probes through
\(p=12,W=20\).

`REFUTED.` It is not injective on every minimum path: 34 rows at
\(p=2,W=9\) have a colliding minimum path. Each nevertheless has an
injective alternative.

`CONJECTURED.` Whenever the target exists, some minimum path has injective
fixed-cone/phase labels.

The exact definition, conditional bound, counterexample, and proof gaps are
in `a-cone-phase-analysis.md`.

## Local transition graphs

`PROVED.` Of the 64 product neighbourhoods, 32 produce a defect. When a path
parent is distinguished, there are 52 phase-free directed defect transition
types per spatial side. On the positive side 36 parent choices are charged;
on the negative side 32 are charged.

`PROVED_BOUNDED.` The observed canonical charged-transition graphs contain
cycles for every \(p=2,\ldots,6\). Repeated transitions exhibit increasing,
equal, and decreasing fixed-edge distances.

`REFUTED.` Neither directed local transition, phase, nor fixed-edge distance
supports a strictly decreasing local potential on the tested transition
system.

`UNKNOWN.` The remaining plausible potential is not purely local: it must
choose among globally minimum defect paths while retaining the nested
fixed-support cone.
