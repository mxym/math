# Elimination of the extreme two-component orders at girth seven

Zhang, Yongxian.

Assume a true337 in the no-signed-unit-026 setting, with two whole negative components, girth at least seven. The excess-(4,6) component of excess four cannot have order 15. In the (5,5) case neither component can have order 16, so the orders are **17 and 18**. The proof uses no Seidel rank. Combined with the whole-component variance and excess-three result, the (4,6) component of excess four can have only order **16 or 17** (thus opposite order 19 or 18 respectively); these surviving cases are not asserted to exist or to have been excluded.

## A hat in either extreme is impossible

Use the [hat radius-three lemma](2026-12-22-337-excess-three-girth-six.md) from the excess-three proof: writing a for the number of private root contacts at depth one and b for those at depth two, a+b≥2 since one private contact in each wing is seen at distance at most two from the hat H. No other hat occurs at depths one or two: the hats already have their two common neighbors p,q and cannot be adjacent. The negative BFS ball has V=13+2a+b sites, with 4+a+b of them in level three (the boundary). By girth, tree levels zero through two have no extra edges, so every edge outside the BFS tree lies in the remainder induced on the level-three sites and the n−V sites outside the ball. For a negative component of order n and edge excess e, the remainder consequently has e+1+n−V edges. Each private site in level two has two children in level three. These b disjoint pairs of children must be at distance ≥5 in the remainder, or in different components, because a shorter connecting route plus their two common-parent tree edges would yield a cycle of length ≤6.

* For n=15,e=4 the only possibility is a=0,b=2. The remainder has six vertices and five edges. Girth ≥7 makes it a tree. A six-vertex tree admitting a pair at distance at least five must be a path with a unique such pair. The required two disjoint pairs are impossible.
* For n=16,e=5 there are three possibilities. At (a,b)=(1,1), the remainder has six vertices and six edges, impossible. At (0,2) it has seven vertices and seven edges; girth ≥7 forces the remainder to be a 7-cycle, of diameter three. At (0,3) it is a seven-vertex tree, but cannot accommodate three disjoint pairs at distance ≥5. Diameter ≤4 is immediate; at diameter six the tree is a path on 0,…,6, and every such pair has endpoint in {0,1}, allowing at most two disjoint pairs. At diameter five it consists of a diameter path on six vertices and an extra leaf attached to one of its four internal sites. The original path admits only its endpoint pair; the additional leaf has at most one partner (which must be a path endpoint), so at most two disjoint pairs are possible.

## The hat-free case

Write H for the degree-three sites and L for the degree-two sites; put s=e(L,L). Let D be the sum, over all centers in the component, of the number of component sites missed by their radius-three balls. The rooted nonbacktracking identity gives
[
 D=n^2-7n-24e-2e(H,H),\qquad e(H,H)=5e-n+s.
]
For n=16,e=5, D=6−2s. There are six low sites; each rooted at a degree-two site sees at most 1+2+4+8=15 sites because all degrees are ≤3. Hence D≥6, forcing s=0 and every low ball to have the full 15 sites. In particular both its neighbors are high and none of those high neighbors has another low neighbor, since all four distance-two sites must be high to attain level three size eight. The six low sites therefore require twelve distinct high neighbors, but there are only ten.

For n=15,e=4, D=14−2s. There are seven low, eight high. At a low center f, if a of its neighbors are low and b of the distance-two vertices are low, the radius-three ball has 15−3a−b sites. Summing these deficits over low centers alone gives
[
 6s+\sum_v k_v(k_v-1)\le14-2s,\qquad k_v=|N(v)\cap L|.
]
The sum counts ordered length-two low-to-low pairs at each middle vertex, with no repetitions by girth. The eight high sites have total k=14−2s. If s=1 convexity gives their k(k−1) sum ≥8, impossible since 6+8>12. If s=2 it gives ≥4, impossible since 12+4>10; for s≥3, 6s alone exceeds 14−2s. Thus s=0. Suppress the seven isolated low vertices: all core edges are direct or subdivided once, and the cubic core on eight vertices is simple and triangle-free, since a loop/parallel edge/triangle would lift to a cycle of length at most 2/4/6.

For completeness, fix any core vertex o and its three independent neighbors a,b,c. The remaining four vertices have exactly three induced edges (six stubs run from the neighbor set into them), and being triangle-free form either a claw or a path of length three. For a claw the center touches no a,b,c, and each of its leaves needs two such neighbors; the incidence graph from a,b,c to these leaves is a simple 2-regular bipartite graph on three plus three vertices, hence C6. This is the cube. Its six face squares require at least 18 subdivided-edge incidences for lifted girth seven, but every core edge belongs to two face squares, supplying only fourteen.

For the remaining path label it 1–2–3–4. Internal 2 and 3 each meet exactly one of a,b,c; their respective contacts must differ, say a,b. To avoid triangles, path end 1 sees b,c and end 4 sees a,c. The four core squares
[
 o-a-4-c-o,\qquad o-b-1-c-o,\qquad a-2-3-4-a,\qquad b-1-2-3-b
]
cover all twelve core edges, four covered twice and eight once. Each of the seven subdivided edges can contribute one incidence plus at most one extra for each of the four twice-covered edges, hence at most eleven, whereas the four squares need at least twelve. This contradiction rules out n=15 without hats and completes both extreme order exclusions.

## The remaining (18,17) size split is impossible

The complementary excess-six component on 17 sites must be hat-free already by the radius-three path count. Indeed its lower bound \(7n+24e+6h+2\max(0,5e-2h-n)\) there equals \(289+2h\), which exceeds \(n^2=289\) when \(h>0\). It has five degree-two vertices and twelve degree-three vertices. Its radius-three deficit formula above gives D=−2s, while each degree-two ball has at most 15 sites and hence contributes at least two to D. Thus D≥10, impossible.

Prior inputs: the whole-component sign/degree and height identities, the no-026 upper bound for far chains (not needed in the hat-free argument above), and the radius-three/hat lemma. None depends on negative triangles beyond the imposed girth assumption.