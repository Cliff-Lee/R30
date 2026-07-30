# Startup audit

## Repository state

`OBSERVED.` The read-only audit was run on 2026-07-30 in timezone
Asia/Shanghai:

```bash
pwd
git status --short
git branch --show-current
git rev-parse HEAD
git log --oneline --decorate -n 15
find .. -name AGENTS.md -print
```

`OBSERVED.` Results before branch creation:

- repository: `/home/cliff/R30`;
- starting branch: `rule30-width2-lifting`;
- starting commit:
  `4b794514a8945c1af2ce862aa337e9119d91e4e9`;
- worktree: clean;
- applicable `AGENTS.md` files: none.

`OBSERVED.` The campaign branch is `rule30-fixed-width-rigidity`, created
directly from that commit.

`SOURCE.` Existing uncommitted or ignored files are not campaign results.
No main-manuscript file is in the campaign write scope.

## Inherited campaign inspected

`OBSERVED.` The following handoff documents were read in full before any
campaign file was created:

- `research/width2_lifting/reports/final-assessment.md`;
- `research/width2_lifting/theory/finite-prefix-obstruction.md`;
- `research/width2_lifting/theory/boundary-state-analysis.md`;
- `research/width2_lifting/theory/unsat-motifs.md`;
- `research/width2_lifting/theory/target-theorems.md`;
- `research/width2_lifting/literature/literature-map.md`.

`SOURCE.` The inherited fixed-width warning is binding: a state or invariant
that permits the support boundary to recede with the requested horizon cannot
prove fixed-support rigidity.

## Software and resources

`OBSERVED.` Versions and availability:

| component | result |
|---|---|
| Python | 3.12.3 |
| virtual-environment Python | 3.12.3 |
| pytest | 9.1.1 |
| Git | 2.43.0 |
| CaDiCaL | 3.0.0 |
| `drat-trim` | available |
| Z3 Python module / executable | unavailable |
| SymPy | unavailable |
| PyEDA | unavailable |
| `dd` BDD package | unavailable |
| NumPy / NetworkX | unavailable |
| logical CPUs | 28 |
| memory | 62 GiB total, 50 GiB available at audit |
| repository filesystem | 915 GiB total, 447 GiB available |

`OBSERVED.` CPU package temperature was 51 C at audit, below the reported
80 C high threshold.

`SOURCE.` Solver hashes:

```text
fc329b0cb2d07e4789d02c82e721d5a6cdb334508e3ec553a8ea4c777b2a3b0d  /home/cliff/opt/bin/cadical
92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a  /home/cliff/opt/bin/drat-trim
```

## Inherited datasets

`OBSERVED.` `results/exact_transitions.csv` contains 240 rows covering
\(1\le p\le12\) and \(1\le W\le20\). Every row records
`exact_search_complete=True` and `certificate_status=certificate-verified`.

`SOURCE.` Important inherited hashes:

| artifact | SHA-256 |
|---|---|
| `results/exact_transitions.csv` | `fc181c3d70193d927b8d103ca496ef4a8e231b5b17a3ee30d81ead3c8e4679f3` |
| `results/certificate_manifest.csv` | `af7680707a3948a2ce17df0a8ea61cb942c2f46db1a326d3b5281ea6b5552cd8` |
| `results/candidate_lemma.md` | `b9d9f9a8435f0398a9e000630f4cbf2e60d7b3df4ceff3f793a4b8ddecbcc40e` |
| `results/p2_family_report.md` | `ce1850336a0858dcdc6430e8aacdb8f654c2cba388c665fc18e573ab293f2eb9` |
| `results/frontier_invariant.md` | `d25506dee4f20467aeaccd83a05b57ba8e77c77a21213bbc64226f027f7dcca9` |
| `research/width2_lifting/data/m-grid-audit.json` | `a2c3fcef00cf3bdf581928c119271d35cdae5fa03b912733b7a6b915cd2f7dac` |
| `research/width2_lifting/data/m-grid-audit-small.csv` | `dbdeb355aed8f0fdf8c2178f0b8c0be1ac17fe558b637a99da71dca6f0694515` |
| `research/width2_lifting/theory/finite-prefix-obstruction.md` | `8874511080d6c0190274999517aefed4b111fd663a11d678ca632544152a5f5a` |
| `research/width2_lifting/theory/boundary-state-analysis.md` | `2b3fd527cee82c9ebecb541c470c56701eb7178e2d378ae5090bbdb70a1d32f4` |

`SOURCE.` The 240-row certificate manifest is present, but the ignored raw
845 MB CNF/DRAT/log corpus is absent. Its historical certificate statuses are
inherited source metadata, not newly rerun checks.

## Conventions to validate

`SOURCE.` The inherited symmetric-support table uses nonzero initial
configurations supported in \([-W,W]\). Its period condition is period
dividing \(p\), not necessarily least period \(p\):

\[
F^s(x)_0=F^{s+p}(x)_0,\qquad s=0,\ldots,H.
\]

`SOURCE.` \(H\) is inclusive. Therefore the first UNSAT horizon is
\(M(p,W)+1\), and a maximal witness first fails at comparison time
\(M(p,W)+1\).

`UNKNOWN.` These conventions and all inherited maxima will be independently
checked in the validated-data milestone before use as new evidence.
