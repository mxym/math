# Rank 38: at least 50,861 short co-positive 337 pairs cross literal skeletons

Zhang, Yongxian

On the final six-family face `{016,020,125,127,226,337}` at Seidel rank 38 over F7, at least **50,861 distinct unordered pairs of true 337 fields** have both positive roots in common, exchange radius at most 19, and different literal skeletons. This strengthens the previous bound 13,680 on the same pairs. It neither excludes this face nor forces any pair with different positive roots. A literal skeleton consists of the two actual positive vertices, the actual near negative set, and the nonisolated part of the far negative set.

## Physical debit for pairs within one skeleton

Write B for the number of true 337 fields and T_i for the number of literal skeletons occupied by i fields. The [three-field lemma](../2026-12-22-337-fixed-nonisolated-core-at-most-three.md) gives B=T_1+2T_2+3T_3. In a triple the three within-skeleton edges are double-blind, with radius 10 or 11; the only distance patterns are (10,10,11) and (11,11,11). Let E_10 and E_11 count ordinary unordered co-positive double-blind pairs globally at their respective radii. Then 3T_3 ≤ E_10+E_11, since an edge cannot belong to two skeletons. Thus all within-skeleton pairs number at most (B+E_10+E_11)/2.

The [single-use norm-20 bound](../2026-12-21-blind-337-per-020-single-use/README.md), with the [negative-cap lemma](../2026-12-21-blind-337-forces-negative-caps.md), gives E_10 ≤ G020/2. The [combined norm-22 cap](../2026-12-21-337-r11-blind-combined-price.md) charges two flags for each double-blind pair and allows at most 42 flags per physical difference line, so E_11 ≤ 21 G022/2. The G counts here are whole raw populations (both signs at charge zero). Using raw populations instead of counting only genuine directions cannot decrease either upper bound. Subtracting the within-skeleton cap from the [short-pair lower bound](../2026-12-22-337-short-radius-demand/README.md) (13B−839916)/4 therefore leaves at least (11B−839916−G020−21G022)/4 pairs.

## A correlated stock upper bound

In the pinned rank-38 station atlas one has
```
G020 + 21 G022 ≤ 3533431/61 − (1275/122)(100154−B).
```
Indeed the verifier adds ten nonnegative station rows with positive weights, and adds (1275/122)(100154−B), to the left side. The result is the displayed constant plus a linear combination of the six absent selected populations and the native-zero-class C014. The latter vanishes at rank 38 by the [original Fano exclusion](../2026-12-20-rank38-original-fano/README.md); no assumption G014=0 is made. At charge zero and cost 22 the station indices −1,0,1 are the only admissible ones; the first and last give the same orbit but both contributions. The entire norm-22 shell is nonnative, since 22 is not divisible by seven, giving the factor 344 in the verifier.

The coefficient of B after substituting this *correlated* stock cap into the physical estimate is (11−1275/122)/4>0. With the [certified lower bound B≥99,404](https://github.com/mxym/math/commit/e4f4c5b989301ddeb0b6d2e383c4ba8c97ebade9), the exact result rounds upward to 50,861. This population is a subset of the prior short-pair population, not a disjoint extra count.

Replay (standard-library Python):
```sh
python3 verify.py ../2026-12-21-rank38-five-support-54/station-atlas.tar.gz
```
The verifier pins the atlas by SHA256, reconstructs G022 from the two orbit rows, and checks the ten nonnegative multipliers, the exact residual support, and the final integer ceiling. No LP solver is required.
