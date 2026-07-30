# Theorem candidates

## PROVED

### One-sided trace reconstruction

Let \(x_i^t\) be any Rule 30 spacetime. The complete temporal columns
\(C_t=x_i^t\) and \(R_t=x_{i+1}^t\) uniquely determine the column immediately
to their left:

\[
L_t=x_{i-1}^t=C_{t+1}\oplus(C_t\lor R_t).
\]

Iterating determines the entire left half-plane. No periodicity assumption is
needed.

Proof: for each fixed \(C_t,R_t\), Rule 30 is a bijection in its left input.
The displayed formula is its literal inverse.

Scope: one-directional reconstruction from a genuine width-two trace. It
does not determine columns to the right.

### Continuum ambiguity from width-one data

For every prescribed infinite centre trace, there are \(2^{\aleph_0}\)
distinct compatible full-shift initial configurations and spacetimes.

Proof: the completion lemma assigns a unique spacetime to every initial right
half. Distinct right halves remain distinct in the time-zero row, so the map
is injective. The set of binary right halves has cardinality
\(2^{\aleph_0}\).

The same conclusion survives after fixing any finite initial right prefix:
vary the untouched tail. Thus centre trace, phase, one adjacent initial bit,
or any prescribed finite initial right window cannot give unique full-shift
reconstruction.

### Unrestricted adjacent-periodicity obstruction

The spatially seven-periodic full-shift orbit in `ring_witness_scope.md` has
an exact period-two centre and an exact period-four right neighbour.
Therefore width-one period-two data does not force adjacent eventual
periodicity on the unrestricted full shift.

Computational dependency: none for existence; the four rows can be checked
directly. Finite enumeration proves only the ancillary minimal-ring claim.

### Minimal ring obstruction

Among rings of sizes \(1,\ldots,7\), seven is the minimum size admitting the
stated centre-period-two/right-neighbour-not-period-two cycle.

Computational dependency: exhaustive enumeration of all \(2^1+\cdots+2^7\)
states in two local-rule implementations.

## REFUTED

- **REFUTED (unrestricted full shift):** a period-two centre forces its right
  neighbour to be eventually period two.
- **REFUTED:** centre trace plus phase determines the neighbouring trace.
- **REFUTED:** the globally-period-two quotient classifies all spacetimes
  having a period-two centre.
- **REFUTED:** the ring witness is confined to rings; spatial periodic
  repetition embeds it into the full shift.

## OPEN

- **OPEN:** whether a finite-support configuration can have an eternal
  alternating centre.
- **OPEN:** whether eventual-zero tail assumptions force adjacent
  periodicity or rule out an alternating centre.
- **OPEN:** the weakest finite compatibility hypothesis, short of a complete
  adjacent temporal column, that forces a useful strip reconstruction.
- **OPEN:** whether either alternating completion map sends an eventually
  zero right half to an eventually zero left half.
- **OPEN:** whether there is a height-independent finite-state quotient for
  the alternating completion map.

## OBSERVED / UNKNOWN

At depth 200, `e=50` is certified UNSAT and `e=200` is replay-verified SAT
for both phases. Sampled interior entries are UNKNOWN. These bounded results
do not enter any infinite theorem above.
