# Hostile invariant tests

## Test domains

`FINITE-EXHAUSTIVE`: `verify_parametric_core.py` uses every committed exact
right word in `R_1,...,R_36` when locating suffix collisions.  It independently
replays the complete left anti-diagonals with `Lambda`.

`FINITE-EXHAUSTIVE`: the K=1,...,36 survival maxima are read from the compact
exact checkpoint and checked to have finite maximum eight.  This is not
extrapolated.

`PROVED`: the period-seven alternating branch is replayed separately in
original Rule 30 coordinates and has infinite left support.

## Results

* `REFUTED`: last-`m` interface suffix as a complete left state, for each
  `1<=m<=10`.
* `REFUTED`: a context-free endpoint charge invariant under all 12 nonempty
  staircase transformations.
* `UNKNOWN`: support-versus-rank growth.
* `UNKNOWN`: a recurring nonzero block on every deep anti-diagonal.
* `UNKNOWN`: a restricted monoid element forcing a nonzero left block.
* `UNKNOWN`: a complete pumping lemma.

## Preserved test packets

The K=17,...,24 exact joint paths and the K=31 and K=37 records cited in the
brief are consistent with the unknown status.  K=17,...,24 are checked from
the committed cascade JSON.  A K=31 bounded record is present in the imported
data.  The compact K=37 manifest and the archived hostile endpoint-quotient
pair are absent, so this campaign does not claim to replay those two packets.

No candidate invariant passed all requested hostile domains.  In particular,
none is promoted to a theorem merely because it survives the available
bounded paths.
