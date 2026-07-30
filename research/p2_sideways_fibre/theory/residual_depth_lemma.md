# Finite residual depth lemma

Fix one phase. For an even prefix \(w\) and \(d\ge0\), let
\(\rho_w^{(d)}\) map every continuation of \(d\) spatial pairs to the aligned
future output of \(d\) pairs.

`PROVED`: This map is well-defined by finite completion compatibility. Its
truth table has \(4^d\) entries and each entry is a \(2d\)-bit word.

`PROVED`: If \(\rho_u^{(d)}=\rho_v^{(d)}\) and \(d\ge1\), then for every input
pair \(Q\):

1. the output pair emitted by \(uQ\) equals that emitted by \(vQ\); and
2. \(\rho_{uQ}^{(d-1)}=\rho_{vQ}^{(d-1)}\).

Indeed, restrict the equal depth-\(d\) maps to continuations beginning with
\(Q\). Their first output pair is the emission on \(Q\), and deleting that
input/output pair leaves exactly the child depth-\((d-1)\) residual map.

`REFUTED`: Equality at depth \(d\) does not imply equality of child residuals
at the same depth \(d\). Exact counterexamples occur already at \(d=1\);
same-depth closure must not be assumed.

`PROVED`: Exact residual equality for all finite continuations is equivalent to
equality of \(\rho^{(d)}\) for every \(d\). The forward implication is
immediate. Conversely, any finite continuation has some pair depth \(d\), so
the corresponding depth-\(d\) equality gives its complete future output.

`UNKNOWN`: These statements do not imply that the exact residual quotient has
finite index.
