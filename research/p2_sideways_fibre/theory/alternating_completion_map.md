# Alternating completion map

## Finite construction and compatibility

`PROVED`: Fix \(\varepsilon\in\{0,1\}\) and
\(b_t=\varepsilon\oplus(t\bmod2)\). For every \(n\ge0\), the finite-cone
reconstruction lemma defines

\[
\Phi^\varepsilon_n:\{0,1\}^n\longrightarrow\{0,1\}^n
\]

by prescribing centre times \(0,\ldots,n\), initial sites
\(x_0=b_0,x_1=q_1,\ldots,x_n=q_n\), and setting

\[
\Phi^\varepsilon_n(q_1,\ldots,q_n)
=(x_{-1},\ldots,x_{-n}).
\]

`PROVED`: These maps are compatible under restriction. If \(N\ge n\) and
\(q'\in\{0,1\}^N\) extends \(q\in\{0,1\}^n\), the restriction of the
\(\Delta_N\) reconstruction to \(\Delta_n\) has the same centre word and the
same nonnegative initial row as the unique \(\Delta_n\) reconstruction.
Uniqueness gives

\[
\Phi^\varepsilon_N(q')_{1\ldots n}
=\Phi^\varepsilon_n(q).
\]

## Infinite inverse limit

`PROVED`: For \(q\in\{0,1\}^{\mathbb N}\), define

\[
\Phi^\varepsilon(q)_k
=\Phi^\varepsilon_k(q_1,\ldots,q_k)_k.
\]

Compatibility makes every finite prefix of this sequence equal to the
corresponding finite completion. Hence this formula defines a unique map

\[
\Phi^\varepsilon:\{0,1\}^{\mathbb N}
\longrightarrow\{0,1\}^{\mathbb N}.
\]

`PROVED`: The coordinate \(y_k=\Phi^\varepsilon(q)_k\) depends only on
\(q_1,\ldots,q_k\). Thus its dependency radius is at most \(k\).

`PROVED`: If \(b_{k-1}=1\), then \(y_k\) is independent of \(q_k\). In the
last update leading to the prescribed centre value \(b_k\), the centre input
is \(b_{k-1}=1\), so

\[
f(l,1,r)=l\oplus1
\]

is independent of its right input. The only forward path from the extreme
initial site \(q_k\) to the centre at time \(k\) enters that final update as
the right input. Changing \(q_k\) cannot change the required extreme-left
input \(y_k\). Consequently the radius is at most \(k-1\) when
\(\varepsilon\oplus(k\bmod2)=0\), equivalently when \(b_k=0\).

`UNKNOWN`: A closed unbounded formula for the exact minimal radius in every
remaining coordinate has not yet been proved. Exact finite values are recorded
in `reports/alternating_prefix_formulas.md` and are not promoted to a general
pattern.

## Exact phase relation

Let \(C_\varepsilon(q)\) be the bi-infinite configuration with centre
\(\varepsilon\), positive half \(q\), and negative half
\(\Phi^\varepsilon(q)\). Define the one-sided boundary evolution

\[
R_\varepsilon(q)_1=f(\varepsilon,q_1,q_2),\qquad
R_\varepsilon(q)_j=f(q_{j-1},q_j,q_{j+1})\quad(j\ge2).
\]

`PROVED`: Finite-cone compatibility gives an alternating centre trace at every
finite time, hence \(C_\varepsilon(q)\) has the prescribed alternating trace
for all nonnegative times. Its image has phase \(1-\varepsilon\) and positive
half \(R_\varepsilon(q)\). Uniqueness of the completion gives

\[
F(C_\varepsilon(q))=C_{1-\varepsilon}(R_\varepsilon(q)).
\]

This is the exact relationship between phases. It is not a harmless time shift
at fixed right input: the right half is transformed by \(R_\varepsilon\).
