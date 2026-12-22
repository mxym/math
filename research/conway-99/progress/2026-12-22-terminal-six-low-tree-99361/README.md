# Exact lower endpoint 99361 on the rank-38 terminal six-family face

Zhang, Yongxian

This package excludes the 24 integers 99,337–99,360 without assuming
that global neutral 014 is absent. With the preceding endpoint
proofs, the whole terminal-six interval for B=G337 is
**99,361 ≤ B ≤ 100,228**, a gap of **867**. This does not exclude the
remainder of the face or any other rank.

## Scope, arithmetic, and reproducibility

The [previous lower proof](../2026-12-22-terminal-six-low-tree-99337/README.md)
gives B≥99337. Its branch cover still puts all T>0 cases above this
window (minimum at least 99385). At T=E=0, Q=0,2,3,4 have minima at
least 99508, 99361, 99479, 99654 respectively, by the
[exact other-Q certificates](../2026-12-22-terminal-six-low-band-569-demand/README.md).
Consequently the only window here is Q=1,T=E=H=0. The flag G of its
unique Q0 is zero or one. The two exact roots fix only this flag.
They do **not** fix the separate count G014; where that count is
used it is branched via G014/2, integral by free sign negation.

The verifier uses the same six original source arrays as before and
the fixed physical count map. The only newer integer forms are those
certified in the
[higher stable-shell identities](../2026-12-22-terminal-six-shell-7-49-343-congruences/README.md):
parp/modc/modK/modG333/modG335/modS/modJ map to a/w/z/u/V7/s/jj,
and the forms L16, L20, L125, L127, L226 have the same names.
As in the previous upper proof, short33=u−1−B=U7, i=C028/2 on the
stated slice, and C236raw is the native raw count S0+693. No
numerical lower bound or extra signed-sector condition is a premise.

| Fixed G | Binary splits | Interval nodes | Bytes (decoded gzip) | SHA-256 |
|---|---:|---:|---:|---|
| 0 | 1 | 1354 | 81122 | 76a4126f1ac53e971112775825bc29562f6d0efe86f301afe3814744a659d464 |
| 1 | 1 | 1335 | 83317 | 089d65ae6b54747183a19adc34fb9446e945d1058ee82e8224d4c2eec9dca13b |

The exact proof checks all terminal intervals and both sides of all
integer splits. For a support it reconstructs the positive rational
multipliers and checks each coordinate in the original equality
quotient. No optimizer or floating-point certificate is used.

Concatenate each sequence of blocks in its numbered order, then replay
using the [same six pinned inputs](../2026-12-22-terminal-six-exact-tree-100248/README.md):

```sh
cat G0-block*.b64 | base64 -d > G0.json.gz
cat G1-block*.b64 | base64 -d > G1.json.gz
python3 verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT G0.json.gz G1.json.gz
```
FLINT is optional for rational row reduction. The
[100228 upper proof](../2026-12-22-terminal-six-upper-tree-100228/README.md)
is unchanged.
