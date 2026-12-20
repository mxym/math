# Several vertex-disjoint far zero triangles for one 337

Zhang, Yongxian · 20 December 2026

For a clean 337 field let Y be its family of all-zero triangles missing both positives and their neighborhoods. By the [far zero triangle count](2026-12-20-337-far-zero-star.md), |Y|≥max(8,14−θ), where θ counts its negative triangles. A far zero vertex has eight zero neighbors by the field equation; since its neighbors pair into triangles, at most four members of Y contain it.

**Packing lemma.** In any family of triangles in an SRG(99,14,1,2) with at most four through a point, nine triangles guarantee three vertex-disjoint ones, and thirteen triangles guarantee four.

Any two triangles share at most one point. There is no triple of distinct triangles intersecting one another at three distinct points: those points would themselves form another triangle on shared edges. In particular, a triangle not through v can meet at most one member of the pencil of triangles through v. A pairwise-intersecting family has a single common point, provided it contains at least two triangles.

First suppose the matching number is at most two, and let Δ be the largest pencil size. If Δ≥3, the family outside a pencil of size Δ has matching number at most one: two disjoint exterior triangles could meet at most two pencil members, so a third disjoint triangle could be added. The exterior family is concurrent and has size ≤Δ, giving total ≤2Δ. If Δ≤2 the intersection graph of the family is triangle-free, and its independence number is at most two. It therefore has at most five vertices: a vertex with three neighbors would give an independent triple; if every degree is at most two a union of paths and cycles on at least six vertices without triangles has independence number at least three. Thus at most eight triangles can have matching number at most two, at most six if Δ≤3.

Next suppose the matching number is at most three. If Δ=4, the family outside a four-member pencil has matching number at most two, for the same pigeonhole reason. Hence the whole family has size ≤4+8=12. If Δ=3, fix such a pencil and write n for the number of exterior triangles. For each of the three pencil members, the exterior triangles that miss it have matching number ≤2 and pencil size ≤3, hence number at most six by the first part. Each exterior triangle misses at least two pencil members, so 2n≤18. Again total size ≤12. If Δ≤2 the intersection graph has maximum degree at most three since a triangle has three sites. Greedy independence gives at least one in every four vertices, so size ≤12 when the matching number is ≤3.

Consequently, **if θ≤1 then four pairwise vertex-disjoint triangles of Y are guaranteed**; if θ≤5 then three are guaranteed. In particular this supplies a fixed twelve-zero configuration anticomplete to both positives in the triangle-free-negative branch. Vertex-disjoint triangles need not be anticomplete to one another: edges between two form a matching of size zero to three. No 026 or contradiction is implied by this packing theorem alone.


## Joint translations at three or four disjoint triangles

Let $X$ be the union of $k$ disjoint members of $Y$ and let $e$ count edges between distinct triangles. Set $D=3I-A$. The fold $b-D1_X-\mathbf1$ has charge $12-3k$ and its cost is
$$
37+(21\cdot3k+2(3k)^2-14(3k+e))-2(6\cdot3k)+99-2(-33+33k)
=18k^2-81k+202-14e .
$$
For $k=3$ the cost is $121-14e$ and the charge is three, so $e\le6$ by the mass floor. If $e=6$ we have a genuine unit 337. At each old triangle site the new value is the cross-triangle degree minus two, hence every such vertex has at least one cross-triangle contact. If every eligible 337 has triangle-free negative shore, no old triangle can have total cross-degree three, which would make all three of its vertices negative in the new 337. The three counts between pairs of triangles therefore have to be $(2,2,2)$: at total six, the other possibilities $(0,3,3)$ and $(1,2,3)$ each give a triangle with cross-degree sum three. In the $(2,2,2)$ case each triangle has one vertex of cross-degree two and two of cross-degree one.

For $k=4$ the cost is $166-14e$ and the charge is zero. Any nonzero neutral field has cost at least 14, and $166-14e$ cannot be zero for integral $e$, so $e\le10$. Equality gives a raw neutral norm-26 vector, not necessarily a signed unit. If the relevant extension lacks both unit 026 and the 121 source of the non-unit norm-26 shell, equality is also forbidden. These operations use site translations and so preserve eligibility.
