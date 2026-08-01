# Interruption recovery audit

Audit time: 2026-08-01 (Asia/Shanghai)
Disposition: `RECOVERED IN PLACE; NO RESET, CLEAN, STASH, OR DISCARD`

## Git and process state

- Current directory: `/Users/cliffpackman/Documents/rule30/p1-left-permutive-family`
- Repository root: `/Users/cliffpackman/Documents/rule30/p1-left-permutive-family`
- Branch: `research/p1-left-permutive-family`
- Commit: `c34c5be72240554b0fdd16eec9bf283194cc6716`
- Git status: the sole change is the untracked campaign tree
  `research/p1_left_permutive_family/`; there are no tracked modifications.
- Recent diff: `git diff --stat` and `git diff --
  research/p1_left_permutive_family` are empty because every campaign artifact
  is new and untracked.  The campaign contains 1,457 lines in 12 source/note
  files before this recovery note, plus Python bytecode caches produced by the
  completed test runs.
- Worktree isolation is intact.  The separate p=2 worktree remains at
  `/Users/cliffpackman/Documents/rule30/p2-joint-infinite-core` on
  `research/p2-ordered-factorization`; it was not modified or used as
  mathematical input.
- Running-process audit: no Python, pytest, unittest, or campaign process was
  alive.  The only process lines returned were the audit shell and its `rg`
  filter.

## Artifact inspection

Every text source under the campaign directory was enumerated, counted, and
hashed.  The following completed artifacts are present and readable:

- `STATUS.md`;
- repository, exact-definition, literature, indexing, and rule-catalogue notes;
- `references.bib`;
- the generic CA module, bounded classifier, and 10 focused tests.

The Rule 60 correction is present in all three required places:

1. `notes/rule_catalogue.md` proves that the singleton at the origin has an
   identically one centre trace;
2. `experiments/classify.py` returns `{0}` as Rule 60's structural infinite
   witness in every box;
3. `experiments/tests/test_ca.py` replays that witness and checks the
   `INFINITY_PROVED` status in box `(0,0)`.

The `__pycache__` files are generated caches, not research artifacts.  They
were left untouched during recovery and will be excluded before completion.

## Command recovery

All tool commands from the prior session that returned output had completed.
In particular:

- the `0<=ell,r<=4` bounded rectangle completed;
- the targeted one-axis diagnostics completed;
- the Rule 60 correction patch completed;
- the corrected 10-test suite completed successfully;
- the final diagnostic printed five-time blocks for the boundary columns of
  Rules 90, 120, 150, and 180 and exited normally.

The turn was interrupted **after** that final diagnostic.  No shell command was
terminated and no write was in progress.  The first incomplete task was the
mathematical formulation of the `C_1` boundary-column classification; no note,
certificate module, or STATUS entry for that task existed at recovery time.

## Recovery verification

- Campaign focused tests: 10 passed.
- Preserved final-manuscript claim tests: 3 passed.
- Independently replayed exact witnesses through time 64 with both the sparse
  spacetime and recursive light-cone evaluators:
  Rule 60 `{0}` (constant one), Rule 90 `{-1,1}` (constant zero), Rule 120
  `{1}` (zero), Rule 150 `{0}` (one), Rule 180 `{1}` (zero), Rule 210
  `{-1,1}` (zero), and Rule 240 `{1}` (zero).
- Independent local Rule 60 check:
  `f(0,1,0)=f(0,1,1)=1`, so the zero left half-line and occupied origin force
  the centre to remain one.

No completed work was recreated or overwritten.
