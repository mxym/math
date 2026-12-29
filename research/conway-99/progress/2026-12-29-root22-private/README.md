# A nineteen-split 022 requires a dense seven-station common core

Zhang, Yongxian

Work in the rank-38 first-entry 020 five-marker portfolio L. Each actual 022 q has at most **26** unordered splittings into true 018s. More precisely, if there are at least nineteen, an actual pair of 018s must agree on a seven-station subgraph with at least eight edges and containing a physical square. There are only five abstract possibilities for that subgraph; none is asserted eliminated here. The [four-column 028 obstruction](../2026-12-29-028-binary-neighborhood/README.md) forces some actual 022 to meet this condition.

Give q either sign and write f_i=q/2+u_i, g_i=q/2−u_i. Its shores are independent (230 absent), eleven vertices per shore, exactly four opposite neighbours per vertex by Aq=−4q: 44 cross edges. At every q-single site x exactly one of f_i,g_i contains x, with the sign q_x; denote its corner label by the corresponding bit. At q-zero sites the two fields are opposite when present; write R_i for these private sites. There are exactly seven: if f_i contains n q-singles, g_i contains 22−n, and both have size 18, so n=11 and |R_i|=7. The two oriented fields f_i and −g_i agree precisely on R_i. Both are genuine 018s with independent shores.

Let D_i count cross edges of q on which the two bit labels for i differ. At a q-positive x assigned to f_i, g_i vanishes. The number of neighbouring q-negatives assigned to g_i is its number of neighbours in R_i: no q-positive neighbour exists, and all neighbours in R_i have negative f_i sign and positive g_i sign. This uses Ag_i(x)=0. Switch f_i,g_i or signs for the other cases. The sum of these degrees on the q support is 2D_i. At a private point y, let s_y be its internal R_i degree. The four opposite neighbours of f_i include s_y in R_i, the remaining 4−s_y on the appropriate q shore. The four neighbours of g_i give another 4−s_y on the other shore. Consequently exactly
```
D_i = Σ_{y∈R_i} (4−s_y)=28−2e(R_i).
```

Fix one of the 44 actual q edges (p+,t−). All splitting columns changing there can be oriented so u_i(p)=u_i(t)=+1/2. For each two such columns u_i+u_j has two adjacent positive points. The short transverse axis, of norm 20 or 22, has independent shores: for a positive edge x~y the station translate d_x+d_y−v would otherwise be a genuine charge-two field of norm 28 or 30, excluded in L (an outer negative double would produce charge-three norm below 33; positive coordinates cannot exceed +1). Thus the long axis is u_i+u_j and the actual rescaled products 2u_i·u_j are **positive** 3 or 5 (the two physical choices are (22,22,28), (22,20,30)). Rescale the finite inner product by 2: the Gram diagonal is 25≡4 mod 7, and the nondegenerate five-dimensional ambient perpendicular has square determinant, since the original six-dimensional determinant, q²=22, and 2 all represent squares. Take a represented basis in the quotient of the midpoint span by its radical. In this oriented test do not normalize away any real positive signs. Every offdiagonal of the pivot Gram and every coordinate of an extra signature is 3 or 5. Test its norm 4 under M⁻¹ and the same pair entries for extras. Since 4 is neither 3 nor 5, no two oriented midpoint signatures coincide. The standard-library verifier exhausts ranks 1 through 5: the maxima are respectively 2,3,4,6,6. Thus each q edge can change in at most six splits. At six there must be at least three distinct norm-30 box pairs among the fifteen. This last count is local to that physical edge.

Inside R_i all edges go between the opposite f_i signs. No two distinct vertices have more than two common neighbours. On seven vertices this implies e≤9; when e≥8 the bipartition is 3+4. Up to independently reordering each part, the three row-neighbour masks on the four-column side are exactly
```
8 edges: (3,5,15), (3,7,13), (3,12,15), (3,13,14);
9 edges: (7,11,13).
```
The verifier includes repeated rows, isolated vertices, all bipartition sizes up to exchanging shores, and the codegree bound on both sides. Each of the five patterns contains a four-cycle.

It follows that Σ_i (28−2e(R_i))≤264. Hence m≤26; if all e≤7 then m≤18, since 19×14>264. More quantitatively if H8,H9 count e=8,9 respectively, then 7m≤132+H8+2H9. Because the counts are integers, this implies H8+2H9≥(m−18)_+ (m≤18 is trivial; for m≥19, 7m−132≥m−18). Summing over the genuine 022 axes, there are at least a7−18L22≥2885 weighted actual dense cores in L (counting the nine-edge case twice). These are real splittings, not 2,885 distinct seven-vertex supports. No existence assertion is made for a passing finite array or a seven-site abstract graph.

Run `python3 -IB verify.py`. Only Python's standard library is used.
