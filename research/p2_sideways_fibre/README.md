# Rule 30 p=2 phase-paired sideways fibre

## Status

`SOURCE`: This is an isolated research workspace for the genuinely alternating
centre branch of the finite-support period-two centre-trace problem.

`UNKNOWN`: The target statement \(M_2(\ell,r)<\infty\) for every finite support
box is not proved here at workspace creation.

All claims in this directory use one of the labels `SOURCE`, `PROVED`,
`OBSERVED`, `CONJECTURED`, `REFUTED`, or `UNKNOWN`. Bounded computation is
reported as `OBSERVED` or `REFUTED` only; it is not promoted to an unbounded
theorem.

## Scope

The primary state is the exact sideways reconstruction fibre grouped into
spatial pairs. Defect paths and ribbons are secondary diagnostics only.

The two centre phases are treated separately:

* `epsilon = 0`: `010101...`;
* `epsilon = 1`: `101010...`.

The protected inputs are read-only source material. This workspace does not
modify the period-one theorem, certified SAT/DRAT data, or manuscript sources.

## Planned milestones

1. Audit and definitions.
2. Independent literal/Boolean reconstruction kernel and p=1 regression.
3. Alternating completion maps and prefix compatibility.
4. Exact bounded residual signatures.
5. Repeated `00` dynamics and zero-tail analysis.
6. Human proof extraction and hostile audit.

## Reproduction convention

Commands are run from the repository worktree root unless a command says
otherwise. The source revision is recorded in `SOURCE_AUDIT.md` and
`STATUS.md`.
