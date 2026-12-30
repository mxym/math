# A one-triangle four-arm star belongs to at most one two-cross ten-word

Zhang, Yongxian

In a hypothetical strongly regular graph with parameters (99,14,1,2), consider a physical five-set C consisting of a hub h and four of its neighbors, with exactly one physical edge between these four arms. Its binary syndrome is A1_C modulo 2. Every syndrome occurs for at most **two** such stars, at all ranks. Equivalently, the distinct binary ten-words with twelve induced edges and exactly two cross-star matching edges never share one of their two five-point half stars. This does **not** exclude one such word or bound signed fields by the number of supports.

### Reduction to three physical half stars

A nonzero binary kernel word has weight at least eight, and a word of weight eight induces no edges. Indeed if d=A1_O is even then 7|O| is the sum of d/2, at most the sum of the binomial coefficients (d choose 2), which is |O|(|O|−1)−e(O). Two different equal-syndrome stars therefore cannot intersect: two common vertices leave a difference of size at most six, while removing even one common vertex from the triangle of either star leaves an edge in the eight-set difference.

Two disjoint equal-syndrome stars form a binary word with at least ten edges. By the [rank-free classification](https://github.com/mxym/math/commit/d937b530112328e58fce44bb1b79363815ffbefa) there are twelve edges: the two hubs see only their own four arms in the word, the eight arms are paired by a matching, and every exterior vertex sees zero or two word sites. On either side two arms are internally paired; the other two are individually paired to arms on the opposite side. This identifies the half stars uniquely from the two hubs. If three such stars have the same syndrome, they are pairwise disjoint and each of their pairs must be one of these two-cross words.

### Complete necessary domain for a pair of stars

Use labels 0,1,2,3,4 on the first star, 5,6,7,8,9 on the second. The hubs are 0,5; the internal arm edges are 34 and 89; the cross edges are 16 and 27. For a pair u,v in the ten-set the number of exterior two-hits with this label is exactly 2−[u~v]−|N_O(u)∩N_O(v)|. In each half there are seven different same-side two-hits D, indexed on the first side by 01,02,12,13,23,14,24 and analogously on the second. The other 44 two-hits B have one label on each side, with cell populations in {0,1,2}. Any two vertices of one cell with population two have both labels in common, so no vertex outside O can be adjacent to both.

For a site x in D on side i let u indicate adjacency to the hub and l count its neighbors among the two unmatched (crossing) arms on that side. Writing d_i,d_j for the numbers of its neighbors within D_i,D_j, we must have d_j−d_i=3+u−l. For completeness, with L_i the set of crossing arms on side i,
```
A1_Ci = 1_B+2·1_Ci+2·1_hi−1_Li+1_Lj+2·1_Di .
```
Applying A to the equations for both i and j at x uses (A²1_Ci)(x)=8, (A²1_Cj)(x)=10, by A²=12I−A+2J. Subtraction gives the claimed difference, including for the hub–arm triangle partners.

The program chooses x's possible neighborhood S among the fourteen D sites. Besides the difference equation and no loop, for each word vertex o it requires the nonnegative residual
```
r_o = 2−[x~o]−|N_O(x)∩N_O(o)|−|{y in S:o in the label of y}|.
```
Every remaining common neighbor of x,o is one of the mixed sites B. The residuals must be row and column sums of a bipartite 5-by-5 table, where x can use at most one member of any cell, and none if the cell is empty. For every subset U of the five row labels the summed row demand is consequently at most the sum over columns of min(column demand, number of nonempty U-cells there). Only necessity is required. The seven row-domain sizes on either side, in code order, are 9,9,43,51,51,51,51.

The integer recursion assigns one row to every D site. For any two assigned rows adjacency is symmetric and their common neighbors on O and on the fourteen D sites total at most 2 minus their adjacency. Forward propagation removes only rows incompatible with a choice already made. It exhausts 3,722 different labelled necessary pair boards without an orbit quotient or a floating-point test.

### Three-star join

For three stars a,b,c choose the crossing-arm labels on b and c to align their matchings to a. The matching between b and c can now be straight or swapped, and both choices are included. The same-side two-hit sets D_a,D_b,D_c are intrinsic to their stars (only the two internal arms other than these seven sites also see two vertices of that star). They are pairwise disjoint because a site seeing two vertices in one star cannot also see two in another; their members are exterior to every half star. In particular the overlapping pair boards must give identical internal adjacencies on their common D set.

For a row state on one seven-set store its internal adjacency U and, on its 21 unordered pairs of sites x,y, the vector v_xy counting their common neighbors in the *opposite* seven-set of the board. Glue two states with identical U only if
```
v_xy+w_xy ≤ 2−[x~y]−|tag(x)∩tag(y)|−|N_U(x)∩N_U(y)|  (all x,y).
```
All four counts use disjoint named populations. This is a necessary test, not a reconstruction of the outside graph. The sets of states at the two ends of a board retain their joint incidence: the third board has to fit both ends simultaneously. Permuting the two crossing arms of the last star swaps tag indices 0↔1, 3↔4, 5↔6 in its seven-set. The direct search records 915 distinct one-shore states and 3,455 ordered state pairs in each relative orientation. After dropping states with no compatible continuation, 400 initial joins require a last check; **zero** have a compatible third board in either orientation. Thus even before enforcing codegrees for sites on *different* D shores, no such triple exists.

There are 99·7·C(6,2)·4=41,580 five-sets of this type. Their syndromes form singleton or doubleton classes; the latter are in bijection with the physical two-cross ten-word supports. In particular the incidence into half-star stock is a matching, not a general relation with uncontrolled reuse. This half-star bound by itself is not stronger numerically than the [unique hub-pair bound](https://github.com/mxym/math/commit/0b66531ac8d44d2d777d6f37525d92ebb5de0c20).

**Replay:** `python3 -IB verify.py`. Only the Python standard library is used, with no supplied lists of candidate graphs or prices.
