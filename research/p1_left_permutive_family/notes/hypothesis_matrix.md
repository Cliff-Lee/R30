# Structural hypothesis matrix

Status: `PROVED` for truth-table and witness columns; `LITERATURE-AUDITED` for
rapid left expansivity and width-two trace aperiodicity.  The matrix is a
comparison inside the eight-rule family, not a criterion for arbitrary CA.

`ZL` means that an initially zero half-line to the left of the origin is
invariant.  `RT` means a nonzero finite one-step rigid `+1` translator exists.  `AC`
means the recorded constant trace is obtained by additive cancellation (or,
for Rule 210, by restriction to its Rule 90 parity subdynamics).  `UP` and
`AA` refer to the forced constant-one first-right column.

| Rule | centre dep. | right dep. | nonlinear | additive | bipermutive | projection shift | `ZL` | finite stationary | `RT` | `AC` | `C_1` `UP` | `C_1` `AA` | const. 0 | const. 1 | finite every box | rapid left expansive* |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 30  | yes | yes | yes | no  | no  | no  | no  | no | no  | no  | yes | no  | no  | no  | yes | yes |
| 60  | yes | no  | no  | yes | no  | no  | yes | no | no  | no  | yes | no  | yes | yes | no  | not supplied by the checked corollary |
| 90  | no  | yes | no  | yes | yes | no  | no  | no | no  | yes | no  | yes | yes | no  | no  | yes |
| 120 | yes | yes | yes | no  | no  | no  | yes | no | yes | no  | yes | no  | yes | no  | no  | not supplied by the checked corollary |
| 150 | yes | yes | no  | yes | yes | no  | no  | no | no  | yes | no  | yes | yes | yes | no  | yes |
| 180 | yes | yes | yes | no  | no  | no  | yes | no | no† | no  | no  | yes | yes | no  | no  | not supplied by the checked corollary |
| 210 | yes | yes | yes | no  | no  | no  | no  | no | no  | yes | yes | no  | yes | no  | no  | yes |
| 240 | no  | no  | no  | yes | no  | yes | yes | no | yes | no  | yes | no  | yes | no  | no  | not supplied by the checked corollary |

All eight rules are left-permutive and have quiescent zero, so those two
columns would be constant `yes`.  No rule has a nonzero finite stationary
configuration, by the universal right-edge law.  The dagger records that Rule
180 has a two-phase translating witness but no one-step rigid translator.

The starred column uses Kopra's checked Corollary 3.7: the four
left-permutive, left-spreading elementary rules 30, 90, 150, and 210 are
rapidly left expansive in the paper's sense.  The same result gives
aperiodicity of the relevant width-two traces, although Rules 90, 150, and 210
have exceptional constant width-one centre traces.  No unchecked verdict is
assigned to the remaining four rules.

## Implication audit

- Left permutivity plus quiescent zero is neither sufficient for the Rule 30
  bound nor descriptive of the successful mechanism: all seven other rows
  are counterexamples.
- Dependence on both centre and right variables is not sufficient (Rules 120,
  150, 180, and 210).  Right dependence alone is not sufficient (Rule 90 as
  well).  These dependencies are only necessary inside this finite table
  because the sole rigid row has them.
- Nonlinearity is not sufficient (120, 180, 210), and additivity is not the
  only failure mechanism (the same three nonlinear rules fail).
- Bipermutivity and rapid left expansivity are not sufficient: Rules 90 and
  150 give the former counterexamples, while 90, 150, and 210 give the latter.
- The invariant zero-left-half property supplies an immediate failure
  mechanism for Rules 120, 180, and 240, but its absence is not sufficient:
  Rules 90, 150, and 210 still fail.  Rule 60 fails even more strongly through
  its constant-one source at the origin.
- Absence of finite stationary patterns is not sufficient because it holds
  for every row.  Absence of one-step rigid translators is not sufficient because Rules
  60, 90, 150, 180, and 210 all lack one but fail the bound.
- Ultimate periodicity of the forced `C_1` is not sufficient (60, 120, 210,
  240), while automatic aperiodicity is not a rigidity mechanism (90, 150,
  180).
- The truth-table condition `g(0,1)=g(1,1)=1` selects Rule 30 alone.  It is an
  if-and-only-if description of finiteness in every box **within these eight truth
  tables**, but no theorem here makes it a necessary-and-sufficient condition
  for larger alphabets, radii, or arbitrary one-sided permutive rules.

The supported structural conclusion is therefore deliberately limited: Rule
30 is uniquely rigid in the elementary family, while none of the standard
properties audited here by itself explains that rigidity beyond the family.
