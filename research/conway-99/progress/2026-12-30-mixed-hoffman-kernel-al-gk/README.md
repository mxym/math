# Two more mixed four-family supports are impossible: 125/020 and 121/024

Zhang, Yongxian

In rank 38 with both genuine 018 and genuine 026, exclude two entire four-family subsets of the [six-case support theorem](../2026-12-29-mixed-four-family-windows/README.md): **al={018,026,125,020}** and **gk={018,026,121,024}**. No value of the 018 angle-five count or Fano population is fixed. Neither argument requires absence of its listed fourth family. The excluded aw type is a separate previous result. Do not conclude that the mixed entrance is empty.

Let J=C222 count original-native Hoffman cocliques. Because 226 is absent in both supports, all of their centered indicator vectors are orthogonal to all genuine 018 lines. In the actual real 44-dimensional minus-four eigenspace each two distinct unit-length centered indicators have inner product −5/22 or 4/22. Thus k such vectors have span of dimension at least ceil(484k/(484+25(k−1))) by trace Cauchy. If this span has dimension at least d, the 018 frame M is supported in at most 44−d dimensions. With N the number of genuine unoriented 018 lines and a_i their unordered pair counts at absolute product i, this states

~~~
V = tr(M²) − (81/11)N² = 324N + 2Σ i²a_i − (81/11)(N+2Σa_i),
K_d = V − [81d/(11(44−d))] (N+2Σa_i) ≥ 0.
~~~

The complete transfer and normalization proof is the [aw case](https://github.com/mxym/math/commit/44d725e6709cac966b1cc27f0ed5d6acaddfa22d). We require no aw-only 022 split bound, no 123 frame, and no hypothesis on whether groups of native physical sets are actually independent.

|support|strict original J lower bound|forced k|forced d|strict lower bound on −K_d|
|---|---|---:|---:|---|
|al|944821576935054339228648043/33963339456122041056191233|28|12|1221456726909395092243337786933079/2009815885182567053482433989|
|gk|11564079613803934198390692/492420501856092423606391|24|11|248372579928396795053976/53233614260079935|

All four are direct identities on the specified support. Neither gap certificate contains an assumed J lower bound or K row. The contradiction in each row uses the two independent signs of its actual K_d.

The supplementary native-028 rows are legitimate on **both** faces: 016 is absent, and either 020 or 024 is absent (024 on al, 020 on gk). Thus the native long-axis orthogonality, unit cap three, general cap six, and oriented nonunit refund by genuine original-native 123 all hold. Write H=C028/2, S0=C123−99, B0=6S0−693·atom770. Then c4≤3H+3B0, U0≤3H+12B0, U0≤c4+9B0, where c4 counts native-long angle-four splittings and U0 native-long (22,22,28) boxes. This is only an upper bound on the orthogonal boxes and is valid on gk **with 121 present**. See the [cross-palette native refund proof](../2026-12-30-mixed-230-native-prices/README.md). Snn=344(W123−C123)−14F counts nonnative genuine 123 fields at this rank; its nonnegativity is also used. No nonnative 022 bound involving seven private sites is used. The original four-family window verifier supplies the other physical rows and the inherited gk floor N≥2840.

Run `python3 -IB verify.py` in the full checkout or use the same six source paths as on aw. Standard-library arithmetic reconstructs every one of the 221 coordinates, checks positive inequality coefficients and both strict contradictions. Totals: al 183+183 entries, gk 180+144, 690 nonzero rational multipliers.
