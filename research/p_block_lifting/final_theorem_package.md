# Final theorem package

## Main theorem: asymmetric constant-trace horizon

**Status: PROVED.**

For \(L,R\geq0\), among nonzero Rule 30 configurations supported in
`[-L,R]`, the greatest inclusive horizon \(H\) for which
\(F^s(x)[0]=F^{s+1}(x)[0]\) for all \(0\leq s\leq H\) is
\[
M_1(L,R)=
\begin{cases}
L,&R=0,\ L\text{ even},\\
L-1,&R=0,\ L\text{ odd},\\
\max\{L,R-2\},&R\geq1.
\end{cases}
\]

- Proof dependency: finite-cone reconstruction and the two constant-trace
  fibre formulas.
- Manuscript section: “Exact asymmetric support theorem.”
- Novelty: **NOVELTY UNCERTAIN**; strict strengthening of the original,
  with no prior statement located.
- Original to this revision: yes.
- Scope: Rule-30-specific boundary calculation.
- Computation: none in the proof.
- Limitation: finite constant prefixes only.

## Structural proposition: exact constant trace fibres

**Status: PROVED.**

An all-one trace forces alternating negative columns.  An all-zero trace
forces
\[
x_{-k}=
\begin{cases}
\bigvee_{i=1}^k x_i,&k\text{ odd},\\
x_k\land\bigwedge_{i<k}\neg x_i,&k>0\text{ even}.
\end{cases}
\]
Equivalently, if the first positive 1 is at \(m\), the negative row is zero
before distance \(m\), one at \(m\), and thereafter one exactly at odd
distances.

- Proof dependency: left inverse and all-zero prefix nonerasure.
- Manuscript section: “Sideways reconstruction.”
- Novelty: all-one mechanism is a known specialization; all-zero formula is
  **APPARENTLY NEW** subject to external review.
- Original to this revision: the first-one formulation and asymmetric use;
  the Boolean formula was already proved in the original paper.
- Scope: Rule 30.
- Computation: none.

## Classification theorem: asymmetric extremizers

**Status: PROVED.**

The complete piecewise count \(C(L,R)\) is given in
`original_proof_reconstruction.md` and the revised manuscript.  It exhibits
three regimes: a free all-one fibre, a first-one geometric sum, and a unique
right-end singleton.

- Proof dependency: main theorem and first forbidden reconstructed 1.
- Manuscript section: “Classification of extremizers.”
- Novelty: **NOVELTY UNCERTAIN**.
- Original to this revision: yes.
- Scope: Rule 30.
- Computation: none.

## Corollary: original symmetric theorem

**Status: PROVED.**

For support in `[-W,W]`,
\[
M_1(W,W)=W,\qquad
C(W,W)=
\begin{cases}
2^W,&W\text{ even},\\
2^W-1,&W\text{ odd}.
\end{cases}
\]

- Proof dependency: substitution \(L=R=W\).
- Manuscript section: end of extremizer section.
- Novelty: **APPARENTLY NEW** according to the previous audit.
- Original to this revision: no; this is the original anchor theorem.
- Computation: none.

## Background lemma: finite-cone reconstruction

**Status: PROVED, KNOWN IN EQUIVALENT FORM.**

A prescribed finite trace and compatible right initial word uniquely
determine the left Rule 30 cone, and every extension of the reconstructed
initial interval realizes that finite trace.

- Manuscript section: “Sideways reconstruction.”
- Novelty: none claimed.
- Scope: specialization of left-permutive CA reconstruction.

## Sharpness examples

**Status: PROVED.**

- Left-dominated even case: truncated invariant alternating ray.
- Left-dominated odd case: zero trace with first positive 1 at site 1.
- Right-dominated case: unique singleton at site \(R\).
- Equality \(R=L+2\): both mechanisms meet; exact count changes.

These are proof constructions, not computational observations.

## Refuted generalization

**Status: REFUTED.**

The asymmetric formula does not follow from left permutivity alone.
Elementary rule 60 is left-permutive, yet its central singleton has constant
centre trace forever.

## Certified finite proposition

No SAT proposition is retained in the revised theorem paper.  The original
manuscript and archive preserve the certified higher-shift grid.  Omitting
it makes the logical hierarchy cleaner and removes all trusted-tool
dependencies from the revised theorem package.

## Principal open problem

**Status: OPEN.**

Determine whether a nonzero two-sided finite-support Rule 30 configuration
can have an eternally alternating centre.  Neither the asymmetric theorem
nor the later completion-map work settles this.
