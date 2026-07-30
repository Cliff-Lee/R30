# Startup audit

## Repository state

`SOURCE.` Audit time: `2026-07-30T16:13:12+08:00`.

`SOURCE.` Working directory:

```text
/home/cliff/R30
```

`SOURCE.` The inherited worktree was clean. The inherited branch and commit
were exactly:

```text
rule30-fixed-width-rigidity
ed1ec911551ede0cc77abf9d2555f3fd87077269
```

`SOURCE.` The new campaign branch is:

```text
rule30-cutoff-path-selection
```

`SOURCE.` No `AGENTS.md` file was found under the repository parent, so no
additional repository-local agent instructions apply.

`SOURCE.` No main-manuscript file was modified during startup.

## Software

`SOURCE.`

```text
Python 3.12.3
pytest 9.1.1
CaDiCaL 3.0.0
drat-trim: /home/cliff/opt/bin/drat-trim
```

The campaign uses the repository virtual environment at `.venv`. Optional
mathematical or graph packages were not installed.

## Inherited artifact hashes

`SOURCE.`

```text
1cd4a841065a169cd68a9cff4299fff4e0ce95f8b2a4008748129764f3866603  research/fixed_width_rigidity/theory/finite-horizon-causal-paths.md
f1655ea8ef5ae363bf6dea551cb3b7537e1700b08cc61960d1f5ca6fc5d4f0a5  research/fixed_width_rigidity/theory/a-cone-phase-analysis.md
ccae6fb57cbc225aaa27724e33dcf74d66f016851badcd600083e077e4b7c66e  research/fixed_width_rigidity/reports/phase2-progress.md
d2e0a7322dd92264f92afd06acbc64935c63033ef4cd28bb04597c5cf634fe4d  research/fixed_width_rigidity/reports/progress-report.md
babede08bd77968da1e45a5004fbdd58ef2cfd911f4d3e154621a1aa4ea2c581  research/fixed_width_rigidity/scripts/finite_horizon_paths.py
e2bd1009c090cb28faa788afadc55287b7854072821d23d8e273a6a7b72f45ce  research/fixed_width_rigidity/tests/test_finite_horizon_paths.py
4e86b13477bf2243fe1242ff5ef81b1f255e11e0ac4173d90dea0c6109197fd9  research/fixed_width_rigidity/data/finite-horizon-path-audit.json
fc181c3d70193d927b8d103ca496ef4a8e231b5b17a3ee30d81ead3c8e4679f3  results/exact_transitions.csv
af7680707a3948a2ce17df0a8ea61cb942c2f46db1a326d3b5281ea6b5552cd8  results/certificate_manifest.csv
```

`SOURCE.` The inherited JSON reports its generator hash as
`babede08bd77968da1e45a5004fbdd58ef2cfd911f4d3e154621a1aa4ea2c581`,
which matches the inherited script.

## Claim discipline

Every substantive campaign statement is labelled `SOURCE`, `OBSERVED`,
`CONJECTURED`, `PROVED`, `PROVED_BOUNDED`, `REFUTED`, or `UNKNOWN`.

The central target is existence of some sufficiently efficient real cutoff
path. Canonical-path, every-path, every-minimum-path, and existential-path
statements are kept separate.
