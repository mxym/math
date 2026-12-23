# Three typed ordinary-difference matchings of true 129s on the last seven face

Zhang, Yongxian

Work on the hypothetical rank-38 SRG(99,14,1,2) with no true 018, 024, 026, 228 or 230. Here cost always means ordinary squared Euclidean norm. Each row concerns a separate simple graph on actual true 129 fields. The two endpoints of an edge share an isolated positive root p. In each row a maximal matching has **at least** the size shown. The counts are not additive and are not counts of different difference vectors.

|Either the two 129s have identical signed star and cost of difference at most 46, or they have this physical alternative|minimum matching|
|---|---:|
|same signed star, k=2, actual cost 50 and p is their **only** common positive|4,869|
|same signed star, k=2, actual cost 50, exactly their root p common positive and their six prescribed neighbors common negative; the difference has exactly three doubles|2,243|
|same root, type k=2, the signed stars differ in replacing one whole negative matching edge and have the same two singleton-negative seats; actual cost at most 38, and the difference is orthogonal to an actual 016 height-two at p|3,993|

In each cost-50 alternative the complementary 016 below is an actual field, orthogonal to the ordinary difference. In the clean 2,243 row, each same-sign subset of its three double pivots is independent in the host. The third row does not assert equality of complete signed stars. No unconditional cap of four on *all* realized choices of T is claimed.

## Ten keys, with at most one and three failures

Use the complete-star formulas and rounded independent-bin budgets in ../2026-12-23-129-equal-star-short-disjoint-matching/README.md. If f and g have the same isolated root p, let R be the six negative seats in its 7-edge link. Write k for the number of full edges of R, B_R=1+d_p+D_R, h=f-g and j=f+g+B_R. Then ||h||²+||j||²=94−14k and h·j=0. In a family with no same-star h of cost ≤46, the ordinary k=0,1,3 bins have at most 3,2,2 occupants respectively. A k=2 bin has at most two, and if two, the cost must be 50: their j cannot vanish, cannot be a height-two 014, and cannot have cost 18 on this face. Thus j is a true 016, j(p)=0. On p's link are exactly two full PN edges: j has +1 on the two singleton-negative seats of R, −1 on their two mates. The remaining ten seats comprise five entirely j-zero link edges. Two such edges, indexed by the unordered pair T of different axes among five, complete R. Each oriented j,p,T specifies R; in the independent family there is at most one pair there.

The unconditional ordinary 016 support theorem is the unique C8 deck (../2026-12-21-mixed-fano016-injects-018/README.md, “The 24 sites of one source”, citing ../../unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md; also see ../2026-12-23-fano-support-and-016-signed-mass.md). It is an all-rank conclusion for an actual neutral 016, not an extension count or an assumption on all small fields. Both independent shores have 8 sites, each with 4 contacts across. Each two sites on one shore have one or two common sites on the other (the Gram is 2I+2J−A(C8)). There are at most 8 height-two zeros per oriented j: each consumes a pair of positives of mutual internal codegree 1, since it cannot consume one of internal codegree 2. There are eight such pairs, each with capacity one external common neighbor. Thus the total M of marked (oriented j,p) with both PN edges matched is at most 8G016, where G016 already counts **both orientations**.

Let A be the two j-positive seats in the p link, B the two j-negative seats. Each b in B sees its mate in A and three positives outside N[p]. The two b's already share the zero p, so they can have at most one common j-positive (host codegree 2), but the C8 Gram gives at least one. It is outside N[p] as the link is a matching. Thus the six exterior positives of j have respectively 2,1,1,1,1,0 parents in B. None has a parent in A (independent shore). The unique last site y+ hence has both its parents on j-blank axes. These axes are distinct: different-axis pairs of neighbors of p label the 84 exterior vertices bijectively, while two mates already have p as the unique cap of their edge. Interchanging signs defines y− analogously outside N[p], with no B or A parent. Write T+ and T− for the unordered pairs of blank parent axes of y+ and y− respectively.

At every exterior site x, (f+g)(x)=j(x)−1+d_R(x), with d_R the number of its two parents in R. At a j-zero site the RHS is never ±2. On a positive j site the only possible +2 is at y+ with T=T+: any other positive has a parent in B, not in R. On a negative j site, −2 is possible only at y− with T disjoint from T−: every other negative has a parent in A, which lies in R. The converse holds in each case. Within the closed star exactly p is common positive and exactly R common negative. Thus exactly one of the ten candidate keys can have a second common positive and exactly three can have a seventh common negative; the two exceptional sets **can overlap**. This is a constraint on the possible keys, not a claim they are all realized. In the clean case, ordinary dot product is (58−50)/2=4, whereas equal-sign overlaps contribute 1+6. Thus there are precisely three opposite-sign positions, the double pivots of h.

If two like-signed double pivots a,b were adjacent, orient h positive there. Then D_{a,b}−h has charge 2 and cost 36+50−56=30. Every raw charge-two cost-30 field is signed unit: at a +2 or larger pivot subtracting its station would have absolute charge one and cost ≤17, below the unconditional floor 21. At a −2 pivot, adding its station gives charge 3 and cost 33; a field of charge 3 and cost 33 must only take values −1 and 0 (sum −33), whereas the pivot would now be +1. A smaller pivot similarly gives cost below the charge-three floor. Therefore this would be a true 230, absent. Negative pivots follow by reversing h.

## Two overlapping exceptional keys produce actual shorter differences

Suppose the same oriented j,p pays two exceptional bins indexed by T,S with |T∩S|=1. Write their pairs as m_T±u and m_S±v, where m_T=(j−B_R)/2, and ||u||²=||v||²=50/4. The difference of the two centers is half the difference of two full, distinct link-edge station sums. Each full edge sum has norm 36, and their mutual inner product is 8, so ||m_T−m_S||²=14. Both residuals are orthogonal to every station on N[p]: each ordinary difference vanishes there and has charge 0. Hence the four actual cross squared differences are two each of 39±2u·v. As neutral differences have even integral cost, the cheaper pair of opposite corners gives two disjoint actual differences of cost ≤38. All four sources have ordinary product 1 with j: j·B_R=14 from its two prescribed positive seats, j·u=j·v=0. Thus the cross differences are orthogonal to j. Their two signed stars are distinct exactly by an exchange of two entire blank-for-j axes, as stated. In a set avoiding the third edge graph the active T pairs therefore form a matching on five axes, of size at most two.

## Unrooted supply and exact replay

Use the actual vertex-cover inequality from ../2026-12-23-129-equal-star-cover-97651/README.md: |C|≥L−K/3, where L=U129−20G335/3 and K upper-bounds all isolated-positive signed-star flags on fields outside the cover C. The baseline K with k=0,1,2,3 per-bin bounds 3,2,1,2 is 99(3·448+2·1680+840+2·35)=555786. Only second occupants of exceptional k=2 bins add to K. In the first, second and third graphs those extra bins number at most dM with d=1,4,2 respectively. Thus
\[
 |C|\ge L-\tfrac{8d}3G016-185262.
\]
The attached pure Python verifier replays three independent exact 144-coordinate prices on the immutable input chain of the global true129 stock theorem, using the same fixed face, inequality signs and original cone checks. Exact lower bounds for L−8dG016/3 have common denominator 77674074425465538398904777272086551709733 and respective numerators:
- d=1: 15146316479609375405422406108616563062138316123;
- d=4: 14738355888290109247111695291062033526968964779;
- d=2: 15010329615836286685985502502765053217081865675.

After subtracting 185262 and taking ceilings, |C|≥9737,4485,7986 respectively. The endpoints of any maximal matching form a cover. These deductions do not imply any of the three alternatives alone, an inventory of distinct 016 or of distinct short differences, or a contradiction for the seven-type face.


Independent exact replay: a fresh root-side standard-library execution on the pinned 144-coordinate input chain verified each 137-term rational bound, covers 9737/4485/7986 and matchings 4869/2243/3993. These are three different alternative graphs, not addable inventories.
