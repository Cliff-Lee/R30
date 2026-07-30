# UNSAT motifs

## Trust boundary

`SOURCE.` Grid entries marked UNSAT by CaDiCaL remain
`OBSERVED_SOLVER_UNSAT_UNCERTIFIED`. Only the two saved CNF/DRAT pairs checked
by `drat-trim` are `PROVED_BOUNDED_UNSAT`.

`SOURCE.` A reduced clause core is not automatically a mathematical
explanation. Clauses below are translated back to named spacetime cells and
literal Rule 30 updates before interpretation.

## Motif U1: centre-only singleton contradiction

`PROVED (bounded instance).` For
\[
(p,L,R,T,H)=(2,0,0,0,14)
\]
with centre period dividing two, `drat-trim` reduced the 2205-clause query to
six input clauses:

```text
p cnf 393 6
1 0
2 -1 0
3 -1 0
4 -1 0
-7 -4 -3 -2 0
7 -1 0
```

`PROVED.` Under the encoder's deterministic variable order:

- variable 1 is \(x_0(0)\);
- variables 2,3,4 are \(x_{-1}(1),x_0(1),x_1(1)\);
- variable 7 is \(x_0(2)\).

`PROVED.` The nonzero clause forces the sole initial cell \(x_0(0)=1\).
Literal Rule 30 then forces the time-one word at \((-1,0,1)\) to be `111`.
The transition `111 -> 0` forces \(x_0(2)=0\), while two-period centre
equality forces \(x_0(2)=x_0(0)=1\). This is the contradiction.

`PROVED.` No adjacent-pair nonperiodicity clause occurs in this core. This
query is therefore a centre-prefix obstruction, not a width-two lifting
motif.

`OBSERVED.` This discovery changed the grid design: shorter horizons were
added to ensure many centre-periodic prefixes survive while pair periods are
excluded.

## Motif U2: asymmetric transient core

`PROVED (bounded instance).` The query
\[
(p,L,R,T,H)=(6,4,0,2,26)
\]
with exact centre period six, the right pair, and excluded periods 1–6 has
1164 variables and 7492 clauses. Its saved proof is independently verified.

`OBSERVED.` The `drat-trim` core retains 1315 clauses. It mixes the nonzero
initial clause, many Rule 30 transitions, centre equalities/exactness clauses,
and pair-difference auxiliaries. No small human-readable local contradiction
was isolated.

`UNKNOWN.` The large core may contain a scalable boundary conflict, but raw
clause recurrence alone does not identify one. No claim of a mathematical
motif is made for U2.

## Comparison with pre-existing \(M(p,W)\) cores

`SOURCE.` The existing `results/certificate_manifest.csv` records 240
certificate-verified transition instances, but all 720 referenced raw CNF,
DRAT, and log artifacts are absent from this checkout. The campaign did not
reconstruct minimized cores for that corpus.

`SOURCE.` Existing human translations in `results/frontier_invariant.md` and
`results/p2_family_report.md` identify a recurring product-state boundary
wave and, in 7 of 20 \(p=2\) extremizers, the sufficient terminal pair
\(P[-1]=10,P[0]=11\) forcing a centre disagreement on the next step.

`UNKNOWN.` That sufficient motif is not universal across the \(p=2\) family
and has not been generalized to arbitrary \(p,W\).

## Catalogue

| motif | classification | mechanism | scalable? |
|---|---|---|---|
| U1 singleton `1 -> 111`, then centre conflict | `PROVED_BOUNDED_UNSAT` | centre-only | `UNKNOWN`; deliberately not a lifting motif |
| U2 asymmetric \(p=6,T=2\) core | `PROVED_BOUNDED_UNSAT` | mixed 1315-clause core | `UNKNOWN` |
| pre-existing \(p=2\) product boundary wave | `SOURCE` / finite observations | travelling defect frontier | `CONJECTURED` |
| pre-existing `10 11` terminal pair | `SOURCE` / finite observations | forces next centre defect | `REFUTED` as universal on stored family |

`UNKNOWN.` The most useful missing core would isolate a clause family saying
that recurrent local-transducer branching forces an initial support boundary
to move outward without bound.
