# Rowland periodicity propagation audit

Primary source: Eric Rowland, *Local Nested Structure in Rule 30* (2006),
local copy `../papers/rowland_2006_local_nested_structure.pdf`, Lemmas 1–2
on pp. 6–7.

## Machine-checkable statement

**SOURCE.** Let \(f\) be a right-bijective \(q\)-colour one-sided cellular
automaton with range \([-d,0]\).  If columns

\[
  m-d,m-d+1,\ldots,m-1
\]

are periodic with respective periods \(p_{m-d},\ldots,p_{m-1}\), then column
\(m\) is periodic with period dividing

\[
  \operatorname{lcm}(1,2,\ldots,q)\,
  \operatorname{lcm}(p_{m-d},\ldots,p_{m-1}).
\]

For binary rules this multiplier is \(2\).

The finite check embodied by the proof is:

1. put \(p=\operatorname{lcm}(p_{m-d},\ldots,p_{m-1})\);
2. sample \(c_j=(f^{jp}R)(m)\);
3. if \(c_j=c_0\), the new period divides \(jp\);
4. if \(c_1,\ldots,c_{q-1}\ne c_0\), right bijectivity (Rowland's Lemma 1)
   makes \(c_0,\ldots,c_{q-1}\) distinct;
5. the \(q\)-symbol pigeonhole principle forces \(c_q=c_0\).

This case split can be checked for a finite alphabet without simulating Rule
30.

## Orientation

Rowland shears/reindexes the centered Rule 30 diagram to a right-bijective
one-sided range-\([-2,0]\) rule (rule 86 in the paper's convention).  The
columns in that statement are columns in the sheared presentation.  They
must not be identified automatically with the vertical centre and
right-neighbour traces used in this directory.

## Blocked-time reinterpretation

Let \(G=F^2\).  In centered coordinates \(G\) has range \([-2,2]\) and is
permutive in its extreme-left input.  After the analogous one-sided shear,
the generic range has length \(d=4\).

**PROVED (hypothesis count).** Applying Rowland's lemma generically to this
presentation would require four already-periodic predecessor columns before
periodicity of the next column follows.  The single condition
\(B_0(k)=01\) supplies only one periodic blocked-time column.

**OBSERVED.** In the globally period-two four-symbol quotient constructed by
`experiments/build_block_transducer.py`, no bi-infinite path contains a
\(01\) or \(10\) block.  This is a useful consistency check, but that quotient
requires *every* spatial column to have time period two and therefore does
not meet the unrestricted lifting problem.

**CONJECTURED.** A Rule-30-specific degeneration of the range-four blocked
rule might reduce the number of prerequisite columns on the constrained
orbit.  The current truth-table and SCC analyses do not prove such a
degeneration.

## Bottom line

Rowland's lemma propagates periodicity after a full one-sided neighborhood of
periodic columns is already available.  It does not create the first
adjacent periodic column from a periodic centre, either for \(F\) or for
\(F^2\).
