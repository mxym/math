# The 31-set layer is impossible on kw

Zhang, Yongxian

In the rank-38 support with exactly the four genuine marker families **018, 024, 026, 230**, write J for the number of original-native Hoffman 22-cocliques, D for their full centered real dimension, N,T for the unoriented genuine 018,026 populations, and S for the genuine original-native positive-mass 123 population. The entire **J=31 layer is excluded**, reducing the full range to **18≤J≤30**. The support itself remains open.

The [two-Fano theorem](../2026-12-30-fano-pair-native-fifteen/README.md) gives F≤1 on this support, where F is the unoriented Fano count. In particular we need not assume that a Fano exists or that its two 22-set endpoints are original-native. Add the single legitimate row 1−F≥0 to the [kw dimension-dependent original-coordinate price system](../2026-12-30-kw-eighteen-dimension-tariffs/README.md). The resulting independent rational prices, together with inherited bounds from the latter system, give:

| Assumption | J | N | S at most | T at least |
|---|---:|---:|---:|---:|
| D≥15 (all remaining kw) | 18–30 | 1866–2394 | 12 | 58816 |
| D≥16 | 20–30 | 1866–2222 | 10 | 61026 |
| D=17 | 22–28 | 1894–2061 | 8 | 64407 |

The first row's direct new upper price initially gives J≤31, not J≤30. If J≥26, the [hereditary span theorem](../2026-12-30-native-nineteen-hereditary/README.md) puts the full dimension at least sixteen, and the second row's exact upper price already gives J≤30. Thus the improvement is global, not the consequence of fixing the population, supposing equality in a moment, or merely rounding a numerical optimizer. The D=17 row may be used conditionally throughout; no existence at an endpoint is asserted.

**Replay.** Run `python3 -IBu verify.py` in the published tree. Alternatively give exactly the same arguments as for the [eighteen-dimension tariffs](../2026-12-30-kw-eighteen-dimension-tariffs/README.md): the kw-native-edge verifier, native-span-thirteen-plus verifier, d12-feedback verifier, and the six original inputs used by the latter. The eight data chunks hold thirteen exact linear combinations. Each coefficient and sign is checked and all 221 output coordinates reconstructed before rounding. The only genuinely new inequality is the physical Fano bound; the already available homogeneous finite/real products are evaluated only at dimensions at least as large as the allowed actual 018 dimension.
