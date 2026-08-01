# Left support versus reverse rank

## Exact target

For an infinite interface `s`, reconstruct the left initial blocks by (3)--(6)
and define

\[
\ell(s)=\sup\{j\ge1:C_j(0)\ne00\}.
\]

For a finite word `u`, let `rho(u)` be its exact disappearance age in the
right reverse tree.  A support-versus-rank theorem strong enough for p=2 would
give `f(d)->infinity` and prove that every exact joint state surviving reverse
age `d` has `ell(s)>=f(d)`.  Equivalently, every finite-left forced interface
would eventually have a window `s_d...s_{d+L-1}` absent from `W_d(L)`.

## Proved statements

`PROVED`: if a finite-support counterexample exists, its interface satisfies

\[
s_ds_{d+1}\cdots s_{d+L-1}\in W_d(L)
\]

for every `d,L`.  This is the necessary projection (12) of the exact joint
tree.

`PROVED`: the alternating interface has infinite reverse rank and infinite
left support.  It is therefore a positive base case for the desired
implication, not a counterexample to it.

`FINITE-EXHAUSTIVE`: the preserved exact-prefix calculation eliminates every
left block-support bound `1<=ell<=36`.  Its maximum additional zero-tail
survival over that finite range is eight, attained at `ell=9`.  This is a
bounded theorem about those support bounds and does not define `f(d)`.

## Candidate invariants and hostile tests

1. **Fixed suffix state.** `REFUTED` for each width 1 through 10 by exact
   right-realizable pairs.  At width 10 the pair
   `011010101010 / 101010101010` shares its last ten symbols but requires
   different next left symbols.

2. **Uniform ten-step death.** `REFUTED` by the inherited hostile result named
   in the campaign brief.  The bounded maximum eight through support 36 does
   not revive this false lemma.  Its compact witness artifact is absent from
   the imported bundle, so the present campaign does not use it quantitatively.

3. **Endpoint charge.** `REFUTED` for a charge invariant under every local
   staircase map: the transformation semigroup contains every constant map.
   A restriction to the genuine joint core remains `UNKNOWN`.

4. **Linear nonzero-support growth.** `UNKNOWN`.  The preserved cascades are
   irregular in the support bound and supply no monotone recurrence.

5. **Pumping a new nonzero block from each reverse layer.** `UNKNOWN`.  No
   pumping state has been proved complete, and the hostile suffix pairs show
   why a width-ten state is insufficient.

## Strongest conclusion

`UNKNOWN`: no unbounded function `f(d)` has been proved.  The exact obstacle
is not a failed inequality on a known state space; it is the lack of a
complete compression of the growing joint state on which such an inequality
could be inductively propagated.

The single smallest useful lemma remains:

> Every finite-left interface has a finite-rank window at its corresponding
> reverse age, unless it is eventually alternating.

This statement is sufficient, agrees with every preserved bounded path, and
would finish p=2 because the alternating completion is already excluded.  It
is not proved here.
