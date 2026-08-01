# Repository snapshot

Audit time: 2026-08-01 (Asia/Shanghai)

## Instructions audit

- The launch directory was `/Users/cliffpackman/Documents/rule30`.
- That directory is a container for Git worktrees, not itself a Git worktree. It has
  no `.git` entry. It contains `rule30-subproof`, `p2-joint-infinite-core`, and a
  historical `.git-parent-backup` directory.
- A search under both Rule 30 worktrees found no `AGENTS.md` file. The only nearby
  `AGENTS.md` found under `/Users/cliffpackman/Documents` belongs to the unrelated
  sibling repository `/Users/cliffpackman/Documents/enumertive combi` and is not
  applicable here.
- No existing file was modified, removed, stashed, reset, cleaned, or overwritten
  during the audit.

## Campaign worktree

- Working directory: `/Users/cliffpackman/Documents/rule30/p1-left-permutive-family`
- Git repository root: `/Users/cliffpackman/Documents/rule30/p1-left-permutive-family`
- Branch: `research/p1-left-permutive-family`
- Starting commit: `c34c5be72240554b0fdd16eec9bf283194cc6716`
- Starting status: clean (`## research/p1-left-permutive-family`)
- Branch creation: the exact requested branch did not previously exist. It was
  created in a new worktree from `c34c5be`.

## Remote

- `origin` fetch: `https://github.com/Cliff-Lee/R30.git`
- `origin` push: `https://github.com/Cliff-Lee/R30.git`
- Nothing was fetched or pushed during this audit.

## Worktrees at campaign start

| Worktree | Branch | Commit | Status at audit |
|---|---|---|---|
| `/Users/cliffpackman/Documents/rule30/rule30-subproof` | `research/p_block_lifting` | `60df6d9aa06e366c9dccc6f94bc0f2ce9200c96d` | clean; one commit behind its upstream as reported before branch creation |
| `/Users/cliffpackman/Documents/rule30/p1-left-permutive-family` | `research/p1-left-permutive-family` | `c34c5be72240554b0fdd16eec9bf283194cc6716` | clean |
| `/Users/cliffpackman/Documents/rule30/p2-joint-infinite-core` | `research/p2-ordered-factorization` | `61de2f423fd4fd06940ef6dbde4464fdbe61e546` | dirty user work; untouched |

## Uncommitted user work preserved

The p=1 source worktree was clean. The separate p=2 worktree contained the
following user changes at audit time; none has been opened for editing or modified
by this campaign.

Modified:

- `research/p2_ordered_factorization/data/local_algebra.json`
- `research/p2_ordered_factorization/ordered_right_scan.md`
- `research/p2_ordered_factorization/scripts/derive_local_algebra.py`
- `research/p2_ordered_factorization/tests/test_local_algebra.py`

Untracked:

- `research/p2_ordered_factorization/data/interval_algebra_exact_depth1_capped.json`
- `research/p2_ordered_factorization/data/interval_algebra_exact_depth2_capped.json`
- `research/p2_ordered_factorization/data/joint_depth2_lifting_search.json`
- `research/p2_ordered_factorization/data/lifting_candidate_search.json`
- `research/p2_ordered_factorization/data/restricted_joint_profiles_K17_K24.json`
- `research/p2_ordered_factorization/interval_algebra_definition.md`
- `research/p2_ordered_factorization/interval_algebra_results.md`
- `research/p2_ordered_factorization/lifting_candidate_protocol.md`
- `research/p2_ordered_factorization/restricted_joint_calculation.md`
- `research/p2_ordered_factorization/scripts/analyze_restricted_joint_profiles.py`
- `research/p2_ordered_factorization/scripts/build_interval_algebra.py`
- `research/p2_ordered_factorization/scripts/check_idempotent_pumping.py`
- `research/p2_ordered_factorization/scripts/check_joint_depth2_lifting.py`
- `research/p2_ordered_factorization/scripts/check_lifting_candidate.py`
- `research/p2_ordered_factorization/tests/test_idempotent_pumping.py`
- `research/p2_ordered_factorization/tests/test_interval_algebra.py`
- `research/p2_ordered_factorization/tests/test_joint_depth2_lifting.py`
- `research/p2_ordered_factorization/tests/test_lifting_candidate.py`
- `research/p2_ordered_factorization/tests/test_restricted_joint_profiles.py`

## Newest committed p=1 manuscript

The newest committed complete p=1 manuscript found across all refs is:

- Commit: `c34c5be72240554b0fdd16eec9bf283194cc6716`
- Ref at audit time: `origin/rule30-paper-final-pierre`
- Subject: `Finalize asymmetric Rule 30 manuscript for expert review`
- Source: `paper/final_pierre/main.tex`
- Bibliography: `paper/final_pierre/references.bib`
- Committed PDF: `paper/final_pierre/main.pdf`
- Proof/audit support: `research/paper_final_pierre/`

This commit descends from the audited p=1 theorem commit `83d77bb` and adds the
asymmetric expert-review manuscript and its claim-verification material. It is the
baseline; the campaign will not overwrite it.

## Recent branches (newest first at audit time)

| Branch/ref | Commit | Most recent subject |
|---|---:|---|
| `research/p2-ordered-factorization` | `61de2f4` | Start ordered factorization campaign with exact local algebra |
| `research/p2-joint-infinite-core` | `1a6a44a` | Define exact p2 joint tree and record unresolved nested core |
| `origin/research/p2-joint-infinite-core` | `1a6a44a` | same |
| `research/p2-window-rank-grammar` | `e1044e5` | Preserve reverse-tree rank grammar campaign |
| `origin/research/p2-window-rank-grammar` | `e1044e5` | same |
| `origin/research/p2_sideways_fibre` | `1164258` | Complete hostile p2 fibre audit |
| `research/p1-left-permutive-family` | `c34c5be` | Finalize asymmetric Rule 30 manuscript for expert review |
| `origin/rule30-paper-final-pierre` | `c34c5be` | same |
| `origin/paper/rule30-obstruction-integration` | `ce7577c` | Integrate sharp period-two lifting obstruction into Rule 30 paper |
| `origin/research/p_block_lifting-final-campaign` | `6c12779` | Establish obstruction to period-two block lifting |
| `origin/paper/original_rule30_revision` | `3a3647f` | Tighten original Rule 30 proof and develop structural results |
| `origin/research/p_block_lifting` | `3b8c523` | Complete p2 completion-map structural stage |
| `research/p_block_lifting` | `60df6d9` | Checkpoint before moving p_block_lifting to Ubuntu |
| `theorem/p1-exact` and `lean-period-one` | `83d77bb` | Prepare manuscript for external review |
| `main` / `origin/main` | `7e7258a` | Add certificate-verified Rule 30 transition table |

## Recent tags (newest first at audit time)

| Tag | Tagged release subject |
|---|---|
| `v0.1-expert-review` | Working draft sent for specialist review |
| `v0.6-external-review` | External review draft of exact period-one theorem |
| `v0.5-integrated-preprint` | Theorem-led manuscript with audited period-one result and certified higher-shift computations |
| `v0.4-p1-audited` | Audited proof of `M(1,W)=W`, extremizer enumeration, and prior-art review |
| `v0.3-p1-proof-draft` | Standalone draft proof that `M(1,W)=W` with extremizer enumeration |
| `v0.2-encoding-correctness` | Proved iff correctness of the finite Rule 30 CNF encoding and completed manuscript consistency audit |
| `v0.1-certified-240` | 240 exact transitions independently verified with plain-DRAT certificates |

## Preservation boundary

- The immutable baseline for this campaign is commit `c34c5be`, especially
  `paper/final_pierre/` and `research/paper_final_pierre/`.
- All new campaign material belongs under
  `research/p1_left_permutive_family/`.
- Existing p=2 directories, including `research/p_block_lifting/`,
  `research/width2_lifting/`, the newer p=2 campaign branches, and the dirty
  `p2-joint-infinite-core` worktree, are outside the edit scope.
