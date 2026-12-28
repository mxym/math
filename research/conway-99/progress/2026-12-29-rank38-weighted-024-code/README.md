# All real 024 splittings: a weighted five-group cover gives twenty, not forty-eight

Zhang, Yongxian. On rank 38 let a6 count all unoriented genuine 018 pairs of absolute product six, L24 the number of actual unoriented neutral norm-24 axes, and X the number of genuine boxes with orthogonal axes of costs (16,24,32). These are ordinary rank-38 221-coordinate counts. With **no genuine unit 026**, but allowing all nonunit 026s, ordinary 016s, and bad 337s, this gives
```
a6 ≤ 20 L24 + X.
```
It applies to every 024, not only companions of double 121 directions. With no absence assumption the same argument gives a6≤20L24+X+Y+8P, with Y the actual (22,24,26) boxes and P the actual unordered unit 026 pairs of absolute product 14, in the scope of the [published defect-deletion argument](../2026-12-24-rank38-defect-paid-twelve/) with its [unit upgrade](../2026-12-26-024-coherent-splits-unit026/). Previously the uniform coefficient in this last upper bound was 48. This is a necessary inequality, not graph nonexistence.

### Reduction to signed physical multiplicities

Fix one sign of a physical 024 axis Q. Its genuine unordered 018 splittings are Q/2±p; p·Q=0 and p²=12. Summing their number over Q counts each actual angle-six pair once. For two distinct splittings with midpoints p,s, the orthogonal axes Q,p+s,p−s form the genuine box of their four 018 corners. The [physical angle list](https://github.com/mxym/math/commit/42f4245ad57878dc522c37d7c14b9fa7b661419b) allows |p·s|=0,1,2,4. At 4 the other axes cost 16,32; the box has just one 024 axis, and at this axis its unordered pair of splits is recovered up to switching signs. Delete one endpoint for each physical defect pair, skipping pairs already hit: at most X deletions globally for 4. At 1 the other axes cost 22,26; [every such box has a genuine 026](../2026-12-26-all-rank-empty-double-026/), so there are none on the asserted no-genuine-026 face. At arbitrary palette, delete at most Y of this type and apply the published hit of all remaining coherent fives with at most 8P more deletions.

Thus all surviving off-diagonal ordinary products are 0 or ±2. Five distinct survivors cannot be signed to have all mutual real products −2. Indeed, the sum V of five such signed midpoints has V²=20 and V·Q=0. On supp Q no four of their half-signs can agree, since each sum of four is integral neutral of cost 24 and therefore unit. Off supp Q no two nonzero entries with the same sign can occur, since each pair sums to integral neutral cost 20, also unit. Consequently Q/2±V are two distinct **genuine unit 026s**, proving the obstruction even with raw nonunit 026s present. We use the obstruction on the entire set of actual lifts, allowing their residual lines to repeat.

### The finite covering lemma

In the nondegenerate rank-38 residual space over F7 use bilinear form ordinary product divided by 12 and reduce the half-integral midpoints modulo seven (two is invertible). The nonsingular Q has a five-dimensional perpendicular space. The finite normalized Gram has diagonal 1; its other entries are in {0,±1}. A signed finite product +1 between different physical survivors lifts uniquely to **−2** (12≡−2 mod 7). We prove the following slightly more general statement, independent of Witt type:

> A symmetric F7 Gram of rank at most five with diagonal 1 and all entries in {0,±1} admits a partition of its rows into at most five groups. In each group one can switch individual signs so that every pair has finite product +1.

Take the span of the actual rows in their bilinear vector space and quotient by the radical of the restricted form, not by the radical of the full ambient space. The quotient is nondegenerate of dimension r equal to the rank of the Gram. Actual rows span it; choose from them a basis. Its principal r×r Gram G is nonsingular, with the required alphabet and diagonal. This proves existence even if the original physical span is degenerate. Equivalently, from a matrix alone take the nondegenerate quotient of the coordinate space by its matrix kernel. Empty input is trivial. For any row with vector v of products against the oriented basis, vᵀG⁻¹v=1 in F7; the product of any two rows is vᵀG⁻¹w **even if the actual rows differ by a radical vector**. Canonicalize v up to sign. All actual rows on the same canonical signature are retained as separate objects: orient them to that signature, so they have mutual product +1. Thus after covering signatures we expand each group by *all* its actual members. There is no assumption of faithful or injective residual labels.

The standalone integer checker enumerates every symmetric pivot G at each r=1,…,5: exhaust the 3^binom(r,2) upper triangles, remove full orbits of simultaneous row/column permutations and sign changes, and reject singular pivots by Gaussian elimination mod seven. It compares the exhausted labelled counts with the original 3^binom(r,2). For each remaining G try every possible v∈{−1,0,1}^r up to sign satisfying vᵀG⁻¹v=1. Form the graph joining two signatures when their normalized product is 0 or ±1. The pivot signatures themselves must occur and are adjacent to every candidate. Bron–Kerbosch with pivoting enumerates **all maximal complete sets containing that pivot basis**; every actual support is contained in some such set. For each complete set the checker constructs an explicit partition into ≤5 balanced groups. It then independently checks disjointness, coverage, and every switched product in every group by multiplying actual finite coordinates with G⁻¹. Restricting this partition to a subset preserves it.

| r | nonsingular basis orbits | maximal signature sets |
|:-:|--:|--:|
|1|1|1|
|2|1|1|
|3|3|6|
|4|10|45|
|5|58|2225|

This is a covering theorem, not a bound of five on distinct directions. Each expanded group has at most **four actual survivors** by the coherent-five obstruction above, so at most twenty survive per Q. Undeleting actual exceptions yields the claimed prices. An orthonormal five-frame with four copies of each is consistent with the finite cover's abstract bound 20; no actual graph realization is claimed.

Run `python3 -IB verify.py`; no dependencies, data downloads or solver. All computations are exact finite-field and integer operations.
