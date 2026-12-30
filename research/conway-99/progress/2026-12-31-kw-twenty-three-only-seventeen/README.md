# When the kw support has 23 original-native Hoffman sets, they span 17 centered real dimensions

Zhang, Yongxian

At station 7-rank 38, let the support kw consist of exactly genuine 018,024,026,230 among the monitored families. Write J for the total number of original-native Hoffman 22-cocliques and d for their centered real dimension. **If J=23 then d=17.** We do not exclude that stratum. The [whole-family hereditary dimension bound](https://github.com/mxym/math/commit/ac45d91d4adca9a3b9e23a92fc7943f719d893e0) gives d≥15 and the [kw frame bound](https://github.com/mxym/math/commit/bf2fa124241d510fa548ae0a2a7ec833f2056ab5) gives d≤17. We exclude 15 and 16 below.

**Common genuine reserve.** Let p,q count label pairs meeting in 1,8 points; p+q=253. If k_x labels contain station x, then Σk_x=506 and Σ binom(k_x,2)=253+7q. The 99 occupancies have minimum pair sum at 88 fives and 11 sixes, giving q≥114. At d≤16 the [23-label short-code theorem](https://github.com/mxym/math/commit/991b90eae1e0a8127e10ee3626c07b529e19c9e2) gives no six-word, and at least m=25 eight-words (m=54 at d≤15). The empty shape costs at least 16 genuine original-native 123s, absent on kw by its upper limit 15. If Kₘ is an upper bound for the number of matched-clique eights, the [disjoint genuine axis bank](https://github.com/mxym/math/commit/0f0965366a447788354d07b6922805398ec56963) gives at least
```
G = q + 8m − 5 min(m,Kₘ)
```
different genuine, unoriented original-native 028s in the label span. Each has zero 018 splits (no genuine 226). This also gives G≥q+3m without any prior bound on Kₘ.

Write r for the number of concurrent singleton four-pencils and X for the number of nonconcurrent singleton triangles. The [actual pencil counts and station variance](https://github.com/mxym/math/commit/78febca1751403724dbfdb82997bedc28605effb) with 23 labels give
```
0≤r≤min(⌊3X/7⌋,⌊p/6⌋),    Kₘ=min(⌊r/2⌋,⌊(p−6r)/4⌋)+⌊X/8⌋.
t=23r−3X;   if t>6r then (t−5r)(t−6r)≤2r(14q−1584).
```
For clarity, the first inequality is (23−16)r≤3X, as there are no six-words. For the variance, Σr_x k_x≥23r−3X, each r_x≤2, and Σ(k_x−5)(k_x−6)=14q−1584. Convexity on occupied pencils yields the displayed implication. Also Kₘ≤⌊p/16⌋+⌊X/8⌋ by the two bounds on its first term.

**Original rows.** With S=C123−99, E its positive-edge inventory, the physical zero-six-word bound is X≤L=C339−231−22J−S−E. If H₀ counts raw unoriented original-native 028s with no split, then 6H₀≤cspu and G≤H₀. For the exact normalized 221-coordinate certificates below the equality is J=23. Each price for D=44−d uses only degree/projective rows at a real dimension ≥D. The corrections for reserving G true zero-split axes in the raw and genuine stocks and their split-capacity rows are those in the [24-label proof](https://github.com/mxym/math/commit/1b3a829956e7869561f0836d89b4b88773e9636b). The checker recomputes every rational coefficient, including the exact nonnegative slope of each reserve correction. The station-Perron relaxation is not needed here.

**d=15.** The first price gives H₀≤306. The second bounds X≤133 at the initial reserve G≥114+3·54=276. Since p≤139, Kₘ≤⌊139/16⌋+⌊133/8⌋=24. Consequently G≥114+8·54−5·24=426>306.

**d=16.** One original price gives X≤114 at G=114+3·25=189, and an exact affine upper bound on X at every improved reserve G. Enumerate all q=114..253 and X=0..114, all r in the displayed interval, retaining each cell that passes the stated variance implication. At each of the 153,640 cells, substitute its Kₘ into G and compare X with this same upper price. The smallest strict integer difference is two. This covers the full necessary domain, including cells that other bounds would already exclude.

**Replay:** `python3 -IBu verify.py` in the published layout, or pass the kw-native-edge-j17 checker and its eight standard relocation arguments. The three files contain 173+164+170=507 exact terms. All calculations use the standard library.
