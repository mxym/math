# The unit support of every neutral integral field of cost at most thirty is connected

Zhang, Yongxian

It remains after the [one-double theorem](2026-12-21-double-coordinate-peeling.md) and [adjacent-double theorem](2026-12-21-adjacent-double-peeling-028-030.md) to treat a neutral norm-30 field f with f_x=+2 and f_y=−2 at **nonadjacent** sites. The other coordinates lie in {−1,0,1}: at these norms the site-translation bounds rule out triples and two doubles of the same sign. We show that deletion of x and y leaves a connected induced support. No rank, eigenlattice eligibility, seed or other family absence is assumed. No listing of the norm-16 support matrices or their height-two overlays is needed.

**The signed core.** Put D=3I−A and g=f−D e_x+D e_y. By station inner products and nonadjacency of x,y this is a neutral integral field of cost 16, with g_x=−1 and g_y=+1. Use the [standard norm-16 shore theorem](../unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md): g has two independent eight-element shores, with four cross-shore neighbors at every signed site. Write S for its sixteen sites, A0=N(x)∩S and B0=N(y)∩S, each of size four. The remaining far signed sites comprise three positives P and three negatives T. Each member of P has at most two neighbors in B0, by common-neighbor counting with y, and hence at least two in T. The symmetric statement holds on T. The induced graph on P∪T is connected: two disjoint components of a bipartite graph of minimum degree two would each require two sites of each sign, exceeding three.

The two common neighbors Z of x,y are exterior to g since its shores are independent, and are nonadjacent since they share x,y. Put X=N(x)∖(A0∪Z) and Y=N(y)∖(B0∪Z). These sets each have size eight. The formula f=g+D e_x−D e_y shows its unit sites are exactly the positive P∪Y and the negative T∪X. Its original doubles touch only opposite-sign unit sites, eight each.

If the peeled support were disconnected, take a component U missing the far core. Each of its sites in X needs at least two positive neighbors in Y (the root x supplied weight two) and can have at most two by codegree with y. Thus it has exactly two such neighbors, with no same-sign neighbors; the same holds on Y. The component is an alternating cycle. Each of its X sites has at least one g-positive neighbor, because it sees x of g-negative sign and is g-zero. It misses P and y, so all its positive contacts belong to A0; being in N(x) it has at most one such contact. Thus it is exactly the triangle cap on its edge xA_i, and its only g-negative contact is x. The symmetric assertion holds for the Y sites. Consequently U has k sites on each wing, where k≤4; k=2 would give its two X sites three common neighbors including x. Only k=3 or 4 remains.

**The integer moment.** Let e be the number of edges on the eleven negative unit sites N=T∪X. There are also e edges on the eleven positive unit sites: summing the −4 equation on either sign, the number of opposite unit incidences is 44−16 plus twice that sign's internal edge count, since its eight anchored unit sites see the opposite double. We have e≥1. Indeed the matching on N(x) has four A0, two Z and eight X vertices; at most six X vertices can be paired to A0∪Z, so some X edge is present.

Let w=1_N−1_U: it equals +1 on N∖U, −1 on U∩Y and zero elsewhere. Thus w has norm squared 11, sum 11−2k, and wᵀAw=2e: cycle sites have no same-sign edges, and there is no edge between the cycle and the remaining peeled support. With B(t)=t(t−1)/2 for all integers t, the identity A²=12I−A+2J gives
```
              Σ B((Aw)_i)=66−7(11−2k)+(11−2k)²−e.                (1)
```

At x and y the values of Aw are 8−k and −k. A cycle negative sees its two cycle positives and gives Aw=−2, whereas a cycle positive gives zero. Elsewhere on the peeled support Aw is just the number of negative unit neighbors. At a noncycle positive v of same-sign degree δ this number is 2+δ if v∈Y and 4+δ if v∈P. Using B(2+δ)≥1+2δ and B(4+δ)≥6+2δ, and summing δ=2e across noncycle positives, proves that the contribution from the two roots, the cycle and the other positives is at least
```
         B(8−k)+B(−k)+3k+(8−k)+18+4e .
```
All omitted terms are nonnegative. Subtracting this from (1), the remaining budget is at most 4−5e for k=4 and 8−5e for k=3. Thus k=4 is impossible and k=3 requires e=1, with remaining budget at most three.

**Four more witnesses.** For e=1, both common vertices Z are matched to X in N(x), not to A0. Indeed if j of them were paired to A0 then exactly 4−j of A0 would be paired to X (A0 is independent); exactly 2−j members of Z would be paired to X (Z has no edge). The remaining 2+2j X vertices pair internally, giving at least 1+j edges on the negative shore. Thus each member of A0 has exactly one adjacent X site. The same argument applies on the y side.

Let t=e(P,T). In the sixteen-point g-cross graph, e(A0,T)=12−t by the four neighbors of each of the three T sites, and e(A0,B0)=12−e(A0,T)=t by the four neighbors of each A0 site including x. For a∈A0 we have
```
     (Aw)_a = 1+d_T(a)−[the cap on xa lies in U].
```
Indeed it sees that unique X site and the indicated T sites, and its only possible neighbor in the cycle is its own private X cap. Since B(j)≥j−1 for every integer j, the A0 contribution is at least 12−t−k.

For b∈B0, put h_b=d_X(b). No such point sees T, since these sites all have g-negative sign. Its only possible neighbor in U is its private Y cap: X cycle sites have x as their sole g-negative neighbor. Therefore
```
      (Aw)_b = h_b−[the cap on yb lies in U].
```
Summing B here gives at least k−Σh_b: a selected cap's b with h_b=0 contributes B(−1)=1, and all other terms are nonnegative. Each b and x are nonadjacent g-negatives, and their two common-neighbor slots already include d_A0(b) signed sites. In particular Σh_b≤8−e(A0,B0)=8−t.

The sites A0,B0 lie outside the terms previously charged. Their contributions alone sum to at least (12−t−k)+(k−8+t)=4, contradicting the remaining budget of three. This completes the nonadjacent case and, together with the earlier cases, the norm-30 peeling theorem.

## Unified consequence: all nonzero neutral integer fields of cost at most thirty

For every nonzero integral f with Af=−4f and squared norm at most 30, its unit-coordinate support {i: |f_i|=1} induces a connected graph. This is graph-wide and rank-free. It is a statement about the unit-coordinate support in the original graph, not that the truncated vector is an eigenvector.

Indeed f has sum zero, so its squared norm is even. The station-translation exclusions of entries of absolute value at least three and of two doubles of the same sign in the adjacent-case note work verbatim at every lower cost. A double at t≤24 would give a charge-one field of squared norm ≤19 by sign and station translation, contrary to the established charge-one minimum 21. Such f is already signed-unit, whose support is connected. A single double is covered at any norm by the one-double peeling theorem. At t=28 or 30 all possible pairs of opposite doubles are handled in the preceding proofs.

For completeness, at t=26 a nonadjacent pair of opposite doubles would yield the neutral field f−d_x+d_y of cost 12, nonzero because its root values are −1,+1, below the neutral minimum 14. For adjacent opposite doubles x,y the fields u=d_x−f and v=f+d_y both have charge one and cost 21, hence are signed units. Both have +1 at x and y; their sum d_x+d_y forces the common cap negative in both and rules out other positives in either private wing. The first field has five positives and sixteen negatives. Counting its seven negative neighbors at either root gives the same six X negatives and six Y positives in the peeled f as in the adjacent proof, but only three far sites of each sign. Every wing site sees a far opposite site, and every far site sees at least two far opposite sites by the same two common-neighbor bounds. A bipartite graph with 3+3 sites and minimum degree two is connected, since each component would need at least two sites per shore. This closes cost 26 and the entire stated range.

