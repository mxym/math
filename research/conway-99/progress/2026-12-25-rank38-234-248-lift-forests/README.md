# Physical 234 and 248 lift forests and disjoint forbidden 042 axes

Zhang, Yongxian

Continue the rank-38 pure face (raw 016, 024, 121, 337 absent), following [the original native-Hoffman and 234 transfer](https://github.com/mxym/math/commit/6b11a849018017316c60b24716c68a0681bc0e7d). Counts of actual fields in the following statement are not counts in the original-native sublattice alone. A “receipt” is an edge retained in a forest of the real 026 pair graph, all r14 edges considered before r21. All bounds are necessary; no large entry branch is declared closed.

**Results.** For an actual 234 with m≥1 original-native Hoffman splittings and e positive edges,
```
e                 0   1   2   3
maximum m         7   5   3   impossible.
```
Let Q be the number of these actual splittable 234 fields, each counted once. The r14 forest edges in genuine native-028 directions obtained from two eight-intersecting native Hoffmans, and the r21 forest edges with adjacent same-sign doubles, satisfy
```
f14_H8 + 2 f21_adj ≤ 3 Q .
```
For fixed positive edge, all the complementary lifts in any one connected component between the two signed directions can furnish only one net r21 receipt after the r14 contraction. For the other r21 edges with a same-sign nonadjacent doubled pair, let Q248 count distinct actual charge-two cost-48 physical fields made in the construction below. If a retained edge has b such unordered pairs, counting both shores, it can be priced with weight b, and
```
sum b ≤ 2 Q248 .
```
Finally the two formerly competing ways of charging unusable original-native 042 directions (native Hoffman pairs; flat native123 pairs) are in fact disjoint, so their costs **add**, rather than taking their maximum.

## 1. Integer obstruction inside every splittable 234

Use d_p=(3I−A)e_p and w_K=−1_K. A charge-c field has sum −11c and d_p-height 7 times its p-entry plus 2c. As in the source proof an admissible g is signed unit, with six positives and 28 negatives. For every marked native Hoffman K, the field x=g−w_K is genuine 026, w_K·g=15, and K avoids all six positives. Distinct such K meet in exactly eight (each uses 15 of the same 28 negatives). The positive edges of g form a matching of size e≤3. Fix **any** m of its eligible Hoffmans. Define Y=Σ w_K and D as the sum of the six positive-site stations. Then
```
Y²=8m²+14m,   Y·g=15m,   Y·D=24m,
g²=34,        g·D=66,     D²=198−14e .
```
For the indicated prohibited m the following explicit integer combinations of actual fields suffice; 1 is the full constant-one vector, charge −9. A larger m contains this subset.
```
e  m  field                                  charge  norm²  required minimum
0  8  Y−5g+D+1                                   3     31     33
1  6  Y−4g+D+1                                   1     19     21
2  4  Y−3g+D+1                                  −1     19     21
3  1  Y−2g+D                                     4     38     44
```
The ordinary charge bound is norm²≥11|c|, with the known absolute-one minimum 21 (the same rank-38 minimum as in [the short-shell inventory proof](https://github.com/mxym/math/commit/6f3843840ed58a6af2fee34e4a83426ac969fbdd)); **not** the stronger native-class minimum 23. In particular e=3 does not merely affect rare high-m lifts; it precludes even one splitting. When e=0,m=7 the field Y−4g+D+1 has positive charge three and norm 35. When e=2,m=3 negate Y−3g+D+1 to obtain the same charge and norm. Both are actual 335s in the projective direction given by multiplication by −4 or +3 on g's signed residue. They must be unit, with one positive and 34 negatives: a negative double at t would make a charge-four field of cost 42 by adding d_t. Thus in a direction without the respective 335 neither of these endpoints is possible. This extra restriction does not assume G335=0 globally.

The previous proof gives exactly two 234 readings per r14_H8 or r21_adj edge. For each g the H-lifts x form a complete r14 graph; the induced edges of any forest among them number at most m−1. After all r14 components contract, the possible e positive-edge lifts connect to at most e more vertices, whence 2 f14_H8≤Σ(m−1) and 2 f21_adj≤Σe. Use m+2e≤7 for every eligible g to get the joint weighted bound. The resulting stock Q is restricted to fields actually admitting at least one splitting.

For a fixed physical positive edge F set D_F=Σ_{p∈F}d_p. A 234 g with F marked has z=g−D_F genuine 026. Each one of its m labels K gives a second 234 g'=D_F+w_K−g. Both contain F positively and both admit K. Indeed g'=D_F−x=w_K−z. Two such opposite signed residue classes are distinct; g,g' determine the label K since g+g'−D_F=w_K, so the graph is bipartite and simple. On every two-step path through distinct labels K,L the same-part lift difference is w_K−w_L, a native 028 with two independent shores. Hence all the z=g−D_F on each side of a connected component are in the same r14 component: subtracting the fixed D_F preserves their pair differences. After identifying projective directions and contracting r14, the component provides at most one new edge. There is no four-cycle either: it would give equal sums of two native Hoffman indicators, but a new 22-block cannot be contained in the union of two other blocks, meeting each in at most eight. The trivial equality of the two label multisets would repeat a graph edge. This graph scope fixes F; summing components over unrelated F cannot claim new disjointness.

## 2. Nonadjacent doubled pairs: real 248s, four heads, and clique reroutes

Let a retained r21 have d=x−z with doubles +2 at nonadjacent p,q (change both orientations if necessary). Put D'=d_p+d_q; its originals have inner product 2, giving D'²=50. Then
```
f=D'−d   original-native charge two, cost 36,
g=D'+z=f+x,  g'=D'−x=f−z  actual charge two, cost 48.
```
Here x_p=x_q=1, z_p=z_q=−1, x·z=5 (squared difference 42); D'·x=14, D'·z=−14, D'·d=28. Both g and g' have exactly two **positive** doubles, precisely p,q, since D' is nonpositive elsewhere, and both are genuinely distinct since x≠−z. A fixed g thus determines D' and z. In this signed direction all of its other heads x have dot 5 with z and equal +1 at both marks. If k receipts are retained at g, their heads belong to pairwise distinct r14 components (otherwise the first r21 already connected the same components). Thus their mutual products are at most 5, by the same-bin angle list. If there are five heads let s be their sum. Then s²≤230, s·z=25 and s·D'=70. The field s−2z−2D'−1 has charge 5 and squared norm at most 53<55, impossible. So k≤4. In fact if the product of two heads from distinct r14 components were ≤−2, the field x+y−z−D'−1 would have charge seven and cost at most 75<77. Thus *every* such pair has product exactly 5: locally the represented vertices including z make a genuine r21 clique across the r14 components.

Every eligible nonedge of doubled sites contributes two readings. Distinct chosen pairs on either oriented shore cannot repeat a g since its two positive doubles recover the chosen pair; at that pair there is only the one orientation of d making it positive. Thus summing the head caps over all g proves the claimed weighted inequality. If an edge has both types of same-sign pair, the two theorems are simultaneous restrictions; do not add their receipt counts as though they were distinct physical edges.

## 3. Two disjoint obstruction families for native 042 directions

Let A=C042/2, S=C123−99, J=C222, and m1,m8 be the original-native Hoffman unordered pair counts by intersection. Write P for the unordered pairs of genuine original-native 123s with dot 2 and both fields triangular-flat (every literal triangle's coordinate sum is −1,0,1). The [previous source](https://github.com/mxym/math/commit/6b11a849018017316c60b24716c68a0681bc0e7d) proved at most three 123-pair decompositions per signed orientation of h=b−c. Those axes have no triple coordinate and no triangle of magnitude 3. We prove they miss the two Hoffman families **even without flatness**. This upgrades the actual usable-axis upper bound to
```
A − 5107 − 76S − 924J − m1 − 140m8 − ceil(P/3).
```
This is not an upper bound on repeated uses of any one axis; and we do not assume a numeric lower bound on P.

For any genuine original-native 123 b and any native Hoffman K, w_K·b belongs to {−3,4,11} (between −6 and 17 and congruent to 4 modulo seven). Therefore h=b−c cannot have w_K-height 21, excluding the Hoffman one-intersection family. For a Hoffman eight-intersection shuffle, orient
```
h=w_K−w_L+d_p−d_q
```
with p∈K outside L, q∈L outside K and p not adjacent to q. Its sole positive and negative doubles are p and q. The native 339 u=w_K+d_p has u·h=21. For any genuine native123 b, u·b can only be −8,−1,6,13,20. The value 20 is impossible: it requires b_p=1 and makes u−b a native charge-two minimum-22 field, yet (u−b)_p=1. If h=b−c, the difference 21 now forces u·b=13 and u·c=−8. In particular c_p=−1 and w_K·c=−3. The field u+c has charge four, norm46 and entry +1 at p. Since norm²+sum=2, this sole +1 uses the entire defect, and all its other entries are zero or minus one. At all other members of K, and all neighbors of p, u equals −1. Thus no other point of K and no neighbor of p is c-negative. The dot w_K·c=−3 then puts four of c's six positives in K. At p the eigen-equation gives neighbor sum two; both remaining positives are therefore neighbors of p (K is independent). But c_q=1 because h_q=−2, with q outside K not adjacent to p. Contradiction.

The obstruction families and their fixed 5107+76S+924J predecessor are thus genuinely disjoint, not just simultaneous upper bounds.
