# Three native stocks together number at most 74 in the rank-38 fourth entry without genuine 125

Zhang, Yongxian

Suppose the graph has rank 38 and lacks genuine 018, 026 and 125. In particular, this covers both the exact-eight +230 palette and the possible nine-color +228,+230 palette. No absence of 228, genuine 121, or nonunit raw 026 is imposed. Let N be the number of genuine native charge-one norm-23 fields. Let I, E count native charge-three norm-39 fields whose three positive sites induce respectively zero edges or exactly one edge. Native means the original zero class, not an extension, not the full ordinary stock. Then

    N + I + E <= 74,       N <= 11,       E <= 25.

In particular the combined allowance of 74 cannot independently be allocated to all three categories. This is not an exclusion of either palette, nor does it give an upper bound on all actual 339 fields. It can be used when a geometric map is proved to land in the original zero class; multiplicities of any such preimage need their own bounds.

## Physical coordinates

The rank-38 native Fano shell is empty, not necessarily the ordinary Fano shell. By the [native 028-edge account](../2026-12-21-rank38-seven-types-force-226/README.md), the only nongenuine native 123s are the 99 literal station fields. Equivalently, by the [ordinary 123 proof](../2026-12-22-123-ordinary-edge-stock/README.md), a nonstation nongenuine field is obtained by translating a signed Fano by a station, which preserves the class. Thus N=C123-99.

For an integral charge-three norm-39 field w, sum w=-33, so sum w_i(w_i+1)=6. Hence if three sites equal +1, they exhaust this cost and every other site equals 0 or -1. The field is genuine and has exactly those three positives. On replacing w by w+1, the chart key (3,39;1,1,1) becomes (-6,72;2,2,2); the native class is unchanged. The original atom list has exactly T0/C atom 1023 and T1/C atom 1823 at that key. T0 is the independent triple and T1 the one-edge triple. There are 231 triangles and 99*(C(14,2)-7)=8316 three-point induced paths. A chosen edge has exactly 97-(13+13-1)=72 possible third sites anticomplete to its endpoints. Thus there are 693*72=49896 unordered one-edge triples and C(99,3)-231-8316-49896=98406 independent triples. No extra ordering factor enters for three +1 sites. Consequently I=98406*a1023 and E=49896*a1823. See the [ordinary 339 incidence proof](../2026-12-26-121-ladder-double-inverse/README.md) for the distinction from 98406*(344*a1022-343*a1023).

## Exact prices and scope

The upper prices on N+I+E, N, E are respectively
* 698686923292097528212398130327257422380285061873972287211 / 9423862909050769721558943832604660508854459073414392557 < 75;
* 7689521346931168574006493 / 680951215327928786696357 < 12;
* 74321937358309660910977563094751067813201267 / 2887058268080199938420197405945711158873910 < 26.

The multipliers use respectively 48/65, 47/67 and 44/64 positive/signed rows. All three identities have zero residual in every one of the 221 original coordinates, with **no** auxiliary zero-angle corrections. The only extra inventory inequalities used are Fano112, 121all, FanoCoc, rawedgebase, and new/capD433. The detailed physical sources, including the global D <= 433, the independent-042 inventory, and the genuine Fano-Hoffman injection, are recorded in the [six remaining supports proof](../2026-12-26-rank38-fourth-six-remaining-supports/README.md). The 121all bound g <= 2772 is the all-rank [two-direction edge cap](../2026-12-21-all-rank-two-direction-cap/). All joint family rows used have the prefix allfourth/. In particular none of the additional no121whole/ rows in the upstream container are used. The only absence equality labels activated are abs18, absT and no125. There is no no228 row, no exact-eight-only price and no g lower-bound row. No relaxation optimum or infeasibility status is accepted as evidence.

## Replay

Keep certificates.json next to verify_prices.py and use the four hash-pinned originals from the [fourth-entry replay](../2026-12-26-rank38-fourth-six-remaining-supports/README.md):

    python3 -IB verify_prices.py rank38-four-families.zip \
        ../2026-12-24-rank38-global-small-shelf-prices/verify.py \
        ../2026-12-21-rank38-six-type-convex/replay.tar.gz \
        ../2026-12-26-rank38-fourth-angle-five/joint.b64

Standard library only. The output gives lower price ceilings for the negatives (-74,-11,-25), equivalently the upper integer bounds reported above.


Independent cold replay on the four pinned originals: all three certificates PASS, zero residual in 221 coordinates. No no228, no no121whole, no assumed g lower bound.
