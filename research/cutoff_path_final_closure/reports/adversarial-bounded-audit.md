# Adversarial bounded selector audit

## Result

`PROVED_BOUNDED.` No deterministic outward-selector collision was found in
the closure domains.

The audit processed:

* 2,883,527 exhaustively enumerated configuration-period pairs;
* 3,072 deterministic hostile wide-support samples;
* 2,894,188 admissible inclusive cutoffs in total;
* 312,858 charged selector arrivals.

Every tested selector path had maximum charged cone-phase multiplicity one.
This is bounded evidence and proves no unbounded selector theorem.

## Domains

| domain | mode | configuration-periods | cutoffs | collisions |
|---|---:|---:|---:|---:|
| \(7\le p\le10,\ 0\le W\le8\) | exhaustive | 699,012 | 706,071 | 0 |
| \(11\le p\le12,\ 0\le W\le7\) | exhaustive | 87,364 | 85,278 | 0 |
| \(p=2,W=10\) | exhaustive | 2,097,151 | 2,097,285 | 0 |
| \(p=2,3;\ W=12,16,20\) | 512 hostile words/case | 3,072 | 5,554 | 0 |

The \(p=2,W=10\) row is the complete first width beyond the inherited
\(p=2,W=9\) hostile audit.

The wide samples include:

* all singleton rows until the sample cap;
* dense complements of singleton rows;
* one-sided filled intervals;
* alternating rows;
* symmetric pairs;
* deterministic pseudorandom rows with seed 20260730.

They are not exhaustive.

## Structurally relevant coverage

Across all domains:

| event | count |
|---|---:|
| negative selected target | 2,892,526 |
| positive fallback target | 1,662 |
| both target signs present at cutoff | 2,890,864 |
| opposite-radius target tie present | 1,334,584 |
| selector parent choice with multiple real parents | 356,727 |
| charged empty cone | 1,544 |
| charged full cone | 187 |
| charged proper negative clipped cone | 21,055 |
| charged proper strict-interior cone | 290,072 |
| cutoffs continuing after first full selector cone | 14 |
| charged proper positive clipped cone | 0 |

The audit therefore exercised empty, full, negative proper, target-tie, parent
tie, positive-fallback, sparse, dense, symmetric, and asymmetric regimes.
The zero proper-positive count is an `OBSERVED` asymmetry, not an exclusion
theorem.

The maximum tested certified horizon was 33, in the sampled \(p=2,W=20\)
case.  The largest selector charge count was 10.

## Independence

The fast orbit generation reuses the inherited packed Rule 30 implementation.
For 424 configurations spread over every case, the complete defect layers and
first-failure horizon were compared with the closure campaign's literal
sparse simulator.

The selector, target tie rule, cone labels, charge predicate, and collision
classification use the independently written closure implementation.

The test suite additionally compares packed and literal defect layers
exhaustively for \(W\le2,p\le3\).

## Reproduction

```bash
.venv/bin/python \
  research/cutoff_path_final_closure/scripts/adversarial_selector_audit.py \
  --sample-size 512
```

Machine-readable results, exact per-case counts, source commit, source script
hash, input-table hash, seed, and conventions are stored in:

```text
research/cutoff_path_final_closure/data/adversarial-audit-summary.json
```

## Interpretation

`OBSERVED.` The selector remains exceptionally robust across every tested
failure-seeking regime.

`UNKNOWN.` The audit gives no control for arbitrary \(p,W,H\).  The real
nonselected collision cycles demonstrate that absence is specific to global
target selection, not a generic scarcity of locally valid collisions.

No further broad enumeration is justified: the remaining obligation is the
negative closest-target ancestry lemma.
