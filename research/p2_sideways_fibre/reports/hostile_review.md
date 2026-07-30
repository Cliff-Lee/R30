# Hostile review

## Scope and protected artifacts

`PROVED`: The branch diff from base
`c34c5be72240554b0fdd16eec9bf283194cc6716` contains only paths under
`research/p2_sideways_fibre/`. No period-one theorem file, manuscript source,
prior campaign report, CNF, DRAT proof, or certificate manifest was modified.

`PROVED`: The primary code and reports define state from sideways completion
prefixes and residual maps. Product/defect code is explicitly secondary and is
not used in any theorem.

## Rule and orientation audit

`PROVED`: Coordinates increase to the right, \(y_k=x_{-k}\), and pair order is
near-to-far:

\[
Q_m=(q_{2m-1},q_{2m}),\qquad
Y_m=(y_{2m-1},y_{2m}).
\]

`PROVED`: The literal table and Boolean formula agree on all eight
neighbourhoods. The inverse identity is checked on all eight rows.

`PROVED`: Literal finite-support evolution uses the table; sideways
reconstruction uses the Boolean formula. Their complete cone patches agree
exhaustively through depth 4, so the primary validation is not a
same-function self-comparison.

## Cone endpoints and horizon audit

`PROVED`: Reconstructing \(n\) initial left cells requires centre times
\(0,\ldots,n\) and right initial sites \(0,\ldots,n\). The centre sequence has
length \(n+1\), while the positive input \(q_1,\ldots,q_n\) has length \(n\).

`PROVED`: The finite cone includes its terminal row. Internal local equations
number \(n^2\), and the implementation asserts this count.

`PROVED`: An inclusive p=2 horizon \(H\) imposes equalities for
\(t=0,\ldots,H\), involving centre values through time \(H+2\). The fixed-box
equivalence does not subtract one or identify \(H\) with a trace length.

## Phase audit

`PROVED`: Phase 0 means \(0101\ldots\) from time zero and phase 1 means
\(1010\ldots\). Both are tested separately.

`PROVED`: The exact phase relationship transforms the right half:

\[
F(C_\varepsilon(q))
=C_{1-\varepsilon}(R_\varepsilon(q)).
\]

It is not treated as a time shift at fixed \(q\). Exhaustive finite-prefix
tests include the transformed positive and negative halves.

`PROVED`: The constant centre branch is excluded only by the source p=1
theorem. It is not mixed into the alternating residual data.

## Finite versus infinite completion

`PROVED`: Infinite \(\Phi^\varepsilon\) is defined only after proving finite
restriction compatibility. For every \(k\), \(y_k\) uses at most
\(q_1,\ldots,q_k\).

`PROVED`: The final-update masking proof gives independence from \(q_k\) when
\(\varepsilon\oplus(k\bmod2)=0\).

`UNKNOWN`: The campaign did not determine a closed exact minimal dependency
radius for every \(k\). The table through \(k=12\) is bounded evidence. This is
an explicit incomplete requirement, not silently promoted.

## Residual-state audit

`PROVED`: Exact residual equality quantifies over all finite continuations.
Equality of every finite-depth signature is equivalent to exact equality.

`PROVED`: A depth-\(d\) class determines the emission and child class only at
depth \(d-1\).

`REFUTED`: Same-depth transition closure fails. The data contain shortest
distinguishing continuations, so no graph in the report treats a bounded
partition as an exact transducer.

`PROVED`: The decision structure is identified as an ordered multi-terminal
BDD with output-word terminals. Node counts are tied to the recorded variable
order; no claim of order-minimal BDD size is made.

`UNKNOWN`: The exact residual quotient may be finite or infinite.

## Zero-input audit

`REFUTED`: Apparent all-`00` cycles in depth-one quotients do not lift: literal
completion escapes them with nonzero output.

`REFUTED`: The small-sweep plateau at seven consecutive `00` pairs is false.
The empty-right long probe contains runs of length eight and nine.

`OBSERVED`: Long probes remain finite. Neither increasing record gaps nor the
absence of a 16-pair terminal zero window proves infinite recurrence.

`UNKNOWN`: No exact finite quotient, counter state, substitution, or
well-founded zero-tail parameter was found.

## Finite-support implication audit

`PROVED`: For a fixed finite box, unbounded horizons are equivalent to one
configuration satisfying every p=2 equality; this uses finiteness/nested sets,
not compactness of the full shift.

`PROVED`: A binary exact period-two trace is constant or genuinely
alternating. The p=1 theorem excludes the first. Completion equivalence handles
the second.

`PROVED`: If every eventually-zero \(q\) has a non-eventually-zero completion
in both phases, then \(M_2(\ell,r)<\infty\) for every box.

`UNKNOWN`: The antecedent is not proved. The p=2 target and single-seed
non-eventual-periodicity are not claimed.

## Reproducibility audit

`PROVED`: All research logic is in importable scripts; no theorem depends on a
notebook. Focused tests cover truth tables, inverse reconstruction, p=1
regression, prefix compatibility, phase relation, brute-force fibre equality,
paired outputs, residual signatures, zero-input artifacts, and product
realizability.

`OBSERVED`: The focused campaign suite passes 26 tests. The inherited
repository suite passes 26 tests with `PYTHONPATH=src`; two optional z3 suites
are skipped because z3 is unavailable in the shared virtual environment.

`SOURCE`: Generated JSON snapshots include runtime and peak-memory fields, so
their full-file SHA-256 identifies the archived run but is not expected to be
byte-identical after regeneration. Mathematical truth tables, counts, witnesses,
and distinguishing continuations are deterministic.

## Hostile conclusion

`PROVED`: The new analytic content is the inverse-limit completion theorem,
the residual depth-drop lemma, and the exact finite-support equivalence.

`REFUTED`: Naive last-pair states, same-depth bounded closure, shallow zero
cycles, and a seven-pair universal gap bound cannot support a proof.

`UNKNOWN`: The decisive infinite zero-tail recurrence statement remains open.
