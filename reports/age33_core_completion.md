# Completion of the age-33 sparse cores

## Status

`FINITE-EXHAUSTIVE`, checked against the exact complete finite dependency triangle.

The exact length-10 window counts are

\[
|W_{32}(10)|=48,\qquad |W_{33}(10)|=46.
\]

Exactly two words disappear at age 33:

```text
1011101010
1011101011
```

Both have minimum fixed-symbol cardinality four. A common minimum core is

```text
1??1?0?0??
```

The full minimum-core lists are:

- `1011101010`:
  - `1??1?0?0??`
  - `1??1?0???0`
  - `?0?11??0??`
  - `?0?1?0?0??`
  - `?0?1?0???0`
  - `?0?1???0?0`
- `1011101011`:
  - `1??1?0?0??`
  - `?0?11??0??`
  - `?0?1?0?0??`

Every proper three-symbol subpattern is compatible with at least one word in `W_33(10)`.

At age 34, two further words disappear:

```text
0111010101
0111010111
```

They share the four-symbol core

```text
0?11??0???
```

This refutes the simplest prediction that the age-29--33 wave simply ends or repeats periodically without changing core shape.
