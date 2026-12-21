# Four-vertex-connectivity of independent-shore neutral support

Zhang, Yongxian

In an SRG(99,14,1,2), let f be a nonzero unit integral −4 eigenvector whose positive and negative shores are independent. The induced graph on the support S is 4-regular bipartite. It is 4-vertex-connected. If |S|≤22, every four-vertex cut separates at least one single vertex. These statements are rank-free and do not constrain induced graphs on one sign shore alone. They strengthen, under the independent-unit hypotheses, the [ordinary support connectivity theorem](2026-12-21-least-eigenvector-connected-support.md).

## Nontrivial edge cuts

Write S=U⊔V, with |U|=m and |V|=n, and let τ=e(U,V). Assume both parts have at least three vertices. Put a_x=d_V(x) for x∈U, b_y=d_U(y) for y∈V, and let h_U,h_V be the restrictions of A1_U,A1_V to the common exterior of S. The identity A²=12I−A+2J gives, after removing the contributions from U and V,
```
 h_U·h_V = 2mn−9τ + Σ a_x²+Σ b_y² ≥ 2mn−7τ,
 ||h_U||² = 2m²−8m+9τ−Σ a_x²−Σ b_y² ≤ 2m²−8m+8τ,
```
and the analogous upper bound for h_V. Here τ=4m−2e(U) is even; both sums of integer degrees equal τ, so the squared sums are each at least τ.

Suppose τ≤6. For either part, its numbers in the two shores differ by at most one: four times their difference is the absolute difference of the two corresponding cut-edge counts. Write these shore sizes k,k or k,k+1. Its internal edge count is at least 4k−3 or 4k−1, respectively. The two parts are each too large for k=0; when k=1 the balanced part would have size two and the unbalanced part would require three internal edges on a 1-by-2 bipartite graph. For k≥2, count pairs of neighbors in the smaller shore over the opposite shore. Each pair has at most two common neighbors. The integer inequality C(d,2)≥3d−6 on each opposite-shore internal degree d gives, in either case,
```
  6k−9 ≤ Σ C(d,2) ≤ 2 C(k,2).
```
This excludes k=2,3,4,5, hence m,n≥12. Then ||h_U||²≤2m²−4m and ||h_V||²≤2n²−4n. Cauchy–Schwarz and the arithmetic–geometric mean yield
```
 h_U·h_V ≤ 2mn sqrt((1−2/m)(1−2/n)) ≤ 2mn−2(m+n) ≤ 2mn−48,
```
contradicting the lower bound 2mn−42. Therefore every cut having both sides of size at least three has at least eight edges. In particular S is connected (as any component in a 4-regular graph has more than two vertices).

Remove a set Z of at most three vertices. No component can be a singleton, by degree four; a two-point component would be an edge with both ends adjacent to all three vertices in Z, contradicting λ=1. If at least two components remained, each would send at least eight edges to Z, exceeding 4|Z|≤12. Thus the vertex-connectivity is at least four, and it is exactly four since the neighbors of a site isolate it and |S|>5.

## Equality at a four-vertex cut

Suppose |Z|=4, S−Z is disconnected, and none of its components is a singleton. A two-point component would have its adjacent ends sending three edges each to Z, hence sharing at least two neighbors there, contrary to λ=1. Therefore there are precisely two components, each sending exactly eight edges to Z, and Z is independent. For a component on s sites the internal edge count is 2s−4; the shore sizes differ by at most two. There is no such component of size 3 to 9:

- Size 3 is a path. Its two ends each send three edges to Z and hence share at least two neighbors in Z, in addition to their internal common neighbor.
- Size 4 is a square. Either pair of opposite vertices already has two internal common neighbors, so needs four distinct neighbors in Z of the opposite sign. Applying this to both signs exceeds |Z|=4.
- Size 5 would require K(2,3), and size 6 requires K(2,4) or K(3,3) minus one edge. Each has a same-sign pair with three common neighbors.
- Size 7 splits 3+4, with ten edges and at least eight neighbor pairs on the 3-side, above its maximum six.
- Size 8 splits 3+5 or 4+4. In the first case twelve edges give at least nine neighbor pairs on the 3-side. In the second, the twelve edges and the pair maximum of twelve on each side force every internal degree to be three. Each side's pair allowance is saturated, so each vertex of Z meets at most one site of the component, too few for its eight exit edges.
- Size 9 splits 4+5. Fourteen edges give at least thirteen neighbor pairs on the 4-side, above its maximum twelve.

Each component therefore has at least ten sites. Since only |S|−4 sites remain, this is impossible for |S|≤22.

For reference, a size-ten equality component would have to split 5+5 (the 4+6 split has at least fourteen neighbor pairs on the 4-side, exceeding twelve). On each of its shores each residual pair allowance can be used by Z, and the sixteen internal edges require at least eighteen internal neighbor pairs on that shore. The four cut contacts from that shore must therefore reach exactly two sites of Z, twice each: one site of Z gives at least six pairs; two split 1+3 gives at least three; needing at least two for each sign forces two sites per sign. The component's internal degree pattern is (4,3,3,3,3) on each shore. The two sites of internal degree four cannot be adjacent. Indeed with each side's 20 pair slots fully used, its two Z stations give disjoint pairs among its four degree-three sites; hence the degree-four site on this side has two internal common neighbors with each other site, giving eight pair incidences. If its four neighbors included the opposite degree-four site, the incidences would be 3+2+2+2=9, a contradiction. Removing the degree-four sites leaves a 2-regular bipartite graph on 4+4 sites. A 4-cycle there would give those same-shore vertices three common neighbors including the removed opposite degree-four site. The graph is therefore an 8-cycle. This extra shape is not needed for the |S|≤22 claim.

