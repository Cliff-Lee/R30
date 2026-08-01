# Canonical indexing conventions for family experiments

Status: `FIXED FOR THIS CAMPAIGN`.

1. Coordinates increase from left to right.
2. At output site `i`, `(a,b,c)=(x_(i-1),x_i,x_(i+1))`.
3. The Wolfram bit index is `4a+2b+c`; displayed words run from neighbourhood
   `111` down to `000`.
4. A row in the asymmetric box `(ell,r)` is any **nonzero** configuration with
   support contained in `[-ell,r]`.  Neither endpoint is required to be one.
5. The centre trace is `c(t)=F^t(x)_0` for `t>=0`; the initial centre is
   `c(0)`.
6. Inclusive horizon `H` means `c(t)=c(t+1)` for every `0<=t<=H`.  It contains
   `H+1` comparisons and needs trace values at times `0,...,H+1`.
7. If the first failure occurs at time `tau`, the row's horizon is `tau-1`.
   In the experiment layer, `-1` therefore means that `c(0)!=c(1)`.  This
   extends the manuscript's nonnegative horizon for diagnostic purposes and
   avoids leaving an empty finite box maximum implicit.
8. Failure not observed by a finite comparison limit is **right-censored**, not
   infinite.  Infinity is emitted only when a separate exact mechanism supplies
   a trace constant for all time.
9. The sparse direct evaluator and recursive light-cone evaluator must agree on
   every retained witness.  The latter derives `g` from `a=0` truth-table bits
   and never constructs whole spacetime rows.
10. A finite constant suffix supplies only a bounded candidate preperiod.  It
    is never reported as an unbounded eventually constant trace without proof.

These conventions are implemented in `experiments/ca.py`; tests cover time
zero, time one, empty and singleton rows, asymmetric boxes, orientation, and
independent witness replay.
