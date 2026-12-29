# A native norm-28 Mantel obstruction in the no-121/no-230 region

Zhang, Yongxian

Work in the first rank-38 entrance of Conway 99: a genuine 018 exists, no genuine 026 exists. Suppose further that genuine 121 and 230 are absent. Write A=344 U125 for the number of genuine positive-charge 125 fields; C=G226, V=G228 are the corresponding genuine positive-charge 226 and 228 counts. These are numbers of distinct fields, not vertex incidences, and a genuine 123 is allowed.

* In this entire region A+C+V ≥ 777.
* If A=0, then C+V ≥ 1,557.
* If also ordinary 016 and genuine 024 are absent (no assumption on A,C,V), then A+C+V ≥ 30,045.
* In particular the six-marker support 016,018,020,024,127,337 is impossible, independent of how many times each occurs. A direct contradictory native-sector price is included as well. The three remaining main entrances are not exhausted; in particular this does not exclude either L+226 or L+228.

**Geometry.** A raw neutral norm-26 field that is not unit translates at its double to a true 121. Thus the absent 026 and 121 empty the entire raw 026 shell. The [unit triple obstruction](https://github.com/mxym/math/commit/aa53cc3db1a22e975a87b84a8bb5f04fd6ade0db) and its [nonunit completion](https://github.com/mxym/math/commit/d4d808186cbf074d173d11e01aaf30bfe8798658) imply that the orthogonality graph on all actual 018 splittings at any fixed norm-28 line is triangle-free here. This concerns the real perpendicularity of the midpoint vectors, not their reductions. It does not require the absence of 016 or 024. Vertex charge-one norm-23 poles, including a single double or adjacent opposite doubles at the norm-28 line, are not discarded.

Let a single 028 line have n vertices (actual splittings), u orthogonal unordered distinct pairs, p nonorthogonal pairs. Mantel gives 4u ≤ n² = n + 2u + 2p. Sum 2u ≤ n+2p separately for native and nonnative **centers**. Using the [physical box census](../2026-12-24-rank38-thirteen-physical-boxes/README.md), the two sides sum respectively to
~~~
2 U0 ≤ c4       + 2(T0 + Z1 + 2 Z2);
2 U1 ≤ a4 − c4  + 2(T1 + 2 Z0 + Z1).
~~~
U0/U1 count actual (22,22,28) boxes by whether their 028 center is native/nonnative; T0/T1 analogously count (20,24,28) boxes. Zi is the number of (16,28,28) boxes with precisely i native 028 sides. A 028 side determines its family pair, and the two 028 sides of a Z-box must both be counted. The allowance for nonorthogonal splits matters whenever 016, or both 020 and 024, are present.

**Exact prices.** The first two bounds and the direct empty-support obstruction each cover 0≤D≤148 and 0≤J≤42 (6,407 integer cells apiece), a superset of the possible counts of ordinary 016 axes and native Hoffman fields in the first entrance. The last quantitative bound, with D=0, is replayed on 0≤D≤12, 0≤J≤42 and the true equality D=0. The support obstruction uses neither extra Mantel row as an input: under A=C=V=0 the original cone forces 2U0−c4−2(T0+Z1+2Z2) ≥ 21,960 by integrality, the opposite sign. The verifier uses neither any 21F/2FN refund nor a small-Fano condition. F≤10 is the general no-026 theorem. It replays exact rational, coordinate-by-coordinate identities, not floating solver statuses. A joint price may use only the native deficit even though both are available.

Run `python3 -IB verify.py` from this directory in a full repository, or supply the same five immutable input paths as in the [original first-entry marker ledger](../2026-12-29-no026-marker-channels/README.md). No solver is used for replay.
