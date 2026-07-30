# Final readiness

## Package

- Title: *Finite-Support Period-One Rigidity in Rule 30*.
- Source: `paper/final_pierre/main.tex`.
- Bibliography: `paper/final_pierre/references.bib`.
- PDF: `paper/final_pierre/main.pdf`.
- Correspondence: `research/paper_final_pierre/correspondence/reply-to-pierre.md`.

## Mathematical readiness

- Principal theorem: `PROVED`.
- Extremizer classification and enumeration: `PROVED`.
- Asymmetric notation audit: passed.
- Inclusive-horizon audit: passed.
- Width-two statements: separated into `PROVED`, `REFUTED` on the full
  shift, and `UNKNOWN` for finite support.
- General-period reduction: `PROVED`.
- General-period finiteness: `CONDITIONAL` on an `UNKNOWN` selection lemma.
- Selector injectivity and terminal shielding: `UNKNOWN`.
- Wolfram Problem 1: `UNKNOWN`.

## Validation

- Focused manuscript-relevant pytest union: 171 passed.
- Independent asymmetric enumeration: 36 boxes, 7,902 nonzero rows, passed.
- Period-one symbolic checker: passed through the recorded bounds.
- Python compilation: passed.
- Tectonic/BibTeX build: passed with no TeX, bibliography, cross-reference,
  underfull, or overfull warning.
- Visual inspection: title/abstract, computation-to-width-two transition,
  and general-period/open-core pages inspected.
- `git diff --check`: passed.

## Computational certificate status

- `SOURCE`: Certification commit records 240 accepted decisive DRAT proofs.
- `PROVED`: The two index hashes in the PDF match the repository files.
- `OBSERVED`: The large CNF/DRAT files are not present in this checkout, so
  they were not freshly replayed in this finalization pass.

## Literature readiness

- Jen and Kopra primary papers inspected at the exact propositions used.
- Wolfram's Rule 30 paper and problem source checked.
- Primary trace/ultimate-trace papers inspected for scope.
- No claim is made that the novelty search is exhaustive.

## Repository scope

- Existing manuscript sources: unchanged.
- Main manuscript on the starting branch: unchanged.
- New paper isolated under `paper/final_pierre/`.
- All research audit material isolated under
  `research/paper_final_pierre/`.
- No cache, virtual environment, CNF, DRAT, solver binary, or unrelated
  generated artifact is intended for staging.

## Decision

`OBSERVED`: The PDF is ready to send to Pierre for expert reading.  It is not
a claim that Rule 30 Problem 1 is solved, and it is not yet a journal-final
archival package.
