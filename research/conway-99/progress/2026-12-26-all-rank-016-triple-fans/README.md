# Count rooted three-neighbour flags of actual 016s at any rank

Zhang, Yongxian

Let L be the number of unoriented genuine 016 lines of a hypothetical SRG(99,14,1,2), and let b6 be the number of unordered pairs of distinct such lines of absolute inner product 6. Then
```
                 32 L − b6 ≤ 13,860.
```
In particular, **if** angle six is absent, then L≤433, at any rank. No absence of a marking type is needed for the displayed inequality. The inequality alone does not prove that angle six is absent.

Each line consists of two independent eight-point shores, with four opposite neighbours at each vertex of its support. At a fixed vertex x its fourteen neighbours form seven disjoint pairs. There are exactly 8 binom(7,3)=280 independent triples in this neighbourhood. An 016 containing x marks the four three-subsets of its four opposite neighbours at x. Thus there are exactly 64L occurrences placed in 99·280 slots.

Orient two distinct lines f,g through such a slot to be positive on its triple U and negative at x. Set K=3I−A and z=f+g−K1_U. We have K²=7K+2J and Kf=7f. Writing j=f·g and using the independence of U gives sum z=33 and z²=32+2j+81−84=29+2j. Each of the three coordinates of z on U is −1. Since every integer t satisfies t(t−1)≥0, with value 2 at −1, z²≥39. Thus j≥5. The [rank-free exclusion of ordinary angle five](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513), together with the prior exclusions of seven and eight and the absolute ceiling eight, gives j=6.

The [intersection theorem for angle six](https://github.com/mxym/math/commit/4e26d49ec36f0f1ca6aeb43f6be9c656cfc643b8) now identifies the entire intersection of the positive-product representatives: three positives and three negatives, with exactly the edges of a bipartite K3,3 minus two disjoint edges. Thus the pair shares exactly two flags, one at the unique degree-three vertex of either shore. Conversely all repeated flags are accounted for by such pairs. If a slot is used t times, its excess max(t−1,0) is at most binom(t,2), so even at multiplicity greater than two there is no undercount. This proves 64L≤27,720+2b6.

A separate rank-free sharpening concerns a **fixed signed** copy J of this six-site intersection. At most three distinct coherently oriented 016s can all take the prescribed signs on its sites. Otherwise let S be the sum of any four. Distinct sources have ordinary product at most six, so S²≤136. Put w=+1 on the three positive sites, −1 on the two degree-two negative sites, and zero elsewhere. Since the selected positive and negative sites span four cross edges, sum w=1 and wᵀKw=23. Thus S−Kw has coordinate sum 11 and squared norm at most 136−14·20+7·23+2=19, contrary to the order-independent [norm-21 floor in the charge-one sector](../2026-12-22-rank-free-230-extreme-hoffman/README.md). The flag inequality itself does not need the charge-one floor.

The scalar and local finite counts are independently replayable using `python3 -I verify.py`. The all-rank geometric inputs are the linked published theorems.
