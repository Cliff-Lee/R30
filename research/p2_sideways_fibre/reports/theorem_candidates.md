# Theorem candidates

## Candidate 1: inverse-limit completion

**Statement.** For each phase \(\varepsilon\), the compatible finite maps
\(\Phi_n^\varepsilon\) define a unique infinite completion map

\[
\Phi^\varepsilon:\{0,1\}^{\mathbb N}\to\{0,1\}^{\mathbb N},
\]

and coordinate \(y_k\) depends only on \(q_1,\ldots,q_k\).

**Status:** `PROVED`.

**Evidence and proof:** Finite-cone uniqueness under restriction; see
`theory/alternating_completion_map.md`. Exhaustive extension tests cover prefix
lengths through six with extensions through three.

**Smallest known failure:** none.

**Missing step:** none for this statement. Exact closed formulas for all
minimal coordinate radii remain `UNKNOWN`.

**Implication for \(M_2\):** This statement defines the correct object but does
not alone imply finite \(M_2(\ell,r)\).

## Candidate 2: finite-support completion equivalence

**Statement.** All values \(M_2(\ell,r)\) are finite if and only if, for both
phases, no eventually-zero \(q\) has an eventually-zero
\(\Phi^\varepsilon(q)\).

**Status:** `PROVED`.

**Evidence and proof:** Fixed-box finiteness, the constant/alternating binary
split, the period-one theorem, and finite-cone extension; see
`theory/finite_support_equivalence.md`.

**Smallest known failure:** none.

**Missing step:** none for the equivalence. Either equivalent assertion itself
is still `UNKNOWN`.

**Implication for \(M_2\):** This is an exact reduction, not a solution.

## Candidate 3: sharp zero-tail recurrence theorem

**Statement.** For every phase and every finite even word \(w\), the output

\[
\Phi^\varepsilon(w0^\infty)
\]

contains infinitely many ones.

**Status:** `CONJECTURED`.

**Computational evidence:** `OBSERVED` for all prefixes through five pairs and
the next 60 zero pairs. The empty prefix was checked through 262,144 output
bits in both phases. Two prior long finite zero-run examples were independently
recovered.

**Smallest tests passed:** both empty prefixes; all four one-pair prefixes in
both phases.

**Smallest known failure:** none. Long finite zero runs are not failures.

**Missing proof step:** identify exact residual information under repeated
`00` and prove that it cannot enter an all-zero-output tail.

**Implication for \(M_2\):** `PROVED` by Candidate 2: this theorem would imply
\(M_2(\ell,r)<\infty\) for every box.

## Candidate 4: finite zero-tail quotient

**Statement.** There is a finite exact quotient of even prefixes sufficient for
all repeated-`00` outputs, and its reachable `00` transition graph has no cycle
whose every emission is `00`.

**Status:** `UNKNOWN`.

**Computational evidence:** Bounded residual partitions and representative
orbits are `OBSERVED`. They do not stabilize in the tested prefix/depth grid.

**Smallest known obstruction:** `REFUTED` for quotients using only the last
input pair, last output pair, or both. Depth-one apparent zero cycles also fail
to lift. Conditionally on a sound quotient with no zero cycle, the observed
nine-pair zero run requires at least ten reachable states.

**Missing proof step:** an exact finite invariant and closure proof. Same-depth
bounded residual closure cannot be assumed.

**Implication for \(M_2\):** If the quotient and cycle statement were proved,
Candidate 3 and hence all-box p=2 rigidity would follow.

## Candidate 5: parametric zero-tail state

**Statement.** Every finite prefix has an exact zero-tail state of the form
\((\tau,n)\), or another explicit finite-type/unbounded-parameter family, such
that repeated `00` updates the parameter by a proved rule and forces nonzero
emissions infinitely often.

**Status:** `CONJECTURED`.

**Computational evidence:** `OBSERVED` record zero-run lengths increase for the
empty prefix, refuting the small plateau at seven. This is compatible with an
unbounded scale parameter.

**Smallest known failure:** no proposed parameterization is precise enough to
test. This candidate is a route, not yet a theorem statement with a complete
state definition.

**Missing proof step:** discover the parameter and prove exact transition and
output formulas. The irregular dependency-radius drops and MTBDD growth do not
yet identify it.

**Implication for \(M_2\):** A recurrence theorem with forced nonzero outputs
would imply Candidate 3.

## Candidate 6: exact full paired residual transducer

**Statement.** The semantic residual equivalence over all four input pairs has
finite index.

**Status:** `UNKNOWN`.

**Computational evidence:** `OBSERVED` bounded counts through three prefix
pairs and depth three are

* phase 0 at prefix length three: 4, 10, 19 classes for depths 1, 2, 3;
* phase 1 at prefix length three: 4, 12, 28 classes.

**Smallest known failure:** no finite-index claim has been refuted. However,
bounded stabilization is absent in these records and cannot serve as proof.

**Missing proof step:** a complete finite invariant, all-input closure, and
analytic identification with semantic residual equality.

**Implication for \(M_2\):** Finite index alone is insufficient; the exact
`00` subgraph would still need cycle analysis.

## Refuted auxiliary claims

`REFUTED`: A state consisting of the last input pair determines the future
residual.

`REFUTED`: A state consisting of the last emitted output pair determines the
future residual.

`REFUTED`: Their combination determines the future residual.

`REFUTED`: Equality of depth-\(d\) signatures is automatically closed under a
child transition at the same depth.

`REFUTED`: Every zero-input output run has at most seven consecutive `00`
pairs.

Exact distinguishing prefixes and continuations are stored under
`counterexamples/`.
