# \(p=2\) stage summary

## Mathematical status

- **PROVED:** the left-column reconstruction identities and finite
  reconstruction lemma.
- **PROVED:** the exact nonlinear defect evolution equations and their
  centre-phase specializations.
- **PROVED:** the globally period-two four-symbol quotient contains no
  alternating column on a bi-infinite spatial path.
- **REFUTED:** on unrestricted spacetime diagrams, a period-two centre does
  not force the neighboring column eventually period two; the checked
  seven-site ring example has a period-four orbit.
- **CONJECTURED:** a useful lift must combine left-tail information with
  reconstruction or right-extendability.  No infinite-tail lifting lemma is
  proved.

## Ubuntu continuation audit

The continuation began from clean branch `research/p_block_lifting` at
commit `60df6d9aa06e366c9dccc6f94bc0f2ce9200c96d`.  The unchanged test suite
passed (`10 passed`).  The machine has 28 CPU threads, 62 GiB RAM, CaDiCaL
3.0.0, and `drat-trim`; no second SAT solver or Python SAT/BDD package was
found.

The pre-existing depth-20 certificates for both phases independently verify
with `drat-trim`.

## Improved encoding

**PROVED.** Six prime implicates encode a Rule 30 transition exactly, versus
eight forbidden-row clauses previously.  At \(T=200\), the variable count
remains 40,401 and the base transition-clause count falls from 320,000 to
240,000.  Exhaustive small-cone tests compare both encodings with literal
simulation.

Every SAT result retained below was reproduced to a complete model, checked
against every clause, and replayed from its initial row through all 200 Rule
30 steps.

## Depth-200 entry-distance sweep

For entry \(e\), the fixed zero interval is \([-200,-e]\).  Thus smaller
\(e\) means a stronger constraint.

| Phase | \(e\) | Result | Evidence |
|---|---:|---|---|
| `01` | 50 | **PROVED bounded UNSAT** | CNF + DRAT; `drat-trim: s VERIFIED` |
| `01` | 75, 100, 125, 150, 175, 190 | **UNKNOWN** | 10-second caps; 100 also UNKNOWN at 90 seconds |
| `01` | 200 | **OBSERVED bounded SAT** | saved model; clause check + literal replay |
| `10` | 50 | **PROVED bounded UNSAT** | CNF + DRAT; `drat-trim: s VERIFIED` |
| `10` | 75 | not retained | overloaded exploratory run; no classification |
| `10` | 100, 125, 150, 175, 190 | **UNKNOWN** | 10-second caps |
| `10` | 200 | **OBSERVED bounded SAT** | saved model; clause check + literal replay |

Monotonicity proves only that the minimum SAT entry at depth 200 lies in
\([51,200]\) for each phase.  UNKNOWN points do not narrow this interval.

## Lower-depth boundary pattern

**OBSERVED exact finite classifications.**

| \(T\) | `01` minimum SAT \(e\) | `10` minimum SAT \(e\) |
|---:|---:|---:|
| 20 | 16 | 16 |
| 40 | 35 | 33 |
| 60 | 52 | 52 |
| 80 | 71 | 67 |

The boundary is clearer when expressed as the longest fixed far-left zero
interval admitted at that horizon: \(T-e+1\).  The observed lengths are
`01`: 5, 6, 9, 10 and `10`: 5, 8, 9, 14.  The data are irregular and
phase-sensitive; no linear law is claimed.

## Strongest next frontier

The quadratic cone encoding is difficult because a remote initial unit
constraint couples through a long nonlinear dependency cone.  Left
permutivity offers a smaller mathematical target: reconstruct
\(x_{-1}^0,\ldots,x_{-T}^0\) from the alternating centre and its right
temporal column, then characterize which right temporal columns extend to a
legal right half-cone.

**CONJECTURED.** A useful provable lemma may be a finite-memory restriction
on zero runs in that reconstructed initial word under right-extendability.
Such a lemma would directly explain the measured entry boundary.  It would
still require a uniform-in-\(T\) argument before saying anything about an
infinite eventually-zero tail.

## Proof-first structural continuation

### Completion map

**PROVED (infinite horizon).** Every prescribed centre trace and every
initial right half have a unique completion to a bi-infinite Rule 30
spacetime.  Evolve the right half with the centre as boundary, then use the
left-permutive inverse column by column.

Thus right-half existence is automatic when the input is parameterized by
the initial right half.  The structural object is the deterministic map

\[
\Phi_c:(x_i^0)_{i\ge1}\mapsto(x_{-j}^0)_{j\ge1}.
\]

This is a conceptual reduction, not yet a finite-state reduction.

### Exact reconstruction structure

**PROVED.**

- Phase `01` reconstruction erases all odd samples of the \(+1\) temporal
  trace and depends only on \(a_k=x_1^{2k}\).
- Phase `10` erases all even samples and depends only on
  \(b_k=x_1^{2k+1}\).
- The maps from \(a_0,\ldots,a_M\) to odd left distances, and from
  \(b_0,\ldots,b_M\) to even left distances, are triangular Boolean
  bijections.
- Extension of centre/right temporal data through just one additional
  spatial column is exactly the golden-mean constraint `11` forbidden on
  the active samples.

The proofs are symbolic.  Exhaustive assignment, recurrence, and literal
simulator tests provide independent audits.

### Adversarial zero-run result

**PROVED.** Any universal maximum zero-run length in the image of
\(\Phi_c\), if it exists, is at least 17.

A genuine phase-`10` infinite-line completion whose initial right support is

\[
\{16,28,42,43,56,79,80\}
\]

contains the flanked left factor \(1\,0^{17}\,1\) at distances
803 through 821.  A phase-`01` single impulse at \(+18\) gives
\(1\,0^{15}\,1\) at distances 1418 through 1434.  Complete covering
triangles were reconstructed and every local equation checked.

**OPEN.** These examples do not prove unbounded zero runs, and neither has
an eventually-zero left tail.

### Finite-state assessment

An exact two-state filter exists for one-column extension, and exact
finite-height pair graphs exist for every height.  The latter grow
exponentially with height.  No sound height-independent state quotient has
been found.

The triangular dependency frontier proves that raw temporal dependency grows
without bound, but does not by itself rule out a sequential finite-state
presentation.  Therefore the universal finite-memory conjecture remains
OPEN rather than refuted.

### Computational status

No new depth-200 threshold search was run in this continuation.  The exact
frontier remains `[51,200]` for both phases.  The depth-200 `e=50` DRAT
proofs and `e=200` SAT witnesses were independently reverified before new
work.

The expanded test suite has 15 tests.  It includes exhaustive small
right-half completions, literal Rule 30 replay, parity-erasure checks,
triangular-bijection enumeration, the golden-mean filter, and the two saved
zero-run examples.
