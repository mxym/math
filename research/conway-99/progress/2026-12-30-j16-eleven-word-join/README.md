# Sixteen native labels: the profile with four eleven-words spans at least fourteen

Zhang, Yongxian

Consider sixteen distinct original-native Hoffman cocliques in a hypothetical rank-38 Conway 99 graph. If their binary indicator kernel contains a three-dimensional subcode with color multiplicities (0,1,1,6,2,2,2,2), up to change of binary basis, the real span of their centered indicators has dimension at least **14**. Thus the only one of the 72 currently admissible length-16 three-dimensional profiles containing an eleven-word cannot occur at span 13. No marker restriction or upper bound on the number of native sets. The other 71 code profiles are not decided by this theorem.

**Four coupled eleven-label pieces.** Name the ten exterior labels A,B and P,Q,R,S, each of P,Q,R,S a pair. The six internal labels form the central set Z. The seven nonzero binary words are:
* A,B,Q,R and A,B,P,S (six labels each);
* P,Q,R,S (eight);
* Z,A,Q,S; Z,B,R,S; Z,A,P,R; Z,B,P,Q (eleven each).

Use graph edges for singleton intersections; other distinct pairs meet in eight. The six-word graph is two disjoint triangles, and the eight-word graphs are the four [published short-word options](https://github.com/mxym/math/commit/fe65e8a63abf11157345f9ca0fe4b5a711d2c2de). The eleven-word graphs must lie in the [three-diagram theorem](https://github.com/mxym/math/commit/a22dfd536df372e260623467b7fb97e9d3f3c182). Generation uses every labeling, not hypothetical automorphisms of the actual graph.

**Exterior coverage.** The two six-words agree on A,B; enumerate their 52 partial labeled gluings. Match every labeling of each eight-word graph on its overlap, giving 1,191 possible labeled eight-graphs in total and 672 complete exterior diagrams. Every label has even singleton degree into each binary word since its intersection pairing with that word vanishes mod 2. The two triangle parts of a six-word have equal sums of their indicators over the reals (their scaled centered difference has norm zero); thus every exterior label must meet that equality as well. These conditions leave 384 labeled diagrams, 32 after independent swaps inside the four named exterior pairs. No reordering of the 6 internal labels was used yet.

**Complete simultaneous extension.** In each of the four eleven-word pieces enumerate every choice of the five exterior sites in each of the three source graphs and every ordering of those five sites. Require their prescribed ten exterior edge bits. Canonicalize the graph on the remaining six sites by all 720 permutations and retain *every* permutation attaining that canonical graph, not just the first: this preserves all possible boundary attachments. A table row for this labeled five-site set records the six-bit neighborhood of each of its five vertices in the canonical six-graph. Join four tables only at a common canonical six-graph, requiring identical six-bit masks at each shared exterior label. Each full join therefore specifies every edge of the sixteen-graph.

Some partial joins are discarded before the final rank test. At each individual internal label test *all* completions of its ten-bit exterior adjacency. Its degree into each exterior word must be even. In addition, every centered signed equality carried on any exterior word, with signs ±1 of equal total and zero squared norm in its actual Gram, forces equality of that vertex's singleton counts on both signs. If at least one completion passes, retain the partial row; there is no search budget or truncation.

**Exact rank.** A centered matrix H has diagonal 22, entries −5 at singleton edges, 4 otherwise. Five exterior charts yield 93 complete labeled joins (these need not be nonisomorphic). Each H has rank exactly 14 modulo 101, hence at least 14 over the reals. This is a lower bound in characteristic zero and uses no unproved interpretation of the reduction. The standalone C++ checks the modular lower bound; the independent Python field elimination checks all returned matrices.

**Replay:** `python3 -IBu verify.py`. Requires C++17 and Python standard library. No artifact downloads, LP solver, or prior run outputs.
