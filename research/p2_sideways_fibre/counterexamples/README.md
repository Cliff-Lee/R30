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
