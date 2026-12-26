# A Hoffman coclique and transversal triples force D <= 393

Zhang, Yongxian

Let C be an original Hoffman 22-coclique on the rank-38 exact-eight +230 face. Keep the hypotheses and original 016 packing of [the 418 bound](https://github.com/mxym/math/commit/7e3c56cfa487f04a741cff1d8a8e429c92451a2f). Write D_i for the number of unoriented 016 fields whose two shores each meet C in i points. As proved there, i is 0, 1 or 2, and at i=2 both same-sign pairs in C give full physical 016 squares. In particular D=D_0+D_1+D_2.

**Count the actual blocks, not only the missing triples.** For u outside C, consider the four-neighbor block of each 016 field through u, made of its four opposite-sign neighbors in N(u). All 14 tips of N(u) come in seven pairs. Exactly four tips lie in C, in four different pairs. Different fields at u cover disjoint transversal triples. Classify a block by its number j of C tips, and let X_j sum the number over all 77 outside centers.

* A D_0 field contributes 16 zero-tip blocks.
* A D_1 field has 14 exterior support points. Its two C points lie on opposite shores and are nonadjacent. Each has four support neighbors on the other's shore, making eight different exterior centers with one C tip. The remaining six have no C tip.
* A D_2 field has twelve exterior support points. For either same-shore C pair, their two common neighbors are in the opposite shore and outside C. Thus four of the twelve centers have two C tips, two on each shore. The four C support points give sixteen C-to-support incidences, leaving eight one-tip centers. None has zero.

Therefore X_0=16D_0+6D_1, X_1=8D_1+8D_2 and X_2=4D_2. At an outside center the 280 available transversal triples have respectively 96,132,48,4 possibilities by C-tip count 0,1,2,3. Indeed there are four triples all in C. A pair of C tips can be completed with any of eight non-C tips outside their two mate pairs, giving 48 triples of type two. Each C tip occurs in 60 transversal triples, hence type one has 4*60-2*48-3*4=132; the remainder is 96.

Disjointness of the transversal triples now gives
```
4 X_0 + X_1 <= 77*96,
3 X_1 + 2 X_2 <= 77*132.
```
Equivalently 8D_0+4D_1+D_2<=924 and 6D_1+8D_2<=2541. Multiply the first inequality by 16 and the second by 14 to obtain **128D+20D_1<=50358**. In particular **D<=393**. This proof needs an original C and disjoint transversal triples; neither is asserted outside the stated scope. A separate lower bound exceeding 393 with matching hypotheses would exclude this whole conditioned face.