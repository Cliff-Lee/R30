# Exploratory \(p=2\) certificates

This directory is separate from the repository's certified transition grid.
Nothing here changes or extends the published/certified data.

## Query encoded

For pattern `01` or `10`, inclusive horizon \(T\), and tail-entry distance
\(e\), `experiments/check_eventual_zero_tail.py` encodes the exact Rule 30
dependency cone

\[
 \{(t,j):0\le t\le T,\ |j|\le T-t\}.
\]

It fixes the alternating centre at times \(0,\ldots,T\) and fixes
\(x_j^0=0\) for \(-T\le j\le-e\).  The `table8` encoding uses \(8T^2\)
transition clauses, one forbidden output for each input neighborhood.  The
equivalent `prime6` encoding uses the six prime implicates per transition,
hence \(6T^2\) transition clauses.  Unit clauses encode the centre and
initial zero interval.

Every JSON report records:

- inclusive horizon and fixed interval;
- variable, transition-cell, and clause counts;
- CaDiCaL version and seed;
- command options and operating platform;
- CNF and proof paths and SHA-256 hashes.

## Trust level

`*.cnf` and `*.drat` files here are exploratory artifacts.  CaDiCaL 3.0.0
generates text DRAT with `--checkproof=3`, enabling its internal proof
checks.  On the Ubuntu continuation machine, `/home/cliff/opt/bin/drat-trim`
independently returned `s VERIFIED` for all four checked pairs:

| Phase | Horizon | Entry | Encoding | Independent result |
|---|---:|---:|---|---|
| `01` | 20 | 15 | table-8 | `s VERIFIED` |
| `10` | 20 | 15 | table-8 | `s VERIFIED` |
| `01` | 200 | 50 | prime-6 | `s VERIFIED` |
| `10` | 200 | 50 | prime-6 | `s VERIFIED` |

**PROVED (bounded instances only).** Each of those four CNFs is UNSAT.  This
label applies to the exact finite formula, not to an infinite tail.

To independently check an instance when `drat-trim` is available:

```bash
drat-trim INSTANCE.cnf INSTANCE.drat
```

The expected result is `s VERIFIED`.  Recompute each hash with:

```bash
shasum -a 256 INSTANCE.cnf INSTANCE.drat
```

The depth-200 hashes and run metadata are recorded in
`../tmp/zero_tail_01_T200_e050.json` and
`../tmp/zero_tail_10_T200_e050.json`.

## Local large-artifact policy

The depth-200 CNFs are tracked.  The much larger depth-200 DRAT proofs and
the `tmp/` JSON/witness files are intentionally Git-ignored and retained
locally on the verification machine.  Their SHA-256 hashes, exact paths,
solver metadata, and verification commands are recorded here and in the
local JSON reports.  A fresh clone therefore needs those large files copied
from the verification store before the commands above can be rerun; their
absence from a clone must not be reported as a successful verification.

## Scope

An UNSAT boundary instance says only that its particular finite zero interval
cannot coexist with the prescribed finite centre trace.  It does not prove
that an arbitrary eventually-zero left tail is impossible for an infinite
alternating trace, and it does not prove the desired \(p=2\) lifting lemma.
