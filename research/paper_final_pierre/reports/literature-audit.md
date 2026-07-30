# Literature audit

Primary sources were inspected rather than relying on campaign summaries.

## Wolfram

### Rule 30 problem

- Source: Wolfram Foundation, *The Wolfram Rule 30 Prizes*,
  `https://www.rule30prize.org/`, accessed 30 July 2026.
- Supported wording: the first problem concerns nonperiodicity of the
  single-seed centre column.
- Manuscript use: Introduction and Proposition 3.
- Status: `SOURCE`.

### Rule and random-sequence paper

- Source: Stephen Wolfram, “Random Sequence Generation by Cellular
  Automata,” *Advances in Applied Mathematics* 7 (1986), 123–169,
  DOI `10.1016/0196-8858(86)90028-X`; publisher-author PDF inspected.
- Supported wording: the local rule is
  \(a'_i=a_{i-1}\operatorname{XOR}(a_i\operatorname{OR}a_{i+1})\), and the
  paper studies its temporal sequences as pseudorandom output.
- Manuscript use: historical context only.  The reconstruction proof in the
  paper is self-contained and does not depend on a literature theorem.
- Status: `SOURCE`.

## Jen

- Source: Erica Jen, “Aperiodicity in One-Dimensional Cellular Automata,”
  *Physica D* 45 (1990), 3–18, DOI
  `10.1016/0167-2789(90)90169-P`.  Public Los Alamos report copy from OSTI
  was inspected; SHA-256
  `eb88bcc4a65cdaecc56d7f177bd6199a4dc9ebd699e88ce8bbf8f59d6947dcf5`.
- Exact result: Proposition 3 (printed p. 6) says that for an elementary rule
  injective in the appropriate outer component and with the corresponding
  propagating boundary neighbourhood, arbitrary finite initial conditions
  admit at most one periodic temporal sequence.
- Rule 30 applicability: the paper explicitly lists Rule 30 among the rules
  satisfying the proposition's hypotheses.
- Manuscript use: the claim that two adjacent eventually periodic columns
  are forbidden.  The final wording follows Kopra's exact width-two
  restatement.
- Status: `SOURCE`.

## Kopra

- Source: Johan Kopra, “Rapid Left Expansivity, a Commonality between
  Wolfram's Rule 30 and Powers of \(p/q\),” *Theoretical Computer Science*
  946 (2023), 113668, DOI `10.1016/j.tcs.2022.12.018`.
- Local primary PDF SHA-256:
  `10b00bb07eb3d6300e860cd5d3cd5956e54970756494209795a4b95967de623a`.
- Exact results:
  - Theorem 3.5 (printed p. 5): for a rapidly left-expansive CA of width
    \(w\) and a configuration having a leftmost nonzero symbol, every
    width-\(w\) trace is not eventually periodic.
  - Corollary 3.7 (printed p. 6): for a left-permutive, left-spreading
    elementary CA, the width-two trace is not eventually periodic; this is
    attributed to Jen Proposition 3.
  - Problem 3.10 and the following paragraph (printed p. 6): the Rule 30
    single-seed width-one question remains open; rapid left expansivity alone
    is insufficient because Rule 90 belongs to the class and produces an
    eventually periodic single-seed column.
- Manuscript use: width-two contradiction, precise scope of rapid left
  expansivity, and open-problem status.
- Status: `SOURCE`.

## Trace subshifts and ultimate traces

- Julien Cervelle, Enrico Formenti, and Pierre Guillon, “Sofic Trace of a
  Cellular Automaton,” CiE 2007.  Primary PDF SHA-256
  `bc09fcc41f28843caffc8ed3a545346d64415c0319fb13d09e38d87d38872593`.
  The paper defines traceability and gives sufficient traceability results.
- Julien Cervelle, Enrico Formenti, and Pierre Guillon, “Ultimate Traces of
  Cellular Automata,” STACS 2010.  Primary PDF SHA-256
  `7404e2ad2a3ed3418d988719a5e06dd6913147484e7d919e19c6465f1857d986`.
  The paper defines ultimate coincidence/traceability and proves general
  realizability results.
- Eric Goles, Pierre Guillon, and Iván Rapaport, “Traced Communication
  Complexity of Cellular Automata,” *TCS* 412 (2011), 3906–3916, DOI
  `10.1016/j.tcs.2011.02.025`.  Bibliographic metadata and the authors'
  publication record were checked.
- Manuscript use: a short scope paragraph only.  No general traceability
  theorem is invoked in a proof.
- Status: `SOURCE`.

## Literature conclusions

- `PROVED`: The paper does not exaggerate Kopra: width two, not width one,
  is the applicable Rule 30 conclusion.
- `PROVED`: Rapid left expansivity alone is explicitly known to be
  insufficient for the width-one goal.
- `PROVED`: No inspected source supplies a finite-support
  width-one-to-width-two lifting theorem.
- `UNKNOWN`: Exhaustive novelty priority for the asymmetric period-one
  formula has not been certified by this finite literature audit.  The
  manuscript avoids an unconditional priority claim.
