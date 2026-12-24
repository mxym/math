# Two components of the two-Fano bipartite cubic: a denominator obstruction and exclusion of 17 hosts

Zhang, Yongxian. Research progress on the hypothetical SRG(99,14,1,2); this is not nonexistence of the graph.

Use the established [two-Fano host root system](https://github.com/mxym/math/commit/3f68a97c5784724c8fcbcf5382cc3900bb18d228), [component classification](https://github.com/mxym/math/commit/bef0a278c86b27f21579e59bf9c95c37f02fbade), [corner geometry](https://github.com/mxym/math/commit/aa45aee59cbaf0e8d6159137510a91d78341b64e) and [corner pairing](https://github.com/mxym/math/commit/da564d29ee5f88300ca9a36c43b7d3cc5df33ede). Let W be the 30 Fano-zero sites, partitioned into the two named 15-site shores of the cubic. Let c be its number of connected components. Suppose c=2. Then the span of all the nonendpoint host roots *together with the residual station of each unoccupied corner* has positive codimension in the d=13 dimensional real space after W and the two Fano fields. Moreover M, the total number of eligible 22-hosts including the four original endpoints, is at most 16. Both conclusions are independent of the assumed marker support. In the selected rank-42 support contained in {026,228,230} one also has M≤12+j across all three values of c, where j is the number of occupied corners.

## Contact with just five actual stations

Choose any one of the four five-element exclusive sign groups S. Its W-neighbor triples partition the opposite 15-site shore: each W site sees one member of the specified sign group. In a component of shore size a, each member sees a/5 sites there (the cubic component contrasts lie in the +3 eigenspace; see [component count](https://github.com/mxym/math/commit/af14dd40d9c10e8eccccbd094fb7e452bb317cab)). The sizes are 5 and 10. Thus each of the five triples has a singleton in the small component and an unordered pair in the large one. The five pairs partition the ten named sites. A pair with two common W-neighbors is forbidden, since its additional common neighbor in S would be a third.

Write B for the large component's 10×10 biadjacency matrix, naming the selected shore as columns. Put L=3I−A_W and
\[
 Y=3\big[(9I-B^tB+J/10)^{-1}-J/10\big]+J/120 .
\]
This is the column-shore block of the Laplacian pseudoinverse: on zero-sum vectors eliminate left variables, while the uniform antisymmetric vector on the two shores has eigenvalue 6 and gives J/120. The little component is K55 minus a 10-cycle: its bipartite 2-regular complement cannot have a 4-cycle, since repeated cubic neighborhoods would give three common neighbors. Its fixed same-shore diagonal is 227/660 (equivalently the above formula with 5 in place of 10, J/60 in place of J/120, and B the small 5×5 matrix). Hence the three-site energy assigned to a big pair a,b is
\[
 T_{ab}=227/660+Y_{aa}+2Y_{ab}+Y_{bb}.
\]
In the scaling with full site Gram 7P=3I−A+J/9, the true squared station norm at the exclusive site s after removing W and the two Fano vectors is 261/100−T_ab. Indeed the entry vector against W is 1/9 minus the indicator of the three neighbors. Its component-constant contrast is zero, and its sum is 1/3. The uniform part costs (1/3)^2/100=1/900 because the uniform eigenvalue of 7P on W is 30/9. The two orthogonal Fano fields cost 1/2 since their squared length is 14 and the exclusive site is nonzero on exactly one. Subtract these and T_ab from 3+1/9.

## No saturation

The nonendpoint root pairing with the scaled station at s is 1_H(s)−1/5. Its squared projection onto the host span has denominator dividing 1500: every component is A1,A2,A3 or the affine cycle C5, and in the last case choose four consecutive roots (basis A4); the inverse Cartan denominators are 2,3,4,5, respectively. Every unoccupied corner station is orthogonal to that whole span, has squared norm 2, and the four corner stations are mutually orthogonal. The inner product from s to corner x is
\[
 1/10-A_{sx}-(r_1(s)r_1(x)+r_2(s)r_2(x))/2\in (1/5)\mathbb Z.
\]
Here the W-uniform cross term removed is 1/90, and there is no W-Laplacian cross term since x sees no W. Each additional projection denominator therefore divides 50. If this augmented span filled the space, then all five pairs of an admissible matching would satisfy 1500(261/100−T_ab) integral.

The checker generates every connected, named-shore 10+10 cubic without twins on either shore. Its row-by-row isomorphism reduction fixes the two shores, individualizes row color cells exhaustively, and sorts the final column masks. A connected final graph has an ordering of triple rows in which each after the first touches a previous column; only obviously impossible degree deficits, repeated triples, and duplicate canonical states are dropped. The consecutive layer sizes are 1,2,8,37,193,1064,4461,9473,6235,667. For each of the 667 terminal boards it checks all 945 matchings and computes the displayed inverse over the rationals. **None** passes the full denominator test. A weaker prime-support-only test would leave eight matchings on one board; this is why the exact denominator matters.

## The remaining 17 endpoint

Put m=M−4. With s0 affine cycles, the host-span rank is r=m−s0 and uses at least 2j+4s0 dimensions: each occupied corner contributes one isolated A2 and each C5 contributes four. Also s0≤2 by the two-Fano root theorem. The preceding strict codimension gives r+4−j+1≤13. If m≥13, s0=0 is impossible. If s0=2 one gets both j≥3 and r≥2j+8, contradicting r≤8+j. For s0=1 the only option is j=4,r=12,m=13: four corner A2s and one affine C5, with one real residual dimension.

For s in S let k count the corner-pair supports X_x containing s (F_x=2e_x+1_X). Exactly two x are eligible for s, those not incident to its endpoint; membership is absence of adjacency to that corner. The physical corner census gives 0,0,1,1,2 for the five values of k in any S. For one A2 at an unhit or hit site the pairing vector is respectively (−1/5,−1/5) or (4/5,−1/5), up to interchange. Its inverse-Cartan price is 2/25 or 26/75. The four pairs thus cost 8/25+4k/15. The affine cycle satisfies sum 1_H=5b and hits s once, so costs 2/5, the diagonal of the cycle Laplacian pseudoinverse (pairing e_i−1/5). The leftover norms are
\[
 R_{ab,k}=189/100-4k/15-T_{ab}.
\]
They must be nonnegative, and all nonzero values must be in one rational squareclass: in a rational one-dimensional Gram, R_u R_v=G_{uv}^2. The independent finite test considers every admissible matching, the five k's in all assignments, each possible positive squareclass, and the possibility of all zeros. All 667 boards again have zero survivors. This proves M≤16 for c=2.

## Other component counts, and scope

For c=1 the same elementary rank inequality without the new codimension, r+4−j≤12, implies M≤17; equality forces all four occupied and exactly 4 A2+C5, by the same integer argument. For c=3 the [mod-11 obstruction](https://github.com/mxym/math/commit/5f443bef2c1787ebe77501c57b7fcacddd09d96a) gives at least four unused dimensions even after adding unoccupied corner stations: their pairings to all sites after W/Fano subtraction have denominator prime to 11, since they have no W-neighbors; eliminating their orthogonal Gram 2I preserves the mod-11 residue. Thus r+4−j+4≤14 and general M≤16 (also follows from r≤10 and s0≤2). In the selected rank-42 support, [the nine-host certificate](https://github.com/mxym/math/commit/711cd940e9c0fc3fcd6f2cfca8f94c5dd48ee774) excludes C5, so m=r. The new bounds give M≤12+j for c=1,2 and M≤10+j for c=3. These are upper bounds, not an exclusion of the two-Fano branch.

Reproduce in stock Python 3.10+ with `python -I two-cubic-components.py`. Only exact fractions and integer square tests decide the result.
