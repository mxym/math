# A cuboctahedron at a ten-partner exterior spread

Research progress, 2026-12-20. Zhang, Yongxian.

This is conditional on the far graph F of a ten-partner triangle T having its own triangle spread, with the notation in [the ten-partner cap note](2026-12-20-ten-partner-defect-caps.md). Then the six caps x_i are distinct and the even and odd cap triples are triangles. Call the root of v_i's physical wing r_(i mod 3). On the twelve sites v_i,x_i the known edges are (all subscripts modulo 6):
* six v_i v_(i+1);
* twelve x_i v_i and x_i v_(i+1);
* six x_i x_(i+2).

These 24 edges form the line graph of the cube. To exhibit it, take a six-cycle of vertices t_i and two additional vertices E,O; join E to the three even t_i and O to the three odd t_i. This is the cube (equivalently K_4,4 minus a matching). Its six cycle edges t_(i−1)t_i represent v_i, and its six other edges incident on t_i represent x_i. The line graph is the cuboctahedron.

The twelve sites and T give a set S of size 15 with at least 33 internal edges: add the three edges of T and the six v_i r_(i mod 3). Let j denote the number of any further internal edges. For the full adjacency A put G=3I−A+J/9. The SRG identities give G^2=7G and G1=0. Each coordinate of f=G1_S is an integer plus 2/3, and sum f=0. Thus (f_i+1/3)(f_i−2/3)≥0 at each vertex, and after summing ||f||²≥99·2/9=22. But ||f||²=7(45−2(33+j)+225/9)=28−14j, so j=0. This rules out every additional edge within S at once.

Each square face of the abstract cube gives an induced four-cycle of its four corresponding edge vertices in its line graph. For each edge of this four-cycle, its unique third vertex is the cube edge exiting its shared endpoint, namely one of the four parallel cube edges perpendicular to that face. Distinct such perpendicular cube edges have disjoint endpoints. They therefore are pairwise nonadjacent in the induced cuboctahedron. A triangular prism covering the four-cycle would have to use the caps of two opposite cycle edges as its additional vertices, and those caps would have to be adjacent. There are no other possible caps because lambda=1. Thus all six faces are uncovered. In particular, if every four-cycle of the full graph is covered, no ten-partner root has a far graph with a triangle spread. Nothing here rules out the general ten-partner wing.

Further necessary local check: f_i is −1/3 or 2/3 on S. For a vertex z outside S, with d=|N(z)∩S|, its contribution to the excess 28−22 is (d−1)(d−2). An elementary pattern check, or a shell search, may use the resulting total 6. This identity alone does not prove that the cuboctahedron is impossible.