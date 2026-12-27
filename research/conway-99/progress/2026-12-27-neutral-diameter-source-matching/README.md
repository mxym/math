# Diameter trees: both ends of every shortest-switch ticket can be paid without reuse

Zhang, Yongxian

This is an **alternative choice of physical tickets** for the [seven-family neutral ledger](https://github.com/mxym/math/commit/2900cb0c7d79141d4cf06030150cd7bd20434ce2). It leaves the total RN unchanged (one less than the number of sources at each occupied slot), but not necessarily its W, R_c or H_c. In this ledger the highest two **actual first-use** populations satisfy the simultaneous all-rank upper price
```
                2(H83+H85) ≤ P26.
```
Here P26 is the number of eligible physical directed 026 source/root records, not a formal count of signatures. Use its [exact calibration](https://github.com/mxym/math/commit/4eaf12f9afc1d4d69b0f5907372c8deeea91748c): P26=26T−2E+B1−M≤26T−3B1−2B2. The bound below actually spends the same bank on high mixed tickets as well. This is not the preceding fixed-founder ledger, so do **not** add the preceding ledger's 026 founder refunds or compare its H values as if they were the same fields.

## Local tree and no duplicate ticket

At each actual neutral slot (p,Q), S is the set of its physical directed unit sources, each of norm-squared 16,…,26, equal to 1 at p and −1 on Q. For |S|≥2 choose a diameter pair a,b for the ordinary Euclidean norm, breaking ties by any fixed total order, add edge ab, and connect each remaining x to its **farther** endpoint among a,b. A simultaneous tie convention is specified below. This double-star is a tree, hence has exactly |S|−1 edges. Send every edge xy to W=d_p−x−y. Among edges with the same endpoint its sum recovers the other endpoint. A collision of an a-edge and a b-edge would give a+x=b+y, i.e. x−y=b−a. Project S onto b−a. Its width is at most ||b−a||² by the diameter bound and Cauchy–Schwarz, and a,b realize that entire width. Each extreme point is unique: a different point in the supporting hyperplane through a would be farther from b, and conversely. Thus x=b,y=a, the same edge. At fixed p the pattern of W on N(p) determines Q; hence (W,p) is an injective receipt over all selected edges. No arbitrary pairing or unproved invertibility of a sum is required.

## The two shortest lengths form a sparse single system

Let a short step be an oriented difference of squared norm 14 or 16. It is a genuine signed-unit 014 or 016. Any two distinct unoriented such lines have absolute usual inner product ≤4:
- 014/014: the [physical Fano intersection table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md).
- 016/016: the upper bound eight and exclusions seven/eight summarized in the [rank-free three-flag theorem](https://github.com/mxym/math/commit/af7ac969e8c13f046eed682e4e1757759b592b76), together with the [five](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513) and [six](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0) exclusions.
- 014/016: the [five](https://github.com/mxym/math/commit/1678e956) and [six](https://github.com/mxym/math/commit/2cf704030f112d1dc6918e3f72cdbf996da03fd7) exclusions; dot≥9 in acute orientation would give nonzero difference of norm²≤12. At dot seven the difference D−F is 016 with D·(D−F)=9. At dot eight it is Fano with F·(D−F)=−6. Both are impossible by the preceding same-size bounds.

In particular a sum of three or four signed short steps on distinct lines cannot vanish: take the product with one step; its square is at least 14, greater than 3·4. More generally in a zero sum of at most four short steps, aggregate coefficients on identical unoriented lines. If any nonzero coefficient remains, multiplying by that line gives an absolute diagonal term at least 14, while the other at most three terms contribute at most 12. Thus *every* coefficient is zero. A three-cycle with short sides is impossible. Four distinct source points with short steps around their cycle must cancel as opposite sides, never as consecutive sides (which would repeat a point). Thus they form an actual parallelogram with its two pairs of opposite sides equal as vectors.

For the diameter tree, if ab is short then all distances are short and the no-triangle result gives |S|=2. Otherwise every remaining x that could issue a short selected edge is short from **both** a and b. Any two such x,y give the short cycle a,x,b,y,a, hence x+y=a+b. This property implies at most two such points. When there are two, their two distances to the endpoints are swapped. If unequal, the farther endpoints are automatically different. If equal, send one to each of a,b, in the fixed tie order. All other ties may be arbitrary. Consequently **the short selected edges in any slot form a matching**; their *two* physical source/root endpoints are never reused by another short edge. This conclusion did not assume the sources have common norm.

A further local filter: when an auxiliary x is short to both endpoints, the two short lines a−x,b−x must be distinct as unoriented lines. If opposite on one line, the signed-unit fields x±v imply x vanishes on the support of v; both endpoints would have norm² at least 16+14>26, impossible. Thus ||a−b||² is between 14+14−8=20 and 16+16+8=40. In particular at squared diameter 18 or ≥42 the entire slot has **no short selected edge**. This does not assert all its other edges are inexpensive in terms of c.

## Real joint source invoices and actual first-use populations

For a ticket from source sizes i,j put s=i+j. Its difference square is 2s−c−5. Thus a short selected edge is exactly one at c=2s−19 or 2s−21. Such a W is absolutely private in the full diameter ledger: a different issuing root needs source-difference square at least 30 by the [two-root pricing](https://github.com/mxym/math/commit/761df68b8cfd39bc2a172b4b6bcb49d578abf1e6), whose proof uses only the incoming pair and the competing root's signs, not the selection rule. Write J_ij=J_ji for the **number of distinct** W of these two costs actually charged to sizes i,j. For each physical size i let P_i be its eligible directed source/root population. The matching, summed over all slots, gives simultaneously
```
               2 J_ii + Σ_(j≠i) J_ij ≤ P_i.
```
A source and its issuing root determine its slot, so there is no cross-slot reuse of a single record. In particular J_26,26=H83+H85: at c≥83 any issuing pair has both sizes 26 by the maximum sum and minimum difference 14. The remaining terms in this very same 026 bank are J_24,26 (c=79,81), J_22,26 (75,77), J_20,26 (71,73), J_18,26 (67,69), and J_16,26 (63,65). Each is counted only at its actual pair type. We do not identify all H81 with one subpopulation, or count an ordinary nonneutral 337 as a source.

One may use a different hybrid ledger if the price of 026 records in shorter-source slots matters: where a source of size ≤24 exists use a minimum-size fixed founder and ordinary star; in slots containing only 026 use the diameter construction above. These slots are disjoint and each choice has the required (W,p) injection. Then every 026 record in a mixed slot issued exactly one mixed ticket R_mix,26, and no top-cost edge arose there. Therefore the stronger, differently selected price is
```
               R_mix,26 + 2(H83+H85) ≤ P26.
```
If E_pure is the total number of selected 026×026 edges in this hybrid ledger, then also R_mix,26+E_pure+(H83+H85)/2≤P26: every pure-only slot consumes |S|−1 tickets and up to two top tickets. These are alternate bounds, not additive. Together with RN≥U−B on rank 38 (U=15304, or 79877 without 018), this gives, for example, that RN−R_mix,26−H83−H85 ≥ U−B−P26+H83+H85. No bound here determines the remaining lower-cost first uses; this is not a rank exclusion.