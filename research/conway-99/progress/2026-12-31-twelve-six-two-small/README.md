# Two further original twelve-odd, six-positive populations: 2959 and 2978

Zhang, Yongxian

**Upstream convention.** Use the [Hoffman-safe verification](../2026-12-31-twelve-six-seven-222-safe/) for the twelve-odd six-positive source domain. It admits all charge-two norm-22 fields and gives the same 80 retained populations and pair masks.

In rank-38 L+226 consider a physical square carrying four genuine one-negative-cap 226 fields in the four directions. Let W be their sum minus the four corner columns. Here W has twelve odd and six positive sites; I denotes its 22 sites of value −2. This theorem excludes the complete original (zero-based) joint field populations 2959 and 2978. It is not a nonexistence proof for L+226.

The 5,648-population, pole and opposite marked frame reductions leave eleven original indices (0b7b973f3e619e04b6147bdca18a2e169a461025; 911704fb1d31cab788a790e38bb531693f6d9ba1). For these eleven, the scoped contact bound and the separate exclusion of three internal I edges (a42a50e9) leave exactly the three candidate values k=e(I)=4,5,6. The present proof tests each of those values and reconstructs 202 possible marked K frames for each parent. No further symmetry is used between the two indices.

Use the general signed O-row domain, rooted 26-site geometry, and 73-exterior-station equations defined in the preceding **twelve-six-two-parents** and **twelve-six-I-three** packets. In particular, not just bipartite O graphs are allowed: all even row degrees up to six are tested with 2k−12+e(O)/2 equal-sign edges. The enumeration has no output cap; its per-instance node cutoff must never have triggered. The recorded integer prices use the unmodified published columns and the physical U²=130−14k. The verifier re-enumerates the complete geometric domain, applies the full twelve-sign filter, regenerates all exterior rows with the original fraction-free GMP test, checks all integral intervals, and verifies every positive price against every remaining row. None of these checks needs a linear-programming solver.

| Index | k | Geometric | Signed | Direct | Priced | Exterior columns priced | Nonzero weights | Least integer gap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|2959|4|158|69|54|15|26,241|4,835|7|
|2959|5|605|232|136|96|237,463|39,763|1|
|2959|6|85|71|40|31|81,912|9,282|1|
|2978|4|367|131|95|36|86,784|14,516|1|
|2978|5|1,180|377|266|111|353,841|43,963|1|
|2978|6|177|141|105|36|125,048|12,943|1|

Together: 1,021 signed boards, 696 direct contradictions, 325 integer prices, 911,289 regenerated price columns and 125,302 nonzero weights. Every initial geometric candidate is accounted for by the signed step or these final contradictions.

Use the same Python 3, NumPy/SciPy and GNU C++17/GMP environment as in the upstream packets. From this directory run:

```sh
OPENBLAS_NUM_THREADS=1 python3 -IB verify.py ../2026-12-31-twelve-six-two-parents ../2026-12-31-twelve-six-I-three ../2026-12-31-twelve-six-poles ../2026-12-31-ten-four-rootcharts-v1 ../2026-12-31-twelve-six-opposite-frozen ../2026-12-31-twelve-six-marked-core ../2026-12-31-twelve-six-seven-full
```

The default runs both parents and reconstructs the 503 upstream rows in an empty temporary directory. For separate jobs set CONWAY12_SELECT to 2959 or 2978. An optional final argument is the upstream hash-checked copy of the 503 rows. The two JSON manifests give the SHA-256 and byte length of the compressed exact integer prices, part count, and ledger per k. Both price tables are zlib-compressed ASCII transport; concatenate their numbered base64 pieces in order, then decode.

Together with the two preceding exclusions 2675 and 2693, this leaves seven unexcluded original indices: 2555, 2677, 2687, 2938, 2951, 2953 and 2957. The last two are exchanged by square reflection via the preceding packet's full original-population rotation check. Thus there are six inequivalent remaining populations, not six demonstrated graphs.
