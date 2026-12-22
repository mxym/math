# A rank-free Mantel bound on pairs of 22-cocliques meeting in eleven

**Zhang, Yongxian · 2026-12-22**

Let G be a hypothetical strongly regular graph with parameters (99, 14, 1, 2).
Call a 33-set a **333 carrier** if every vertex in the set has exactly two
neighbors in it and every vertex outside has exactly six. If there are (m)
actual 333 carriers, then the number of unordered pairs of 22-cocliques
meeting in eleven vertices is at most ⌊m²/4⌋. The bound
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

## The carrier graph is triangle-free

Suppose three carriers X₁, X₂, X₃ were pairwise adjacent. Label each
physical vertex by the indices of the carriers containing it. Two
adjacent physical vertices must either have disjoint labels or have
labels whose union is {1,2,3}: a shared label and a label omitted by
both would put them in the same independent wing of the corresponding
carrier pair.

Write F for the triple-label class, Pᵢ for the double-label class
missing i, and Sᵢ for singleton {i}. The three equalities
|Xᵢ ∩ Xⱼ| = 22 show that the Pᵢ all have the same size s, and
|F| = 22−s. Since each carrier has size 33, |Sᵢ| = 11−s.

Let v be in Pᵢ, with j and k the two other indices. By the O₃ row
of the table, its two-element neighbor sets in Xⱼ and Xₖ share
exactly one vertex. That common neighbor must have full label:
it shares j and k with v and therefore its label must add i.
The private neighbor in Xⱼ must have label {i,j}, since it shares j
and does not have k; the private neighbor in Xₖ has label {i,k}.
These are exactly the three neighbors of v in F, Pⱼ and Pₖ combined.
Because v is outside Xᵢ and has six neighbors in it, its other three
Xᵢ-neighbors are all in Sᵢ.

Now let x be in Sᵢ. Its two neighbors inside Xᵢ must both be in F,
by the label rule. Write t for its number of neighbors in Pᵢ, the
only double-label class it can meet. For each j distinct from i,
it has six neighbors in Xⱼ, of which two are in F and t in Pᵢ;
hence it has 4−t neighbors in Sⱼ. On the other hand, for the pair
j,k of indices distinct from i, x is outside Xⱼ ∪ Xₖ and has 2+t
neighbors in their intersection F ∪ Pᵢ. Only the values four and six
are possible by the I and O₂ rows of the table. Thus t is two or four.

Counting Pᵢ–Sᵢ edges in both directions, the sum of all t in Sᵢ equals
3s. Therefore 2(11−s) ≤ 3s ≤ 4(11−s), and 3s is even. This forces s=6.
Each Sᵢ has five vertices, four with t=4 and one with t=2. The former
have no neighbors in any other singleton class. But the vertex with
t=2 needs two distinct neighbors in each other singleton class,
where at most one is available. This contradiction excludes a triangle.

Mantel's theorem gives the stated bound. In particular, if there are K
actual 22-cocliques and n₀,n₁ have degree zero or one, respectively,
in their intersection-eleven graph, then the degree sum gives
2n₀ + n₁ ≥ 2(K − ⌊m²/4⌋). Thus caps m≤16 and K≥88 would imply at
least 24 distinct cocliques of degree at most one. This is a structural
bound, not a nonexistence proof.
