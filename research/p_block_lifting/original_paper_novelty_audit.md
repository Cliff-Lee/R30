# Novelty audit for the revised theorem package

This audit supplements `research/novelty/novelty_report.md`.  It compares
the strengthened theorem with the exact local sources already inspected.
It is not a guarantee of priority.

## Candidate theorem classifications

### Finite-cone completion from a trace and right data

**Classification: KNOWN IN EQUIVALENT FORM.**

Wolfram (1986), especially the Rule 30 discussion around printed pp. 131 and
147--148, gives the inverse-in-space identity and reconstruction from two
adjacent temporal sequences.  Goles--Guillon--Rapaport (2011) gives the
finite-word bijection for one-sided permutive cellular automata.  The paper
uses a finite-cone specialization and claims no novelty for it.

### All-one trace rigidity

**Classification: SPECIALIZATION / elementary unpacking.**

Wolfram (1986), printed p. 147, states that the Rule 30 left triangle for an
all-one temporal sequence is independent of the adjacent sequence.  The
alternating negative-row formula in the revision makes the boundary values
explicit but should not be framed as a wholly new mechanism.

### Constant-zero first-one formula

**Classification: APPARENTLY NEW, with external review required.**

No inspected theorem states
\[
x_{-k}=
\begin{cases}
\bigvee_{i\leq k}x_i,&k\text{ odd},\\
x_k\land\bigwedge_{i<k}\neg x_i,&k>0\text{ even}
\end{cases}
\]
for a zero Rule 30 trace.  Wolfram's published finite table does not state a
general formula.  The inaccessible private Feynman calculations remain a
priority risk.

### Symmetric exact cutoff and count

**Classification: APPARENTLY NEW.**

The earlier audit found no source stating \(M_1(W,W)=W\) or the count
\(2^W\) versus \(2^W-1\).  Jen's periodic-column theorems and Kopra's rapid
left-expansivity theorem are qualitative and width-two in the Rule 30
application.  They do not imply a support-radius-dependent finite cutoff.

### Asymmetric exact cutoff

**Classification: NOVELTY UNCERTAIN.**

The formula
\[
M_1(L,R)=
\begin{cases}
L,&R=0,\ L\text{ even},\\
L-1,&R=0,\ L\text{ odd},\\
\max\{L,R-2\},&R\geq1
\end{cases}
\]
is a strict strengthening of the symmetric result.  It was not a separate
target of the earlier literature search, and no inspected source states it.
Because asymmetric finite temporal fibres may appear under other
terminology, the manuscript should not call it new without specialist
review.

### Asymmetric extremizer enumeration

**Classification: NOVELTY UNCERTAIN.**

No inspected work counts the intersection of a constant temporal fibre with
the two asymmetric zero boundaries.  Spatial preimage enumeration by Jen
and others concerns a different map.  External confirmation remains
necessary.

### General left-permutive version

**Classification: REFUTED.**

Left permutivity alone is insufficient.  Elementary rule 60,
\(f(\ell,c,r)=\ell\oplus c\), is left-permutive, but the singleton at the
centre has an eternally constant-one centre trace.  The Rule 30 formula at
\(L=R=0\) would give horizon zero.  The exact counterexample is recorded in
`counterexamples/left_permutive_generalization.json`.

### Rapid-left-expansive generalization

**Classification: OPEN / NOVELTY UNCERTAIN.**

Kopra's Definition 3.4 and Theorem 3.5 control eventual periodic width
through rapid left expansivity.  The present exact finite-prefix formula
also uses Rule 30's special all-zero prefix identity.  No abstract theorem
with only the published rapid-left-expansive hypotheses was derived.

### Fixed-edge dyadic periodicity from the p=2 stage

**Classification: SPECIALIZATION / NOVELTY UNCERTAIN.**

The mechanism overlaps Rowland's one-sided shearing and period propagation.
It concerns the wrong diagonal for the finite-support p=2 problem and is
excluded from the revised theorem package.

## Closest qualitative results that do not imply the theorem

- Jen (1986, 1990): at most one adjacent periodic column for the relevant
  class of Rule 30 seeds; no finite support-radius cutoff.
- Kopra (2023), Theorem 3.5 and Corollaries 3.6--3.7: width-two eventual
  trace restrictions; no width-one finite-prefix count.
- Rowland (2006), Lemmas 1--2: periodicity propagation in a sheared
  one-sided presentation; no two-boundary temporal fibre calculation.
- Cervelle--Formenti--Guillon: trace and ultimate-trace language theory; no
  prescribed constant fibre over finite-support rows.

## Priority risks

1. The unpublished Carl/Richard Feynman calculations behind Wolfram's
   Table 7.2.
2. Older temporal-sequence terminology in theses or notebooks.
3. Unindexed finite-word fibre calculations for permutive elementary CA.
4. Very recent work not covered by the existing audit.

## Framing decision

The manuscript may state that sideways reconstruction is classical and that
the exact boundary formulas and counts were not found in the inspected
literature.  It should classify the asymmetric theorem as requiring
external novelty verification and avoid an unconditional priority claim.
