# Revision memo: family note versus preserved Rule 30 manuscript

## Paper decision

Outcome B: complete specialist classification note.  The new result is exact
and self-contained for the eight elementary rules, but the hypothesis audit
does not support advertising a broader structural theorem.

## Old central theorem

The preserved manuscript `research/paper_final_pierre/main.tex` proves the sharp Rule 30
formula

```text
M_1(ell,r)=ell                    (r=0, ell even),
M_1(ell,r)=ell-1                  (r=0, ell odd),
M_1(ell,r)=max(ell,r-2)           (r>=1),
```

and classifies/counts its extremizers.  It also places the p=1 result beside
bounded p>=2 computations and an explicitly open general-period reduction.

## New central theorem

The new paper `paper/main.tex` defines `M_1^F(ell,r)` with the same asymmetric
enclosing-box and inclusive-horizon convention and gives its exact value for
all eight quiescent binary left-permutive elementary rules.  It proves that
Rule 30 is the unique member with finite horizon in every box.

## Retained material

- The exact support convention `[-ell,r]`.
- The inclusive horizon indexing.
- Universal left reconstruction.
- The Rule 30 constant-one and constant-zero fibre proof.
- The sharp asymmetric Rule 30 formula, unchanged.
- The caution that width-two aperiodicity does not imply a width-one result.

## Replaced or reorganized material

- The introduction is organized around the eight-rule family rather than the
  all-period Rule 30 problem.
- The main body replaces bounded p>=2 material with exact p=1 proofs for the
  other seven rules.
- Computational details move to an appendix and are limited to finite local
  certificates and audits.
- The Rule 30 extremizer enumeration is not reproduced; the exact bound and
  fibre mechanism are retained in a shorter self-contained section.

## Genuinely new results

- Complete truth-table derivation and exact `M_1^F` table for all eight rules.
- Complete finite constant-zero and constant-one fibre parametrization.
- Classification of possible eventual constant values.
- Five-periodic versus three-automatic forced-first-column dichotomy.
- Rule 120's 26-state, 52-edge arbitrary-tail certificate and its minimal
  width within that certificate template.
- Rule 120's reconstructed period-five left-tail cycle.
- Corrected Rule 180 restricted morphism and symmetrized fibre proof.
- Rule 210's finite parity filter and intertwining with Rule 90.
- A structural counterexample matrix showing the limitations of standard
  candidate hypotheses.

## Remaining open problems

The note does not give a necessary-and-sufficient criterion for larger radii,
alphabets, or arbitrary rapidly left-expansive rules.  Periods p>=2 remain
open and no unfinished p=2 campaign claim enters the paper.

## Recommendation for Pierre

Send the new classification note for feedback, accompanied by a short
explanation that it grew from the zero-boundary question.  Do not delete or
silently replace the preserved Rule 30 manuscript: the older paper contains
the extremizer enumeration and wider Rule 30 context that the classification
note omits.  After Pierre's response, choose whether the family note should
become the primary submission or whether the two results should be merged.
