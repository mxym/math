# The signed ten-word transfer and the extremal four-positive bank

Zhang, Yongxian

Work with an integral charge-four W having only values +1,0,−1,−2, as for a four-direction c1-226 square in the rank-38 L+226 palette after [the pole exclusion](https://github.com/mxym/math/commit/1ec81cf485f405b8dbadeba92667db04a73e8db7). Let P,M be its positive and negative odd sites, O=P∪M of size ten, I its −2 sites, t=|P|. Write e=e(O), a=e(P,M), k=e(I). No four-mother assumption is used in the transfer identity itself. Integer q-fields obey Af=−4f−2q and have mass −11q. Write D_S=(3I−A)1_S and extend linearly to signed vectors.

### Exact section and cutoff

Let R=1_P−1_M and X=(W−(3I−A)R)/2, the negative of the half-section (D_O−W)/2 followed by addition of D_M. It is an actual integral field: A R is even since A1_O is even, and W=R modulo two. Its charge, norm, and all its coordinates are
```
q=7−t,     ||X||²=57+t+2t²−14k;
X_v=−R_v+d_P(v)−τ(v) on O,
X_v=d_I(v)−1 on I,    X_v=d_P(v)−τ(v) on the other zero sites,
τ(v)=|N(v)∩O|/2.
```
Indeed d_I(v)=4+2W_v+d_P(v)−τ(v). Summing on P, then using Σ_I τ=(Σ_P d_I+Σ_M d_I)/2, gives 2k=4t−10+e/2−a. Since (3I−A)²=21I+2J−7A, the numerator norm is the sum of 78+4t and 210+2(2t−10)²−14e+28a, minus twice (16t−10). This proves the formula. Every integral q≥0 field has squared norm at least 11q, and its exact excess budget is
```
(||X||²−11q)/2 = Σ_v [max(X_v,0) + |X_v|(|X_v|−1)/2].
```

For t=2,3,4,5 the respective upper bounds on k are 0,2,4,6 at every rank. In L+226 the final 6 improves to **5**: at equality one obtains charge two, norm 28. An entry +2 or larger would give a charge-one field of norm ≤15 after subtracting its station; an entry ≤−2 gives charge three of norm ≤31 by adding its station. The lower bounds are 21 and 33 respectively. Thus equality would produce a genuine 228, absent. In particular at t=5 both e=8 and e=4 must have, respectively, at least four and two sign-crossing edges. The other three k-bounds require no palette. At t=2 the whole −2 shore is independent, not just its four triangle leaves.

### Four positives, maximum k=4

Here X has charge three, norm 37 and excess budget only two. The [ten-word census](https://github.com/mxym/math/commit/d937b530112328e58fce44bb1b79363815ffbefa) applies without a rank assumption. We claim that X is a genuine 337 in every surviving case. There are exactly two marked positive sites in M; every other X coordinate is 0 or −1.

* For e=0 the edge formula gives a=−2, impossible. For e=4, a=0 and the cycle is monochrome. If all four cycle sites were P, six isolated M sites would have X=1. Thus the cycle lies in M; its other two sites of M are isolated and give the two positives.
* For e=8, a=2. The mass contributed by M on the positive side of X is exactly (number of isolated M sites)+a, since a degree-two M site takes value d_P in X. Hence both isolated sites are P and no double entry occurs. The other two P lie on the cycle part and are adjacent. Their two M-endpoints are distinct (otherwise an X=2 costs three) and they are the only two positive sites of X.
* For e=12, a=4. Let j be the number of the two degree-four hubs in P. The signed sum on M of X is 6+a−(12−4−j)=2+j. The budget forces j=0, all M entries nonnegative, and exactly two single X positives. The four positive arms alone make four edges to their negative hubs, so every matching edge between arms is monochrome. A hub with h positive arms has X=h−1, with 1≤h≤2. There are four positive arms altogether; each hub has two, so both hubs have X=1. The positive arms have X=−1, the negative arms X=0.

In the last case the two positive sites of an unmarked X recover the unordered hub pair. This pair uniquely determines the entire physical binary ten-set by the [all-rank hub theorem](https://github.com/mxym/math/commit/0b66531ac8d44d2d777d6f37525d92ebb5de0c20). On its eight arms, negative X values recover P; thus R and then W=2X+(3I−A)R are unique. Over the whole graph, distinct such W map injectively into **actual** 337 fields. This does not count marked squares or four-mother decompositions of W as distinct fields.

### Additional L+226 restrictions

Here there is no raw charge-one norm 21 (nonunit would shift to nonzero neutral norm ≤12 or charge two norm ≤20); neutral norm 26 is also empty, since a double shifts to a charge-one field of norm ≤21 and genuine 026 is absent. For any genuine 337 in this palette its two positive sites are nonadjacent: if adjacent, subtracting both stations gives norm 21, charge one. Each common neighbor of the positives must be negative; otherwise subtracting both positive stations gives charge one norm 35 and a +2 at that zero neighbor, and subtracting its station gives neutral norm 26. At either positive root, no two zero neighbors are adjacent: subtracting the three stations of that triangle (values +,0,0) yields neutral norm 26. These calculations use d_v²=23 and f·d_v=7f_v+2q.

Thus at t=4,k=4,e=8 one must have a single C8. A C4 containing the two consecutive P has adjacent positive endpoints in X. A C3 containing them repeats its M-endpoint, already excluded. A C5 containing them has its two X positives joined by a zero common M-neighbor in the other three-vertex arc. These exhaust the C4+C4 and C3+C5 alternatives. On the twelve-edge hub graph both negative-arm matching edges cross between the hubs: the negative arms are X-zero, and a same-hub pair would be adjacent zero neighbors of a positive root. Thus only two or four crossing edges remain, not zero.

The accompanying standard-library check enumerates the eight proved topology representatives and all signs on them, checks the integer norm and excess identities and prints the terminal necessary sign counts. They are not constructions.
