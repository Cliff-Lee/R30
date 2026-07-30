# Build and verification commands

## Original manuscript

```bash
cd paper
make check-data
make assets
make pdf
```

## Revised manuscript

The revision Makefile uses Tectonic:

```bash
cd paper/original_rule30_revision
make pdf
```

On the audited Ubuntu host, no system TeX installation was initially
available.  The revision was built with the official standalone Tectonic
0.16.9 binary and a temporary cache:

```bash
cd paper/original_rule30_revision
XDG_CACHE_HOME=/tmp/tectonic-cache /tmp/tectonic \
  main.tex --keep-logs
```

The downloaded engine is an environment tool and is not committed.

## Mathematical regression suite

```bash
python3 -m py_compile \
  research/p_block_lifting/experiments/*.py \
  research/p_block_lifting/tests/*.py

python3 -m pytest -q research/p_block_lifting/tests

PYTHONPATH=src python3 -m pytest -q
```

The asymmetric theorem audit alone is:

```bash
python3 -m pytest -q \
  research/p_block_lifting/tests/test_reconstructed_left_word.py \
  -k asymmetric
```

## Repository checks

```bash
git diff --check
git status --short
git status --short --ignored
```
