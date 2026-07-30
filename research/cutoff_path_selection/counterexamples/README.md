# Counterexample policy and index

Every item here is a counterexample to a stated selector or abstract path
claim.  No finite-support counterexample to S1 was found.

| ID | Class | Refuted claim | Smallest status |
|---|---|---|---|
| O1 | synthetic layered DAG | Phase-2 geometric axioms alone imply S1 | explicit family |
| O2 | finite-support Rule 30 | every minimum path is injective; equal-label cycle deletion | inherited smallest known, \(p=2,W=9\) |
| O3 | finite-support Rule 30 | positive tie-broken nearest target always works | first exact hostile witness |
| O4 | finite-support Rule 30 | some globally nearest-radius target always works | first exact hostile witness |

Machine-readable witnesses and provenance are in:

```text
research/cutoff_path_selection/data/exchange-audit.json
research/cutoff_path_selection/data/minimum-scope-p2-w9.json
research/cutoff_path_selection/data/tie-target-p2-w9.json
research/cutoff_path_selection/data/side-target-p2-w9.json
```

All stored Rule 30 paths were replayed with the independent literal simulator.
For O3, all 4,955 paths were explicitly enumerated.  For O4, all 11,676 paths
at \(H=12\) were explicitly enumerated.

`UNKNOWN.` S1, S2, and S3 remain open.
