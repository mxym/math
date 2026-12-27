# The whole graph contains at most 2,908 induced cubes

Zhang, Yongxian

This is an unconditional improvement of [the cube–prism inequality](https://github.com/mxym/math/commit/bba21900b02e1f08804dd7fbaa1f310ba5cab69a) for every SRG(99,14,1,2). The earlier prism-sensitive inequality still applies and can be stronger for small P. No rank, symmetry or small-field hypothesis is used.

**Theorem.** At most 235 induced cubes pass through any vertex, and the entire graph contains at most **2908**. Consequently on either rank-38 no-230 fourth support with genuine 125s, if B denotes exactly the three cheapest tight 2K2 types, the four-inverse inequality B≤3K+4U228 and the original A−4U228≥15029 give at least **6305 nonbottom 125s**, independent of 228 or prism count. For P=0 the earlier 2598-cube bound gives 7235. Do not count nonbottom sources themselves as extra short-pair or negative-cap payments.

**Rooted equalities.** Fix p. Label its 14 neighbors by their matching of seven mate pairs. A nonneighbor q=[ij] is uniquely identified by the distinct nonmate pair of common neighbors i,j. Use Lq as in the linked proof: its edges are [xy] adjacent to q outside N[p]. The special four i,i*,j,j* have degree one, the other ten labels have degree two, and native mate pairs and {i,j} are not Lq edges. Let t be the triangle-component count, equal to the number of cubes with p,q as antipodes. Let m count ordinary degree-two labels a in Lq whose two neighbors b,c are mates in N(p). Let s be the number of the two side edges {i,j*},{i*,j} present in Lq. Write z=1 if s=0, otherwise z=0. Let Vp count the usual physical triangular prisms containing p.

Then, summing over the 84 q at this p,

    Σm = 84 − Vp,          Σs = 2 Vp.

For the first equality, fix a∈N(p) and an entire mate pair b,c other than a's pair. The nonneighbors [ab],[ac] of p both see a. If they are adjacent, this is a prism ticket for (p,a); summing gives Vp, exactly once per prism containing p. If they are nonadjacent, their second common neighbor besides a is outside N[p] (their two root labels intersect only in a). It is a unique q making the desired wedge b−a−c in Lq. Conversely such a wedge has two common neighbors a,q, so its two cells are not adjacent. There are 14·6 candidate pairs over a. For the second equality, a side edge in Lq is the prism ticket from the linked proof. Fixing a prism through p gives exactly two such q, the two off-matching sites on its opposite triangle; these give two actual side incidences.

**Real four-cell refund.** Let c count the four-cycle components of Lq using two complete, distinct native mate classes {u,u*},{v,v*}, i.e. all four edges across these classes. Each contributes a block consisting of the four nonneighbors [uv],[u*v],[uv*],[u*v*] of p, all adjacent to q. No two cells in a common row or column can be adjacent: they already share their common coordinate and q. Hence all four cells have s=0 in their own graphs L, since their possible sides are exactly such row/column edges. The same block cannot be used by two q: two cells sharing u have as their unique second common neighbor the actual q. Blocks belonging to different pairs of native classes are disjoint on their physical four cells. Thus 4Σc≤Σz at p. This uses an actual graph injection rather than charging the same missing side independently through many q.

**Finite local inequality.** For every allowed individually marked Lq,

    5t+2m+s−4c+z ≤ 16.

The included exact verifier checks this small assertion without solvers. There are four named degree-one endpoints and ten degree-two labels. The simple graph is the disjoint union of two paths on the four endpoints (zero internal vertices allowed) and cycles of length at least three. Choose the first endpoint's partner, the two path lengths, and a nondecreasing partition of the remaining ten degree-two labels into cycle lengths. Arbitrary internal labels are equivalent before specifying native mates. Exclude the forbidden edge between the root pair i,j. Now choose all 9·7·5·3·1=945 perfect matchings on the ten ordinary sites; the other four have fixed native mates. Reject every L edge between native mates. The 196 path/cycle descriptions before this last filter and 95 distinct (t,m,s,g,d,c) profiles cover every possibility; g records presence of {i*,j*} and d common L-neighbor of i,j, neither needed by the inequality. The maximum left side is exactly 16. No actual existence is inferred for any individual profile.

Sum the inequality, substitute 2Σm+Σs=168 and 4Σc≤Σz: 5Σt≤16·84−168=1176. Integrality yields at most 235 cubes through p. Each physical cube has eight vertices, so K≤floor(99·235/8)=2908.

Run `node verify.js` (standard Node, no dependencies).