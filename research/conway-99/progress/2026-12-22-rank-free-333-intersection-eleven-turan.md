# A rank-free bound on pairs of 22-cocliques meeting in eleven

**Zhang, Yongxian · 2026-12-22**

Let G be a hypothetical strongly regular graph with parameters (99, 14, 1, 2).
Call a 33-set a **333 carrier** if every vertex in the set has exactly two
neighbors in it and every vertex outside has exactly six. If there are (m)
actual 333 carriers, then the number of unordered pairs of 22-cocliques
meeting in eleven vertices is at most ⌊m²/3⌋. The carrier is the support of the negative unit field of type 333. The bound
does not assume a rank or the absence of any marking.

## From a pair of cocliques to an edge of carriers

Every vertex outside a 22-coclique has exactly four neighbors in it: over the
77 outside vertices the first and second factorial sums are (22·14=308)
and (2·22·21=924), so the sum of squared deviations from four is zero.

Write (I=C ∩ D), (A=C ∖ D), (B=D ∖ C) for two
22-cocliques with (|I|=11). Outside their union, let (d) be the number of
neighbors in (I). The first two moments are (Σ d=154) and
(Σ d²=374), since the 55 pairs in (I) each have exactly two common
neighbors and both are outside the union. Over the 66 outside vertices
(Σ(d-2)(d-3)=0), so (d=2,3) only. Denote the resulting classes by
(O_2,O_3), of sizes 44 and 22. An outside vertex has (4-d) neighbors
in each of (A,B). The complete neighbor table, with the classes ordered
(I,A,B,O_2,O_3), is

| From | I | A | B | O₂ | O₃ |
|---|---:|---:|---:|---:|---:|
| I   |0|0|0|8|6|
| A   |0|0|4|8|2|
| B   |0|4|0|8|2|
| O₂  |2|2|2|4|4|
| O₃  |3|1|1|8|1|

To obtain the last two columns, count the remaining neighbors by degree 14
and use (H² = 12 Id − H + 2J), where (H) is the adjacency matrix:
if the vertex has (d) neighbors in (I), the weighted neighbor sum is
(2d_{O_2}+3d_{O_3}=12·1_I − d + 22).

Define a simple graph on actual 333 carriers by joining (X=A ∪ O_3)
and (Y=B ∪ O_3) for each such pair of cocliques. Both are carriers by
the table. The edge recovers (O_3=X ∩ Y), the two wings by set difference,
and (I) as the vertices outside (X ∪ Y) with six neighbors in
(O_3). Thus distinct coclique pairs give distinct edges.

## The carrier graph has no K₄

Suppose (X_1,…,X_4) were mutually adjacent. Label each vertex of
G by its membership in these four sets. For an edge of G with
endpoint labels (M,N), either (M ∩ N = ∅) or
(M ∪ N=[4]): otherwise an index in the intersection and one missing
from both would put the two endpoints within a single independent wing
of the corresponding pair.

A vertex of label ([4]) has four two-element neighbor sets within
the respective (X_i). They pairwise meet in one vertex, by the
(O_3) row. Four distinct two-element sets pairwise meeting in one
have a common element: if three without a common element form a triangle,
no fourth distinct pair meets all three. Thus a four-label vertex has
one four-label neighbor and one neighbor of each singleton label;
there are no neighbors of label size two or three. A vertex of label
({i,j}) would need one neighbor in (X_i ∩ X_j), by the same
(O_3) row. Its label would have to be ([4]), by the edge rule, which
has just been shown impossible. Thus there are no double-label vertices.

Write (F) for the four-label class, (S_i) for singleton ({i}),
and (T_i) for triple ([4] ∖ {i}). The six equalities
(|X_i ∩ X_j|=22) imply that the four (|T_i|) have a common value
(r); hence (|F|=22-2r) and (|S_i|=11-r).
A vertex in (T_i) has exactly one neighbor in each of the three other
(T_j): in each pairwise intersection (X_j ∩ X_k) containing the
vertex, the only allowable class for its unique joint neighbor is the
remaining triple class. Its six neighbors in (X_i) (which omits this
vertex) therefore include exactly three in (S_i).

For (x ∈ S_i) write (t=d_{T_i}(x)). It has exactly two neighbors in
(X_i), both in (F) by the edge rule and absence of double labels.
For each (j ≠ i), its six neighbors in (X_j) consist of those two
plus (t) in (T_i) and (4-t) in (S_j). Take distinct (j, k ≠ i).
The vertex (x) is outside (X_j ∪ X_k); in the table it is in
(I) or (O_2), so it has zero or two neighbors in the wing
(X_j ∖ X_k = S_j ∪ T_k). The edge rule bans (S_i)-to-(T_k)
edges for (i ≠ k), hence (t ∈ {2, 4}).

Counting edges between (S_i) and (T_i) gives
(2(11−r) ≤ 3r ≤ 4(11−r)) and (3r) even. Consequently (r=6).
Each (S_i) contains five vertices, exactly one with (t=2) and four
with (t=4). The latter have no neighbors in any other singleton class.
Yet the vertex with (t=2) needs two distinct neighbors in each other
singleton class, where at most one is available. This contradiction
proves the claim.

Turán's theorem now gives the stated bound. For example, if independent
certificates imply at most 16 actual carriers and at least 88 actual
22-cocliques in a subcase, there are at most 85 intersection-eleven
pairs, so at least one coclique has at most one intersection-eleven
neighbor. In fact, if n₀ and n₁ are the counts of cocliques of degrees zero and one
in the intersection-eleven graph with K vertices, the degree sum gives
2n₀ + n₁ ≥ 2(K − ⌊m²/3⌋). The example therefore has at least three
cocliques of degree at most one. This does not exclude the subcase.
