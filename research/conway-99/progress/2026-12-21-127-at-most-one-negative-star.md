# A genuine 127 has at most one negative star component

Zhang, Yongxian

In an SRG(99,14,1,2), a genuine signed-unit 127 field has at most one negative \(K_{1,3}\) component. This is rank-free with no absent-shell assumption. In particular it has at most five induced negative three-paths. Under no018, the [negative-star to triple-double raw450 bijection](2026-12-21-127-all-negative-paths-stars.md) therefore has at most one marked star over each genuine 127. Together with the [separate positive-P3 \(n_2\le3\) result](2026-12-21-127-positive-p3-degree-two-three/README.md), the graph-wide raw negative-three-path count is at most \(5U_{127}-2Z_1\) in that absence scope.

Let \(P,N\) be the positive and negative supports of \(f\), of sizes eight and nineteen. The negative row is \(d_P=d_N+2\), and summing both signed rows gives \(e_N=5+e_P\). The positive-pair budget and this negative row give \(19+4e_N\le56-e_P\), hence \(e_P\le3\). Any negative degree-three site is a whole star component by the preceding theorem.

Assume there are two negative star components, with centers \(x,y\), and six leaves in total. Their two sets of five positive neighbors have intersection of size exactly two, denoted \(\{r,s\}\): they meet in at least two by support size, and at most two by codegree. Write \(A,B\) for their respective exclusive triples of positive neighbors. A leaf of the x-star sees three positives. Because it is adjacent to x it sees at most one of x's five positives, so it sees two in B and one in x's five. The latter cannot lie in \(\{r,s\}\), since it would then share three positive neighbors with y. Two leaves of this star already share x, so their B pairs must be distinct (they already intersect in at least one B), and their single A labels are distinct. Thus the three leaves use all three B pairs and all three A labels exactly once. The analogous statement interchanges A and B for the other star. In particular neither r nor s sees any leaf.

Let \(W\) be the eight vertices of the two stars. Define
\[
 g=f+D_W+\mathbf1.
\]
The station cost is \(212\): there are eight vertices and six induced edges. Before adding the constant the charge is nine and the norm is \(27+212-80=159\), so g is neutral with norm \(159-198+99=60\). Its six leaves are positive doubles. Each old positive in \(A\cup B\) sees one center, one same-star leaf, and two opposite-star leaves, so becomes a negative double. The shared old positives \(r,s\) see just the two centers and become zero; the centers also become zero. All old negatives outside W miss W and become zero. Any old zero sees at most one vertex of each star: for a single star the nonpositive fold \(-f-D_{K_{1,3}}-\mathbf1\) has already established this. Hence the other entries of g are unit, and the neutral norm budget leaves exactly six positive singles \(S_+\) and six negative singles \(S_-\). All \(S_\pm\) are old zeros.

Each new negative double sees exactly three positive-double leaves. Since its g neighbor-sum is eight, summing its signed row over \(A\cup B\) gives
\[
 E(S_+,A\cup B)-E(S_-,A\cup B)=12+4e(A\cup B).
\]
In particular the six old zeros \(S_+\) have at least twelve contacts to the old positives \(A\cup B\). They therefore supply at least six common-neighbor pair witnesses for old positive pairs, by the integer second moment. Equality at six requires that all six have exactly two old positive neighbors, both in \(A\cup B\).

Two stars require \(e_P\ge1\). If \(e_P=3\), the old negatives already use at least \(19+4\cdot8+6=57\) positive-pair witnesses, more than \(56-3=53\): the six extra are the two degree-three centers in the identity \(\binom{2+d}{2}=1+2d+\binom d2\). If \(e_P=2\), the stars use \(2\binom52+6\binom32=38\), and the other eleven negatives comprise one edge and nine isolates, using another \(2\binom32+9=15\). The old positive-pair budget is 54, leaving at most one for all old zeros, contradicting the at-least-six from \(S_+\).

If \(e_P=1\), the remaining eleven negatives are isolated and the negative contribution is \(38+11=49\); the old positive-pair budget is 55. Thus the \(S_+\) lower bound must be equality. They all see exactly two positives in \(A\cup B\), none in \(\{r,s\}\), and the displayed row forces \(e(A\cup B)=0\). Each of r,s is now g-zero with no positive neighbor in g (it sees neither a leaf nor a positive single), so its g row forces it to miss every negative double. Thus neither had an f-positive edge into \(A\cup B\). The two sites r,s are not adjacent because they already share x and y. Consequently \(e_P=0\), a contradiction in the last case.

Finally, all negative components are isolated stars or paths of order at most four. If \(e_P=0,1,2\), then \(e_N=5,6,7\); with at most one star the respective negative-three-path ceilings are four, five, five (a star contributes three; the remaining edges in paths contribute at most two additional flags). If \(e_P=3\), the same positive-pair witness budget already gives at most two negative-three-path flags. The positive-P3 subfamily has no stars and at most three degree-two sites by its separate theorem, hence contributes at most three flags per field. In no018 the nonunit raw127 negative singles form a matching, so the graph-wide raw negative-three-path count obeys the stated weighted bound.
