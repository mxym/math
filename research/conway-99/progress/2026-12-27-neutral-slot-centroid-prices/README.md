# Pricing low-cost neutral tickets by their physical slot centroid

Zhang, Yongxian

These are actual-source upper prices for the lower end of the seven-family neutral ledger. One all-rank choice of a fixed founder gives simultaneously at every source size i
```
 M_i + Σ_c [2(4i−5−c)/(4i−35)] R_(i,i,c) ≤ P_i.
```
P_i is the true eligible directed source/root inventory, M_i counts all mixed receipts whose larger source has size i, and R_(i,i,c) counts all rooted i,i receipts, **including repeated as well as first-use W**. Thus at i=26 each pure ticket at c≤59 spends at least 80/69 of this budget, and all other costs may still be counted with their stated weights. Stronger cutoff choices give
```
  M26 + 2   Σ_(c≤51) R_(26,26,c) ≤ P26             any rank
  M26 + 3/2 Σ_(c≤53) R_(26,26,c) ≤ P26             any rank
  M26 + 4/3 Σ_(c≤57) R_(26,26,c) ≤ P26             any rank
  M26 + 7/6 Σ_(c≤59) R_(26,26,c) ≤ P26             any rank
  M26 + 6/5 Σ_(c≤59) R_(26,26,c) ≤ P26             rank 38.
```
Each cutoff may choose a different founder. One can instead fix a convex combination **before choosing founders** to obtain one simultaneous weighted inequality. Do not apply two separate founder choices to the same shell histogram.

## The universal rational center of a physical slot

For the adjacency A of an SRG(99,14,1,2) the projection on the ordinary −4 eigenspace is Π=(3I−A+J/9)/7 (J is all ones). The zero-sum −4 eigenspace has dimension 44. At a slot p,Q the fourteen link points of p are seven pairs forming its link matching L. The four points S=Q belong to different pairs; call their mates T and the six other points E. The common restriction of each source to this link is b=−1_S. The fourteen marked columns of Π have invertible Gram B=(3I−L+J/9)/7; the projection h of every such field onto their span is fixed and determines also h(p)=1. On the pair-antisymmetric subspace, the pair-constant sum-zero subspace, and the whole constant line respectively, the three squared components of b are 2,6/7,8/7. The inverse eigenvalues of B there are 7/4,7/2,63/32. Therefore ||h||²=bᵀB⁻¹b=35/4. Every true source of size i equals h+r with ||r||²=i−35/4, r in the orthogonal complement of those fourteen columns (dimension 30).

For k sources of the same size in a slot, (1/k)Σ_{x,y}||x−y||²=2k(i−35/4)−(2/k)||Σr_x||². Equivalently, for any probabilities t the expectation of the distance divided by 2(i−35/4) is at most 1. The minimum total-distance source beats this uniform average. In each slot choose such a medoid of its **minimum-size block** as the one founder of the entire star. A record of size i pays one mixed ticket if the founder is smaller; when its size equals the founder's, the whole pure price in the block is at most the number of its records. The physical squared distance between two sources of size i equals d=4i−5−c. This proves the first price. In particular the weights are greater than one for every c≤2i+11, including c≤63 at size 26 and c≤59 at size 24.

## Exact row-marginal information beyond the continuous sphere

Every one of the 84 points outside N[p] corresponds to the unordered pair of its two link neighbors. These are from different matching pairs (paired tips already have p as their unique common neighbor); every other unordered pair occurs exactly once by the two-common-neighbor rule. The link coefficients B⁻¹b equal −35/16 on S, −7/16 on T, +7/16 on E. Projecting these coefficients to the external points gives the following explicit table:
```
external pair class    SS     ST     SE     TT     TE     EE
population              6     12     24      6     24     12
8h                     +4     +2     +1      0     −1     −2.
```
Along with h=1 at p and −1 on S, zero on the rest of its link, this shows 8h is an actual **integral neutral** field. For any k integral source fields in the slot, not necessarily all distinct for this rounding lemma, write F for their sum. All non-external entries of F−kh vanish. The sum of the external F entries whose pair uses a given tip is 3k,0,−k according as the tip is in S,T,E. This is AF=−4F at that tip after subtracting p and its sole matching mate. Summing these row equations in the three tip classes gives the six integer cell sums, in the order in the table, of the form
```
           a, b, 12k−2a−b, d, −b−2d, −9k+a+b+d.
```
For n integers of given sum s, the least sum of squared distances to a common target kh_j is attained by entries floor(s/n),ceil(s/n) with the prescribed multiplicities. Sum the six lower bounds over this relaxed integral system, forgetting further individual row equations. Since 8h is integral with the corresponding margins, the minimum is periodic modulo 8. The complete three-integer minimization in verify.py yields the **necessary** bounds (not a physical existence assertion)
```
k modulo 8           0      1     2      3     4      5    6      7
||F−kh||² ≥          0    21/4   15   69/4    12   69/4  15    21/4.
```
To check completeness one may work below cost 22, larger than all proposed minima: each individual cell sum differs from its real center by at most sqrt(22n) by Cauchy–Schwarz. The verifier tests the resulting bounded integer intervals and exhibits a relaxed minimizer for each residue. This also gives a positive rebate ||F−kh||²/[k(i−35/4)] in the pure-size block budget when using the distance medoid alone. At k=1 the exact rebate is 1 rather than just its relaxed lower bound.

## Far-distance cliques give larger payments for the lowest costs

For k distinct pure 026 sources, their unordered total squared distance is exactly k²(26−35/4)−||F−kh||². For k=3,4,5,8 the respective upper bounds are 138,264,414,1104. They are strictly below binom(k,2) times the respective minimum distances 48,46,42,40. Hence the four threshold graphs on each physical pure-026 block (join if d is at least this threshold) have clique sizes at most 2,3,4,7.

At rank 38 even seven vertices at d≥40 are impossible: their total is at most 49·69/4−21/4=840=21·40, forcing all distances exactly 40. Their ordinary Gram has diagonal 26 and off-diagonal 6. The [six-dimensional neutral residue form at Seidel rank 38](https://github.com/mxym/math/commit/ac135e31) realizes all these products modulo 7. But their seven-by-seven Gram modulo 7 is 6J−I, invertible because J²=7J=0 there. This argument does not require an absent Fano or 018. Separately at **any** rank the same K7 equality would give an actual 014 Fano at the identical slot: 8h−F is integral neutral, with squared norm 35/4+21/4=14 and the original slot values on N[p]. Consequently the K7 cannot occur in a slot without that Fano even without a rank assumption.

For any finite graph of clique number at most t, the expectation of the indicator of an edge under arbitrary vertex probabilities is at most 1−1/t: merge any two nonadjacent positive masses into the better endpoint (the sum is affine in the split), then on a clique use 1−Σt_i²≤1−1/t. The minimum weighted degree of a pure-026 block thus pays t/(t−1) per selected eligible edge out of its k records. Convert d≥48,46,42,40 to c≤51,53,57,59. Choose the block founder under the desired weight; add all mixed tickets as in the first section. This proves the five cutoff prices.

## An actual combined inventory and what it still leaves

For each i one may fix nonnegative coefficients summing to one on any of the following pair weights: 1 for every distinct pair; ordinary normalized squared distance d/[2(i−35/4)]; the two [high-cost clique weights](https://github.com/mxym/math/commit/ce8589beecf2e4d816bfc4150ca7871c668fc5ef); and, at i=26, any of the applicable far-clique indicator prices above. Each individually has expected weight ≤1 for every probability distribution, hence so does their fixed convex combination w_i(d). Choose the minimum-degree founder under this **single** combination in the minimum-size block of each slot. In that one ledger
```
 M_i + Σ_c w_i(4i−5−c) R_(i,i,c) ≤ P_i       for all six sizes i.
```
Any mixture actually using the distance weight with coefficient η_i can subtract η_i times the sum of the per-block rebates above on the right, provided each block is one of minimum size in its slot. This follows by averaging the same combined objective, not by applying a medoid inequality to a different founder. A sphere term at general probabilities also admits nonnegative unit-sphere tensor feature alternatives: e.g. w=1−(30t²−1)/29 with t=1−d/[2(i−35/4)], because the centered traceless tensors vvᵀ−I/30 have normalized Gram (30t²−1)/29 and nonnegative squared mean. On the full pure-026 middle interval c=59,…,69 this particular w is at least 139200/138069>1, including middle distinct-first-use costs. This is a further alternative weight in the same convex family, not an extra copy of the stock.

In particular these bank rows can be added to RN=Σ_i(P_i)−O and RN≥U−B (U=15304, or 79877 without 018) respecting the very same choices of tickets. They are not a numerical contradiction: e.g. the distance weight for i=26 at c65 is only 68/69 and neither of the high-end weights pays this shell individually. No rank-38 candidate is excluded by these inequalities alone.