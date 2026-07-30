# Experiment plan and executed scope

## Evidence policy

`SOURCE.` Every experiment uses

\[
x_i(t+1)=x_{i-1}(t)\mathbin{\mathsf{xor}}
          (x_i(t)\lor x_{i+1}(t)).
\]

`PROVED.` All three new simulators agree with the repository reference
simulator on exhaustive small configuration sets. All eight local-rule rows
and the inverse
\[
x_{i-1}(t)=x_i(t+1)\mathbin{\mathsf{xor}}
           (x_i(t)\lor x_{i+1}(t))
\]
are tested.

`SOURCE.` A SAT finite prefix is not an infinite counterexample. A solver
UNSAT result is labeled `OBSERVED` unless a saved proof is independently
accepted by `drat-trim`. Exact finite enumeration is labeled
`PROVED_BOUNDED_EXHAUSTIVE`.

## E1: periodic-ring obstruction

`SOURCE.` Hypothesis tested: a temporally cyclic spatial ring has a centre of
least period \(p\), while its left/right neighbours and pairs may have
different least periods.

`OBSERVED.` Model: periodic rings, all \(8190\) initial states at spatial
sizes \(1,\ldots,12\). Boundary: periodic. Seed: none. Independent checks:
two local-rule implementations, exact divisor-based least periods, and
standalone replay of the known four-cycle.

`SOURCE.` Command:

```bash
python3 research/width2_lifting/scripts/periodic_ring_analysis.py \
  --max-ring 12 \
  --json research/width2_lifting/data/periodic-ring-summary.json \
  --csv research/width2_lifting/data/periodic-ring-mappings.csv \
  --source-commit 4ded0f919d39a7af24af45878da2407e02e5cad5
```

## E2: finite-support SAT prefixes

`SOURCE.` Every query imposes:

- initial support contained in the asymmetric interval \([-L,R]\);
- a nonzero initial row and exact zero background outside that interval;
- literal Rule 30 evolution on the complete finite dependency cone;
- centre period dividing \(p\), or exact least period \(p\), on
  \([T,H]\);
- failure of the selected adjacent pair to have every period
  \(q=1,\ldots,Q\) on that same finite window.

`SOURCE.` Left and right pairs, exact/dividing centre modes, and transients
\(T=0,1,2\) are separate cases. CaDiCaL 3.0.0 uses seed 30 and a
10-second limit per case. Every SAT assignment is reconstructed from its
initial row and replayed by the independent sparse simulator.

`OBSERVED.` Executed grids:

| artifact stem | \(p\) | \(L,R\) | \(T\) | \(H\) | \(Q\) | SAT | solver UNSAT | timeout |
|---|---|---|---:|---|---:|---:|---:|---:|
| `finite-support-grid-T0` | 2–8 | 0–6 | 0 | \(3p+8\) | 8 | 0 | 1372 | 0 |
| `finite-support-grid-T1` | 2–6 | 0–4 | 1 | \(T+3p+6\) | 6 | 0 | 500 | 0 |
| `finite-support-grid-T2` | 2–6 | 0–4 | 2 | \(T+3p+6\) | 6 | 0 | 500 | 0 |
| `finite-support-grid-short-T0` | 2–8 | 0–6 | 0 | \(2p+2\) | 8 | 267 | 1105 | 0 |
| `finite-support-grid-short-LR12-T0` | 2–8 | 0–12 | 0 | \(2p+2\) | 8 | 2813 | 1919 | 0 |

`SOURCE.` When \(Q>H-T\), the actual maximum is
\(\min(Q,H-T)\), so every tested period has at least one comparison.

`OBSERVED.` The long grids are confounded by finite centre-prefix
impossibility in some cases. The short grids were added specifically because
they retain many periodic-centre prefixes while excluding tested pair
periods.

`UNKNOWN.` None of these bounded grids decides whether one fixed
finite-support configuration can satisfy the centre hypothesis forever.

`SOURCE.` The largest short-grid command was:

```bash
python3 research/width2_lifting/scripts/finite_support_search.py grid \
  --p-min 2 --p-max 8 --left-max 12 --right-max 12 \
  --transient 0 --horizon-factor 2 --horizon-extra 2 --q-max 8 \
  --solver /home/cliff/opt/bin/cadical --seed 30 \
  --timeout-seconds 10 --source-commit 5ce0ec2 \
  --json research/width2_lifting/data/finite-support-grid-short-LR12-T0.json \
  --csv research/width2_lifting/data/finite-support-grid-short-LR12-T0.csv
```

## E3: representative proof certificates

`PROVED (bounded CNFs only).` Two representative UNSAT queries have saved
plain DRAT proofs independently accepted with `s VERIFIED` by `drat-trim`:

| \(p,L,R,T,H\) | centre | pair | excluded \(q\) | variables | clauses |
|---|---|---|---|---:|---:|
| 2,0,0,0,14 | dividing | left | 1–8 | 393 | 2205 |
| 6,4,0,2,26 | exact | right | 1–6 | 1164 | 7492 |

`SOURCE.` The JSON records in `certificates/` contain solver/checker hashes,
return codes, runtimes, commands, and artifact hashes. Regenerate with the
`certify` subcommand documented in `certificates/README.md`.

## E4: finite-prefix truncation

`PROVED.` A radius-one trace on columns \(S\) through time \(H\) depends only
on initial sites \([\min S-H,\max S+H]\). Truncating outside this interval
therefore gives a finite-support configuration with the identical prefix.

`OBSERVED.` The period-seven orbit was truncated separately at
\(H=4,8,16,32,64\); columns \(-1,0,1\) agreed in every checked cell.

`SOURCE.` Command:

```bash
python3 research/width2_lifting/scripts/finite_prefix_density.py \
  --horizons 4,8,16,32,64 --source-commit 536d422 \
  --json research/width2_lifting/data/finite-prefix-density-period7.json
```

## E5: local transducer and grouped time

`PROVED.` States \((t\bmod p,b_t)\) exactly encode the existence of one bit
\(c_t\) satisfying the column-one update. This is a \(2p\)-state local
projection, not a complete spacetime or zero-tail presentation.

`PROVED.` The graph supports non-eventually-periodic paths for every nonzero
periodic centre word. Grouping \(p\) steps therefore gives a nondeterministic
block relation, not a deterministic map \(B_{n+1}=\Phi_p(B_n)\), unless
additional boundary data are supplied.

`OBSERVED.` Every binary centre word of lengths 1–8 was enumerated. Exactly
one word at each length—the all-zero word—had no recurrent internal branch.

`SOURCE.` Command:

```bash
python3 research/width2_lifting/scripts/neighbour_transducer.py \
  --max-period 8 --prefix-blocks 4 --source-commit ee4631d \
  --json research/width2_lifting/data/neighbour-transducer.json \
  --csv research/width2_lifting/data/neighbour-transducer.csv
```

## E6: boundary-model compatibility prefixes

`SOURCE.` \(N_{A,\mathrm{side}}(n)\) counts distinct length-\(n\) neighbour
prefixes beside an exact centre word \(A\), for \(p=2,3,4\) and \(n\le8\).
Models are full finite cones, a left zero tail beginning at the origin, a
right zero tail beginning at the origin, fixed support radius three, and a
size-seven ring.

`OBSERVED.` The enumeration is exhaustive within those finite scopes. It
does not count infinite paths.

`SOURCE.` Command:

```bash
python3 research/width2_lifting/scripts/compatibility_prefix_counts.py \
  --periods 2-4 --maximum-length 8 --fixed-radius 3 --ring-size 7 \
  --source-commit 51d130a \
  --json research/width2_lifting/data/compatibility-prefix-counts.json \
  --csv research/width2_lifting/data/compatibility-prefix-counts.csv
```

## E7: \(M(p,W)\) audit

`PROVED_BOUNDED_EXHAUSTIVE.` A standalone literal simulator enumerated every
nonzero configuration in \([-W,W]\) for \(p=1,\ldots,4\) and
\(W=1,\ldots,6\). All 24 values matched `results/exact_transitions.csv`.

`OBSERVED.` The existing 240-row table has \(1\le p\le12\),
\(1\le W\le20\), and records all rows as complete and certificate-verified.
The raw ignored certificate corpus is absent from this checkout, so those 240
checks were not rerun.

`OBSERVED.` Fitting the smallest \(c_p\) in \(M(p,W)\le2W+c_p\) on widths
1–10 produced no violation on held-out widths 11–20. The uniform tested
statement \(M(p,W)\le2W+3\) remains only a finite-data pattern.

`SOURCE.` Command:

```bash
python3 research/width2_lifting/scripts/audit_m_grid.py \
  --periods 1-4 --maximum-width 6 \
  --table results/exact_transitions.csv \
  --manifest results/certificate_manifest.csv \
  --source-commit ee4631d \
  --json research/width2_lifting/data/m-grid-audit.json \
  --csv research/width2_lifting/data/m-grid-audit-small.csv
```

## Decision

`OBSERVED.` No finite-support infinite counterexample was found; bounded SAT
prefixes were found in abundance. The smallest local finite-state model was
proved insufficient, and finite-prefix-only boundary compression was
refuted.

`SOURCE.` The campaign therefore follows a combination of Branch 2 and
Branch 5: retain the finite-state viewpoint only after adding a sound global
support-edge witness, and document the failed prefix/local-state
formulations so they are not repeated.
