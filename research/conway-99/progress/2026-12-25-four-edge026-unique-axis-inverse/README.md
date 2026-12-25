# Injectivity at a physical 16-endpoint set for the matching e=4, X=28 two-root 026 family

Author: Zhang, Yongxian. Computational proof with integer certificates; verification requires only Python's standard library. This closes the entire two-axis inverse case left by the [four-square theorem](https://github.com/mxym/math/commit/ddd5cb7a35641f5cf1c9e234c753bff2f43e9570).

**Theorem.** Fix an actual set E of 16 vertices in a hypothetical Conway graph. At most **one** unoriented true 026 with the specified properties has E as its matched endpoint set: each shore induces four disjoint edges, each within-shore edge is capped in the opposite shore, X=28, and exactly two eligible roots exist across the two signs. No rank assumption is used. Zero or one such axis at E is not excluded. Different E giving the same charge-minus-two field are not identified or assumed impossible.

## Complete first level

If two different axes u,v share E, the four-square theorem gives four equally sized sign groups (A,B,C,D), respectively (++),(-+),(+-),(--), and a simultaneous labeling of their elements by i=0,...,3. The two sets of monochromatic edges are the eight edges of each matching; their union consists of the four squares A_i--B_i--D_i--C_i--A_i. Other edges can occur only in K=A--D and L=B--C. Their diagonals are forbidden, and together K,L omit four additional positions among the 24 off-diagonal positions. Thus there are binom(24,4)=10626 labeled possibilities. The 97 representative orbits are obtained by simultaneously permuting the four indices, interchanging K with L and independently transposing K,L; these operations are induced by index relabelings and the eight square symmetries of the sign groups. In particular both signs of the shared-root product must be considered for each representative (194 cases). The 16 true endpoint signs determine u and v up to their singleton values outside E, and each always has exactly five singletons of each sign, including precisely one free vertex of each sign.

There is at least one shared free vertex z with w=|N(z) intersect E|>=3; all shared singletons have the same value of u_z v_z=mu, in {+1,-1}, and are free in both axes. These are consequences of the four-square theorem, not probabilistic assumptions. Every vertex outside E sees at most four points of E, since the actual field g=D_0 1_E+2 (D_0=3I-A_graph) has absolute entries <=2 by the [endpoint theorem](https://github.com/mxym/math/commit/57c21ba444ad5fa3877c1a784360c230f0ffa2c3). Also each zero of either axis has height at most three in each shore: for one 13-set P its 73 exterior zero heights h_z satisfy sum h=114, sum h^2=198, by counting with A_graph^2=12I-A_graph+2J and the known shore degrees. Therefore sum_z (h-1)(h-2)/2=1. A height >=4 is impossible. These bounds apply regardless of whether a vertex is a singleton in the other axis.

## Universal column equations (all levels)

Take the actual distinguished vertices F (first E; subsequently E with one to three particular free vertices). Let M be their induced zero-one adjacency matrix, l=|F|, and let x,y be the two known signed assignments on F. An outside vertex contributes a pattern (K0,a,b): K0 is its true neighborhood in F and a,b its values in the two axes (0 or +/-1). The column generator includes all physically possible vertices, possibly extra ones. With n_c the nonnegative multiplicity of each column, its mandatory equalities are:

* count 99-l; for each i in F, incidence total 14-deg_F(i); for each i<j in F, common incidences total 2-M_ij-(M^2)_ij. A negative desired common count rules out the case immediately.
* for each axis and each sign, exactly five outside-E singleton sites minus those already fixed outside E in F.
* for each i in F, the sum of a over columns incident to i equals -4x_i-(Mx)_i, and similarly for b,y.
* on the first level only, require at least one shared high free root: the sum of indicators a*b!=0 and |K0 intersect E|>=3, minus one nonnegative slack, is one.

We enumerate |K0 intersect E|=0,1,2,3,4, together with all subsets of the extra distinguished anchors. Pairs with zero remaining common count cannot be included. M[K0] must have maximum degree at most one, since the neighborhood of a vertex in the physical graph is a matching. For an axis, if K0 contains a monochromatic endpoint edge, the vertex is its cap: the sign is opposite; a singleton cannot cap two matching edges in this minimum-two-root class. A singleton has no same-sign neighbor, and at most four opposite neighbors in K0. A zero is not a cap and sees at most three vertices of each sign. If the same-sign free singleton was already distinguished, an additional singleton of that sign must be a cap. A site with a,b both nonzero must have product mu. These are all restrictions used by the generator; other possible dependencies between exterior vertices are not assumed.

After 60 initial degree exits (sum_E deg^2>330 precludes two axes) and strict integer prices, just one of the first-level cases is continued. For that representative mu=+1, K has holes precisely (i,i) and (i,i+1 mod 4); L is the entire off-diagonal. There are 12 labeled versions in its orbit. Deciding it solely on this first column relaxation would be invalid.

## Complete last level on the residual representative

A shared high free root has its >=3 endpoint neighbors entirely among A or entirely among D (mu=+1). The simultaneous label reversal A<->D,B<->C, i->-i, preserves the core and exchanges those two cases. Use A: the root p has values (-1,-1). Its three-vertex subsets are equivalent under cyclic rotation; the branch with exactly three is excluded by a fresh integer price with p added to F. It remains to take p adjacent to all four of A. Its four opposite neighbors in BOTH supports are now exhausted; in particular p sees none of the remaining positive free sites.

Each vertex of B or C has degree 5 inside E: four opposite-sign endpoint neighbors and its own matched partner in each individual axis. For that axis its last opposite neighbor must be the cap of its own matched edge. Thus no free site of either axis can see B or C. Since A is positive in both axes, the remaining positive free sites can see only D among the endpoints (possibly no D sites). The two positive free vertices may coincide or differ:

* If shared, add one point with values (1,1) and every possible subset of D as its neighbors on E. The 16 subsets give 6 cyclic orbits; all checked. There is no edge to p.
* If distinct, add ordered vertices with values (1,0) and (0,1): a point shared with nonzero values would be free in both, by the four-square theorem, and their negative free sites are already p. Every D site has four choices of belonging to neither, either or both neighborhoods. All 4^4=256 ordered membership patterns are included (70 cyclic orbits), independently with and without an edge between the two positive free points. Thus 140 cases. No assumptions on intersection, union, adjacency, or saturation of these two subsets have been imposed.

In these raised cases we use the very same boundary equations on F of size 17, 18, or 19. All are ruled out, which proves the stated injectivity.

## Exact replay

Run `python3 verify.py` in this directory. The checker reconstructs every orbit and column; every stored price is an integer y with y.b<0 and y.c>=0 for EACH admissible column c, including the first-level slack. Therefore no nonnegative real combination has the required b. Of 341 nodes there are 248 strict integer prices, 60 direct degree exits, 32 direct negative common-pair exits, and one continued first-level node. The discovery calculation used floating-point LP, but no floating-point decision, external library, or solver is required for verification.

This sharpens the inverse map from minimum-root X28 axes u to their actual endpoint sets E, not the population of distinct E nor the possible existence of individual two-root axes. Other X, marker combinations and the unrestricted Conway question remain open.
