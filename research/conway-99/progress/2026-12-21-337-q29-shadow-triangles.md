# Cube-shadow decomposition of the physical angle-29 graph on 337s

Zhang, Yongxian

Consider the graph on all true337 fields, joining distinct fields when their inner product is 29. Without a rank condition, missing-type assumption or shared-root assumption, every edge is in at most one triangle. More precisely, the edges have canonical unoriented cube-shadow colors. For each color, its nontrivial components form a disjoint union of edges and triangles. Every triangle of the whole angle graph is monochromatic.

## Inputs and canonical color

The difference of two adjacent fields is a nonzero neutral integral −4 eigenvector of squared norm 74−2·29=16. The [rank-free norm16 deck exclusions](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-rank-free-44/README.md) leave only the 8-cycle deficiency deck (the proof links the previous three exclusions). The [matched-partition calculation](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/n16-matched-partitions.md) gives exactly one unordered matched cube partition on this deck. Hence the difference is canonically z_i−z_j, where z_i,z_j are oriented bipartite signs on disjoint induced 3-cubes and both have the same shadow h=(A+4I)z_i=(A+4I)z_j. Reversing the ordered 337 pair reverses the global shadow sign, so {h,−h} is a canonical edge color.

As proved in the same matched-partition note, different cubes with the same signed shadow are disjoint and are linked by sign-preserving perfect matchings. The [four-matched-cubes exclusion](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-no-four-matched-cubes/README.md) thus leaves at most three cubes of a given signed shadow. This is a different exclusion from the absence of an induced 4-dimensional cube.

## Pairwise constraints at a vertex

Fix a true337 b and one orientation h of a color. Each neighbor of b in this color has the form b−(z_i−z_j) for two distinct cubes in this shadow class, with the z's oriented to h. If two such differences use opposite coefficients on a shared cube, their difference has four coordinates +2 and four coordinates −2 on that cube. This is impossible for the difference of two true337s: a coordinate +2 can occur only at a positive site of the first of those true337s, and there are just two positive sites. By the same argument there are at most two negative doubles.

Since the class has at most three cubes, any two distinct admissible differences at b must therefore share a cube with the same coefficient (the same source or same destination in the directed difference). Their difference is then exactly the difference of the remaining two oriented cubes, of norm 16 and the same shadow. In particular the two neighbors are adjacent in the same color. There cannot be three admissible differences at b: every two would need the same source or same destination, which is impossible for three distinct directed pairs on at most three objects. Thus each one-color component is an edge or a triangle.

For any triangle b_1,b_2,b_3 in the entire angle graph, the two norm16 vectors b_1−b_2 and b_1−b_3 have inner product 8. The [three-matched-cubes theorem](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-dot-eight-cube/README.md) says that their common signed support and both private supports are matched cubes. With the orientations used for the difference, all three have the same shadow. By canonicality of the matched partitions, all three edges therefore have the same color. In particular no edge can lie in two equilateral angle-29 triangles, and no physical K4 has all six angles 29. This theorem is independent of the charge-one angle-29 midpoint construction.

