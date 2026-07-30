# Final bounded p-block-lifting campaign

This campaign identifies the exact useful boundary:

- **PROVED:** a genuine width-two temporal trace reconstructs uniquely to
  the left;
- **PROVED:** a centre trace alone has continuum many full-shift completions;
- **REFUTED:** on the unrestricted full shift, an exact period-two centre
  need not have an eventually-period-two neighbour;
- **OPEN:** the two-sided finite-support and eventual-zero-tail questions.

The obstruction is the explicit spatially seven-periodic lift documented in
`ring_witness_scope.md`. No new SAT search was needed.

## Reproduction

```bash
python3 research/p_block_lifting/final_campaign/experiments/verify_lifting_boundary.py \
  --max-ring 8 \
  --emit research/p_block_lifting/final_campaign/data/lifting_boundary_report.json

python3 -m pytest -q research/p_block_lifting/final_campaign/tests
python3 -m pytest -q research/p_block_lifting/tests
```

For the existing depth-200 certificate commands, see
`../certs/README.md`. The large DRAT files and witness reports are
intentionally ignored local artifacts and are not duplicated here.

Read first:

1. `final_decision.md`
2. `ring_witness_scope.md`
3. `lifting_boundary_matrix.md`
4. `hostile_review.md`
5. `manuscript_patch.tex`
