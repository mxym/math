# Three entire shared-dark-edge labels excluded: #334, #517, #675

Zhang, Yongxian.

**Scope.** Rank≤38 in the final support (no018, 026, 024, 228, 230), ordinary centered angle two between two marked primary edges of the same physical triangle, with their two common darks forming an actual edge. This is not an exclusion of all such pairs, of all triangles with two marked edges, or of the full rank. The earlier 225+2+12 labels are disjoint from these three. Together with the separately published #519–#521 and their partner labels, 676 previously closed original labels among 1,108 become 679, and 432 still-open labels become 429. The live-domain quotient 327 becomes 325 (only #334, #517 are new inequivalent domains). The third label is not an independent huge computation.

**Known domain.** Both basic genuine 236s have the two-positive-edge shape in any remaining realization: [mixed-shape completion](https://github.com/mxym/math/commit/20a5157926389c10aadac78e9d088678a6acd6fd), [double-three](https://github.com/mxym/math/commit/c1fc1129ab0922cabf2ba4470d724d76b21b1238). For the (2,2) boards, use [wing sign correlation](https://github.com/mxym/math/commit/352e1122ad60f5b55718c14d87808c68d0461706): each signed 12×12 B–C matching gives |K|≤12. Each of #334, #517 has exactly 24 literal boards with both these properties. All 24 are regenerated from the source, not inferred from random sampling.

## 1. Eighteen and twenty-three complete small-board prices

The 26-site masks and grouped moment inequalities are as in [the signed-branch verifier](https://github.com/mxym/math/commit/07719fdd76623d98ed59d9202baa4d69b97f31ad). Replace each independent choice of six individual wing-site masks by a choice of a joint full six-seat profile if its search is small. Profiles preserve the fixed signed totals at all old darks and the cap, and the exact number (12+K)/4 of cross matches of agreeing signs in each half. Two same-wing sites have their wing root as a common neighbor, so cannot share more than one additional old far neighbor. A same-sign half has no internal edge; hence a projected PSD negative direction on any partial subprofile excludes all its completions. If the profile-generation cap triggers, revert to the earlier six *independent* mask blocks, never to a truncated profile set. Thus all grouping is necessary for actual realizations. Each grouped price either directly contradicts an interval, has an empty complete half-profile domain, or has a strict integer target exceeding the sum of exact block maxima (no optimization in receipt replay).

#334: 12 old interval, 6 empty half-profile domains, 5 integer prices, leaving only board 0. #517: 7 old interval, 2 grouped intervals, 9 integer prices, leaving exactly boards 0,9,10,15,18,21. These small-board counts/receipts were independently rerun from the frozen verifier without calling a numeric optimizer.

## 2. Real centered projection and exact sign guards

For the full SRG A, Q=27I−9A+J is 63 times the orthogonal projection onto its −4 eigenspace. The two known globally labeled centered directions P,R have ordinary squared norms 48 and scalar product +8; both are −4 eigenvectors by the genuine 121 construction. Subtracting their orthogonal span yields, on every physical induced board S, the integer PSD matrix

M_S = 280 Q_S − 63 X_S L X_Sᵀ, where X_S=[P_S,R_S] and L=[[6,−1],[−1,6]].

Indeed the inverse of their full two-vector Gram is the displayed 2×2 matrix divided by 280. This is rank-independent; the later finite-field rank cap is not. Every numerical eigen-direction in the verifier merely *proposes* a short integer vector. It removes a seed only after evaluating its exact integer quadratic form and finding it strictly negative. At a mandatory exterior vertex z one similarly tries every legal mask h, forms its integer augmented block with column 280(1−9h)−63X_S L(P_z,R_z)ᵀ and diagonal 280·28−63(P_z,R_z)L(P_z,R_z)ᵀ, and discards that option only for exact strict negativity or a separate physical contradiction. Coordinates are bounded in absolute value by 16,000 (usually 10,000), matrix entries at most 10,000, dimension at most 50, so all int64 sums of absolute products are <6.5×10^15 even with triangle terms. Failure of a numerical witness to find a true obstruction is conservatively a pass.

## 3. Full 38/44/50 wing geometry at K=8,4,0

Use the complete six-site B+,B−,C+,C− profile generation from the [K=12 foundation](https://github.com/mxym/math/commit/f3f38f2162ff6ec4f8389f25f59f7650a3c70990). Pick opposite-sign B,C halves. For m=(12−|K|)/4 there are m cross matches between those two selected halves. Each selected site's required opposite center sum fixes whether its mate belongs to the selected other half. Match the m source sites to the m target sites **by every permutation**; there are 1!, 2!, 3! in the present K=8,4,0 boards. The two groups are internally independent.

At the third (remaining B or C) half, every one of its six sites hits the first same-wing half in its one within-wing mate. Exactly 6−m of the six also hit the selected opposite wing, bijectively onto the 6−m sites not already used by the selected matching edges. Zero or one such additional edge is tried on each actual row; distinctness and the required total are checked. The m third-group sites missing this cross edge must match the final fourth group. For each named last site, a 38-mask which does not already use a cross match can choose **any of these m sites**, not a fixed order; for m≥2 even allowing duplicates between different final-site choices is a safe relaxation, never an exclusion. At rank≤38 extend all third columns at once with exact GF(7) Schur tests; every surviving rank is checked against all six final sites. For rank 37 both one-dimensional square classes are admitted; for rank 38 either an individually impossible mask, zero/nonnull diagonal, or explicit failure to choose mutually nonadjacent sites closes the seed. If an algorithmic bound is reached or a surviving completion appears, the finished target may not claim closure; the frozen script asserts exact counts and terminal reasons.

Input | full source match tickets | raw Gram-geometry failures | negative 38-PSD prices | mandatory-outside failures | lifted 38 seeds | all 44 candidates | rank≤38 44 | complete 50
---|---:|---:|---:|---:|---:|---:|---:|---:
334/0, K8 | 77,236 | 0 | 75,204 | 354 | 1,678 | 35,212 | 96 | 0
517/0, K8 | 27,912 | 0 | 27,142 | 113 | 657 | 16,276 | 50 | 0
517/9, K4 | 60,498 | 33,537 | 24,997 | 280 | 1,684 | 92,430 | 281 | 0
517/10, K8 | 154 | 0 | 141 | 0 | 13 | 5 | 0 | 0
517/21, K0 | 33,918 | 28,568 | 5,191 | 64 | 95 | 670 | 3 | 0

The last three rows use the optional 32-site PSD pruning on individual half profiles *before* forming their product; first two do not, so the fixed raw source counts from the complete default run are preserved. The K4 initial count is 30,249 pairs×2!, K0 is 5,653×3!.

**Literal transfers.** In #517 the same-root tip permutation (0,1,5,4,3,2,7,6,11,10,9,8,13,12) with simultaneous sign reversal sends board 9 to 15 and 10 to 18 (and conversely). The verifier generates the four full 26×26 adjacencies, compares every entry and all 99 center coordinates, verifies K, and checks the inverse directly. Finally #517→#675 swaps the two primary tips via (1,0,9,8,11,10,13,12,6,7,4,5,2,3), no sign change; the [published 438→330 transport](https://github.com/mxym/math/commit/069ee24710cfaeeb592d0d9277d799cdcb5a2a26) verifies all fixed and unspecified edges, dark masks, cap, centers, and inverse. No need to recompute #675.

## Replay

In one directory run:
```sh
OPENBLAS_NUM_THREADS=1 python hull.py 334 334.json
OPENBLAS_NUM_THREADS=1 python hull.py 517 517.json
OPENBLAS_NUM_THREADS=1 python transfer.py
OPENBLAS_NUM_THREADS=1 python wings.py 334/0
OPENBLAS_NUM_THREADS=1 python wings.py 517/0
OPENBLAS_NUM_THREADS=1 python wings.py 517/9
OPENBLAS_NUM_THREADS=1 python wings.py 517/10 517/21
```
Python 3 + NumPy, plus SciPy sparse for hull replay. The five wings targets are independent, `wings.py` with no arguments covers all five. The small qualification receipts, all 38 match tickets, and every branch to 44/50 are independently regenerable. No solver is invoked. Expect all five exact numeric rows above.
 
Optional, integer-only 38-price receipts for the two large K8 rows: `OPENBLAS_NUM_THREADS=1 python directions.py ./prices 334 517`. The named shards matching `*K8-334-0-PSD-directions-*.hex` (2) and `*K8-517-0-PSD-directions-*.hex` (1) concatenate to zlib-compressed signed int16 vectors, 3,897 and 1,891 respectively, of length 38. Compressed SHA256: #334 ae011f21f268c3f74e5bed4faacb342fa0a9fb6c18f1b252e9d1e327426b03e8; #517 d6e3606c5187e15f7d2a5004f7d389829f8491ae83618fbd887ae61c21e6e043. Separate replay computes the simple integral quadratic for each witness source without any floating direction discovery and confirms union coverage on the original pair domain **75,204/77,236** and **27,142/27,912**, not merely a log count. The full `wings.py` driver independently regenerates its negative vector whenever needed and does not depend on the optional pool.