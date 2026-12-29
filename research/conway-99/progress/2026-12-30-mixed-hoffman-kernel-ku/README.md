# Empty native 028 differences exclude the 024/127 four-family support

Zhang, Yongxian

In the rank-38 mixed entrance (genuine 018 and genuine 026), the four genuine marker families cannot be exactly **018,026,024,127**. Neither Fano population nor the number of acute-five 018 pairs is fixed. With the three earlier exclusions ([aw](https://github.com/mxym/math/commit/44d725e6709cac966b1cc27f0ed5d6acaddfa22d), [al and gk](https://github.com/mxym/math/commit/8a995c952292dcb77bd727e83e610a94cc0a5169)), only 024/020 and 024/230 remain among the [six four-family possibilities](https://github.com/mxym/math/commit/5260511de94890ec1e345b0533002a66f8b73967). This is not a closure of the mixed entrance.

**An empty physical owner per overlap.** Let J=C222 be the number of original-native Hoffman 22-cocliques. They meet pairwise in 1 or 8, and, since there is no genuine 226, every genuine 018 field is perpendicular to every one of their centered indicators (see the [native-Hoffman transfer](../2026-12-24-018-native-hoffman-transfer-motifs/README.md) or the aw proof above). For each of the m unordered native pairs C,D meeting in eight, the difference h=χ_C−χ_D is a genuine unit native 028 axis. Its two shores have 14 points each. Either shore determines its containing native 22-set uniquely, since two distinct native sets meet in at most eight. This works up to swapping C,D; no sign multiplicity is lost. Furthermore h admits **zero** 018 decompositions: a decomposition h=b+b′ of squared lengths 18 would give b·h=14, whereas b·χ_C=b·χ_D=0. This extra emptiness is stronger than merely bounding m by the number of unit native 028 axes.

Let H=C028/2 be the raw native 028 axis count, B=6(C123−99)−693 atom770 its nonunit part. This exact refund is valid regardless of palette ([physical refund](../2026-12-30-mixed-230-native-prices/README.md)). Write n_i for the 018 decomposition count at each of the H−m remaining owners, c4 for their sum. In this support 016 and 020 are absent: native 028 decomposition centers are pairwise orthogonal, all active owners have n_i≤6, and unit owners have n_i≤3. In particular Σ binom(n_i,2)=U0=v[(22,22,28),1]; the other native box type T0=v[(20,24,28),1] vanishes because 020 is absent. These physical split counts use unoriented axes and unordered splittings throughout. Thus

    m ≤ H−B,
    U0 ≤ 3(H−m)+12B,
    2(T0+U0)−2j c4+j(j+1)(H−m) ≥ 0   (j integral).

The last inequality adds (n_i−j)(n_i−j−1) over *remaining* axes and does not include any artificially nonempty difference. The unit/nonunit upper bound uses 3 and 15 as the per-axis pair capacities. The nonunit part is not silently counted as physical unit axes.

For the number r_x of native sets through station x, Σr_x=22J and Σr_x²=J²+21J+14m. Cauchy on the 99 actual stations gives 18m≥5J²−27J. For integer u we consequently have the linear bound m≥[(5(2u+1)−27)J−5u(u+1)]/18. The certificate uses only u=30 and j=6. Coefficients of −m in the three upper-budget rows have the correct sign for substitution.

**Two exact prices on the entire support.** The first identity has J≥24168660673812065458787903/1243686575997376177188235>19. Any 20 of the native sets span at least ceil(484·20/(484+25·19))=11 dimensions, by the real trace bound for their centered unit vectors (mutual inner products −5/22 or 4/22). The actual 018 frame M=Σ bbᵀ on unoriented genuine 018 lines is therefore supported in dimension at most 33 of the real 44-dimensional eigenspace. If N is their number and a_i their unordered pair counts by absolute inner product, this gives

    K11 = 324N + 2Σ i²a_i − (324/33)(N+2Σa_i) ≥ 0.

The second identity instead gives −K11≥3603142995818567601173976/37249881627602636377>96728. It uses the three new rows without assuming any conclusion of the first identity. The original-coordinate equalities, inequalities and source charts are as in the [four-family windows](https://github.com/mxym/math/commit/4cab7a78154452f59eefc4d11a3075e85b13a310); in particular the no125/no121/no020 Fano equiangular cap is eight, not a Fano-free assertion.

**Replay.** Run `python3 -IB verify.py` in a full checkout, or give the same six source paths as for al/gk. Only the standard library is required. Both 221-coordinate identities have 144 nonzero rational multipliers, inequalities with the required signs. No numerical optimizer is used by the verifier.
