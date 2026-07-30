# Final Pierre manuscript

Build from this directory with:

```bash
make TECTONIC=/tmp/tectonic pdf
```

The expert-reading PDF is `main.pdf`.  The paper is standalone apart from
standard LaTeX packages; its bibliography is `references.bib`.

The focused mathematical validation is:

```bash
cd ../..
PYTHONPATH=src .venv/bin/pytest -q \
  tests/test_p1_exact_research.py \
  research/p_block_lifting/tests \
  research/width2_lifting/tests \
  research/fixed_width_rigidity/tests \
  research/cutoff_path_selection/tests \
  research/cutoff_path_final_closure/tests \
  research/paper_final_pierre/tests

.venv/bin/python research/paper_final_pierre/verify_asymmetric_period_one.py \
  --maximum-parameter 5
```

The certificate grid indices are present in `results/`; the large CNF/DRAT
archive is supplied separately and is not required for the analytic
period-one theorem.
