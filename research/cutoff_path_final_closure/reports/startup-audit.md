# Startup and inheritance audit

## Repository state

`PROVED.` The closure campaign started from the requested clean inherited
state:

```text
repository:       /home/cliff/R30
inherited branch: rule30-cutoff-path-selection
inherited HEAD:   a8bf370d671492dd81c432d8ec424155a8ad8983
new branch:       rule30-cutoff-path-final-closure
initial status:   clean
AGENTS.md:        none found
```

No reset, checkout of individual files, or manuscript edit was performed.

## Software

```text
Python: 3.12.3
pytest: 9.1.1
```

No optional mathematical or graph package was installed.

## Inherited artifact hashes

```text
e3b8d6a488eae7f85649e9cb96059881d1708703df0fda063c69ae02a8273d48  research/cutoff_path_selection/data/outward-selector-audit.json
cbaf0f6022ede24a7ff318cbafc83cd2d0d4db980a8e14dcbe9c9d8d93e37e92  research/cutoff_path_selection/scripts/outward_selector.py
1cd4a841065a169cd68a9cff4299fff4e0ce95f8b2a4008748129764f3866603  research/fixed_width_rigidity/theory/finite-horizon-causal-paths.md
```

## Material read in full

* `research/cutoff_path_selection/reports/final-assessment.md`
* `research/cutoff_path_selection/theory/outward-selector-conjecture.md`
* `research/cutoff_path_selection/theory/exchange-lemma.md`
* `research/cutoff_path_selection/theory/rerouting-obstruction-atlas.md`
* `research/cutoff_path_selection/reports/optimal-multiplicity-table.md`
* `research/fixed_width_rigidity/theory/finite-horizon-causal-paths.md`
* the inherited literal simulator, selector, packed simulator, and tests.

## Independently reconstructed conventions

`PROVED.`

* The local rule is
  \(f(l,c,r)=l\oplus(c\lor r)\).
* Packed bit \(j\) represents coordinate \(-W+j\); bit \(W\) is the centre.
* Reflection is not a Rule 30 symmetry.
* A child at \((i,t)\) has geometric parent candidates
  \(i-1,i,i+1\) at time \(t-1\).
* An arrival is charged exactly when
  \(|i_t|\geq|i_{t-1}|\).
* The phase of an arrival at time \(t\) is \(t\bmod p\).
* The clipped earlier-component cone is
  \([i-t,i+t]\cap[-W,W]\), represented by `None` when empty.
* The target is the closest negative cutoff defect when one exists,
  otherwise the closest positive defect.
* For a negative target the outward parent is the minimum-coordinate
  available parent; for a positive target it is the maximum-coordinate
  parent.
* A collision is equality of two cone-phase labels attached to two charged
  arrivals.  Uncharged vertices do not receive labels relevant to the
  cutoff bound.

The independent convention test owns its simulator and selector and compares
them against inherited code only at the end.

## Inheritance decision

`PROVED.` No inherited theorem or coordinate inconsistency was found during
startup.  The campaign may use the finite-horizon cutoff theorem as proved
infrastructure while independently auditing every new collision claim.
