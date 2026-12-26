# A paired full component costs at least 66 on its external rows; the entire six-full 123-grid endpoint is impossible

**Scope reconciliation (2026-12-26):** The pre-existing rank-independent [63-grid theorem](https://github.com/mxym/math/blob/main/research/theory-2026-12-13/conway-99/grid-bound-63/README.md) is stronger numerically. This note is retained for its alternative argument and any distinct structural statements, not as a new numerical grid bound. See [reconciliation](../2026-12-26-reconciliation-grid-bounds.md).

Zhang, Yongxian

In every SRG(99,14,1,2), a matching pair of full triangles costs **at least 66** ordinary deficit on its thirty physical exterior rows, or **at least 67** if its ordinary third core row is included. For a collection consisting of matching pairs these extended payments are disjoint. In particular **G=123 with six full lines is impossible**. Combined with the [external-third-row theorem](https://github.com/mxym/math/commit/3f4a08ce989154709c100b093d7be3548aa4659b), a 123-grid graph could only have exactly one triple-full grid, with three or four full lines all inside it. Its point counts would be exactly 13 inside this grid and 11 elsewhere. This does not yet exclude those two possibilities or settle Conway 99.

## The missing homogeneous-prism price

Use the notation and proved [actual 30-row inventory](https://github.com/mxym/math/commit/5f8ddafd2006cca1305d3c04151e1768c33d8e14). A full matching pair A,B has one physical parent grid Q with ordinary third row C. The three saturated core rows each have ten genuine matched outside triangles, and these thirty disjoint lines partition the 90 exterior sites of Q. Put d=g(C)−1∈{0,1,2,3}; 2d of the ten C-colour outside rows belong to true outside prisms of C, the others are unpaired. Every grid on an exterior row is either its parent (if one exists), or has its three parallel rows outside Q, one of each of the three core colours. Let K count these nonparent grids. The above inventory together with the [zero balanced triple theorem](https://github.com/mxym/math/commit/70c979a44e78e027fc7c8e37e9149a707b7a3173) gives K≤10: there are at most ten aligned A–B component pairs and none can pay twice, since that would generate a balanced triple. It also shows every nonparent grid's C-colour row U must be **unpaired**. Indeed all A- and B-colour rows have parents, and a nonparent grid using three paired-colour rows would yield a forbidden balanced triple. This use of balanced triples makes no new assumption about matchings that do not form true grids.

Each unpaired C-colour row U can belong to **at most two** such grids. It is far from A, and in the full A-prism with opposite rows B,C (namely Q), the three sites of U have three distinct anchors, forming exactly the row C. Thus Q is already one homogeneous prism for U at A. For each nonparent grid containing U, its A-colour row V is perfectly matched to U and is one row of an *exterior*, hence different, A-prism. As its sites all have their unique neighbour in that prism on V, this too is homogeneous for U. Two such different nonparent grids cannot use the same A-prism: U's three actual anchors in this prism determine V uniquely, and two perfectly matched triangles U,V determine their third parallel by the true caps of their three matching edges, hence have at most one common grid as parallel lines. The [all-rank far-triangle footprint theorem](https://github.com/mxym/math/commit/2ed26f06aa13e0aee412297ae442d2d998ee7f66) bounds the number of homogeneous A-prisms of any actual far triangle by three. The slot already occupied by Q leaves at most **two**. There is no parent grid for an unpaired U. We conclude
```
K ≤ min(10, 2(10−2d)),    d+K ≤12 .
```
Parent grids contribute 20+2d total incidences on the thirty exterior rows; each of the K nonparent grids contributes three. Their total ordinary deficit, summed over those thirty lines, is exactly
```
120−(20+2d+3K)=100−2d−3K ≥66 .
```
Including C adds 4−g(C)=3−d, so the extended cost is 103−3(d+K)≥67. The four values d=0,1,2,3 give extended lower bounds 73,70,67,70 respectively.

## The extra lines really are new

Exterior stocks of distinct paired components are disjoint by [far-stock separation](https://github.com/mxym/math/commit/a6eb60733ca4a46fab7235870cdb5864c64cceac). Each outside row of a paired grid is far from at least one of its genuine fulls. Its own third core row C is not one of these thirty. Nor can it be an exterior row of **any other** paired grid. With L=A_graph−3I, write Q for the core and X,Y for its two full lines. For a full H in a different component, ⟨1_H,L1_X⟩=⟨1_H,L1_Y⟩=1: the distinct full pair is either disjoint with one cross edge, or meets once with four adjacency incidences. Distinct components cannot be matched, and the full geometry excludes zero and two cross edges. Because L1_Q=1 everywhere and C=Q minus X,Y as sets,
```
⟨1_H,L1_C⟩=3−1−1=1 .
```
In particular C is not far from H. Different components' ordinary third rows cannot coincide either: the ordinary third row of H's own pair is matched to H, giving the product 3 instead of 1. Thus any number of distinct paired components have *mutually disjoint* 31-line extended payments. Where other kinds of components are also present, this statement need not assert disjointness of those extra C-payments from every further non-paired tariff.

## Endpoint consequence

At G=123 and n=6 full lines the total ordinary deficit D=924+2n−6G=198. If there is a triple component, the [integral bound](https://github.com/mxym/math/commit/79510ea3bed8a2ed47446c205d0e804de5d5cce4) forces every full line to meet its grid. The [external-third-row theorem](https://github.com/mxym/math/commit/3f4a08ce989154709c100b093d7be3548aa4659b) makes all such fulls lie in that grid. Two extra transverse fulls on the same grid are [impossible at G=123](https://github.com/mxym/math/commit/d4f4cc1f0c0308ea32d53662ae81e06b09256f1f). Hence only the nontriple possibility remains: with the already-proved isolated/pair ordinary tariffs, D≥41u+64v and u+2v=6 imply u=0,v=3. These three pairs now pay **at least 201**, greater than 198.

The [external-third-row theorem](https://github.com/mxym/math/commit/3f4a08ce989154709c100b093d7be3548aa4659b) independently excludes all n=5 possibilities and pins every full of a triple-full graph to the one support. Since 3≤n≤6, and [n=3 or 4 forces a triple](https://github.com/mxym/math/commit/d53416baadcb2f57d54fc5f72dc2087e7cf4c8a6), only a single triple of full parallel rows or that triple together with **one full transverse column** can remain at G=123. In either case the exact [13/11 pointwise count](https://github.com/mxym/math/commit/13aded36d61d1c9f05852db0f5629ceddc517421) applies.

Run `python3 -I -B verify.py` to reproduce the small integer tariffs and endpoint comparison. The geometric step is the extra occupied homogeneous prism Q, not an integer optimization assumption.