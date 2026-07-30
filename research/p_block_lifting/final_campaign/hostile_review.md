# Hostile review

## Candidate: one-sided trace reconstruction

**Verdict: survives.** The formula
\[
L_t=C_{t+1}\oplus(C_t\lor R_t)
\]
is checked against all eight truth-table rows. Existence and uniqueness are
pointwise in time. Iteration uses genuine adjacent columns and reconstructs
only to the left.

Attack results:

- Reversing left/right fails: Rule 30 is not right-permutive when \(C_t=1\).
- A finite-height column leaves a terminal boundary bit unused; the theorem
  is stated for complete infinite temporal columns.
- No periodicity, finite-support, compactness, or SAT assumption is hidden.

## Candidate: continuum width-one ambiguity

**Verdict: survives.** The completion lemma supplies a spacetime for every
initial right half, and different right halves differ at time zero.
Cardinality is therefore exactly continuum. Fixing a finite right prefix
still leaves continuum many tails.

The statement does not assert that all these completions have finite support,
zero tails, or different immediate-neighbour temporal traces.

## Candidate: full-shift obstruction

**Verdict: survives.** All four ring transitions were checked with a literal
truth table. Spatial repetition is an exact CA factor embedding because the
local rule has radius one and respects reduction modulo seven.

The centre trace `1010` has exact minimal period two. The neighbour trace
`1001` has exact minimal period four, so it is not eventually period two.
Phase reversal merely time-shifts the same cycle.

Attacks rejected:

- Ring versus line: resolved by the explicit spatially periodic lift.
- Finite support versus line: not resolved and not claimed.
- Pure versus eventual periodicity: a purely period-four word that is not
  period two cannot become eventually period two.
- Global-period-two SCC: irrelevant; this orbit has global temporal period
  four.
- Indexing: words list sites from zero upward; site one is the right
  neighbour.

## Candidate: minimal ring size

**Verdict: survives only as a finite computer-assisted proposition.** Every
state of sizes one through seven is enumerated to its eventual cycle. A
literal table implementation and a separately written Boolean rule produce
identical witness lists. The test pins the exact first cycle.

This is not an analytic classification of all rings and is not promoted to a
finite-support theorem.

## Bounded SAT results

**Verdict: scope correct.** Both `e=50` DRAT proofs returned `s VERIFIED`.
Both `e=200` witnesses passed every clause and literal evolution replay.
Interior cases remain UNKNOWN. No infinite conclusion is drawn.

## Literature and novelty

Kopra's width-two hypothesis was checked in the primary PDF. Rowland's
one-sided propagation needs a complete predecessor neighbourhood. Jen's
original article text remains unavailable locally, so only Kopra's explicit
attribution is used. The periodic-lift argument is elementary; novelty is
not claimed.

## Final referee finding

No critical mathematical flaw was found in the three retained results.
Their scopes are narrow. The full finite-support \(p=2\) question remains
open, and the campaign does not provide a uniform finite-state
classification.
