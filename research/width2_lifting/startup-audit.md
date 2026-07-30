# Startup audit

## Audit identity

`OBSERVED.` The read-only audit was run on 2026-07-30 in
`/home/cliff/R30`, before any campaign file was created.

`OBSERVED.` Exact audit command:

```bash
pwd
git status --short
git branch --show-current
git rev-parse HEAD
find .. -name AGENTS.md -print
```

`OBSERVED.` The command reported:

- working directory: `/home/cliff/R30`;
- starting branch: `research/p_block_lifting-final-campaign`;
- starting commit: `6c12779208b3f42757c70436d3cce01699f1e621`;
- starting short status: empty (clean);
- applicable `AGENTS.md` files: none found under `..`.

`OBSERVED.` The isolated campaign branch is `rule30-width2-lifting`, created
directly from the starting commit with:

```bash
git switch -c rule30-width2-lifting
```

`SOURCE.` Pre-existing tracked or untracked files are not campaign results.
The initial status was clean, so there were no uncommitted files to classify.

## Repository map

| classification | location | audited role |
|---|---|---|
| `SOURCE` | `paper/main.tex`, `paper/sections/`, `paper/references.bib` | Current manuscript source and bibliography. These files are out of scope for initial campaign edits. |
| `SOURCE` | `src/rule30proof/reference.py` | Sparse literal Rule 30 simulator and repository coordinate convention. |
| `SOURCE` | `src/rule30proof/bitparallel.py`, `src/rule30proof/crosscheck.py` | Independent bit-parallel simulator and cross-check layer. |
| `SOURCE` | `src/rule30proof/dimacs.py`, `src/rule30proof/z3backend.py` | Independent DIMACS and Z3 finite-cone encoders. |
| `SOURCE` | `src/rule30proof/cadical.py`, `src/rule30proof/certificates.py`, `src/rule30proof/verify.py` | Solver invocation, certificate orchestration, and witness replay. |
| `SOURCE` | `results/exact_transitions.csv`, `results/certificate_manifest.csv`, `results/certificate_status.md` | Certified finite grid and artifact metadata. |
| `SOURCE` | `research/p1_exact/` | Exact proof of \(M(1,W)=W\), period-one extremizers, and independent checks. |
| `SOURCE` | `research/p_block_lifting/experiments/`, `research/p_block_lifting/tests/` | Earlier period-two reconstruction, completion-map, zero-tail, and transducer experiments. |
| `SOURCE` | `research/p_block_lifting/final_campaign/` | Earlier bounded lifting audit and period-seven obstruction. |
| `SOURCE` | `research/p_block_lifting/final_campaign/experiments/verify_lifting_boundary.py` | Generator/checker for the known seven-site ring obstruction. |
| `SOURCE` | `research/p_block_lifting/final_campaign/data/lifting_boundary_report.json` | Curated period-seven enumeration report. |
| `SOURCE` | `research/p_block_lifting/certs/` | Separate exploratory zero-tail CNFs and DRAT proofs; not part of the published 240-case grid. |
| `SOURCE` | `research/p_block_lifting/papers/`, `research/p_block_lifting/notes/` | Stored primary papers and earlier source-specific audits. |
| `SOURCE` | `research/novelty/` | Broader literature matrix, search log, and candidate bibliography. |
| `SOURCE` | `tests/`, `research/p_block_lifting/tests/`, `research/p_block_lifting/final_campaign/tests/` | Existing validation suites. |
| `SOURCE` | `lean/Rule30Proof/` | Lean definitions and elementary local lemmas; not a formalization of the open theorem. |

## Exact convention

`SOURCE.` Coordinates increase to the right. The audited repository rule is

\[
x_i(t+1)=x_{i-1}(t)\mathbin{\oplus}
          \bigl(x_i(t)\mathbin{\lor}x_{i+1}(t)\bigr).
\]

`SOURCE.` In input order `111,110,101,100,011,010,001,000`, the output word
is `00011110`. In integer index order \(4l+2c+r=0,\ldots,7\), the lookup
tuple is `(0,1,1,1,1,0,0,0)`.

`PROVED.` The existing period-seven checker exhaustively verifies the inverse
identity

\[
x_{i-1}(t)=x_i(t+1)\mathbin{\oplus}
           \bigl(x_i(t)\mathbin{\lor}x_{i+1}(t)\bigr)
\]

on all eight local assignments and also checks uniqueness of the reconstructed
left input. New campaign tests will repeat this without importing that checker.

## Baseline software and validation

`OBSERVED.` Host and tools at startup:

| item | version or identity |
|---|---|
| OS/kernel | Linux `7.0.0-28-generic`, x86_64 |
| Python | 3.12.3 |
| pytest in `.venv` | 9.1.1 |
| pip in `.venv` | 24.0 |
| Git | 2.43.0 |
| CaDiCaL | 3.0.0 |
| `pdftotext` | 24.02.0 |
| ripgrep | 15.2.0 |
| CaDiCaL executable SHA-256 | `fc329b0cb2d07e4789d02c82e721d5a6cdb334508e3ec553a8ea4c777b2a3b0d` |
| `drat-trim` executable SHA-256 | `92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a` |

`OBSERVED.` Z3 is absent from the current virtual environment. An unqualified
baseline `pytest -q` also cannot import the uninstalled `src/` package. With
the repository source path supplied explicitly, the non-Z3 baseline is:

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
```

`OBSERVED.` Result: `26 passed, 2 skipped in 0.75s`; the two skips are the
Z3-dependent test modules. The existing period-two and final-campaign tests
are included by the root test discovery.

`OBSERVED.` Syntax compilation of the existing source, root tests, earlier
period-two experiments/tests, and final-campaign experiments/tests passed.

## Important artifact hashes

`OBSERVED.` SHA-256 hashes at the starting commit:

| artifact | SHA-256 |
|---|---|
| `paper/main.tex` | `e4674d51a0ecb8329227d79863eac7df41a190f2d695e28773d1f8e13cfcfb2e` |
| `paper/references.bib` | `f37eb01f1bcc0d11572ef8847e5e89163b6c8f71132f180f3b9a2b33d3f2b1fe` |
| `src/rule30proof/reference.py` | `4647ac6a18ef6de6a381382b202e6b4a355ad11cc9f030e42ada010cd64b9c68` |
| `src/rule30proof/dimacs.py` | `8a11d6fef41a0749de6c1b00ebb226189835cd1482599eaefcec3835ac480309` |
| `results/exact_transitions.csv` | `fc181c3d70193d927b8d103ca496ef4a8e231b5b17a3ee30d81ead3c8e4679f3` |
| `results/certificate_manifest.csv` | `af7680707a3948a2ce17df0a8ea61cb942c2f46db1a326d3b5281ea6b5552cd8` |
| `research/p1_exact/theorem_p1_exact.tex` | `74d64ff6020429bc2573a0a98eea0376d0c5938c811680ec9801745c43e227f1` |
| prior period-seven checker | `5b758871900d69c6fcfbad1be0ff49aa3f3b0e5e485648f1f531931735029cf3` |
| prior period-seven JSON report | `bbbe8cfceaede5d3bea06205fe5dd9d10791a2d05018297ded7c99c33a0379f0` |
| `tail-01-T200-e050.cnf` | `0568765df865028aeff5b0cf81929786b1c781d9ffdc78e7be34d105d93aad3b` |
| `tail-01-T200-e050.drat` | `5cc6d3ca61c9d5154090b2b8d401b21a4ac7c8547986edcb710041bb6ddca808` |
| `tail-10-T200-e050.cnf` | `491bf4cbe61d5fa5513b685b31ce7a5ad9f2d691d7381318cef41129d037bb84` |
| `tail-10-T200-e050.drat` | `2d1d3ff21fe9205eea13cefb116a555c854064ba32c65aacb9829814010a0a9b` |

`SOURCE.` The depth-200 DRAT files are present locally but ignored by Git
under the repository artifact policy. Their presence is not inferred for
other clones.

## Pre-existing mathematical boundary

`SOURCE.` The prior campaign proves an unrestricted full-shift obstruction:
the spatially seven-periodic cycle

```text
1111101 -> 0000001 -> 1000011 -> 0100110 -> 1111101
```

has a site-zero trace of least period two and a site-one trace of least period
four.

`SOURCE.` That configuration has infinitely many nonzero sites in both
directions. It is not finite support, not one-sided zero-tail data, and not
the single-seed configuration.

`UNKNOWN.` At startup, the desired finite-support width-one-to-width-two
eventual-period lifting theorem remains open.

`SOURCE.` The existing certified \(M(p,W)\) grid covers
\(1\le p\le12\), \(1\le W\le20\). It is a family of bounded results and does
not prove finiteness for arbitrary \(p,W\).

