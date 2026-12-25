# A weighted independence bound for every rank-38 fiber, with physical fees at equality

Zhang, Yongxian

In all four rank-38 entries let T be a long independent family of t genuine 337s with a fixed positive nonedge P, and let z count those with a zero hat. Then **t+z≤19**. If equality holds, the only possible sizes are (18,1), (17,2), (15,4); each now has a true external field certificate. In particular the t=15 equality needs a **genuine non-native 228**, and t=17 with the bads at opposite hats needs a **genuine non-native 339** (not a double field); bads at the same hat instead require a **genuine non-native 446**, whose unique positive determines P.

For the whole graph let N count short unordered co-positive 337 pairs, N_bb its subset with both endpoints bad, B the genuine 337 population, and H26 the number of real oriented 026s with a marked negative three-path. Let K count **distinct root pairs carrying an equality family**. Then
~~~
                   N + N_bb ≥ B + H26 − 74,844 − K.
~~~
K is bounded as a union by the actual marked fees below; it is not automatically 4158. All statements are necessary and no global contradiction is asserted.

## The three equality sizes

The [whole-rank bad-count chart](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) rules out t≥19 and bounds z for 4≤t≤17. At t=18 use [z≤1](https://github.com/mxym/math/commit/4d5548d86879125c336c6c4e3d4cf07bf07bc21f). In increasing t=4..18 the resulting maxima are 4,5,6,6,6,6,6,6,5,5,4,4,2,2,1. For t≤3 the bound is immediate. This gives both the weighted cap and the three equality shelves without any palette assumption.

At (18,1) the [one-bad marked bills](https://github.com/mxym/math/commit/1200e147951461cf026220051c7c9152f223e0f9) are true oriented 018 × marked 026 at product −6 (W36), or Fano × marked 026 at −4 (W38, the bad is in the only double group). The true placements per oriented 018 or Fano are bounded by 378 or 168, respectively.

At (17,2) use the [fixed physical 339 center](https://github.com/mxym/math/commit/3c153be6f6eb2e99a09d80f9858573bb4c4a633c)
~~~
          Z = 8D_P+D_H−4·1−ΣT.
~~~
The six oriented multiplicities are 2,3,3,3,3,3 with W32. Z is non-native, has both positive roots +1 and each hat −z_h. If it has a negative double at i, F=Z+D_i has charge 4 and square 39+23+2(−14+6)=46, and F(i)=1. Its sum is −44, so its triangular excess Σ F_j(F_j+1)/2 is exactly one, already spent at i. It is a genuine 446 with one positive and 45 negative sites. Both original positive roots must have lost one to become nonpositive, so both are adjacent to i: i is a hat. Therefore the **opposite-hat** case cannot be nonunit; its true 339 has at most three candidate root pairs. In the **same-hat** case the double is forced at the twice omitted hat. F recovers that site as its only positive. Its 14 neighbors have precisely twelve negatives, by AF=−4F−8·1. The two zero neighbors are exactly P. The center shift does not change the nonzero native residue. This same-hat case still also pays the non-native norm-28 positive-P3 bill of the cited theorem.

The (17,2) fees can be restricted to actual angles. For a bad source b on a line of multiplicity n in {2,3}, Z·b=13+2(n−1)+7. Its marked field G=b−D_P−D_k has G(k)=−1 at its missing hat k. In the split case Z·D_P=26 and Z·D_k=−1, so Z·G=−3 or −1. In the single-hat case Z·D_k=−8 but D_k·G=−7, giving **the same** two products F·G=−3 or −1. There are two distinct real marked G, not a factor on the entire shell.

## Four bads in a long fifteen

Write z_1+z_2=4. The physical four-block ceilings at (4,0),(3,1),(2,2) are 21,24,25 (keep the actual hat overlap when the two counts are different). The [existing 15-point native chart at W≤25](https://github.com/mxym/math/commit/5df4f8c35bc3189956e6075b4cefde40387d2775) forces a full six-frame with multiplicities 2,2,2,3,3,3, all on those six fixed orientations and W=24; this initial cost chart uses only the native weights, not forbidden physical radii. The four-at-one-hat case is already impossible. Set
~~~
            Y = ΣT−7D_P−D_H+3·1.
~~~
Direct Gram evaluation gives charge 2, squared norm 28, value −1 on both P and z_h−1 on each hat. The finite residue is nonzero by the six nonzero basis coefficients. If three bads miss one hat k then Y_k=2; Y−D_k would have charge 1 and square 28+23−2(14+4)=15, below the charge-one minimum 21. Thus the only distribution is 2+2 and H consists of two positive sites. The triangular excess of Y is (28−22)/2=3. After the two positive hats there is only one unit left. A negative double anywhere would give Y+D_i of charge 3 and square 28+23+2(−14+4)=31, smaller than its integer coordinate-sum magnitude 33. Hence Y is true 228 with three positive and 25 negative sites. An unordered nonedge pair H in its positive triple determines P as its two common neighbors. Each Y therefore serves at most three P in the graph.

For a bad b from a line of multiplicity n, Y·b=10−2(n−1)−7 (1 or −1). The roots are negative in Y, so Y·D_P=−6, and Y·D_k=11 at the missing positive hat. Consequently Y·G=−4 or −6. There must be four different marked 026s, two with each missing hat, each with the physical 228 at one of these two products.

## One joint root ledger

For each of the K distinct root pairs carrying a weight-19 independent family choose just one such family; split those choices as k_15,k_17m,k_17s,k_18 by the above cases (m = mixed hats, s = same hat). Then
~~~
 K = k_15 + k_17m + k_17s + k_18 ≤ 4158,
 4 k_15 + 2 k_17m + 2 k_17s + k_18 ≤ H26.
~~~
Every true marked 026 (negative P3 with specified orientation) recovers its source and P, so none of these charges can be used at different root pairs. Additional necessary constraints are:
* k_15≤3U228, k_17m≤3U339, k_17s≤U446, where U counts **true non-native** fields of the stated charge and norm. Also k_17s≤4F028 for the oriented, non-native positive-path norm-28 fields from the 17-source theorem (this last collection may include one negative double).
* k_18≤min(378U018+168U014,D6+D4), in the oriented scope of the 18-source theorem.
* Four times k_15 is at most the total of actual marked (228,G) bills at −4/−6. Twice k_17m and twice k_17s are at most the corresponding actual (339,G) and (446,G) bills at −3/−1. They count pairs of fields, not merely modular directions.

Put k_17=k_17m+k_17s. For example, if a geometry estimate supplies caps x_18,x_17 for these chosen root counts, then K≤min(H26, floor((H26+x_18)/2), floor((H26+3x_18+2x_17)/4)). These improve the generic subtractive allowance when the relevant centers are scarce; no small all-graph shell bound is presumed.

To see the asserted short-edge inequality, give a good vertex weight 1 and a bad vertex weight 2 in each actual short graph. For each still-present edge delete an endpoint of least weight. The total weight lost is at most its edge count plus its bad–bad edge count: each processed edge is distinct. The remaining independent weight is ≤18 except on the K actual root pairs, where it is ≤19. Sum over the 4158 nonedges. The initial weight is B+H26 by the marked-026/337 bijection. This measures actual unordered short pairs rather than repeated source sums. In particular it is a second ledger to combine with 3N+I7≥4B−303534, **not** a formal addition of separate lower bounds on N.

Reproduce with `python3 -I -B verify.py`. The higher-dimensional native chart and previous full-domain bad caps are linked inputs; the code replays the new integer residuals, signed six-line options, inverse charges and weighted-table arithmetic.
