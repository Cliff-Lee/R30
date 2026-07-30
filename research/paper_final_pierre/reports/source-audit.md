# Source audit

## Repository state

- `PROVED`: The publication branch was created as
  `rule30-paper-final-pierre` from
  `dd219d6fea6ea306f6977b230bb0256f5f52dd91`, the requested final-closure
  commit.
- `PROVED`: The worktree was clean before the branch was created.
- `PROVED`: No applicable `AGENTS.md` file was found.
- `PROVED`: The main manuscript was not edited in place.  The expert-reading
  version is isolated under `paper/final_pierre/`.

## Manuscript source selection

Two plausible manuscript lines were found.

1. `paper/main.tex` on the starting branch is the modular certificate-facing
   paper.  It contains the 240-case symmetric table, SAT/CNF correspondence,
   certificate workflow, and a symmetric period-one presentation.
2. `paper/original_rule30_revision/main.tex` at commit
   `ce7577c8bad1fe61cd00f5ccb8005d8989e39426` is the later intended
   Pierre-facing article.  It is a standalone asymmetric manuscript,
   contains the complete two-fibre proof and extremizer enumeration, and was
   accompanied by a revision memo responding to Pierre.

`PROVED`: The second source was selected as the prose and proof baseline
because it is later, explicitly intended for Pierre, and already contains
the verified asymmetric theorem.  The modular source was retained as the
provenance baseline for certified computations and bibliography metadata.
The final paper is a rewrite, not a blind copy of either source.

## Mathematical source map

- Period-one proof and enumeration:
  `paper/original_rule30_revision/main.tex` at `ce7577c...`,
  `research/p1_exact/`, and `tests/test_p1_exact_research.py`.
- Symmetric certified grid:
  `results/exact_transitions.csv`,
  `results/certificate_manifest.csv`, and
  `results/certificate_status.md`, certification commit
  `7e7258a36e4f276e9a2e24d514e845f8148547c8`.
- Width-two reconstruction and period-seven orbit:
  `research/width2_lifting/` and the independent checker stored on the
  `paper/rule30-obstruction-integration` history.
- Finite-prefix theorem:
  `research/width2_lifting/theory/finite-prefix-obstruction.md`.
- Finite-horizon defect paths:
  `research/fixed_width_rigidity/theory/finite-horizon-causal-paths.md`.
- Selector closure and positive fallback:
  `research/cutoff_path_final_closure/`.

## Artifact availability

- `PROVED`: The two commit-sized CSV indices are present.  Their SHA-256
  hashes match the certification status:
  `fc181c...4679f3` and `af7680...52cd8`.
- `SOURCE`: The certification report at commit `7e7258...` records 240
  independently accepted DRAT certificates, zero failures, and zero missing
  artifacts at certification time.
- `OBSERVED`: The current checkout does not contain
  `results/certificates/`.  A fresh replay of the large certificates was
  therefore not performed in this paper-finalization pass.  The manuscript
  says this explicitly.
- `PROVED`: The asymmetric period-one theorem does not depend on SAT or DRAT.

## Output selection

The final article is:

- source: `paper/final_pierre/main.tex`;
- bibliography: `paper/final_pierre/references.bib`;
- PDF: `paper/final_pierre/main.pdf`.

The old manuscript sources were not modified.
