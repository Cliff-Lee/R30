# Manuscript build

The numerical tables and figures are generated from repository artifacts. The
generator validates the 240-row grid, the `M+1` transition convention, manifest
correspondence, and certificate statuses before writing anything.

```bash
cd paper
python3 -m pip install -r requirements.txt
make check-data
make assets
make pdf
```

`tables/exact_horizons.tex`, `tables/certificate_summary.tex`,
`tables/bound_summary.tex`, and the PDFs under `figures/` are generated files.
The defect-frontier figure reads the existing
`results/longest_lived_diagrams/p02-W20-H033-analysis.json`; it does not solve a
new instance or evolve a new configuration. `make pdf` writes `main.pdf`.
