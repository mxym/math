# Exclusion of the entire mixed four-family support 018 / 026 / 125 / 230

Zhang, Yongxian

Assume rank 38 and monitor the same twelve genuine families as the [mixed four-family census](../2026-12-29-mixed-four-family-windows/README.md). We exclude the **whole** support aw: 018,026,125,230 present and the other eight monitored families absent. In particular we impose no restriction on Fano count, angle-five 018 pairs, or native 123 count. This does not by itself exclude the other four-family types or the general third entrance.

Let J=C222 be the **number of actual original-native Hoffman 22-cocliques**, not the total number of 22-cocliques or their mean over extensions. The centered indicator h=χ_C−2·1/9 has norm squared 154/9 in the real −4 eigenspace E of dimension 44. Distinct native cocliques meet in 1 or 8: 22−|C∩D| is divisible by seven by original nativeness, and a 15-intersection would give a native Fano difference, impossible in rank 38. Thus the normalized unit vectors have mutual products −5/22 or 2/11. For any k actual distinct native sets the Gram G of these unit vectors is positive semidefinite. Cauchy on its nonzero eigenvalues gives
~~~
dim span ≥ (tr G)²/tr(G²) ≥ 484k/[484+25(k−1)].
~~~
In particular J≥11 implies span dimension at least 8, and J≥16 implies dimension at least 10. These claims do not require independence of all selected cocliques.

Fix one sign per genuine 018 line b and put M=Σ bbᵀ. All such b lie in E, have squared length 18, and are perpendicular to every original-native h on aw. Indeed b·χ_C is divisible by seven and at most nine in magnitude. Orient any nonzero contact to +7. Then χ_C−b is an integral charge −2 field of squared norm 26. A positive double at x would leave charge −3 norm 29<33 on subtracting the station d_x=(3I−A)e_x; because its pairing there is 7·2+2(−2)=10 and d_x has norm 23. With no positive double all entries of χ_C−b lie in {−1,0,1}; the resulting field would be a genuine 226, absent on this support. This transfer and the distinct native intersections were already used in the [Hoffman-018 frame](https://github.com/mxym/math/commit/50035116465dadfea2dc626bfb474aae01f81690) and the [unit transfer](../2026-12-24-018-native-hoffman-transfer-motifs/README.md), and in the [native Hoffman tariff](https://github.com/mxym/math/commit/6b11a849018017316c60b24716c68a0681bc0e7d); we use the **rank of the full annihilated span**, not just an individual finite-height estimate.

With N actual unoriented 018 lines, a_i their pair counts and µ=18N/44, write W=tr[(M−µP_E)²]. By exact pair counting:
~~~
N² = N+2Σa_i,       W=324N+2Σi²a_i − (81/11)N² .
~~~
If M annihilates d linearly independent directions in E then its rank is at most 44−d. Cauchy on the remaining eigenvalues gives tr(M²)≥(18N)²/(44−d), or equivalently the following **linear row on the original 221 coordinates**:
~~~
K_d = W−[81d/(11(44−d))] (N+2Σa_i) ≥ 0.
~~~
We never infer a dimension by rounding an LP point or combine different graphs' values of J and N.

**Exact chain.** Step 1 uses only already-verified aw rows, including the [genuine 028 refund and 022 split count](../2026-12-30-mixed-230-native-prices/README.md). It gives J≥430868762884570881390327383067/41146402668622095876538363234>10; so J≥11, and K_8≥0. Step 2 uses that necessary row to give J≥5191805501379226745380688118112/327319613931226547109423021903>15. Thus J≥16, and K_10≥0. Step 3 imposes J≥16 but does not assume K_10≥0 in its input. Its positively priced objective is **−K_10**, which contradicts the necessary sign. No input row uses the exclusion to be proved.

The third certificate in fact uses zero multiplier on J≥16: it gives
−K_10 ≥ 19580166305825469945368944/10888114230600634947 > 0 on the entire aw face. The span argument supplies the opposite sign on all actual graphs in that face.

**Reproduction.** Run `python3 -IB verify.py` in the complete repository, or `python3 -IB verify.py ATLAS.zip BASE.py STOCK.py UPPER_ENVELOPE_VERIFY.py STATION.tar.gz FLAGS.py` with the same six sources as the mixed four-family windows. No optimization or spectrum fitting is used by the replay. It checks the direction, every coefficient on the original 221 entries, positive inequality weights, the two span roundings and the strict final sign. The three certificates use 177, 180, 93 nonzero multipliers (450 total).
