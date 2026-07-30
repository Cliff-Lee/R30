# Counterexample index

`REFUTED`: `naive_state_summaries.json` gives exact distinguishing
continuations for three proposed bounded state descriptions in both phases:

* the last input pair;
* the last emitted output pair;
* the pair consisting of both of those quantities.

Each stored example gives two same-length prefixes with the same proposed
state, a continuation, and unequal future output words. The file SHA-256 is
`d45be0857c571df24aa2b7a052b9ee4105360c488514e42d87344b36a6fa8d50`.

`UNKNOWN`: These counterexamples refute only the named summaries. They do not
refute the semantic residual route or an enriched finite/parametric state.

`REFUTED`: `bounded_zero_cycles.json` records one depth-one apparent
all-`00` self-loop per phase and the subsequent literal nonzero emissions.
These examples refute interpreting a bounded-signature cycle as an exact
infinite residual cycle. The file SHA-256 is
`4e13efb74f087e42b6d037d1302854317275acdcef25c37199d48c8e67a36dba`.
