# SAT encoding and audit notes

Parameters are a shift `p >= 1`, support half-width `W >= 0`, and agreement
horizon `H >= 0`. Variables `r_t_i` represent `F^t(x)[i]` only for
`-W-t <= i <= W+t` and `0 <= t <= H+p`.

The constraints are:

1. the disjunction of all `r_0_i` is true;
2. there are no time-zero variables outside `[-W,W]`, so every missing parent
   is the constant zero;
3. every later variable satisfies
   `r_(t+1)_i = r_t_(i-1) XOR (r_t_i OR r_t_(i+1))`;
4. `r_s_0 = r_(s+p)_0` for every `0 <= s <= H`.

Z3 uses the Boolean formula directly and retains the solver while new time
layers and equalities are appended. The DIMACS generator is deliberately
separate: for each local relation it forbids all eight invalid assignments of
the four input/output bits (with impossible constant-zero assignments removed).

DIMACS comments map every initial coordinate to its variable number. A CaDiCaL
`v` model can therefore be decoded without Z3. Regardless of backend, a SAT
model is accepted only after both simulators agree on every row through `H+p`
and both traces satisfy all `H+1` centre equalities.

Solver timeouts produce `unknown`, never `unsat`. JSON records preserve the Z3
reason/statistics or the complete CaDiCaL stdout/stderr log.

