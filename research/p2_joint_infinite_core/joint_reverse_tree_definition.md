# Exact joint reverse tree

## 1. Coordinates and phase

Let `B={00,01,10,11}`.  A block is identified with its two bits, not with a
quotient state.  For a Rule 30 spacetime `x_j^t`, put

\[
 Z_i^k=(x_{2i-1}^{2k},x_{2i}^{2k})\in B .
\]

`PROVED`: two literal Rule 30 steps give the radius-one block cellular
automaton

\[
 Z_i^{k+1}=H(Z_{i-1}^k,Z_i^k,Z_{i+1}^k),
\]

where, for `L=(a,b)`, `C=(c,d)`, and `R=(e,g)`,

\[
H(L,C,R)=
\bigl(a\oplus((d\lor e)[b=c]),
      b\oplus((e\lor g)[c=d])\bigr).
\tag{1}
\]

Here `[P]` is one when `P` is true and zero otherwise.  The inverse in the
left block is

\[
\begin{aligned}
b&=v\oplus((e\lor g)[c=d]),\\
a&=u\oplus((d\lor e)[b=c])
\end{aligned}
\tag{2}
\]

for output `(u,v)`; denote it by `Lambda(C,R,(u,v))`.  The fast audit checks
both directions of (1)--(2) on all local assignments.

If the centre trace is `1010...`, then `x_0^{2k}=1` and
`x_0^{2k+1}=0`.  The Rule 30 equation at `(2k+1,0)` forces
`x_{-1}^{2k}=1`, so `Z_0^k=11`.  Conversely, `Z_0^k=11` for every `k`
implies `x_0^{2k+1}=1 xor 1=0`; hence the centre trace is `1010...`.
The other alternating phase becomes this phase after one Rule 30 step.
Finite support is preserved by every finite time shift.  Nonzeroness is also
preserved for finite-support rows: if `m` is the leftmost occupied site, then
`F(x)_{m-1}=1`.  Thus shifting past a preperiod never turns a candidate into
the zero configuration.

Thus it is enough, and is exact, to exclude a finite-support block
configuration whose zeroth block remains `11` under every iterate of `H`.

## 2. Interface and exact left reconstruction

Assume `Z_0^k=11`.  Put

\[
s_k=[Z_1^k\ne00].
\]

The central equation and (2) give

\[
Z_{-1}^k=\Lambda(11,Z_1^k,11)=(s_k,1-s_k).
\tag{3}
\]

Write `C_j(k)=Z_{-j}^k` for `j>=0`.  Then

\[
C_0(k)=11,\qquad C_1(k)=(s_k,1-s_k),
\]

and every farther-left block is uniquely reconstructed by

\[
C_{j+1}(k)=
\Lambda(C_j(k),C_{j-1}(k),C_j(k+1)).
\tag{4}
\]

For a finite interface prefix `s_0...s_n`, define the complete left
anti-diagonal

\[
A_n=(C_0,C_1(n),C_2(n-1),\ldots,C_{n+1}(0)),
\tag{5}
\]

and set `A_{-1}=(11)`.  Given `A_{n-1}`, `A_{n-2}`, and `s_n`, equation
(4) constructs every entry of `A_n`, from the centre outwards.  The
endpoint

\[
e_n=\operatorname{last}(A_n)=C_{n+1}(0)
\tag{6}
\]

is the newly exposed initial left block.

`PROVED`: the initial left row is supported in blocks `-1,...,-ell` exactly
when `e_n=00` for every `n>=ell`.  Consequently a correct left state at
level `n` is

\[
\mathcal L_{\ell,n}=(\ell,A_{n-1},A_n),
\tag{7}
\]

together with all earlier endpoint assertions `e_k=00` for
`ell<=k<=n`.  The complete anti-diagonals in (7) cannot be replaced by a
fixed interface suffix unless a separate completeness theorem proves that
replacement sound.

## 3. Exact finite-right staircase

Fix a right support bound `r` and initial right blocks

\[
q=(q_1,\ldots,q_r),\qquad q_i=00\quad(i>r).
\]

Evolve the right half using (1), with the fixed boundary block `Z_0^k=11`.
For horizon `n`, retain the complete dependency staircase

\[
\mathcal S_n(q)=
\{Z_i^k:0\le k\le n,\ 1\le i\le n-k+1\},
\tag{8}
\]

as well as the labelled finite word `q`.  Initial cells in (8) with `i>r`
are literally `00`.  Every equation whose output lies on the next row of
(8) is retained.  The interface label at time `k` is

\[
s_k=[Z_1^k\ne00].
\tag{9}
\]

The pair

\[
\mathcal R_{r,n}=(r,q,\mathcal S_n(q))
\tag{10}
\]

is the exact right state.  It is variable length and contains ordered
internal staircase data.  Endpoint-map sets, terminal support, bounded
lookahead signatures, and unordered transformation products are projections
of (10), not substitutes for it.

## 4. Nodes and edges

For fixed nonnegative block-support bounds `(ell,r)`, a level-`n` joint node
is

\[
J=(s_0\ldots s_n,\mathcal L_{\ell,n},\mathcal R_{r,n})
\tag{11}
\]

such that:

1. the right staircase is a genuine `H` staircase from the displayed `q`
   and its interface is exactly `s_0...s_n`;
2. the left anti-diagonals are obtained from the same interface symbols by
   (3)--(5);
3. every exposed initial left block beyond `ell` is `00`.

There is an edge from a level-`n` node to a level-`n+1` node precisely when
the interface, both anti-diagonals, the labelled initial right word, and the
right staircase all extend by restriction.  In particular, the same next
interface symbol is used on both sides.

Call the disjoint union over `(ell,r)` the **exact joint reverse forest**.
The word "reverse" records its projection to the predecessor hierarchy of
interface windows; the actual edges above point toward increasing verified
horizon so that nestedness is explicit.  An infinite branch always lies in
one fixed `(ell,r)` component.  This qualification is essential: allowing the
support bound to increase with the level would create false branches.

## 5. Soundness and completeness

### Soundness

`PROVED`: let a finite-support Rule 30 configuration have alternating centre
from time zero.  Shift by at most one microstep so the phase is `1010...`,
and block it as above.  Choose finite `ell,r` containing its initial block
support.  Its literal spacetime supplies (8); equations (3)--(5) supply the
same left side by uniqueness.  Restriction to every horizon therefore gives
an infinite branch in the `(ell,r)` component.

### Completeness

`PROVED`: suppose the `(ell,r)` component has an infinite branch.  Edge
nestedness fixes one finite initial right word `q`, one interface sequence,
and one compatible left reconstruction.  Define the time-zero block row by

\[
Z_i^0=
\begin{cases}
q_i,&1\le i\le r,\\
11,&i=0,\\
C_{-i}(0),&-\ell\le i<0,\\
00,&\text{otherwise}.
\end{cases}
\]

Every local equation in every finite dependency cone occurs in some node of
the branch.  Hence the genuine `H` orbit of this finite-support row has
`Z_0^k=11` for every `k`.  Unblocking gives a finite-support Rule 30
configuration with centre trace `1010...`.

Therefore

> **Exact joint-tree proposition (`PROVED`).** A finite-support Rule 30
> configuration with an alternating centre exists if and only if at least one
> fixed-support component of the exact joint reverse forest has an infinite
> branch.

Together with the period-one theorem, the same equivalence covers eventually
period-two centre traces: shift past the finite preperiod, split the binary
period-two trace into constant or alternating, and observe that finite support
and nonzeroness survive the shift.  The constant case lies in some symmetric
finite support box and is excluded by the period-one theorem; the alternating
case is exactly the joint-tree problem above.

## 6. Relation to `rho` and `W_d(L)`

Let `R_m` be the exact length-`m` finite right-interface language and let
`W_d(L)` be its exact age-`d`, length-`L` window projection.  Deleting the
first time layer gives

\[
W_{d+1}(L)=\operatorname{suffix}_L(W_d(L+1)),
\]

and hence the proved rank recursion

\[
\rho(u)=1+\max(\rho(0u),\rho(1u))
\]

for finite positive rank.

Every infinite joint branch satisfies

\[
s_ds_{d+1}\cdots s_{d+L-1}\in W_d(L)
\tag{12}
\]

for all `d,L`.  The converse to (12) is not automatic.  The sets `W_d(L)`
project away:

* the fixed right support bound;
* the identity of the initial right word;
* compatibility of witnesses at different `(d,L)`;
* the complete right staircase;
* the complete left anti-diagonal.

Thus the 44 words in `W_36(10)` are exact right projections, not 44 exact
joint states.  Reconstructing the exact age-36 joint core requires restoring
all of the discarded labelled staircase and anti-diagonal data.  No bounded
suffix or endpoint quotient may be used for that restoration without a proof
of completeness.
