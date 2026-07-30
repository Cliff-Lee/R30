# Independently checked bounded certificates

`SOURCE.` This directory is isolated from the repository's pre-existing
certified \(M(p,W)\) corpus. It contains two campaign-specific finite-prefix
queries only.

`PROVED_BOUNDED_UNSAT.` For each retained `.cnf`/`.drat` pair, CaDiCaL 3.0.0
reported UNSAT, generated plain DRAT with `--checkproof=3`, and the independent
`drat-trim` binary returned code 0 with `s VERIFIED`.

`SOURCE.` Solver SHA-256:
`fc329b0cb2d07e4789d02c82e721d5a6cdb334508e3ec553a8ea4c777b2a3b0d`.
Checker SHA-256:
`92f0aa9575ed519d66a99b8b1b3dde6ece4618ae4c202a3a4b200265dda0aa7a`.

`SOURCE.` Regeneration commands:

```bash
python3 research/width2_lifting/scripts/finite_support_search.py certify \
  --left-support 0 --right-support 0 --centre-period 2 \
  --transient 0 --horizon 14 --side left --q-max 8 \
  --solver /home/cliff/opt/bin/cadical \
  --checker /home/cliff/opt/bin/drat-trim \
  --seed 30 --timeout-seconds 60 --source-commit 5ce0ec2 \
  --output-dir research/width2_lifting/certificates

python3 research/width2_lifting/scripts/finite_support_search.py certify \
  --left-support 4 --right-support 0 --centre-period 6 \
  --transient 2 --horizon 26 --exact-centre-period \
  --side right --q-max 6 \
  --solver /home/cliff/opt/bin/cadical \
  --checker /home/cliff/opt/bin/drat-trim \
  --seed 30 --timeout-seconds 60 --source-commit 5ce0ec2 \
  --output-dir research/width2_lifting/certificates
```

`SOURCE.` Direct verification commands:

```bash
/home/cliff/opt/bin/drat-trim \
  research/width2_lifting/certificates/p02-L00-R00-T00-H014-dividing-left-q08.cnf \
  research/width2_lifting/certificates/p02-L00-R00-T00-H014-dividing-left-q08.drat

/home/cliff/opt/bin/drat-trim \
  research/width2_lifting/certificates/p06-L04-R00-T02-H026-exact-right-q06.cnf \
  research/width2_lifting/certificates/p06-L04-R00-T02-H026-exact-right-q06.drat
```

`SOURCE.` Each JSON record contains every artifact hash, exact query,
variables/clauses, commands, versions, seed, runtimes, and scope warning.

`PROVED.` These certificates prove only their finite CNFs. They do not prove
eventual width-two lifting and do not prove the absence of a finite-support
infinite counterexample.
