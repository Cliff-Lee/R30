# Exact eight-rule period-one horizon theorem

Status: `PROVED`, conditional only on the preserved Rule 30 theorem and the
Rule 120 forced-column input whose status is `FINITE-CASE PROVED`.

For a family rule `F`, define `M_1^F(ell,r)` by the preserved manuscript's
enclosing-box and inclusive-horizon convention, with the additional explicit
conventions `sup(empty)=-1` and an unbounded supremum equal to `infinity`.

## Theorem

For every `ell,r>=0`:

```text
Rule 30:
  r=0, ell even:                         ell
  r=0, ell odd:                          ell-1
  r>=1:                                  max(ell,r-2)

Rule 60:                                 infinity

Rule 90:
  ell,r>=1:                              infinity
  min(ell,r)=0, n=max(ell,r):
      n       if n=2 mod 3,
      n-1     otherwise

Rule 120:
  r>=1:                                  infinity
  r=0, ell<=2:                           ell-1
  r=0, ell>=3:                           5(floor(ell/5)+1)-2

Rule 150:                                infinity

Rule 180:
  r>=1:                                  infinity
  r=0:                                   max(0,ell-1)

Rule 210:
  ell,r>=1:                              infinity
  r=0:                                   ell-1
  ell=0, r>=1:                           r-2

Rule 240:
  r>=1:                                  infinity
  r=0:                                   ell-1.
```

The formulas include negative-one values when the first comparison fails for
every nonzero row in the box.

## Proof

The Rule 30 row is exactly Theorem `thm:asymmetric` of the preserved
manuscript.  Rules 60 and 150 have constant-one singleton witnesses in every
box.  The witnesses `e_-1+e_1` for Rules 90 and 210 and `e_1` for Rules 120,
180, and 240 prove every displayed infinite region; their all-time proofs are
in `eternal_witnesses.md`.

It remains to prove the finite boundary boxes.  On `[-ell,0]`, the triangular
one-sided lemma and exact fibres in `one_sided_fibres.md` say that the first
forced one beyond the left boundary determines the constant-one branch, while
the constant-zero branch is at most `ell-2`.  Reading the eight fibre words
gives every `r=0` formula above.  Rule 90 commutes with reflection, so the same
formula holds on `[0,r]`.

For Rule 210 on `[0,r]`, a row with occupied centre cannot pass even its first
comparison: `f_210(0,1,c)=0`.  If the centre is initially zero, let `L>=1` be
the leftmost occupied site.  Rule 210 has `f_210(0,0,1)=1`, so its left edge is
exactly `L-t`; the trace is zero through time `L-1` and one at time `L`.
Its agreement horizon is `L-2<=r-2`, with equality for `e_r`.

These cases exhaust the complement of the proved infinite regions and finish
the theorem.

## Consequences

Rule 30 is the unique one of the eight rules for which `M_1^F(ell,r)` is finite
in every enclosing box.  This uniqueness uses an unbounded proof for Rule 30
and eternal symbolic witnesses for the other seven; it is not inferred from
the bounded rectangle.

The exact Rule 30 formula is not a consequence of left permutivity alone.  The
triangular reconstruction is universal, the reduction to a first omitted
one is common to every zero-right-tail boundary box, and the alternating
constant-one fibre plus the prefix-OR zero-fibre identity are specific to Rule
30.  In particular the last identity is what produces the sharper asymmetric
maximum when positive initial data are allowed.
