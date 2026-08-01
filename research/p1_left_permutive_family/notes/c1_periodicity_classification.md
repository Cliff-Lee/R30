# Finite local classification of the forced boundary column `C_1`

Status: `PROVED`, with the Rule 120 entry `FINITE-CASE PROVED`.
Date: 2026-08-01.

## Boundary problem

Fix a family rule `F`.  On the right half-line define `u_0(t)=1` for every
`t>=0`, set `u_i(0)=0` for every `i>=1`, and update

```text
u_i(t+1)=f(u_(i-1)(t),u_i(t),u_(i+1)(t)),  i>=1.
```

Write `C_1^F(t)=u_1(t)`.  This is not an arbitrary trace: it is the unique
right-half spacetime forced by a hypothetical constant-one centre column and
an initially zero right tail.  It is the first input to the universal
left-permutive column reconstruction.

## Classification theorem

For the eight zero-quiescent binary left-permutive elementary rules:

| Rule | Exact `C_1^F(t)` | Periodicity status | Proof mechanism |
|---:|---|---|---|
| 30 | `0,1,0,0,0,...` | eventually fixed; minimal preperiod 2 | two-cell local trap |
| 60 | `t mod 2` | purely periodic; minimal period 2 | one-cell recurrence |
| 90 | `floor(log2(t+1)) mod 2` | not eventually periodic | additive generating function |
| 120 | repetition of `01101` | purely periodic; minimal period 5 | 26-state, 52-edge local certificate on six cells |
| 150 | `v_2(t+1) mod 2` | not eventually periodic | additive generating function |
| 180 | zero exactly when `t=2^k-2`, `k>=1` | not eventually periodic | no-`00` doubling morphism |
| 210 | `0,1,1,1,...` | eventually fixed; minimal preperiod 1 | one-cell trap |
| 240 | `0,1,1,1,...` | eventually fixed; minimal preperiod 1 | projection recurrence |

Thus exactly five of the eight columns are ultimately periodic (30, 60, 120,
210, 240), and exactly three are not (90, 150, 180).

## Direct local cases

### Rules 30, 60, 210, and 240

- Rule 30 reaches `(u_1,u_2)=(0,1)` at time 2.  The identities
  `f_30(1,0,1)=0` and `f_30(0,1,c)=1` for both `c` preserve this pair, so
  `C_1=010^infinity`.
- Rule 60 ignores the right input, hence
  `u_1(t+1)=1+u_1(t)` and `C_1=(01)^infinity`.
- For Rule 210, once `u_1=1`,
  `f_210(1,1,c)=1` for both `c`.  Since the first step creates one,
  `C_1=01^infinity`.
- Rule 240 copies the left input, so `u_1(t+1)=u_0(t)=1` and has the same
  column.

These proofs inspect at most the two cells adjacent to the boundary.

## Additive cases

Work in `F_2[[z]]`.  Put

```text
U_i(z)=sum_(t>=0) u_i(t) z^t,        U_0(z)=1/(1+z).
```

The causal solution has `U_i=q^i U_0`, where `q` is the unique series with
zero constant term satisfying the indicated quadratic equation.

### Rule 90

The recurrence is `u_i(t+1)=u_(i-1)(t)+u_(i+1)(t)`, so

```text
q=z(1+q^2).
```

Successive substitution in characteristic two gives

```text
q = sum_(m>=1) z^(2^m-1).
```

Therefore

```text
U_1 = q/(1+z),
C_1(t) = #{m>=1: 2^m-1<=t} mod 2
       = floor(log2(t+1)) mod 2.
```

Equivalently, with `c_t=C_1(t)`,

```text
c_0=0,
c_(2n+1)=1+c_n,
c_(2n)=1+c_(n-1)  (n>=1).
```

The column has alternating constant runs of unbounded lengths, while both
symbols occur infinitely often, and hence is not eventually periodic.

### Rule 150

Here

```text
(1+z)q=z(1+q^2).
```

Writing `C=U_1=q/(1+z)` and using
`(1+z)^2=1+z^2` gives

```text
C(z)=z/(1+z^2)+z C(z^2).
```

Thus

```text
c_(2n)=0,
c_(2n+1)=1+c_n,
```

and induction yields `c_t=v_2(t+1) mod 2`.  If this sequence had eventual
period `p`, choose `k` larger than `v_2(p)` and beyond the transient.  Then
`c_(2^k-1)=k mod 2`, whereas
`c_(2^k-1+p)=v_2(p) mod 2`.  Choosing the two parities of arbitrarily large
`k` contradicts periodicity.

## Rule 120: finite arbitrary-tail certificate

For a six-cell prefix encode

```text
P_t=(u_1(t),...,u_6(t)).
```

At each step allow `u_7(t)` to be an arbitrary bit.  This over-approximates
the actual half-line, so a result valid for every labelled path is an unbounded
proof.  Augment the 64 prefix states by the phase `t mod 5`, start from the
zero prefix at phase zero, and close under both possible tail bits.

The reachable graph has 26 phase-states and 52 labelled edges.  Written in
site order `u_1...u_6`, its phase sets are:

| Phase | Reachable prefixes |
|---:|---|
| 0 | `000000`, `000110`, `000001`, `000011`, `000111` |
| 1 | `100000`, `100100`, `100010`, `100001`, `100101`, `100011`, `100111` |
| 2 | `110000`, `110100`, `110010`, `110001`, `110101`, `110011` |
| 3 | `011000`, `011010`, `011001`, `011011` |
| 4 | `111100`, `111110`, `111101`, `111111` |

Every prefix in a phase begins with the corresponding bit of `01101`.
Closure under both tail labels proves `C_1=(01101)^infinity`.  The word is
primitive, so its minimal period is five.

Widths one through five each admit a spurious arbitrary-tail path with a wrong
first bit.  Hence six is the smallest width for **this robust arbitrary-tail
certificate**.  This minimality is about the proof template, not a claim that
no different narrower argument exists.

The complete graph is generated and checked by
`experiments/c1_periodicity.py::rule120_certificate`; the test fixes the node,
edge, and phase counts so the certificate cannot silently change.

## Rule 180: a finite local doubling identity

Let `B` be one boundary step on the finite occupied word from site zero to its
right edge; the word starts and ends in one and is padded by zero on the right.
Let

```text
phi(0)=01,  phi(1)=11,
```

so `phi(x)_2i=x_i` and `phi(x)_(2i+1)=1`.  On the language with no factor
`00`, direct substitution in

```text
f_180(a,b,c)=a+b(1+c)
```

gives the local intertwining identity

```text
B^2 phi(x) = phi B(x).
```

The only nontrivial even-site simplification is

```text
x_(i+1)+1 = x_i(1+x_(i+1)),
```

which holds because `x_i x_(i+1)` cannot be `00`.  The boundary cases use the
padded terminal zero and are the same two-bit substitutions.  Moreover both
`phi(x)` and `B phi(x)` contain no `00`; this supplies the simultaneous
induction needed for orbit words.

Writing `W_t=B^t(1)`, one obtains

```text
W_(2n+1)=phi(W_n).
```

Consequently the site-one column satisfies

```text
c_0=0,
c_(2n+1)=1,
c_(2n+2)=c_n.
```

Its zero set is therefore exactly `{2^k-2:k>=1}`.  The gaps between zeros are
unbounded while zeros occur infinitely often, so the column is not eventually
periodic.

The local language and intertwining cases are independently enumerated in the
test suite; the displayed algebra is the unbounded proof.

## Computational audit and scope

The closed forms were replayed against literal half-line evolution through
time 256 for all eight rules.  This is only an implementation audit.  The
unbounded statuses follow from the direct recurrences, formal-power-series
identities, finite Rule 120 graph, and Rule 180 morphism above.

This note classifies only `C_1`.  It does **not** yet prove the complete
box-by-box formulas for `M_1^F(ell,r)`.  The smallest remaining proof task is
to feed these columns into the left-reconstruction transducer and certify the
constant-one initial left fibres.  Rule 120 is the first nontrivial case: its
period-five `C_1` should produce a short period-five cycle of reconstructed
columns, but that cycle has not yet been entered in the claim register as a
proof.
