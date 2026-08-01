# Exact baseline problem definition

Status: `PROVED` reconstruction of the committed p=1 baseline at
`c34c5be72240554b0fdd16eec9bf283194cc6716`.

Primary source: `paper/final_pierre/main.tex`. The principal result is source
label `thm:asymmetric` (Theorem 6 in the compiled manuscript). The earlier
standalone symmetric proof is `research/p1_exact/theorem_p1_exact.tex`, source
label `thm:p1-exact`.

## Dynamics and orientation

A configuration is a bi-infinite binary sequence

\[
x\in\{0,1\}^{\mathbb Z},
\]

with coordinates increasing to the right. The global Rule 30 map is

\[
F(x)_i=x_{i-1}\mathbin\oplus(x_i\mathbin\lor x_{i+1}).
\]

Thus the neighbourhood variables are ordered `(left, centre, right)`. This is
the orientation used by the paper and all verification code. See
`paper/final_pierre/main.tex`, lines 116--121, equation `eq:rule30`.

The all-zero configuration is quiescent because the local output on `000` is
zero (line 122).

## Support and the asymmetric box

The support is

\[
\operatorname{supp}(x)=\{i\in\mathbb Z:x_i=1\}.
\]

For nonnegative integers \(\ell,r\), the paper defines

\[
\mathcal X_{\ell,r}
=\{x\in\{0,1\}^{\mathbb Z}:x\ne0,
\ \operatorname{supp}(x)\subseteq[-\ell,r]\}.
\]

See `paper/final_pierre/main.tex`, lines 123--132. Important consequences:

- `[-ell,r]` is an **enclosing interval**, not necessarily the actual support
  hull. Neither endpoint is required to be occupied.
- The zero configuration is excluded.
- `ell=0` and `r=0` are allowed.
- Every member of `X_{ell,r}` has zero initial data outside this fixed box.
- The observation site is fixed at coordinate zero. There is no requirement
  that the centre be occupied, that either support endpoint be occupied, or
  that a leftmost/rightmost occupied site be normalized to a fixed coordinate.

The paper separately uses the **actual support hull** `[a,b]` of a nonzero
configuration. For Rule 30 only, Lemma `lem:extremes` (source lines 153--166)
proves that the actual hull at time `t` is `[a-t,b+t]`. Hence the initial zero
tails do not remain stationary zero boundaries: both occupied extremes move
outward deterministically. The phrase “zero boundary” in the p=1 problem means
the two zero tails imposed on the **initial row** outside the enclosing box.

## Centre trace

The centre trace of `x` is the one-sided temporal sequence

\[
c_x(t)=F^t(x)_0,\qquad t\in\mathbb N_0.
\]

See `paper/final_pierre/main.tex`, lines 123--125. Time zero is included.

The paper studies a width-one trace at the fixed origin. It does not take a
maximum over observation sites, and it does not define the trace modulo a
spatial translation.

## Inclusive agreement horizon and the function M

For an integer `p >= 1`, the manuscript defines

\[
M_p(\ell,r)=\sup\left\{H\in\mathbb N_0:
\begin{array}{l}
\text{there is }x\in\mathcal X_{\ell,r}\text{ such that}\\
c_x(t)=c_x(t+p)\quad(0\le t\le H)
\end{array}\right\}.
\]

See `paper/final_pierre/main.tex`, lines 134--149, equation `eq:Mp`.

The indexing is inclusive:

- horizon `H` contains `H+1` displayed equalities, for `t=0,...,H`;
- when `p=1`, these equalities make the centre constant at the `H+2` times
  `0,...,H+1`;
- if `tau` is the first time with `c_x(tau) != c_x(tau+1)`, the horizon of
  that configuration is `tau-1`;
- in the p=1 proof, `T` denotes the last time in the constant trace prefix,
  so `T=H+1`.

The final manuscript does not state a convention for a supremum over an empty
set. This ambiguity is harmless for Rule 30 because its theorem supplies a
nonempty witness set in every box. The earlier authoritative symmetric fragment
`research/p1_exact/theorem_p1_exact.tex`, lines 27--37, explicitly uses
`sup(empty)=-1` and `+infinity` for an unbounded set. Any family extension must
state its own convention rather than silently attributing the older convention
to the final asymmetric paper.

The older notation `M(1,W)` is only the symmetric predecessor. In the final
manuscript the primary function is `M_p(ell,r)`, and the symmetric result is a
corollary obtained by setting `ell=r=W`.

## Exact period one versus eventual period one

For `p=1`, satisfaction of the defining equalities for every `H` means that the
centre trace is constant from time zero. More generally, an **eventually
constant** (eventually period-one) centre trace means that there is a time
`T >= 0` such that

\[
c_x(t+1)=c_x(t)\quad\text{for every }t\ge T.
\]

The final manuscript does not introduce a named “preperiod” variable or define
a minimal preperiod. Its proof of Proposition `prop:eventual` (source lines
173--197) uses a time `T` after which periodicity holds and shifts the orbit to
`y=F^T(x)`. In standard terminology, the least such `T` would be the preperiod.
This distinction is essential:

- `M_1(ell,r)` measures agreement **from time zero**, not after an arbitrary
  preperiod.
- For Rule 30, Lemma `lem:extremes` ensures `F^T(x)` is still nonzero and
  finitely supported. It therefore belongs to some later box
  `X_{ell',r'}`. Finiteness of `M_1` for every box then excludes eventually
  constant traces from every nonzero finite-support initial configuration.
- That time-shift argument is not automatically valid for another rule if a
  nonzero finite configuration can evolve to zero, because the paper excludes
  the zero configuration from every `X_{ell,r}`. This is a family-classification
  issue, not part of the Rule 30 theorem.

## Population covered by the theorem

The theorem covers **all nonzero configurations contained in the stated
asymmetric box**, not a normalized subclass. In particular it includes rows
whose actual support is strictly smaller than the box, rows supported only to
one side of the centre, and rows with centre value zero. It excludes only the
identically zero row.

Because every nonzero finite-support binary configuration lies in some
`X_{ell,r}`, the collection of all boxes covers all nonzero finite-support
configurations. A theorem for one fixed box is nevertheless a quantitative
statement about that particular anchored enclosing interval.

## Exact Rule 30 theorem already proved

Theorem `thm:asymmetric` states that for every `ell,r >= 0`,

\[
M_1(\ell,r)=
\begin{cases}
\ell,&r=0\text{ and }\ell\text{ is even},\\
\ell-1,&r=0\text{ and }\ell\text{ is odd},\\
\max\{\ell,r-2\},&r\ge1.
\end{cases}
\]

See `paper/final_pierre/main.tex`, lines 306--370. Corollary
`cor:symmetric` (lines 424--431) gives

\[
M_1(W,W)=W.
\]

The associated extremizer theorem is source label `thm:count`, lines 372--422.
It counts all extremizers and describes two disjoint fibres:

- a constant-one trace forces the alternating negative initial row, with
  positive data free when that branch is extremal;
- a constant-zero trace is classified by the first positive occupied site.

The proof mechanism is:

1. left permutivity gives the inverse equation
   \(u_{t,j-1}=u_{t+1,j}\oplus(u_{t,j}\lor u_{t,j+1})\)
   (`eq:left-inverse`, lines 201--233);
2. Proposition `prop:fibres` gives exact reconstructed left triangles for the
   two possible constant centre values (lines 235--304);
3. the initial left zero boundary forces a contradiction at the first
   reconstructed one beyond `-ell`, producing the upper bound;
4. explicit truncated reconstructed rows attain each branch of the bound.

The decisive Rule-30-specific identity in the zero-trace fibre is

\[
A_n(q')=A_{n+1}(q),
\]

where `A_n` is prefix OR. The manuscript itself identifies this literal
Boolean identity, rather than left permutivity alone, as the special ingredient
(`paper/final_pierre/main.tex`, lines 758--762).

## Proof and verification cross-check

The exact theorem was checked against all of the following before family work
began:

- the full proof in `paper/final_pierre/main.tex`, especially labels
  `lem:reconstruction`, `prop:fibres`, and `thm:asymmetric`;
- the longer standalone proof
  `research/p1_exact/theorem_p1_exact.tex`, which derives both parity branches
  of the zero-trace recurrence explicitly;
- `research/p1_exact/p1_tools.py` and
  `research/p1_exact/check_lemmas.py`;
- the independent literal simulator
  `research/paper_final_pierre/verify_asymmetric_period_one.py`;
- `tests/test_p1_exact_research.py` and
  `research/paper_final_pierre/tests/test_final_manuscript_claims.py`;
- the committed proof and notation audits in
  `research/paper_final_pierre/reports/`.

Fresh audit results on 2026-08-01:

- independent asymmetric replay: 36 boxes and 7,902 nonzero rows for
  `0 <= ell,r <= 5`, verifying both the maximum and extremizer count;
- Boolean/reconstruction checker: truth table; prefix and reconstruction
  lemmas through length 10; exhaustive symmetric widths `0..10`; construction
  widths `0..256`;
- focused tests: 8 passed.

These finite checks audit the implementation and indexing. The unbounded
formula is `PROVED` by the human-readable reconstruction argument and does not
depend on the bounded enumeration.
