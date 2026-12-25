# A true radius-eight pair of 121s on different negative edges has at most two complete 29-site support boards

Zhang, Yongxian

**Theorem.** At every rank, if two true 121s have different negative edges and ordinary squared distance 16, their two signed supports together with their induced graph, up to exchanging records and relabeling, belong to **at most two explicitly regenerated types**. Each has eleven common positives, two common negatives, and five private positives and three private negatives in each record. The two negative edges are disjoint: of the two common negatives, each is an endpoint in precisely one record. The common positives of each negative edge (its unique triangle cap) are different sites, each positive in *both* records. No palette or 028 is required. We do not assert that either surviving board occurs in a Conway graph.

The complete induced graph on the union of the two supports is specified on 29 vertices, not just by selected counts. In the terminal 028 exchange application the eight common positive isolates must be among these eleven positives. This does not itself exclude the thirteen remaining five-record distance tables without a Fano difference.

## The 016 and the private/common split

Write the two fields c,c', each with sixteen positives and five negatives, and let X,Y be the positive and negative shores of the true 016 f=c−c'. For the [unconditional actual C8 deck](https://github.com/mxym/math/commit/6a1f1767), the shores are independent sets of size eight linked by a four-regular bipartite graph. The pairs in one shore that have just one common opposite-shore neighbor form a simple 8-cycle (all other pairs have two). Its eight edges are in bijection with the eight exterior height-two sites; the other exterior sites have height one or zero. Here height is the number of neighbors on X, equal to that on Y. This census is also recalled in the [all-rank height-two paper](../2026-12-24-016-eight-high-one-edge-physical.md). The checker independently generates all four-set decks having this fixed C8 deficiency, with maximum two-point block intersection: the two indexed solutions are conjugate. Take the Y neighbor masks on X to be 43,149,101,89,86,202,178,172 in binary (low bit first X site).

On X let C consist of sites where c=0 and c'=−1, with A=X minus C; on A we have c=1,c'=0. On Y use D of private negatives for c and B=Y minus D of private positives for c'. Both records coincide outside the 016. Their private positive counts agree; put k=|A|=|B|. The common positive set P has 16−k sites and the common negatives U have m=k−3. In each field the private negatives on its single shore are independent. Because the records' two negative edges are distinct, U is independent too. Each negative edge runs between U and a private negative. Thus m≥1, 8−k≥1. Exactly one neighbor slot from U lands in C, at a named endpoint a, and exactly one in D, at b.

At x in A there are exactly 2−d_D(x) neighbors in U, since every true 121 positive has just two negatives. At each x in C the count is [x=a]. The analogous equations hold on the other shore. With e the number of C–D edges, summing over X gives
```
sum_{u in U} height(u) = 2k−[4(8−k)−e]+1 = 6k−31+e ≤2(k−3).
```
So k≤6. If k=4, U consists of the single common negative u, an endpoint in each record. Each h in P must have all its X,Y parents in C,D (it is positive in both records). Its remaining 2−height(h) negative neighbors are in U. Consequently there are no blind common positives, and the height-one common positives are exactly the neighbors of u in P. In c, u needs seven positive neighbors, of which height(u)−1 are in A (it has one C parent). Thus there are 8−height(u) height-one common positives and 4+height(u)≥4 height-two common positives. Each of the latter needs a different deficiency edge inside the four-element C, whereas a proper four-subset of an eight-cycle induces at most three edges. Hence **only k=5,6** need consideration.

## Completing all actual common positives from the literal negative sites

Choose C,D modulo the preserving permutations of the fixed indexed bipartite deck. These give respectively 392 and 100 possible pairs. Choose a in C,b in D. A point of U has on each shore a footprint which is empty, a singleton, or an actual deficiency edge; the two heights must agree. The preceding pointwise equations give the exact required number of contacts into each shore site. Match the two lists of footprints in every height-preserving way, permitting repeated zero/singleton segments but not a repeated deficiency edge on the same shore. Discard a placement only when a site pair would have more than its two (or one at an edge) allowed common neighbors. This yields 287 and 94 necessary lists of common negatives.

Now every p in P has, for each record, exactly **two named negative** neighbors:
- at height zero a pair of U;
- at height one one C, one D and one U (the two negatives of either record are its C or D contact, plus U);
- at height two one deficiency edge entirely in C, and one entirely in D, with no U.

For any pair of negatives of one 121, its total number of common positive neighbors is two for an endpoint/free pair and one in the other two cases (edge mates or two free negatives). Indeed an endpoint exhausts 1+2+2+2 among its seven positives; once both endpoints have been counted, the three free negatives each have two residual incidences, forcing one for each of the three free/free pairs. Subtract their known common *private* positives from those exact pair requirements. For two U points the residual prescribes the number of P vertices on that pair and must be the same in the two fields. For two C (respectively D) points it decides whether a height-two P on that edge is required, with at most one and only on a deficiency edge. For a pair (u,x), x in C or D, it gives the exact number of height-one positives meeting that pair. Match the two required height-two edge lists bijectively; for each u, match the C and D height-one lists in every possible order. A core X,Y pair has at most 2−[adjacent] common parents outside K. The resulting 40+9 necessary completions prescribe the induced graph on all 29 sites: bipartite original K, the U and P attachments just described, and no other edges (each of U and P is independent). Requiring that all 29-site pairs respect their physical codegrees leaves 18+5 boards. Repeated identical footprints here mean distinct vertices when the exact multiplicity requires it.

## Seventy outside stations and integer separators

All remaining graph sites z are zero in both records. On X,Y enumerate its zero/one/two parents as for U. Include an arbitrary subset of U in its neighborhood. Writing x,y for its parent masks and q for its U contacts, the number of P neighbors in z must be
```
2+|q|+|y intersect D|−|x intersect A|
 =2+|q|+|x intersect C|−|y intersect B|.
```
This is the eigen-equation (A_graph+4I)c=2 at z, and likewise for c'. Try **all** sets of this cardinality in the actual named P. Two sites whose core common-neighbor capacity is saturated cannot both be selected. For every core site v also require |N_core(v) intersect N(z)|≤2−[v in N(z)], the exact upper allowance for the pair v,z. Each surviving footprint is a possible column of a relaxed table. Its required rows are population 70, remaining degree 14−d_core(v), and remaining pair count 2−[v adjacent w]−|N_core(v) intersect N_core(w)| for every pair. All true graphs give nonnegative integer tables, so a strict separating integer price rules the board out.

Of the 23 boards, nineteen are strictly impossible. The exact prices are replayed on 39,285 generated columns (on fourteen boards a single missing codegree row suffices). The four survivors are all at k=5; an explicit search of simultaneous sign-swap and rearrangement of the C8 deck pairs boards 0↔3 and 1↔2. The common negatives each have height one and the eleven common positives have heights 0,1,2 with populations 2,8,1. Read edge endpoints and their single triangle cap directly from these fully named cores. The two remaining unoriented types are necessary possibilities only.

Run `python3 -B verify.py` using only the Python standard library. No optimizer, sampled cases or graph construction is required. 
