# Evidence status and claim discipline

The repository separates three kinds of output.

## Finite evidence

A verified SAT model proves only that one finite-support configuration agrees
with its `p`-shift through the requested finite `H`. Its observed first later
disagreement, frontier motifs, extension to `2H`, and graph transitions are
finite empirical facts about that model. A cycle in the motif graph is a cycle
of radius-limited observed labels; it does not establish that an infinite or
even full finite product configuration can repeat.

## Bounded conclusions

An UNSAT answer for `(p,W,H)` means the encoded finite proposition has no model:
no nonzero configuration supported in `[-W,W]` has all requested equalities.
The source and tests make the reduction auditable, but a solver's bare UNSAT
message is not by itself an independently machine-checked theorem.

For a machine-checkable bounded theorem, retain the exact DIMACS file and ask a
proof-producing SAT solver for a DRAT/LRAT-style certificate, then validate that
certificate with an independent checker. Record the solver/checker versions,
hashes, commands, exit statuses, and certificate hash. Z3 statistics or an
SMT-LIB dump aid reproduction but are not a proof certificate.

The CaDiCaL adapter's `--proof PATH` option retains the solver proof and marks
`proof_checked: false` in JSON. That flag must not be changed merely because the
solver exited successfully; only an independent certificate-checking step can
justify a checked bounded-theorem claim.

SAT models have a different validation route: a model is a short witness, and
this project checks it with two independent simulators. The exhaustive small
CNF tests additionally compare the entire truth set of the encoding with the
reference dynamics.

## Unbounded theorem

No finite list of `(p,W,H)` decisions proves the conjecture for arbitrary
`p`, arbitrary finite support, and unbounded time. The Lean file currently
formalizes definitions and elementary identities only. It deliberately has no
theorem whose type asserts `timeShiftSeparation`.
