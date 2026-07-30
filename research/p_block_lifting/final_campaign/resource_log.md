# Resource log

No long-running solver campaign was launched. The structural obstruction was
settled by a four-row local calculation and an exhaustive search over only
the 510 ring states of sizes 1 through 8.

Commands:

```text
lscpu
free -h
nproc
uname -a
cadical --version
/home/cliff/opt/bin/drat-trim
python3 --version
```

At startup the machine exposed 28 logical CPUs, 20 physical cores, and
approximately 50 GiB available RAM. Certificate verification used one
process per phase and completed in about 9.0 and 6.8 seconds. No new CNF or
proof file was generated.
