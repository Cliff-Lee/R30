# Defect-frontier graph

For each time, analysis records the leftmost and rightmost coordinates in states
`01` or `10`. A boundary motif is the ordered product-state word of radius `r`
around that coordinate, with implicit `00` padding.

Graph nodes are `(side, motif)` pairs. An edge is added only when the same side
of the same verified model has those motifs at consecutive times. Observation
counts are retained. The report computes reachable nodes from each model's
first observed boundary motif, Tarjan strongly connected components, self-loops,
and multi-node cyclic SCCs.

This graph is a discovery instrument. Fixed-radius labels discard the rest of
the configuration, so edges can combine contexts that do not compose. A proof
based on it would require a rigorously closed frontier state definition,
realizability invariants, complete transition enumeration, and an argument
connecting all initial configurations to the analyzed components.

