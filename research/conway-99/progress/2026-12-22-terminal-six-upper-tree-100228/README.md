# Exact upper endpoint 100228 on the rank-38 terminal six-family face

Zhang, Yongxian

This package excludes the 11 integers 100,229–100,239. Together
with the previous endpoint proofs this narrows the whole terminal-six
face to **99,337 ≤ B ≤ 100,228**, a gap of **891**.
The conclusion is for this face only.

The [preceding upper proof](../2026-12-22-terminal-six-upper-tree-100239/README.md)
establishes B≤100239 and documents the complementary coverage:
all positive-T cases have B≤100172, and all other Q cases with
T=E=0 have maxima at most 100154. The remaining Q=1,T=E=H=0
subcase has G014=0 in the entire 100229–100239 window by the
[independent high-band proof](../2026-12-22-terminal-six-high-band-Hoffman-degree/README.md),
which starts at B=100229. The two possibilities G=0,1 for the
unique nonunit shared-zero flag remain distinct from G014.

The verifier uses the same original six-source chart, physical
integer counts and [stable-shell integrality identities](../2026-12-22-terminal-six-shell-7-49-343-congruences/README.md)
as the 100239 verifier. In addition to the previously used
`L16` and `L226`, any actual branch on `L125`, `L20` and
`parp` is integral by the listed identities L125, L20 and a,
respectively. No new geometric cap is a premise.

| Fixed G | Interval nodes | Bytes (decoded gzip) | SHA-256 |
|---|---:|---:|---|
| 0 | 117 | 11868 | e9522f450e60302cd07fe9678ee6cfd6203756fea3e3cbeee3fe35f72219b242 |
| 1 | 152 | 14670 | 244d51661302b91d59436f9002cf5eb9269c041240f29bc7aab962c267d9a57c |

Each terminal interval is empty after outward-complete checking of
all integer children. Float optimization is not used in replay.
Run `python3 verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT G0.b64 G1.b64`
with the same source and source order as the previous package.
The [lower proof](../2026-12-22-terminal-six-low-tree-99337/README.md)
supplies the other endpoint, unchanged here.
