# Paper architecture decision

## Architecture I: exact constant traces with asymmetric support

Headline the asymmetric cutoff and extremizer classification; derive the
original symmetric theorem as a corollary.  Use completion only as
background and present the constant-zero first-one formula as the core
Rule-30-specific structure.  Omit the large higher-shift SAT survey.

- Novelty: credible but externally unconfirmed.
- Coherence: high.
- Dependence on open problems: low.
- Proof readability: high.
- Substance without computation: complete theorem, classification, and
  sharp equality regimes.

## Architecture II: general left-expansive theorem

Attempt an abstract theorem for rapidly left-expansive CA and specialize to
Rule 30.

- Novelty: uncertain.
- Coherence: potentially high.
- Fatal issue: the exact cutoff uses Rule 30's special zero-trace formula.
  Left permutivity alone is refuted by rule 60, and no proof from rapid left
  expansivity was obtained.

## Architecture III: period-one theorem plus certified higher shifts

Keep the original architecture with the symmetric theorem, the 12-by-20
certificate grid, structural observations, and p=2 discussion.

- Novelty: mixed.
- Coherence: lower; theorem and computation answer different levels of
  quantification.
- Dependence on unresolved questions: visually dominant.
- The mathematical paper remains substantive after removing this material,
  so the survey distracts from the strongest result.

## Decision

Choose **Architecture I**.

The revised article is a narrow theorem paper:

1. classical left-permutive reconstruction;
2. exact constant-one and constant-zero fibres;
3. asymmetric support cutoff;
4. complete extremizer count;
5. symmetric theorem as a corollary;
6. sharpness regimes and exact limitations.

The original manuscript and certified grid remain preserved for a possible
separate computational article or archive report.
