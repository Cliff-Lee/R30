# Final report: phase-paired sideways fibre

## Outcome

`UNKNOWN`: The campaign does not prove
\(M_2(\ell,r)<\infty\) for all \(\ell,r\).

`CONJECTURED`: The sharp reduced statement is:

> For each phase \(\varepsilon\) and each finite even right word \(w\), the
> completion \(\Phi^\varepsilon(w0^\infty)\) contains infinitely many ones.

`PROVED`: This statement is equivalent to all-box finite-support p=2 rigidity
after the constant branch is removed by the period-one theorem.

`SOURCE`: This report concludes in success category 4: a precise reduced
conjecture with exact bounded evidence, accompanied by several useful negative
results.

## New proved structure

`PROVED`: Compatible finite-cone maps define the infinite alternating
completion

\[
\Phi^\varepsilon:\{0,1\}^{\mathbb N}\to\{0,1\}^{\mathbb N}.
\]

Coordinate \(y_k\) depends on at most \(q_1,\ldots,q_k\). The final variable is
masked whenever \(\varepsilon\oplus(k\bmod2)=0\).

`PROVED`: The phase relation is

\[
F(C_\varepsilon(q))
=C_{1-\varepsilon}(R_\varepsilon(q)),
\]

so changing phase also evolves the right half.

`PROVED`: Depth-\(d\) residual equality determines one emitted pair and a child
class at depth \(d-1\). Exact residual equality is equality at every finite
depth.

`PROVED`: An eventually-zero right half has an eventually-zero alternating
completion exactly when it defines a nonzero finite-support configuration with
that alternating centre trace. Together with fixed-box finiteness and the p=1
theorem, this gives the exact reduction to the displayed conjecture.

## Exact computational findings

`OBSERVED`: The p=1 control recovers both proved fibres through depth 7 and the
exact asymmetric horizons for \(0\le\ell,r\le4\).

`OBSERVED`: Bounded residual counts at three prefix pairs are:

* phase 0: 4, 10, 19 classes at continuation depths 1, 2, 3;
* phase 1: 4, 12, 28 classes.

`OBSERVED`: Exhausting all prefixes through five pairs and 60 subsequent zero
pairs finds nonzero output in every tested case.

`OBSERVED`: For the empty right half through 262,144 output bits, the longest
`00` runs have length 8 in phase 0 and 9 in phase 1. The longest zero-bit runs
have lengths 17 and 19.

`PROVED`: No bounded observation in this report is used as an unbounded
theorem.

## Exact negative results

`REFUTED`: The last input pair is not a residual state.

`REFUTED`: The last output pair is not a residual state.

`REFUTED`: Their combination is not a residual state.

`REFUTED`: A bounded depth-\(d\) partition is not generally transition-closed
at the same depth.

`REFUTED`: A shallow residual cycle with `00` emission need not lift to an
exact residual cycle.

`REFUTED`: A universal bound of seven consecutive `00` output pairs is false,
even for the empty right half.

These failures point away from a tiny finite automaton and toward an unbounded
scale/frontier parameter, but that interpretation remains `CONJECTURED`.

## Remaining theorem gap

`UNKNOWN`: The exact residual information controlling repeated `00` input has
not been compressed into a finite quotient or an explicit parametric family.

`UNKNOWN`: It is not proved that record zero gaps are unbounded, nor that
nonzero outputs recur forever.

`UNKNOWN`: The exact minimal dependency radius for every output coordinate has
not been classified; only the general upper bound, one parity masking theorem,
and finite values through \(k=12\) are available.

`SOURCE`: The next proof-first attack should seek a recursively defined temporal-frontier
or scale parameter for the empty-right orbit first, then prove how a finite
nonzero prefix perturbs that parameter. Larger residual tables alone are not a
substitute for this invariant.

## Verification boundary

`PROVED`: The literal table, Boolean rule, inverse identity, finite cone,
bit-parallel cone, phase relation, and direct finite-support fibres are
cross-checked independently in the focused test suite.

`OBSERVED`: The focused campaign suite passes 26 tests. The inherited
repository suite passes 26 tests and skips two optional z3 modules because z3
is not installed in the shared virtual environment.

`SOURCE`: No manuscript, p=1 theorem source, prior report, or certified
SAT/DRAT artifact was modified.
