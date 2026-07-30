# Rule 30 width-two lifting campaign

`SOURCE.` This directory is an isolated research campaign begun from commit
`6c12779208b3f42757c70436d3cce01699f1e621` on 2026-07-30.

`OBSERVED.` The main manuscript is outside this directory under `paper/`.
This campaign does not modify those manuscript files during its initial
literature, reproduction, and experiment stages.

`SOURCE.` Substantive claims in campaign documents use one of the labels
`SOURCE`, `OBSERVED`, `CONJECTURED`, `PROVED`, `REFUTED`, or `UNKNOWN`.
Computational labels always state a finite scope unless a separate
mathematical proof removes that restriction.

`SOURCE.` Generated temporary solver files and large certificates are excluded
from ordinary commits. Curated witnesses, manifests, hashes, exact commands,
and independently checked small artifacts belong under this directory.

`SOURCE.` Campaign map:

- `literature/`: primary-source theorem map and bibliography;
- `theory/`: target hierarchy, ring obstruction, finite-prefix theorem,
  transducer classification, boundary analysis, and UNSAT motifs;
- `scripts/` and `tests/`: independent simulators, encoders, enumerators, and
  exhaustive validation;
- `data/`: curated bounded outputs and SHA-256 manifest;
- `certificates/`: two independently checked bounded CNF/DRAT instances;
- `experiments/experiment-plan.md`: exact hypotheses, ranges, and commands;
- `reports/`: progress report and direct final assessment.

`PROVED.` The main new structural result is finite-prefix
indistinguishability: no finite temporal word can distinguish arbitrary
full-shift data from finite support when the support bound is allowed to grow.

`PROVED.` The Rule 30 local neighbour transducer has \(2p\) states but supports
non-eventually-periodic paths for every nonzero periodic centre. A successful
lifting proof therefore needs persistent support-boundary information.
