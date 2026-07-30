# Period-one recovery control

`SOURCE`: The exact asymmetric period-one theorem in
`paper/final_pierre/main.tex`, Theorem “Exact asymmetric period-one horizon,”
states

\[
M_1(\ell,r)=
\begin{cases}
\ell,&r=0\text{ and }\ell\text{ even},\\
\ell-1,&r=0\text{ and }\ell\text{ odd},\\
\max\{\ell,r-2\},&r\ge1.
\end{cases}
\]

`PROVED`: The finite-cone reconstruction lemma and its period-one fibre
corollaries give the following exact initial-left values \(y_k=x_{-k}\).

For constant centre one,

\[
y_k=\mathbf 1_{\{k\text{ even}\}}.
\]

For constant centre zero and right word \(q_1,q_2,\ldots\),

\[
y_k=
\begin{cases}
\bigvee_{i=1}^k q_i,&k\text{ odd},\\
q_k\land\bigwedge_{i=1}^{k-1}\neg q_i,&k\text{ even}.
\end{cases}
\]

`OBSERVED`: The independent kernel exhaustively matches these formulas for
all right words through depth 7.

`OBSERVED`: Literal finite-support evolution independently matches the exact
asymmetric horizon formula for every \(0\le\ell,r\le4\). This is a bounded
regression control, not a new proof of the source theorem.

`UNKNOWN`: No period-two conclusion follows from this control alone.
