# Period-one horizons and constant fibres paper

Build from this directory:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

Clean TeX intermediates without removing `main.pdf`:

```bash
latexmk -c main.tex
```

Run the paper claim tests from the repository root:

```bash
PYTHONPATH=src python3 -m unittest discover \
  research/p1_left_permutive_family/paper/tests -v
```

Run the full campaign suite:

```bash
python3 -m unittest discover \
  research/p1_left_permutive_family/experiments/tests -v
```

Run the campaign, manuscript, and inherited Rule 30 checks together, and print
the Python version, repository commit, test counts, elapsed time, and canonical
Rule 120 certificate digest:

```bash
python3 research/p1_left_permutive_family/experiments/verify.py
```

The supplement is the complete `research/p1_left_permutive_family/` directory,
not just the PDF.  External circulation should include that directory in a
repository commit or frozen archive so the reported certificate and tests can
be reproduced.  The preserved Rule 30 manuscript is
`research/paper_final_pierre/main.tex`; this paper does not modify it.
