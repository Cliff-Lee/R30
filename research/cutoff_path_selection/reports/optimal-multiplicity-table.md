# Exact optimal-multiplicity audit

## Scope and status

`PROVED_BOUNDED.`  The program
`research/cutoff_path_selection/scripts/optimal_multiplicity.py` exhaustively
evaluated every nonzero configuration supported in \([-W,W]\), for

\[
1\leq p\leq 6,\qquad 0\leq W\leq 8,
\]

at every inclusive cutoff \(H\) through the inherited exact maximum for that
configuration and period.  Period dividing \(p\) is allowed.  A separate
finite-prefix flag records whether no proper divisor of \(p\) satisfies the
same comparisons through that cutoff.

For an admissible instance, the quantity computed exactly was

\[
\mu(x,p,H)=
\min_P\ \max_\lambda
\#\{\text{charged arrivals of }P\text{ carrying }\lambda\},
\]

where \(P\) ranges over **all** real off-centre causal defect paths from any
time-zero defect to any real time-\(H\) defect.  There is no nearest-target or
minimum-charge restriction in this definition.

`OBSERVED.`  In the completed bounded range,

* configuration-period pairs examined: \(1{,}048{,}518\);
* admissible configuration-period-cutoff instances: \(1{,}043{,}919\);
* instances with \(\mu=0\): \(1{,}021{,}968\);
* instances with \(\mu=1\): \(21{,}951\);
* instances with \(\mu>1\): \(0\);
* greatest number of undominated injective-prefix states at one layer:
  \(1{,}923\).

Consequently, `PROVED_BOUNDED` \(K(p,W,H)\leq1\) throughout this exact range.
This is not an unbounded selection theorem.

## Aggregate table

Each entry is `max H / max K / admissible cutoffs`, aggregated over all
nonzero rows for the indicated pair \((p,W)\).  A dash means that no cutoff in
the inherited table is admissible.

| \(p\backslash W\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | 0/0/1 | 1/0/4 | 2/0/26 | 3/0/116 | 4/0/492 | 5/0/2010 | 6/0/8122 | 7/0/32632 | 8/0/130808 |
| 2 | — | 4/1/7 | 4/1/26 | 4/1/122 | 4/1/473 | 6/1/1995 | 7/1/8084 | 7/1/32618 | 12/1/130465 |
| 3 | 1/0/2 | 1/0/8 | 2/0/26 | 6/1/110 | 6/1/491 | 6/1/2021 | 10/1/8118 | 10/1/32480 | 13/1/130873 |
| 4 | 2/0/3 | 2/0/14 | 2/0/34 | 3/1/112 | 6/1/415 | 8/1/1954 | 9/1/8203 | 9/1/33079 | 12/1/131193 |
| 5 | 0/0/1 | 5/1/8 | 5/1/38 | 5/1/133 | 5/1/491 | 7/1/2098 | 7/1/8221 | 8/1/32575 | 10/1/130152 |
| 6 | — | 1/0/5 | 3/1/22 | 7/1/109 | 7/1/493 | 7/1/1904 | 9/1/7746 | 9/1/31743 | 11/1/131043 |

The zero values of \(K\) mean that every admissible instance in that aggregate
has a real path with no charged arrival.  They do not indicate absence of
defects.

## Exact method

`PROVED.`  For injectivity, a state at a path-DAG vertex is the set of charged
cone-phase colours already used by its prefix.  An extension by an uncharged
edge leaves the set unchanged.  An extension by a charged edge is rejected if
its colour is already present and otherwise inserts that colour.  At each
vertex only inclusion-minimal sets are retained.  If \(S\subseteq T\), every
injective continuation feasible from \(T\) is feasible from \(S\); therefore
discarding \(T\) is exact.

The implementation was checked against literal enumeration:

* on every three-layer synthetic DAG over coordinates
  \(\{-1,0,1\}\);
* at every prefix of independently simulated small Rule 30 instances;
* against a second general multiplicity DP that retains componentwise-minimal
  colour-count vectors;
* by replaying every stored representative witness.

The largest retained antichain had 1,923 states, so no heuristic pruning or
state cap was used.

## Reproduction and provenance

Command:

```bash
.venv/bin/python \
  research/cutoff_path_selection/scripts/optimal_multiplicity.py
```

Artifact:

```text
research/cutoff_path_selection/data/optimal-multiplicity.json
```

The artifact records:

* source commit
  `ce200b80e7373d5bd122ec7b8a445f06373f472a`;
* source-script SHA-256
  `b1c71294631ef2e6b8efadf60f095bb0d99bb29f0106feca3f714f4d97ea59af`;
* artifact SHA-256
  `c6f64df0ea01b16d095e5a12b852196c86a8212d417b6ae353c5939784860449`;
* parameter range and exact conventions;
* 35 representative witness hashes.

## Decision gate

`OBSERVED.`  Gate 1 survives: every exhaustively tested instance admits an
injectively labelled real path.

`UNKNOWN.`  S1 for unbounded \(p,W,H\) remains open.  The exact computational
obligation is now to explain why the inclusion-antichain of viable injective
prefixes cannot become empty in a genuine Rule 30 cutoff-path DAG.  More
collision-free cases would not resolve that obligation.
