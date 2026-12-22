# Exact upper bounds for the four non-Q1 terminal-six zero-T branches

Zhang, Yongxian

Work on the rank-38 terminal six-family face with \(H=0\), \(T=E=0\). The exact rational linear combinations give:

| \(Q\) | \(B\) at most | Terms |
|---:|---:|---:|
| 0 | 100,073 | 140 |
| 2 | 100,154 | 148 |
| 3 | 100,025 | 151 |
| 4 | 99,896 | 148 |

The named \(B\) is the actual graph-wide positive-charge unit 337 count. Each certificate proves a rational upper bound strictly below the next integer. No cutoff on \(B\) and no additional high-band shell restrictions are assumed to obtain these four bounds. The \(Q=1\) case is not included. The [separate positive-\(T\) proof](https://github.com/mxym/math/commit/16e7d678f68113a33fe4fe19a494b59597726815) gives \(B\le100172\) in its branch. Taken alone these results do not improve the previous whole-face upper bound.

The verifier rebuilds the 156-coordinate rows from the [public terminal-six source](../2026-12-22-terminal-six-low-tail-envelope/README.md) and the [public full-deck refinement](../2026-12-22-terminal-six-double-private-deck/README.md). Use the original verifier and the same six byte-pinned artifacts in their original order. The replay needs only Python's standard library:

```sh
python3 verify.py OLD ATLAS STATION UNRES CONVEX STOCK JOINT \
    Q0.json.gz Q2.json.gz Q3.json.gz Q4.json.gz
```

It checks every exact coefficient and the claimed integer cutoff for each of the four branches.
