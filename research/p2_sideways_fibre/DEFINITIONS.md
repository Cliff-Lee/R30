# Definitions

All definitions below are local to this campaign unless marked `PROVED` from
the source audit.

## Coordinates and Rule 30

`PROVED`: Spatial indices increase to the right. For a configuration
`x : Z -> {0,1}`,

\[
F(x)_j=x_{j-1}\oplus(x_j\lor x_{j+1}).
\]

The left-side initial word is written

\[
y_k=x_{-k},\qquad k\ge1.
\]

## Finite cone

For inclusive time depth `T`,

\[
\Delta_T=\{(t,j):0\le t\le T, |j|\le T-t\}.
\]

`PROVED`: A centre word `b_0,...,b_T` and right initial word
`r_0,...,r_T`, with `r_0=b_0`, uniquely determine the Rule 30 patch on
`Delta_T` by forward computation on the right and the left inverse on the
left. This is the finite-cone reconstruction lemma from the source audit.

## Alternating phases

For `epsilon in {0,1}`, define

\[
b_t^\epsilon=\epsilon\oplus(t\bmod2).
\]

Thus epsilon `0` is `0101...` and epsilon `1` is `1010...`. The phases are
kept separate unless an exact finite-time relationship is proved.

## Finite completion map

For a right prefix `q_1,...,q_n`, choose a centre word long enough to contain
the required reconstruction cone. Compute the right boundary column and use
the left inverse. The resulting first `n` left bits, if defined by the chosen
cone, are denoted

\[
\Phi^\epsilon_n(q_1\cdots q_n).
\]

The exact required prefix length is an experimental/theoretical quantity to
be recorded per output bit; it is not assumed here.

## Infinite completion map

`CONJECTURED`: If the finite maps are compatible under restriction and every
output coordinate has finite dependency, their inverse-limit value defines

\[
\Phi^\epsilon:\{0,1\}^{\mathbb N}\to\{0,1\}^{\mathbb N}.
\]

Until the compatibility and dependency proof is supplied, this notation is
only a target construction, not an assumed object.

## Paired input and output

For an even right prefix, set

\[
Q_m=(q_{2m-1},q_{2m})\in\{00,01,10,11\}.
\]

The corresponding left output pair is

\[
Y_m=(y_{2m-1},y_{2m})\in\{00,01,10,11\}.
\]

The first bit in each pair is closer to the centre. A macrostep appends two
right cells, extends the staircase cone by two spatial layers, advances the
alternating centre data through one complete two-time phase cycle, and emits
the next two left bits.

## Residual equivalence

For a finite even right word `w`, its exact residual transformation maps every
finite continuation `z` to the forced future left output produced by the
concatenation `wz`, with the output length matching the continuation length.

Two prefixes `u,v` are exactly equivalent when

\[
u\sim v\iff \rho_u(z)=\rho_v(z)
\quad\text{for every finite continuation }z.
\]

The residual class `[u]` is semantic. `UNKNOWN`: finite index is not assumed.

## Depth-d residual signature

For continuation depth `d`, the bounded signature is the exact truth table

\[
\rho^{(d)}_w:\{0,1\}^{2d}\to\{0,1\}^{2d},
\]

mapping each `d`-pair continuation to its next `d` forced output pairs. Two
prefixes with the same signature are only `OBSERVED` equivalent through depth
`d`; equality at every tested depth is not exact residual equality.

## Zero-tail state

A zero-tail state is any exact residual datum sufficient to determine the
future output under the fixed input `00,00,00,...`. A finite zero-tail quotient
is a proven or explicitly bounded representation of these data under repeated
`00`. `UNKNOWN`: no such quotient theorem has yet been proved.

## Exact versus bounded equality

* `PROVED`: an algebraic identity or induction valid for all finite inputs in
  its stated domain.
* `OBSERVED`: an exact computation over a stated finite domain.
* `REFUTED`: an exact counterexample to a proposed claim.
* `CONJECTURED`: a proposed unbounded statement supported by evidence but
  lacking proof.
* `UNKNOWN`: no reliable classification yet.

Every report must state the domain, phase, prefix length, continuation depth,
and horizon for bounded data.
