# Reproducibility protocol

1. Work from a recorded Git commit and clean environment.
2. Install the editable project with the `dev` extra and run `pytest`.
3. Run `cross-check` with a recorded seed and adequate trials.
4. Use one new output directory per sweep. The manifest records the parameter
   grid and base seed; each task seed is a stable SHA-256 derivation of the
   parameter tuple.
5. Preserve all per-run JSON files and the summary CSV. Do not edit a JSON
   result in place.
6. For important points, reproduce with both Z3 and CaDiCaL/DIMACS.
7. For bounded UNSAT claims, archive a checked proof certificate as described
   in `evidence-status.md`.
8. Build Lean definitions with `cd lean && lake build`; record the toolchain
   pin and Lake output.

Multiprocessing uses Python's `spawn` context. Workers compute only; the parent
publishes artifacts atomically, preventing partial JSON from being mistaken for
a complete run. Resume mode accepts only parseable per-run JSON artifacts and
recomputes the CSV from those records.

