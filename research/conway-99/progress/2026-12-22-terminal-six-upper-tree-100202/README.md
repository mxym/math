# Exact upper endpoint 100202 on the rank-38 terminal six-family face

Zhang, Yongxian

This package excludes 100,203–100,214. Together with the previous
endpoint proofs, the entire terminal-six interval is now
**99,361 ≤ B ≤ 100,202**, a gap of **841**. It is not an exclusion
of this whole face, rank 38, or the graph.

The [prior upper proof](../2026-12-22-terminal-six-upper-tree-100214/README.md)
covers everything above 100,214, and its complementary branches at
T>0 or Q≠1 lie below the present window. The two roots here fix the
original shared-zero flag G=0,1 in H=0,Q=1,T=E=0. The separate
global neutral 014 count is **not fixed** and is branched only as the
integer G014/2 when used. Neither a signed-sector guard nor a
numerical candidate exclusion is used.

All integer forms are the same physical counts and stable-shell
quotients justified in the earlier upper and lower proofs. In
particular m1, used in the G=1 tree, is one of the actual nonnegative
integer normalized private masks in the original published deck,
not an unconstrained real variable declared integral.

| Fixed G | Interval nodes | Bytes (decoded gzip) | SHA-256 |
|---|---:|---:|---|
| 0 | 807 | 67888 | 18f7dfb5306c7b3ca836f0d4295388663c214baf1b62448e00f050e31cc65e3d |
| 1 | 851 | 67346 | eb743b3d169b87f31f73d5f4aa629b1aed20a2e047706175408f2ce76c4ea8ca |

Replay with the same original six sources and the exact rational
checker as in the [100214 package](../2026-12-22-terminal-six-upper-tree-100214/README.md):

```sh
cat G0-block*.b64 | base64 -d > G0.json.gz
cat G1-block*.b64 | base64 -d > G1.json.gz
python3 verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT G0.json.gz G1.json.gz
```

Every interval and all its integer children are checked. Optional
FLINT accelerates exact RREF; standard-library Fraction is available.
The [99361 lower endpoint](../2026-12-22-terminal-six-low-tree-99361/README.md)
is unchanged here.
