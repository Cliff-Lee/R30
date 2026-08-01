# One-sided constant fibres and exact left-axis horizons

Status: `PROVED` (the Rule 120 column input remains `FINITE-CASE PROVED`).

## Triangular reconstruction lemma

Fix a zero-quiescent left-permutive rule

```text
f(a,b,c)=a+g(b,c)
```

and an initial zero right tail `x_i=0` for `i>=1`.  Prescribe a centre trace
`c(0),c(1),...`.  At time `k`, the initial bit `x_-k` enters the centre through
the all-left path with coefficient one; no cell left of `-k` is in the light
cone.  Hence the equations for the trace determine

```text
x_0, x_-1, x_-2, ...
```

successively and uniquely.  This is the time-zero form of the literal inverse

```text
u_(t,j-1)=u_(t+1,j)+g(u_(t,j),u_(t,j+1)).       (1)
```

For the constant-zero trace, quiescence makes the unique fibre the all-zero
half-line.  For the constant-one trace, write `z_k=x_-k`.  The eight fibres
are:

| Rule | `z_0 z_1 z_2 ...` | Occupied distances |
|---:|:---|---|
| 30 | `101010...` | even `k` |
| 60 | `1000...` | `k=0` |
| 90 | `111011011...` | `k=0` or `3` does not divide `k` |
| 120 | `111101000010000...` | `k=0,1,2,3`, and positive multiples of `5` |
| 150 | `1000...` | `k=0` |
| 180 | `101111...` | `k=0` or `k>=2` |
| 210 | `1111...` | every `k` |
| 240 | `1111...` | every `k` |

The entries have the following unbounded proofs.

- Rule 30 is Proposition `prop:fibres` of the preserved manuscript.
- For Rule 60, `e_0` has constant-one trace because the rule is `a+b` and
  the zero left half-line is invariant.  For Rule 150, reflection symmetry of
  the singleton gives the same conclusion.  Triangular uniqueness excludes
  every further left bit in both cases.
- For Rule 90 put `q=z(1+q^2)` in `F_2[[z]]`.  A source at distance `k`
  contributes `q^k` to the centre-trace generating series (the coefficient is
  the parity of the walks from `-k` to zero).  If
  `X(s)=sum z_k s^k`, the constant-one requirement is

  ```text
  X(q)=1/(1+z).
  ```

  Since `z=q/(1+q^2)`, this gives

  ```text
  X(s)=(1+s^2)/(1+s+s^2)
      =1+(s+s^2)/(1+s^3),
  ```

  which is exactly the displayed period-three tail.
- Rule 120 is the phase-labelled reconstruction in
  `rule120_constant_one_fibre.md`: the ordered column pair first repeats at
  depths 6 and 11, forcing the period-five tail.
- For Rule 180 let `W_t=B^t(1)` be the finite boundary word used in the
  corrected morphism proof of `c1_periodicity_classification.md`.  Every
  `W_t` has no factor `00`.  Define

  ```text
  V_t=reverse(W_t without its first bit) W_t.
  ```

  On a no-`00` word Rule 180 is reflection-symmetric, because

  ```text
  f_180(a,b,c)+f_180(c,b,a)=(a+c)(1+b)=0:
  ```

  if `b=1` the last factor vanishes, and if `b=0` the no-`00` condition forces
  `a=c=1`.  Direct substitution at the two padded endpoints then gives

  ```text
  F_180( ...111 0 V_t 0... )=...111 0 V_(t+1) 0... .
  ```

  At `t=0` the left row is `...111101000...`, namely
  `z=10111...`; the centre is the first bit of `W_t` and is always one.  The
  Rule 180 doubling identity proves the no-`00` premise for every `t`.
- For Rules 210 and 240 the left Heaviside configuration
  `x_i=1` iff `i<=0` advances its interface one cell right per step.  For
  Rule 240 this is the projection formula.  For Rule 210 the only boundary
  neighbourhoods are `111`, `110`, `100`, and `000`, which update to the
  shifted Heaviside row.  Thus the centre remains one, and triangular
  uniqueness gives `z_k=1` for every `k`.

The finite Boolean endpoint identity in the Rule 180 argument and every bit of
the table are checked independently by literal column inversion and by direct
triangular trace solving in `experiments/tests/test_one_sided_fibres.py`.

## Exact horizon on `[-ell,0]`

Adopt `sup(empty)=-1`.  Let `K_F(ell)` be the first occupied distance in the
constant-one fibre strictly greater than `ell`.  If there is no such distance,
the fibre itself is finite and the horizon is infinite.  Otherwise, truncating
the fibre at `-ell` first changes the trace at time `K_F(ell)`, and therefore
has inclusive agreement horizon `K_F(ell)-2`.

The constant-zero fibre contributes at most `ell-2`: a nonzero bit may be put
at `-ell`, but left permutivity makes it reach the centre at time `ell`.
Triangular uniqueness proves that these are the only two branches.  It follows
that

```text
M_1^F(ell,0)=
  infinity,                                      F=60,150;
  ell                 if ell even,               F=30;
  ell-1               if ell odd,                F=30;
  ell                 if ell=2 mod 3,             F=90;
  ell-1               otherwise,                 F=90;
  ell-1               if ell=0,1,2,               F=120;
  5(floor(ell/5)+1)-2 if ell>=3,                 F=120;
  max(0,ell-1),                                  F=180;
  ell-1,                                         F=210,240.
```

For Rule 180 the formula at `ell=0` is zero; the singleton trace begins `11`
before changing.  Values `-1` at `(ell,r)=(0,0)` for Rules 90, 120, 210, and
240 mean that no nonzero row in that box satisfies even the comparison at
time zero.  The displayed formulas include those cases.

The proof is unbounded: it is the unique triangular fibre plus the first
omitted forced one.  Exhaustion through `ell=7` is retained only as an indexing
audit.
