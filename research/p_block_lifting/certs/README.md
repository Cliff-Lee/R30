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
\(x_j^0=0\) for \(-T\le j\le-e\).  The \(8T^2\) transition clauses exclude
the incorrect output for each of the eight input neighborhoods.  Unit
clauses encode the centre and initial zero interval.

Every JSON report records:

- inclusive horizon and fixed interval;
- variable, transition-cell, and clause counts;
- CaDiCaL version and seed;
- command options and operating platform;
- CNF and proof paths and SHA-256 hashes.

## Trust level

`*.cnf` and `*.drat` files here are **OBSERVED exploratory artifacts**.
CaDiCaL 3.0.0 generates text DRAT with `--checkproof=3`, enabling its
internal proof checks.  An independent `drat-trim` executable was not
available in the current environment.  Therefore no bounded UNSAT result is
labeled **PROVED** solely from these artifacts.

To independently check an instance when `drat-trim` is available:

```bash
drat-trim INSTANCE.cnf INSTANCE.drat
```

The expected result is `s VERIFIED`.  Recompute each hash with:

```bash
shasum -a 256 INSTANCE.cnf INSTANCE.drat
```

## Scope

An UNSAT boundary instance says only that its particular finite zero interval
cannot coexist with the prescribed finite centre trace.  It does not prove
that an arbitrary eventually-zero left tail is impossible for an infinite
alternating trace, and it does not prove the desired \(p=2\) lifting lemma.
