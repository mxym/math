# Exact upper endpoint 100214 on the rank-38 terminal six-family face

Zhang, Yongxian

The 14 integers 100,215–100,228 are excluded. With the existing exact
[lower endpoint](../2026-12-22-terminal-six-low-tree-99361/README.md),
the whole terminal-six face now has **99,361 ≤ B ≤ 100,214** for
B=G337, a gap of **853**. Neither the rest of this face nor the rank
or Conway graph as a whole is excluded.

The [preceding upper proof](../2026-12-22-terminal-six-upper-tree-100228/README.md)
gives B≤100228; its complementary coverage already places all T>0
and T=E=0,Q≠1 below the present window. For Q=1,T=E=H=0 we check
G=0,1 for the original shared-zero flag. Crucially, the separate
global G014 count is **not fixed**; G014/2 is an integer by free sign
negation, and all of its allowed possibilities are covered by the
certified intervals. This proof does not use either of the
subsequent signed-sector support or isolated-source obstructions.

The verifier is the same original-chart proof logic and integer-form
map as the [99361 lower proof](../2026-12-22-terminal-six-low-tree-99361/README.md),
with only the numerical window and tree hashes changed.

| Fixed G | Interval nodes | Bytes (decoded gzip) | SHA-256 |
|---|---:|---:|---|
| 0 | 529 | 45264 | 94d377c2db54e04f1ce16ba5b646758823a99e78b86fd785b526a4091ceb831b |
| 1 | 581 | 48407 | 34ac6896dc8e82983c50c3b7625bc85987fed82270e586b66b6663ea0e52d580 |

Each interval is checked by exact rational combinations in the
original equality quotient. The verifier checks all children specified
by rounding the bounds inward; terminal intervals are empty. No
optimizer or floating-point stopping status is used in replay.

```sh
cat G0-block*.b64 | base64 -d > G0.json.gz
cat G1-block*.b64 | base64 -d > G1.json.gz
python3 verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT G0.json.gz G1.json.gz
```

Use the same six pinned inputs as in the prior upper proof.
FLINT is optional for rational row reduction.
