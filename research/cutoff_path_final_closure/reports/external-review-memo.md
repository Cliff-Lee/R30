# External review memo

## Requested review

This package does **not** claim to solve Rule 30 Problem 1.  Please review the
following limited statements.

### 1. Positive fallback

Check the proof in `theory/positive-fallback-bound.md`, especially:

* exact left-edge propagation under the repository convention;
* the defect at \(L-H-p\);
* use of centre agreement to exclude coordinate zero;
* the inclusive bound \(H\le L-p-1\).

### 2. Collision classification

Check `theory/collision-trichotomy-independent-proof.md`:

* nested raw endpoints;
* strict-interior nonrecurrence;
* left/right clipped ballistic motion;
* negative `001` substitution;
* positive `100` asymmetry;
* \(p=1,W=0\), short horizons, and support endpoints.

### 3. Local collision witnesses

Replay:

```bash
.venv/bin/python \
  research/cutoff_path_final_closure/scripts/replay_local_collision_cycles.py
.venv/bin/python \
  research/cutoff_path_final_closure/scripts/verify_artifacts.py
```

Confirm that every stored path is:

* a genuine finite-support Rule 30 product defect path;
* centre-agreeing through its cutoff;
* collision-bearing;
* not the deterministic selector.

### 4. Negative conclusion

Check that the package never infers a selector counterexample from a
nonselected path and never infers an unbounded theorem from the adversarial
audit.

### 5. Remaining lemma

Assess whether the terminal shielding lemma in
`theory/remaining-open-core.md` is genuinely narrower or merely a restatement.
The specific desired content is propagation of a closer companion defect
through all intervening \(-1\) gates to the cutoff.

## Questions for the reviewer

1. Is there a known global order invariant for left-permutive product
   spacetime defects that controls successive \(-1\) gates?
2. Can closest-negative frontier flights be organized into a noncrossing
   family whose terminal order is preserved?
3. Does a repeated full clipped label retain any sideways-reconstruction
   datum not captured here?
4. Is the local-impossibility result sufficiently reusable to merit a short
   note?

## Claimed status

```text
UNKNOWN_WITH_EXHAUSTED_CURRENT_ROUTES
```

Any stronger interpretation is contrary to this package.
