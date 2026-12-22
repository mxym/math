# Exact exclusion of the terminal-six lower band 99316–99320

Zhang, Yongxian

On the rank-38 terminal-six face, let B=G337 be the actual 337
population. The two supplied exact integer trees close the bottom five
integers of the previous interval. The resulting range is
**99,321 ≤ B ≤ 100,248**, a gap of **927**. This is not an exclusion
of the rest of the face, the whole rank, or the Conway graph.

## Scope and exact coverage

The old whole-face lower bound is 99,316
([prior lower certificate](https://github.com/mxym/math/commit/f22f874eaa86f3a9a90318ba94f66497d1a47d89)).
The old whole-face upper remains 100,248
([prior upper proof and coverage](../2026-12-22-terminal-six-exact-tree-100248/README.md)).
In the five-value window 99,316–99,320 the
[independent support certificates](../2026-12-22-terminal-six-low-band-569-demand/README.md)
give H=0, Q=1, T=E=0 and G014=0. In particular the four T=E=0
Q alternatives 0,2,3,4 independently have minimum B at least
99,508, 99,361, 99,479, and 99,654. The existing positive-T cover
also has lower endpoint above the window in every allowed branch.
Thus no outside Q or T alternative has been omitted.

In Q=1, T=E=0 the shared-zero flag G of the unique original
nonunit Q0 is either zero or one, by the physical argument in
the 100248 upper package. This is distinct from the unconditionally
zero G014 count *within the five-value window*. The only
integral branch quantities actually used are B, C137int, Crel1/2,
G022half, G123, G333, Spar, i and r. The old upper package gives the
physical integrality of the common branch quantities and of the
shell counts. C137int is the actual native charge-one norm-37
population. G022half is integral by the fixed-point-free sign
involution on the actual directed neutral shell, not by any
identification with intersection-eleven pairs.

| Branch | Interval nodes | Direct negative leaves | SHA-256 of decoded gzip |
|---|---:|---:|---|
| G=0 | 9 | 0 | 1810a5604060daaa4d366b58cda15fa9ca5d407505cd8891110ab8f2cc0c5112 |
| G=1 | 16 | 0 | 4d65d21e4c0633e8d93a6f89a15c4bc1928a6d5afdce94b6f7504449bb1bf2b1 |

An interval node may be terminal when its exact integer interval
is empty; this explains why no direct negative leaves are required.
Each bound is a checked positive rational combination in the
original equality quotient. The verifier reconstructs the unique
rational weights from the saved row supports, verifies every
coordinate and weight sign, then checks the complete list of
integer children. No floating-point status or unpublished congruence
is a premise.

## Replay

Use the same six public inputs in the same order as the earlier
100248 upper proof, plus its original source verifier and these two
base64-encoded gzip trees:

```sh
python3 verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT G0.b64 G1.b64
```

Optional FLINT accelerates rational row reduction; set
CONWAY_PURE_PYTHON=1 for the standard-library Fraction fallback.
