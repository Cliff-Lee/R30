# Rule 30 p=2 Campaign 1: reverse-tree rank grammar

This standalone workspace reconstructs and analyzes the exact delayed right-window hierarchy from the preserved p=2 synchronization packet.

Main result: the disappearance age of a right-interface word is its exact reverse-tree leaf-pruning rank,

\[
\rho(u)=1+\max(\rho(0u),\rho(1u)).
\]

The campaign does **not** prove p=2. See `reports/FINAL_DECISION.md`.

## Reproduction

Compile the C++ files against `/lib/x86_64-linux-gnu/libz3.so.4`, use `enumerate_windows.cpp` to regenerate the committed compact window sets, then run:

```bash
pytest -q
```
