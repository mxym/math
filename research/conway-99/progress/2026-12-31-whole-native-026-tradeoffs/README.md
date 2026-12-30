# Two full-palette native-Hoffman / genuine-026 tradeoffs at rank 38

Zhang, Yongxian

The only assumption below is station rank 38. N,D,T count the *unoriented* genuine 018, ordinary 016 and genuine 026 axes; g,B,F count the genuine 121 fields, genuine 337 fields and unoriented Fano axes. Write H=G222 for all Hoffman 22-sets and J=C222 for original-native ones. Define
~~~
 I = 2772 − g − 8D,    U = H − 2F,    V = 344(W123−C123) − 14F.
~~~
Here V is the genuine nonnative 123 count (the 14F translated single-double copies have been removed). The two new inequalities, retaining their inventory terms, are
~~~
6508T + 86754N + 6954955 ≥ 13864256J
  +12906I +29806(54−F) +76022(141−D) +65323U +18600V,
19(B+T) +422N ≥ 18620J +175F +1311556 +43I +80U +24V.
~~~
All these right-side stocks are nonnegative, and **U≥J**. Indeed, on distinct axes the Fano endpoints are all distinct by the [four physical endpoint matrices](https://github.com/mxym/math/commit/e38a0bf6d864048a60842f65cbd75b606688b659). For any single axis f its corrected endpoint classes are ±3[f] by the [actual station-height formula](../2026-12-21-222-fano-slice-and-eleven.md). No Fano is original native at rank 38 (C014=0 in the original rank-38 station coefficients), so neither endpoint is native. This also handles F=1, without invoking any other axis; F=0 is immediate. Thus U≥J counts a literal disjoint union, not an average. For the other stocks see the [star theorem](https://github.com/mxym/math/commit/cb96f6194e423e2dcc045719d00a2cc0d56165c5) together with the all-palette exclusion of P4, the [D≤141 theorem](https://github.com/mxym/math/commit/d784fb78a69681bf903606d751227e0f541cdaed), [F≤54](https://github.com/mxym/math/commit/5b00b61d218b2d4cdaddc479ad8b38553893f056), and the native/nonnative 123 count as in the [reciprocal-pin ledger](https://github.com/mxym/math/commit/6112bbae2a1e5ee197fc51495d00a544eb605aaf).

In particular with no 018 (no Fano count assumption), T≥ceil((13929579J−6954955)/6508). The lower bounds for J=1,…,5 are 1072,3213,5353,7493,9634. If T=31 then J=0; even dropping other nonnegative terms, 12906I+76022(141−D)≤7156703 implies D≥47 and g≥1090. Without 121, D≤141 gives I≥1644 and T≥2192; without ordinary 016, T≥579. These are necessary conditions on the low-T part, not a contradiction for J=0 or the second entrance.

**Certificate rather than extension by analogy.** The first discovery was in a slice N=0, J≥1, F≥3. Multiplying its two rational prices by 6508 and 19 respectively and explicitly *moving* the signed N term, the J−1 term, and (second price only) the F−3 term onto the displayed sides removes these conditional rows completely. The constant shifts are 6909301−13864256=−6954955 and 1330701−18620−525=1311556. The permanent multipliers in this package are already scaled and contain none of those row labels. The independent reconstruction calls only the unrestricted original-221 replay; it does not build a support, impose marker positivity, assume J or F bounded below, or set B or N to zero. The surviving rows are original station and color rows, the published all-palette fullGcap/rawedgebase/eqpsi stock constraints and the three identically vanishing [native atoms 258/331/1151](https://github.com/mxym/math/commit/5fa35f49048fa4cc8f633e972b70a07866caa4fc). Each displayed left side minus its entire right side is checked as an exact 221-coordinate linear combination with only positive multipliers on inequalities. No numerical solver is needed.

**Replay:** run `python3 -IB verify.py` in a full checkout, or pass the six inputs used by the [previous forest-slice proof](https://github.com/mxym/math/commit/eabe7c29929230270c02ac6185b97d7745b2bca7). Those input paths are accepted for source compatibility; the no337 verifier is never called.
