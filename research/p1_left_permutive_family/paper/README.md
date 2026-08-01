# Period-one left-permutive ECA paper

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

The preserved Rule 30 manuscript is `paper/final_pierre/main.tex`; this paper
does not modify it.
