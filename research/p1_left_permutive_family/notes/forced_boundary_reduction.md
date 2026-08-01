# Forced-boundary reduction and possible eventual constants

Status: `PROVED`, including the finite constant-zero and constant-one fibres.

## Time-shift bridge

For every rule in the family, a nonzero finite configuration stays nonzero and
finite under every iterate.  Finiteness is preserved by finite radius.  If
`R(t)` is the rightmost occupied site, the neighbourhood at `R(t)+1` is `100`,
whose output is one for every left-permutive zero-quiescent rule; no site
farther right can be born.  Thus

```text
R(t)=R(0)+t.                                      (1)
```

In particular the orbit cannot reach zero.

If a finite-support configuration has centre trace equal to `q` for every
`t>=T`, then `y=F^T(x)` is again nonzero and finitely supported and has centre
trace identically `q` from its time zero.  Conversely an identically constant
trace is eventually constant with `T=0`.  No complement, reflection, or state
conjugacy is used in this reduction.

This proves the exact bridge:

> A value `q` occurs as the eventual constant of a nonzero finite-support
> trace if and only if some nonzero finite-support configuration has trace
> identically `q`.

## Constant values

The possible values are:

| Rule | constant zero | constant one | eventual constants |
|---:|:---:|:---:|:---:|
| 30 | no | no | none |
| 60 | yes | yes | `0,1` |
| 90 | yes | no | `0` |
| 120 | yes | no | `0` |
| 150 | yes | yes | `0,1` |
| 180 | yes | no | `0` |
| 210 | yes | no | `0` |
| 240 | yes | no | `0` |

The affirmative entries have the eternal finite witnesses in
`eternal_witnesses.md`; Rule 60 also has the zero witness `e_1`, and Rule 150
has the zero witness `e_-1+e_1`.

Here are the exclusions of constant one.

- Rule 30: its proved finite horizon in every box excludes either constant
  value for every nonzero finite row.
- Rule 90: let `q=z(1+q^2)` be the walk series from
  `one_sided_fibres.md`.  For a finite row its trace series is `P(q)`, where

  ```text
  P(s)=x_0+sum_(k>=1)(x_-k+x_k)s^k
  ```

  is a polynomial.  The constant-one series would require
  `P(q)=1/(1+z)=(1+q^2)/(1+q+q^2)`, which is not a polynomial in `q`.
  Substitution into a series of valuation one is injective, so no finite row
  has constant-one trace.  The same calculation shows that the exact
  constant-zero rows are precisely the finite reflection-symmetric rows with
  zero centre.
- Rule 120: its left edge never moves left.  If a finite row had constant-one
  centre, its nondecreasing left edge would be bounded above by zero and hence
  eventually stabilize at a site `L`.  Stability forces the two cells at
  `L,L+1` to be `11` at every sufficiently large time, because
  `f_120(0,1,c)=c`.  Keeping the second one then forces the cell at `L+2` to be
  zero, since `f_120(1,1,d)=1+d`; but at the next step that zero becomes one,
  because `f_120(1,0,e)=1`.  This is a contradiction.
- Rule 180: its left edge is likewise nondecreasing.  Eventual stabilization
  at `L` forces the cell at `L+1` to remain zero, since
  `f_180(0,1,c)=1+c`; but then
  `f_180(1,0,d)=1` makes it one at the next step.  Thus constant one is
  impossible for a finite row.
- Rule 210: if the centre column is one, then
  `f_210(a,1,c)=a`, so the column immediately to its left is also identically
  one.  Repeating the same argument reconstructs an infinite initial left
  tail of ones, impossible for finite support.
- Rule 240: `F^t(x)_0=x_-t`; constant one would require infinitely many
  occupied initial sites.

## Complete finite-fibre parametrization

The same reconstruction gives every nonzero finite row with an identically
constant centre trace.

| Rule | constant-zero finite rows | constant-one finite rows |
|---:|---|---|
| 30 | none | none |
| 60 | arbitrary nonzero positive half-word, with every site `i<=0` zero | `x_0=1`, every `i<0` zero, positive half-word arbitrary |
| 90 | nonzero finite reflection-symmetric rows with `x_0=0` | none |
| 120 | arbitrary nonzero positive half-word, with every site `i<=0` zero | none |
| 150 | nonzero finite reflection-symmetric rows with `x_0=0` | finite reflection-symmetric rows with `x_0=1` |
| 180 | arbitrary nonzero positive half-word, with every site `i<=0` zero | none |
| 210 | the parity-filter graph described below | none |
| 240 | arbitrary nonzero positive half-word, with every site `i<=0` zero | none |

For Rules 60, 120, 180, and 240, `g(0,c)=0`.  With `C_0=0`, equation (1)
therefore reconstructs `C_-1=0` and then every further left column as zero;
conversely the zero left half-line is invariant.  The Rule 60 constant-one
row and the additive Rule 90/150 rows were classified by the trace-series
arguments above.  Rule 30 is excluded by its finite horizon theorem.

It remains to state the Rule 210 filter.  Let the positive initial half-word
be `p=(p_1,p_2,...)`, finitely supported, and define

```text
(Dp)_i = p_i product_(1<=j<i, i-j odd) (1+p_j).  (2)
```

Equivalently, `D` retains an occupied site only while no earlier occupied site
of the opposite parity has appeared.  Its output is supported on at most one
parity class.  Every Rule 210 constant-zero row, and no other one, is

```text
x_i=p_i  (i>=1),     x_0=0,     x_-i=(Dp)_i.     (3)
```

Here is the finite algebra behind (3).  If `P` is the Rule 210 half-line map
with zero boundary and `A_i(p)` is the product in (2), then

```text
(Pp)_i=p_(i-1)+p_(i+1)(1+p_i),
A_(i+1)=(1+p_i)A_(i-1).
```

Substitution, followed by induction on `i`, gives the Boolean identity

```text
D(Pp)=F_90(Dp).                                  (4)
```

(A simultaneous form of the induction is
`(Pp)_i A_i(Pp)=(Pp)_i A_(i-1)(p)`; multiplying out the next factor proves
the successor case.)  Reflect `Dp` to the negative side.  Because `Dp` has no
adjacent ones, Rule 210 equals Rule 90 on it.  Identity (4) therefore advances
both reflected halves consistently, while the two neighbours of the zero
centre agree and cancel.  This proves sufficiency of (3).  Conversely, if the
centre column is zero, left permutivity reconstructs the negative columns
uniquely from the positive half-spacetime; (4) reads their phase-zero row as
exactly `Dp`, proving necessity.

The filter identity is exhaustively checked for every word through length 12,
and the constructed full rows through length 8 are replayed in two independent
trace engines.  These are audits of the displayed Boolean induction, not the
unbounded proof.

For completeness, the additive Rule 150 trace series is

```text
(1/(1+z)) P(q),       (1+z)q=z(1+q^2).
```

Thus its finite constant traces are exactly the reflection-symmetric finite
rows, with constant value `x_0`.  Rule 60's binomial transform similarly says
that a constant trace is equivalent to all negative initial bits being zero;
its value is `x_0`, while positive bits are invisible.  These observations
prove both values in the table without transferring a claim between rules.

## Scope of the bridge

The table and (3) classify the exact constant fibres at time zero.  The
time-shift theorem classifies eventual constants by the exact finite row
reached at the start of the constant tail; it does not attempt to parametrize
all finite preimages of those rows under arbitrary iterates.
