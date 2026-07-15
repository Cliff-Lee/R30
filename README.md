# rule30-proof

`rule30-proof` is an exactness-first research repository for a machine-assisted
attack on Wolfram Rule 30 Prize Problem 1. It studies the following strong
time-shift separation statement. For every nonzero finite-support configuration
`x` and every `p >= 1`, is there an `s >= 0` for which

```text
F^s(x)[0] != F^(s+p)(x)[0]?
```

The repository does **not** claim to prove this conjecture. It provides
independently checked finite searches, audit-friendly SAT instances, empirical
defect-frontier analysis, and an initial Lean 4 statement of the problem.

## Exactness architecture

- `reference.py` is a clear sparse cell-array simulator using the eight-entry
  Rule 30 lookup table.
- `bitparallel.py` is an independent Python-integer simulator using
  `left XOR (centre OR right)` over complete rows.
- `product.py` evolves the four states `00`, `01`, `10`, `11`; `01` and `10`
  are signed defects between `F^s(x)` and `F^(s+p)(x)`.
- `z3backend.py` incrementally unfolds the exact finite cone as `H` grows.
- `dimacs.py` independently emits a truth-table CNF accepted by CaDiCaL.
- Every SAT assignment is replayed through both simulators before it is saved.
- JSON artifacts retain parameters, the full initial configuration, solver
  logs/statistics, runtime, environment, verification counts, defect
  frontiers, boundary motifs, and doubled-horizon behavior.

## Install and test

Python 3.10 or newer is required. Core simulation and DIMACS generation have no
third-party dependencies.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
pytest
```

The DIMACS tests exhaust all configurations for several small parameter triples
and compare CNF truth against direct simulation. The simulator tests compare
every generated row and trace, not only final answers.

## Common runs

```bash
# Independent randomized simulator check.
rule30-proof cross-check --trials 1000 --half-width 30 --steps 100 --seed 30

# One incremental-Z3 bounded search and complete JSON artifact.
rule30-proof solve --p 5 --W 8 --H 100 --output results/p5-W8-H100.json

# Save the exact assertions as well.
rule30-proof solve --p 5 --W 8 --H 100 \
  --output results/p5-W8-H100.json --smt2 results/p5-W8-H100.smt2

# Generate solver-neutral CNF for CaDiCaL.
rule30-proof dimacs --p 5 --W 8 --H 100 --output results/p5-W8-H100.cnf

# Or run an installed CaDiCaL and independently verify a returned model.
rule30-proof solve --backend cadical --p 5 --W 8 --H 100 \
  --dimacs results/p5-W8-H100.cnf --output results/p5-W8-H100-cadical.json

# Ask CaDiCaL to retain a proof file for an UNSAT result (check it separately).
rule30-proof solve --backend cadical --p 5 --W 8 --H 100 \
  --dimacs results/p5-W8-H100.cnf --proof results/p5-W8-H100.drat \
  --output results/p5-W8-H100-cadical.json

# Deterministic, multiprocessing, resumable sweep.
rule30-proof sweep --p 1-8 --W 1-10 --H 10,20,40,80 \
  --jobs 8 --base-seed 30 --output-dir results/sweep-001

# Build the empirical boundary-motif transition graph.
rule30-proof frontier-graph 'results/sweep-001/runs/*.json' \
  --output results/sweep-001/frontier.json \
  --dot results/sweep-001/frontier.dot

# Run or resume the fixed p=1..12, W=1..20 mathematical pilot study.
rule30-proof pilot --output-dir results/pilot --jobs 7

# Rebuild the pilot tables and reports without solving.
rule30-proof pilot --output-dir results/pilot --compile-only
```

Re-running a sweep skips valid per-run JSON files and deterministically rebuilds
`summary.csv` and `manifest.json`. Use `--no-resume` to recompute every point.

## Reproduce the exact-transition milestone

Run these commands from the repository root after installing `.[dev]`. The
search is resumable; `--compile-only` rebuilds tables and diagrams from stored
runs without starting new mathematics.

```bash
# Reproduce/resume the coarse pilot used to seed the exact searches.
rule30-proof pilot --output-dir results/pilot --jobs 7

# Find every exact SAT/UNSAT transition for p=1..12 and W=1..20.
rule30-proof exact-transitions --repository . --p 1-12 --jobs 7

# Recompile the 240-row transition table and longest-lived diagrams.
rule30-proof exact-transitions --repository . --compile-only --diagrams
rule30-proof analyze-exact
```

The milestone table is `results/exact_transitions.csv`. Each row is a bounded
statement for one `(p,W)` pair; neither the table nor its fitted bounds prove
the conjecture for arbitrary finite support or arbitrary `p`.

## Reproduce and check all UNSAT certificates

The certificate run used CaDiCaL 3.0.0 at commit
`7b99c07f0bcab5824a5a3ce62c7066554017f641` and `drat-trim` at commit
`2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. Build those tools outside this
repository (or under the ignored `.local-tools/` directory), then run:

```bash
CADICAL=/absolute/path/to/cadical
DRAT_TRIM=/absolute/path/to/drat-trim

# Regenerate all 240 DIMACS instances and DRAT proofs, and invoke the
# independent checker for every case even if resumable records already exist.
rule30-proof certificates --repository . \
  --cadical "$CADICAL" --checker "$DRAT_TRIM" --jobs 7 --force

# Rehash the existing artifacts and rebuild status/manifest files only.
rule30-proof certificates --repository . \
  --cadical "$CADICAL" --checker "$DRAT_TRIM" --compile-only
```

A successful complete run ends with JSON containing
`"cases": 240` and `"statuses": {"certificate-verified": 240}`. The
human-readable count is in `results/certificate_status.md`; the commit-sized
`results/certificate_manifest.csv` records the exact transition horizon and
SHA-256 of every CNF, DRAT proof, and checker log. The raw certificate corpus is
generated and ignored by Git because it is about 845 MB; preserve/publish it as
a hash-addressed research archive rather than adding it to ordinary Git history.

## Repository map

```text
src/rule30proof/   simulators, SAT encodings, validation, sweeps, analysis
tests/             exhaustive and randomized correctness tests
lean/              Lean 4 definitions and elementary proved lemmas
docs/              mathematics, encodings, evidence policy, reproduction
results/           curated tables/reports plus ignored generated artifacts
```

Read [docs/evidence-status.md](docs/evidence-status.md) before interpreting an
UNSAT result or a graph cycle. The remaining proof obligations are summarized
in [docs/proof-roadmap.md](docs/proof-roadmap.md).
