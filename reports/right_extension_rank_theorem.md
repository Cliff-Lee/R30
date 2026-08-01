# Exact reverse-tree rank theorem

## Status

`PROVED`.

Let `R_n=W_0(n)` be the exact length-`n` right-interface trace language. For a binary word `u` of length `L`, define

\[
\rho(u)=\min\{d\ge 0:u\notin W_d(L)\},
\]

with `rho(u)=infinity` if `u` belongs to every `W_d(L)`.

The exact suffix recurrence

\[
W_{d+1}(L)=\operatorname{suffix}_L(W_d(L+1))
\]

is equivalent to

\[
u\in W_{d+1}(L)
\iff
0u\in W_d(L+1)\ \text{or}\ 1u\in W_d(L+1).
\]

Therefore:

\[
\boxed{
\rho(u)=
\begin{cases}
0,&u\notin R_L,\\[1mm]
1+\max\{\rho(0u),\rho(1u)\},&u\in R_L,
\end{cases}}
\]

using the convention that the maximum is infinite if either parent has infinite rank.

## Proof

If `u` is absent at time zero, its rank is zero. Otherwise, `u` first disappears at delay `d+1` precisely when both one-bit left extensions are absent by delay `d`. The earliest such `d` is the larger of their two disappearance delays. Hence the displayed recurrence.

## Interpretation

The delayed right-side obstruction waves are exactly leaf-pruning waves in the reverse trace tree. A word has rank `d` when it survives `d-1` rounds of deleting nodes without a surviving one-bit past, but not the `d`-th round.

Equivalently,

\[
W_d(L)=\{u\in\{0,1\}^L:\rho(u)>d\}.
\]

This is the exact recursive grammar sought in Campaign 1. It is not yet the left/right synchronization theorem.

## Remaining coupling problem

For an infinite left-zero-tail forced interface sequence `s`, a p=2 proof would follow from showing that for some age `d` and length `L`,

\[
\rho(s_d s_{d+1}\cdots s_{d+L-1})\le d.
\]

No universal bound or decreasing rank connecting the left inverse recursion to `rho` has yet been proved.
