# Technical summary for external cellular-automata review

## Problem

Let Rule 30 act on \(x\in\{0,1\}^{\mathbb Z}\) by
\[
F(x)[i]=x[i-1]\oplus(x[i]\lor x[i+1]).
\]
For \(L,R\geq0\), restrict to nonzero configurations supported in
`[-L,R]`.  Let \(M_1(L,R)\) be the largest inclusive horizon \(H\) for
which the centre is constant at times \(0,\ldots,H+1\).

This is a finite-prefix extremal problem.  It does not ask whether a centre
column is eventually periodic.

## Main theorem

The revised paper proves
\[
M_1(L,R)=
\begin{cases}
L,&R=0,\ L\text{ even},\\
L-1,&R=0,\ L\text{ odd},\\
\max\{L,R-2\},&R\geq1.
\end{cases}
\]
It also classifies and counts every extremizer.  For symmetric support this
specializes to the original result
\[
M_1(W,W)=W,
\]
with \(2^W\) extremizers for even \(W\) and \(2^W-1\) for odd \(W\).

## Proof strategy

Rule 30 is left-permutive:
\[
u_{t,j-1}=u_{t+1,j}\oplus(u_{t,j}\lor u_{t,j+1}).
\]
Therefore a prescribed centre word and a compatible initial right word
uniquely reconstruct a finite left triangle.

For an all-one centre word, the reconstructed negative row is independent of
the right data and alternates:
\[
x_{-k}=1\iff k\text{ is even}.
\]

For an all-zero centre word, the revision uses the exact formula
\[
x_{-k}=
\begin{cases}
\bigvee_{i=1}^k x_i,&k\text{ odd},\\
x_k\land\bigwedge_{i<k}\neg x_i,&k>0\text{ even}.
\end{cases}
\]
If the first positive 1 is at \(m\), the negative row is zero before
distance \(m\), one at \(m\), and thereafter one exactly at odd distances.
In the upper-bound argument, short cones \(T\leq L\) satisfy the desired
bound immediately; only after taking \(T>L\) is the full allowed negative
support reconstructed and nonzeroness used to force such an \(m\).

The theorem follows by locating the first forced 1 beyond the permitted left
boundary.  For the one trace it is the first even distance beyond \(L\).
For the zero trace it is \(m\) when \(m>L\), and otherwise the first odd
distance beyond \(L\).  Optimizing over \(m\leq R\) gives the displayed
formula.  Counting right words by their first-one position gives the exact
extremizer enumeration.

## Relationship to known work

Sideways reconstruction is classical: Wolfram (1986) gives the Rule 30
inverse identity and discusses temporal-sequence reconstruction, and
Goles--Guillon--Rapaport (2011) gives a general one-sided-permutive finite
trace bijection.  Wolfram also records the special rigidity of the all-one
trace.

Jen's 1986/1990 periodic-column results and Kopra's rapid-left-expansivity
theorem are qualitative eventual-periodicity results; for Rule 30 the
relevant application uses width two.  They do not state a support-radius
finite cutoff or fibre count.  Rowland's shearing and period-propagation
work concerns different one-sided structures.

The contribution claimed here is therefore narrow: the explicit all-zero
trace formula and the exact intersection of the two constant trace fibres
with asymmetric zero support boundaries.  An existing internal literature
audit found no prior symmetric formula or count.  The asymmetric theorem has
not yet received external novelty review.

## Rule-30-specific content

The theorem is not a consequence of left permutivity alone.  Rule 60 is
left-permutive, but its singleton at the centre has an eternal constant-one
trace.  The proof relies on Rule 30's all-zero prefix identity and the
resulting first-one formula.

## What remains open

- The single-seed centre-column problem.
- Arbitrary-period finite-support centre traces.
- The complete finite-support period-two/alternating-centre problem.
- A natural abstract CA class for which an analogous exact boundary formula
  holds.

The later p=2 completion-map work proves exact reconstruction identities and
some one-sided obstructions, but neither impossibility nor a finite-support
example.

## Questions for the reviewer

1. Is the asymmetric theorem correctly stated and is its boundary proof
   complete?
2. Is the all-zero first-one formula or an equivalent asymmetric cutoff
   already known?
3. Does a standard theorem on permutive/closing or directional CA imply the
   result more directly?
4. Is the exact extremizer count mathematically substantial enough to retain
   in the main text?
5. After novelty confirmation, is this package suitable for a specialist
   cellular-automata or discrete-dynamics journal?

## Optional acknowledgment draft

> The author thanks [reviewer name, subject to permission] for comments on
> the relationship between finite temporal fibres and the literature on
> permutive cellular automata.  Any errors remain the author's responsibility.
