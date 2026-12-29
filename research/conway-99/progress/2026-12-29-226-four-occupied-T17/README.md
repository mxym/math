# The seventeen-station extreme is impossible for a four-occupied two-cap square

Zhang, Yongxian

Take four genuine two-cap 226s on a physical square, two on each positive diagonal. Suppose both same-diagonal pairs have half-distance eleven. Then their common far station set T (the external sites blind to the square and its four triangle partners) cannot have size 17. The local obstruction does not require rank 38 or any restriction on the other palettes. Combined with the [four-occupancy theorem](https://github.com/mxym/math/commit/4ef96bdac273029fc2606f8c86a15bc6209073ba), it follows on L+226 that **every** four-occupied square has |T|≥18: if |T|=17 each two-cap pair must overlap its far ten-sets in at least three, forcing s=11 even on the second diagonal by the same-pair long-end structural bound there. Size below 17 is impossible because the eleven pair already has union 17. No assertion about the 18/19-station cases is made.

Use Q for the four corners and S for the sum of the four 226 fields. Let X_1,X_2 and Y_1,Y_2 be the far ten-sets on the two sides. By the all-rank [sharp eleven analysis](https://github.com/mxym/math/commit/4ef96bdac273029fc2606f8c86a15bc6209073ba), each same-side pair has three common fars and four common negative tips (within the eight negative tips in the two positive-root zones). Thus the two private tip sets on either side each have size four. Suppose |T|=17. Both same-side unions now fill T. A far point belonging to both same-side mothers has no neighbor in T, since far negatives are isolated and those two ten-sets cover T.

Write l for the overlap of the two three-sets of common fars. The sum of the four cross-overlaps |X_i∩Y_j| is 23+l, by multiplying (one plus the membership indicator in each three-set) on T. Every cross-overlap is at most six by the [opposite-cap bound](https://github.com/mxym/math/commit/f752773c53adbfc1e493ec8cd2316bc4497123d0). Thus l≤1. If l=0, the three common X sites fall into two private Y categories; two sites u,v in the same category, say only Y_1, are isolated in T. They are negative in the first Y mother and zero in the other, with neither positive adjacent. They must each see four Y_2-negative vertices, none in T, so all four contacts in its two tip zones must be Y_2-selected. They are not Y_1-selected because the sites are Y_1-isolates. Since there are just four Y_2-private tips, u and v would have all four as common neighbors, impossible. Therefore l=1, with common site t, and the four overlaps are all six. The four other repeated sites form I, disjoint from t; each belongs to three of the four mothers. They and t are isolated in the induced graph on T. The 12 remaining sites belong to two mothers, one on each side. Put J=T outside I (13 vertices, including t).

Every edge of T is inside J. There are at least twelve such edges: for the X pair the 022 on its two private eleven-sets is 4-regular bipartite, with four private tips and seven private fars per side. Removing the two tip-degree sums from its 44 edges and restoring the tip–tip edges gives 44−16−16+e_tip=12+e_tip edges between the two private far sets; these are all genuine T edges.

Let D_M denote the sum of the site fields (3I−Adj)e_v over M. For e=e(J), the exact Gram of (1,D_Q,D_J,D_I,S) is
~~~
  99   −44   −143    −44   −88
 −44    60    104     32    64
−143   104  611−14e  104    12
 −44    32    104    116   −20
 −88    64     12    −20   212.
~~~
Indeed D_M²=2|M|²+21|M|−14e(M), Q spans four edges, I is isolated in T, and T avoids Q. Each source has charge two, squared norm 26, sum −22; same-side products equal 15, and four cross products are six apiece, giving S²=104+2(30+24)=212. The corner values of S vanish, hence each corner station product equals 2·8=16. At the twelve ordinary sites of J, S has value −2 giving station product 2, at t value −4 giving −12, and at the four I sites value −3 giving −5. This yields the last column directly. But the integer vector of coefficients (4,−4,2,1,3) has square −20−56(e−12), strictly negative. This Euclidean contradiction proves the theorem without enumerating the internal T graph.

Run python3 -IB verify.py to reproduce the Gram and all integer overlap cases.
