# Startup audit

Date: 2026-07-30 (Asia/Shanghai).

## Repository

- Repository: `/home/cliff/R30`
- Starting branch: `research/p_block_lifting`
- Starting HEAD: `2788571a6533667e40b4fdf7921888cf2adcc2cc`
- Campaign branch: `research/p_block_lifting-final-campaign`
- Required ancestor: `60df6d9`; `git merge-base --is-ancestor 60df6d9
  HEAD` returned success.
- The tracked worktree was clean. The only ignored research artifacts were
  the two depth-200 DRAT files, `experiments/__pycache__/`,
  `tests/__pycache__/`, and `tmp/`.
- Remote: `origin`, `https://github.com/Cliff-Lee/R30.git`.
- No `AGENTS.md` was found.

The ignored DRAT proofs, witnesses, JSON reports, caches, and solver outputs
were preserved. No file outside `research/p_block_lifting/` was changed.

## Host and tools

- Linux `7.0.0-28-generic`, x86-64
- Intel Core i7-14700KF: 20 physical cores, 28 logical CPUs
- RAM: 62 GiB total, 50 GiB available at startup; swap 8 GiB unused
- Python 3.12.3; pytest 9.1.1
- CaDiCaL 3.0.0
- `/home/cliff/opt/bin/drat-trim` available
- PySAT, Z3, `dd`, NumPy, and SymPy were not installed

## Baseline verification

`python3 -m py_compile` succeeded for all existing experiment and test
modules. The unchanged test suite reported `24 passed in 2.32s`.

The depth-200, `e=50`, prime6 proofs were independently rechecked:

| phase | variables | clauses | drat-trim |
|---|---:|---:|---|
| `01` | 40,401 | 240,352 | `s VERIFIED` |
| `10` | 40,401 | 240,352 | `s VERIFIED` |

The saved `e=200` assignments for both phases were reparsed, every CNF
clause was checked, and the initial row was replayed through a literal Rule
30 evolution. Both returned `VERIFIED`.

## Verified research baseline

- **PROVED:** the exact finite-height column graph and the
  globally-period-two quotient are different objects.
- **PROVED:** an SCC claim in the global quotient does not apply to a
  spacetime with only one period-two column.
- **SOURCE / PROVED SPECIALIZATION:** Kopra's reconstruction uses a
  width-two trace; the Rule 30 inverse contains both the centre and its right
  neighbour.
- **PROVED:** centre periodicity alone does not supply the width-two
  hypothesis.
- **REFUTED (unrestricted full shift after the lift proved in this
  campaign):** a period-two centre need not have an eventually-period-two
  right neighbour.
- **PROVED FINITE CHECKS:** the inverse table, 128 assignments per phase,
  literal finite-support evolutions, 64 defect pairs, and small SAT/BDD-style
  cross-checks are present and pass their tests.
- **UNKNOWN:** sampled interior depth-200 zero-tail instances remain
  UNKNOWN. The rigorous minimum-entry interval remains `[51,200]`.
- **PROVED:** the period-one theorem remains the cleanest positive theorem
  for the paper.
