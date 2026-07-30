# Finite-support equivalence for the alternating completion map

## Fixed-box compactness

`PROVED`: For fixed \(\ell,r\), \(M_2(\ell,r)<\infty\) if and only if no
nonzero configuration supported in \([-\ell,r]\) has a centre trace satisfying

\[
c_x(t+2)=c_x(t)\qquad(t\ge0).
\]

There are only \(2^{\ell+r+1}-1\) admissible nonzero configurations. If one
has exact period dividing two from time zero, it witnesses every finite
horizon. Conversely, if horizons are unbounded, the nested nonempty sets of
configurations satisfying the equalities through horizon \(H\) have nonempty
intersection because the ambient set is finite. A configuration in the
intersection satisfies every equality.

## Binary period-two split

`PROVED`: A binary sequence satisfying \(b_{t+2}=b_t\) for every \(t\) is
either constant or genuinely alternating. This is the exhaustive split
according to whether \(b_0=b_1\).

`PROVED`: The constant branch cannot occur for a nonzero finite-support Rule 30
configuration. Such a configuration lies in some finite support box. A
constant centre trace would satisfy the period-one centre equalities at every
horizon, contradicting the proved finite value \(M_1(\ell,r)\).

## Alternating completion equivalence

Fix \(\varepsilon\in\{0,1\}\). Let \(q=(q_1,q_2,\ldots)\) be the positive
initial half, and let \(\Phi^\varepsilon(q)=(y_1,y_2,\ldots)\) be the proved
inverse-limit completion.

`PROVED`: The following are equivalent.

1. There is a finite-support configuration with centre trace
   \(b_t=\varepsilon\oplus(t\bmod2)\).
2. There is an eventually-zero \(q\) for which
   \(\Phi^\varepsilon(q)\) is eventually zero.

For `1 => 2`, take \(q_j=x_j\) for \(j\ge1\). Finite support makes \(q\)
eventually zero. Every finite prefix of the negative initial row is the unique
finite-cone reconstruction from the same centre and right data, so inverse-limit
uniqueness gives \(x_{-k}=\Phi^\varepsilon(q)_k\); this sequence is eventually
zero as well.

For `2 => 1`, define a bi-infinite initial row by

\[
x_0=\varepsilon,\qquad x_j=q_j\ (j\ge1),\qquad
x_{-k}=\Phi^\varepsilon(q)_k\ (k\ge1).
\]

Both tails are eventually zero, so \(x\) has finite support. It is nonzero:
if \(\varepsilon=1\), the centre is occupied; if \(\varepsilon=0\), the
prescribed next centre value is one, which the zero configuration cannot
produce. For every finite \(T\), the initial interval \([-T,T]\) is the
finite-cone completion with centre \(b_0,\ldots,b_T\). The extension clause of
the reconstruction lemma gives \(F^t(x)_0=b_t\) for \(0\le t\le T\).
As \(T\) is arbitrary, the centre trace is alternating for all time.

## Exact reduced target

`PROVED`: The following statements are equivalent.

1. \(M_2(\ell,r)<\infty\) for every \(\ell,r\ge0\).
2. For both phases \(\varepsilon\), no eventually-zero right half \(q\) has an
   eventually-zero completion \(\Phi^\varepsilon(q)\).

The implication `1 => 2` follows from the finite-support configuration
constructed above. For `2 => 1`, an exact period-two finite-support
configuration in any fixed box would be constant or alternating. The constant
case is excluded by the period-one theorem and the alternating case by `2`;
fixed-box compactness then gives finite \(M_2(\ell,r)\).

`UNKNOWN`: The equivalent statements themselves remain unproved.
