# Four Hoffman-producing extreme neighbors per genuine native 123

Zhang, Yongxian

Work at rank 38 in the original native class. Orient each genuine signed-unit 123, denoted (Y), to have sum +11 and square 23. Let (S=C123-99) count these fields, excluding the 99 literal stations, and (E) count fields with an edge in their six negative sites. Say two fields are extreme neighbors if their ordinary inner product is −12. In the whole rank, with no mark absences, each field has **at most four extreme neighbors**. If a field with a negative edge has four, at least two of those four also have a negative edge. Neighbors of a fixed field have pairwise ordinary inner product 9. In particular the extreme graph is triangle-free and its undirected edge count (T) is at most (2S).

Each extreme pair sums to a specific actual native Hoffman 22-coclique, with no projective extension choice. Conversely a sum that is a Hoffman 22-block has product −12. A block may be realized by multiple disjoint pairs; no global injection into blocks is assumed.

## Extreme-neighbor footprints

Write L and C for the negative six and positive seventeen sites of Y. The [support and height theorem](https://github.com/mxym/math/commit/dbd587d305ba2a3fb245cabb9432258ac5cd97d2) shows that b, the number of edges in L, is 0 or 1; C spans a matching with b+1 edges. For a zero x of Y put k(x)=|N(x) intersection L|. Its C-degree is k(x)+2, and exactly 37−b zero sites have k=0.

If Y and Z have product −12, H=Y+Z has sum 22 and square 22. Since its coordinates are integers, every one is 0 or 1 (sum of h(h−1) is zero). Also AH=4·1−4H, so its 22-support is independent. It is native because the summands are. Hence each neighbor Z_i is negative on some six-set M_i contained in C and positive on L together with an eleven-set J_i outside L union C. Its block is H_i=(C minus M_i) union J_i, and different i give different blocks.

Two distinct native 22-blocks intersect in one or eight by the [native Hoffman theorem](../2026-12-25-rank38-global-hoffman-cap/README.md): the neutral difference has square 44−2j, a positive multiple of 14 and at least 28. For H_i,H_j the common C sites alone are 5+|M_i intersection M_j|, ruling out one. Therefore
~~~
|M_i intersection M_j| + |J_i intersection J_j| = 3,
Z_i · Z_j = 8−2·11+23 = 9.
~~~
At a shared J site x, all k(x)+2 C-neighbors must belong to both M sets: neither H_i nor H_j contains a neighbor of x. In particular the two intersection sizes above can only be (2,1) or (3,0); a shared J site necessarily has height zero. Thus no pair shares two J sites.

In its own positive shore L union J_i, each vertex x of J_i has exactly k(x) neighbors, because J_i is independent and L supplies the rest. This shore is a matching with 1+b_i edges, where b_i is the edge count of M_i. Exactly b edges are inside L. Consequently exactly 1+b_i−b members of J_i have height one and the remaining 10−b_i+b have height zero. For any selected m neighbors, with t=sum b_i,
~~~
(10+b)m−t ≤ (37−b) + binom(m,2).
~~~
Indeed the left counts all height-zero incidences; any point used r times accounts for r−1 incidences beyond its first, bounded by binom(r,2), and distinct points cannot spend the same pair. The inequality applies to any subfamily, without circularly supposing a bound on m.

## The one-edge saving that excludes the fifth neighbor

If b=1 and m=5, even t=5 needs 50 incidences among 36 positions, with at most ten saved by repetition. This is impossible. For b=1,m=4, the same calculation gives t≥2.

Suppose b=0. The positive shore C has just one edge ab. For any family of five neighbors the basic inequality forces t≥3. The t neighbors whose M_i contains an edge all contain ab. For any shared J site of two of these t neighbors, their common M is exactly the pair a,b; thus x must be the **unique** common neighbor of the adjacent vertices a,b. Within the t-set the total excess of incidences over the union is at most t−1, not binom(t,2). After taking this union, add the other m−t sets. Each further excess can be charged to a different intersecting index pair with at least one index outside the t-set. (For a new set, charge each of its already-seen points to one earlier set containing that point.) For t≥1 this proves
~~~
(10m−t) − 37 ≤ binom(m,2) − binom(t,2) + t−1.
~~~
For m=5,t=3,4,5 the required excesses are 10,9,8 and the upper bounds are 9,7,4 respectively. No choices remain. Any family of size at least five would contain a five-subfamily, proving the bound.

## Global ledger

Classify the undirected edges by endpoint bits 00,01,11, with counts T00,T01,T11. Summation gives
~~~
2T00+T01 ≤ 4(S−E),    T01+2T11 ≤ 4E,    T01+T11 ≤ 3E.
~~~
The third row follows at an edged center with degree d and t edged neighbors: d−t/2≤3 since d≤3 or d=4,t≥2. Distinct neighbors of any center have product 9, so the extreme graph contains no triangle. For fixed H, Z=H−Y is uniquely determined by Y, hence its pairs form a matching, not a single pair in general. These are necessary global incidence bounds, not an exclusion of all native 123s, all 22-blocks, or a graph.


The exact arithmetic of the incidence bounds can be replayed with `python3 -I -B verify.py` (standard library only).
