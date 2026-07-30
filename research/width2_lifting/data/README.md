# Curated data manifest

`SOURCE.` Every JSON artifact records its model, boundary condition, parameter
range, source commit, command, seed, and independent validation. CSV files are
compact projections of the corresponding JSON.

`SOURCE.` SHA-256 values:

| artifact | SHA-256 |
|---|---|
| `periodic-ring-summary.json` | `9bafc0e00ab11b429f93d42fcbc28b9429feeaa67bab599bf8e37b800c6ac608` |
| `periodic-ring-mappings.csv` | `762591417f1f5c1f4944e0393e4876b01fb48f0f92c2602dc1560c2c0fe6379e` |
| `finite-prefix-density-period7.json` | `830c5a8345efdf62bbaba038c852160bccc73e13e380016d52ed39f805450c19` |
| `neighbour-transducer.json` | `4f8e911b607d8869ba003c62901e1caae5e7dcb573e2f71bf829855cfed29ea8` |
| `neighbour-transducer.csv` | `22350d4be57a9e2e123e7958ebccc17f0d34cf3e1f62d4ca44300abaaca13fbf` |
| `compatibility-prefix-counts.json` | `3257b66d5f8d3edaaf4f18ae1e78470babec14f052047906e8a31f15cf0f3348` |
| `compatibility-prefix-counts.csv` | `0e26a375818390cc51e34f544f07356ae6e701ee6c504acdf1421fb485e4e430` |
| `m-grid-audit.json` | `a2c3fcef00cf3bdf581928c119271d35cdae5fa03b912733b7a6b915cd2f7dac` |
| `m-grid-audit-small.csv` | `dbdeb355aed8f0fdf8c2178f0b8c0be1ac17fe558b637a99da71dca6f0694515` |
| `finite-support-grid-T0.json` | `ace0c213ea84eaf1b1adedc40b26a3d2b9d5e3969ca15663a3cf903a3d9b7cde` |
| `finite-support-grid-T0.csv` | `f15c43b3404034dc4c1225c600cdd955d1d44c3eecb11c6fb4f57b4b9c1e7c4e` |
| `finite-support-grid-T1.json` | `d8d15c46f8bba14736bb84ef36d747b277f6bcb396cf9bb497f6e3f894ff066b` |
| `finite-support-grid-T1.csv` | `e2a897213ccfacba2847c87c0f774898776b648cbc75988607a655a41b36dff9` |
| `finite-support-grid-T2.json` | `9e8e440abbb2f061c6efb9b821b394b66bac7fe6940de6d521fa38f09bab1afb` |
| `finite-support-grid-T2.csv` | `ac02e552463f99775ace2612d723c348e9bd885fb78884c56bf9748c01d648a6` |
| `finite-support-grid-short-T0.json` | `15f35d5dae311c4ebb3bdab9988cc9b96210e05adabf9b4a3fd3c2d6d97c04ff` |
| `finite-support-grid-short-T0.csv` | `dc1f1443d18a8ae7b52862e98b38c43dfd57729a13889bbec9f20dbbdbad0f7b` |
| `finite-support-grid-short-LR12-T0.json` | `ed4c0de9d645f09c1fdee08e10a7e849988ae7ef9613d3fe372c838955c4174c` |
| `finite-support-grid-short-LR12-T0.csv` | `147e334e27c6cbdbc51e3a19122db878166ce894e7db6fb0b273e86b75c225bb` |

`OBSERVED.` The complete finite-support grids contain 8476 solver cases, of
which 3080 are replay-verified SAT and 5396 are
solver-UNSAT; the \(L,R\le6\) short grid is a subset of the \(L,R\le12\)
parameter domain but was run independently, so these totals count duplicated
parameter cases.

`SOURCE.` No temporary CNF from a grid case is retained. The two selected
certificate cases and their proof artifacts are under `../certificates/`.

`SOURCE.` The data are reproducible from `../scripts/`; they are retained
because they are the curated finite campaign record and include all bounded
SAT witnesses.
