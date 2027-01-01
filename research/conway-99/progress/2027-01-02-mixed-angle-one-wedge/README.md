# A Fano and an ordinary 016 cannot have one net agreement and two opposite contacts

Zhang, Yongxian

At every station rank and on every palette, let f be a genuine Fano line and d an ordinary 016. Orient them so that f·d=1. They cannot share three agreeing and two disagreeing sites. In the notation of the [mixed overlap table](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md) this says **B₁,₂=0**. This does not exclude product one with one or zero oppositions, and uses no assertion about light pairs of ordinary axes.

Write P,Q for the seven positive and seven negative sites of f, and A,B for the eight positive and eight negative sites of d. Each shore is independent. Every supported vertex has four neighbours on its opposite shore. Every vertex outside the Fano support has at most one neighbour in P and at most one in Q. Outside the ordinary support the two neighbour counts into A and B are equal, by the eigen-equation. These are the usual physical Fano and ordinary support properties. Distinct vertices in the graph have at most two common neighbours.

Suppose first that the three agreements are all in P∩A. Any common neighbour in B of two of them would have to be in Q: it cannot be in P and an outside vertex sees at most one P. Since Q∩B is empty, the three four-sets of B-neighbours would be pairwise disjoint in eight points. Interchanging both signs also rules out three in Q∩B. Thus name P∩A={p,y}, Q∩B={w}.

If both oppositions belong to P∩B, the B-neighbour sets of p and y both avoid those two sites. Their two four-sets would then share at least two points, whereas only w is possible. If both belong to Q∩A, their own four-sets of B-neighbours both avoid w by Q-independence; any common neighbour would have to belong to P∩B, now empty. Consequently P∩B={x} and Q∩A={z}.

The B-neighbours of p and y avoid x and can share only w; their union is therefore exactly B minus x, with intersection {w}. The vertex z has four P-neighbours, of which at most two see w, by the codegree of z,w. Take one, v, that does not see w and is not x. It cannot be p or y because z,p,y all belong to A. It is therefore in P but outside A∪B. It sees z in A, yet sees nothing in B: x is on its own shore; w was excluded; every other B-vertex is outside the Fano and already sees p or y in P. This contradicts the equal neighbour counts. No relation between x and z was presumed.

## Exact receipt for mixed same-shore pairs

A diagonal is an unordered pair of distinct sites on the same shore of a line. For a Fano f and ordinary d count their common diagonals, irrespective of the signs chosen. For any selected families write M_j for their number of unordered mixed pairs of absolute product j. Then the number of common-diagonal receipts, with both parents distinguished, is **exactly M₃+2M₄**.

Indeed two sites in a given ordinary shore have at least one common neighbour in the other ordinary shore, as seen directly in the physical eight-by-eight core (the checker confirms this separately). If those sites also belong to one Fano shore, all their common neighbours in the graph belong to the opposite Fano shore (already two there). So whenever a sign cell contains two sites, the diagonally opposite cell contains at least one. There is no cell of size three in any allowed pair: for three sites in P∩A, each sees four B-neighbours. If Q∩B has at most one site then these twelve incidences fit in at most 7+3=10 positions; equivalently 12≤8+2|Q∩B| requires |Q∩B|≥2. Apply the same argument to any reorientation. Use the first theorem and the [mixed signed overlap table](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md): at product zero each cell has size at most one, while at product one there are now at most two agreements and one opposition. At product two the acute difference has [no oppositions](../2026-12-28-genuine-fano016-angle-two/); at products three or four the acute difference has squared norm at most 24 and is signed-unit. Products above four are excluded by the [mixed class theorem](../2026-12-24-fano-mixed-class-excluded/). Hence only three and four contribute. Their agreeing cells split as 2+1 or 2+2, respectively, proving the identity.

For a direct check at product zero, orient either line as needed to make a proposed cell a set of opposite contacts with f=1 and d=−1. If it contains x,y then x,y are nonadjacent. Write dₓ,dᵧ for the station columns of 3I−A (A here means adjacency). The integer field f−d−dₓ−dᵧ has sum 22, squared norm 30+46+4−56=24 and value −1 at both x,y. Its squared norm minus its sum would have to be at least four, not two. Thus every cell has size at most one.

At station rank 38 let h count the strong pairs among F selected Fanos, and U the **actual number of unordered graph nonedges not a diagonal of any selected ordinary**. Then
~~~
42F−2h−U ≤ M₃+2M₄.
~~~
Each Fano contributes 42 diagonals. A pair of Fanos sharing one meets on a strong square, contributing two shared diagonals, by the [Fano contact table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). Thus the number of distinct Fano diagonals is at least 42F−2h, even without bounding multiple occupancy. At least the stated number must be covered. If D is the selected ordinary count and s_p the number of distinct full labels at each p, the physical [ordinary pair rules](../2027-01-02-ordinary-low-stars-676/) give U=4158−16D−(Σs_p)/2 at this rank: sum the uncovered degrees 84−2m_p−s_p. No such last expression is presumed at an arbitrary rank.

Run `python3 -IB verify.py` to check the two necessary cell conditions, all integer cell populations, the ordinary-core minimum, and the local contradiction without a graph database.
