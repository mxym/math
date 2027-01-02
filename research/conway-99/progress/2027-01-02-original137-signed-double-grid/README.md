# The complete original 137 signed-double table at rank 38

**Zhang, Yongxian.** In a putative SRG(99,14,1,2) with 7-rank 38, retain every spectrum and permit original 123 and Hoffman fields. The nine populations of original charge-one, cost-37 fields without a triple are given below up to a **single nonnegative integer** c. Their first three positive-single moments, including both original marked 221 rows available at orders two and three, are exact with **no** undetermined parameter. A fourth positive-single binomial moment would recover c with coefficient 9; a fourth-order atlas row is not assumed.

All quantities below are counts in the original (zero seven-residue) class. T is the genuine original 123 count, E the number of positive edges on them, H the number of original Hoffman 22-cocliques, U the unoriented genuine 028 count, and K the genuine 236 count. As in [the disjoint 236 census](../2027-01-01-native236-odd-stock/README.md) let Q count the genuine 446s, P those whose unique positive has its two zero neighbors adjacent, I the independent-positive genuine 339s, and J=T+E−P the one-edge genuine 339s. Set
```
M=3I+J+2(Q−P),  R=693 a486,   V=8316 a2837,
W=9T−5E,         h=3(K+M)−(R−4E),
A=7K+6M+66T−2E,  Δ=C137−28U−129T+27E−154H−K.
```
R counts raw 236 positive-single edges and V counts positive–zero–positive paths in raw 339s with the middle zero (an unordered endpoint pair at each middle). A counts all positive-single 236 flags. For W,h use the [positive-path identity](../2027-01-02-native123-path-surplus/README.md); for Δ the [original 137 surplus](../2027-01-01-native137-mass/README.md).

**The table.** Let n_ij count the fields with i positive doubles, j negative doubles, and no triple. A negative triple accounts separately for exactly 77H fields with ten positive singles. Write c=n22 and set
```
n22=c,              n21=9T+3E−2c,                   n20=6T−4E+c;
n12=V+2J−2c,        n02=3I+Q−P−V+c;
n01=K+2h+W−2n02,    n00=K+Δ+77H−n01−n02;
n11=A−(K+2h+W)−(9T+3E)−2n12;
n10=28U+114T−26E−n11−n12.
```
All nine entries must be nonnegative integers. For a row n_ij the number of positive singles is s=13−3i−j by its mass −11 and squared norm 37. Changing c by one changes the nine entries by the outer product (1,−2,1)⊗(1,−2,1). Its sum against any polynomial in s of degree at most three is zero (take second differences along each index); against binom(s,4) it is 9. If B_d denotes the positive-single binomial moment, use c=0 in
```
B_d = 77H binom(10,d)+Σ_ij binom(13−3i−j,d)n_ij       (0≤d≤3).
B_2 = 4158 a63 + 693 a786;
B_3 = 98406 a1490 + 49896 a1746 + 8316 a2676 + 231 a3638.
```
These last two are physical counts of unordered pairs and triples by induced graph; the atlas atom identifications and shape multiplicities are [the previously verified original rows](../2027-01-02-native339-two-pivot-stock/README.md). This proves their general form without imposing T=H=0. Do not impose nonnegativity on the c=0 baseline instead of requiring one *common integral c*.

## Derivation from physical marks, not formal fitted moments

Write d_x=(3I−Adj)e_x. Two same-sign double sites of a 137 are nonadjacent: shifting towards zero at both gives cost 23−14[edge] at absolute charge one for two positive doubles, or 39−14[edge] at charge three for two negative doubles. Three same-sign doubles would thus be independent. The three positive shifts would give cost 22 with mass +22 but three negative entries; the three negative shifts would give cost 46 with mass −44 but three positive entries, both impossible. A positive triple would shift to native neutral 014, absent in rank 38; at magnitude four or higher the signed single shift is below its allowed minimum. Each negative triple shifts up to a negative original Hoffman indicator with the pivot outside its support, so its field is exactly −1_C−d_x, x∉C. This has just that one exceptional site and ten positive singles. There are 77H. (Each outside point sees four points of the Hoffman set.)

**The mark on two positive doubles.** Their simultaneous shift and reversal bijects n20+n21+n22 with unordered *nonadjacent* positive pairs u,v in genuine original 123s S: the inverse is X=d_u+d_v−S. The two positive pivots in S preclude a literal station column. There are 15T−E such choices. At other sites X(z)=−Adj_zu−Adj_zv−S(z). Its negative doubles are precisely (1) common **zero** neighbors of u,v in S and (2) a third positive adjacent to one endpoint. The positive shore of S has at most one edge, so a third positive cannot touch both. Positive-edge caps in S are negative, by the [123 edge identity](../2026-12-22-123-ordinary-edge-stock/README.md), hence the common-zero count on these nonedges is the whole W. Type (2) contributes 8E, since a unique edge can send either endpoint to any of the other four positives. Thus n21+2n22=W+8E. This proves the last row of the table, with n22 counted *once* per field, not once per mark.

**The mark on two negative doubles.** Their shift bijects n02+n12+n22 with unordered nonadjacent positive-single pairs in raw original 339s Z: now X=Z−d_u−d_v and the two pivots are positive in Z. The 231 literal positive triangles have no eligible pair. A positive-double 339 is −1_C+d_x, x∈C, with no positive single. A genuine independent or one-edge 339 has three or two eligible pairs, respectively; a negative-double 339 has one iff its positive pair is a nonedge (Q−P fields). This gives 3I+2J+Q−P. Outside the pivots the positive doubles of X are the common Z-zero neighbors and any additional positive of Z adjacent to one endpoint. No common zero on a positive *edge* contributes to V: a literal triangle already supplies its unique cap, an edged negative-double 339 has its double as cap, and for an edged genuine 339 a zero cap would give a positive double in the original charge-one cost-23 field Z−d_u−d_v; only unit 123s and literal station vectors (with a positive triple, not a double) exist there. Thus the zero-neighbor total on eligible pairs is exactly V. The additional positive contributes on each of the two nonedges for every one-edge genuine Z; no other source has such a contribution. Hence n12+2n22=V+2J. This also explains the cancellation of J in n02: not every positive pair of an edged 339 is eligible.

**The remaining marginal counts.** A mark at *any* negative double of X shifts it to a raw 236 with marked positive single. The converse has no further exclusion, so the total negative-double flags is A. Within i=0 the same correspondence is precisely the isolated positives of the K genuine and M negative-double-only 236s: the absence of a positive double after subtracting d_x means the marked positive is isolated and no positive double is already present. Conversely adding d_x at a negative double of a field without positive doubles can never create a positive double. These K+M positive graphs have 7K+6M vertices in total, R−4E edges and W three-vertex paths, all components isolated, edges or three-vertex paths. Consequently n01+2n02=K+2h+W. The [original positive-double census](../2027-01-01-native137-mass/README.md) counts 28U+129T−27E fields with at least one positive double; subtract the two-double row to get n10+n11+n12. Removing the positive-double fields and the 77H triple fields from the total leaves K+Δ+77H, including the 77H signed-unit positive-triangle fields rather than removing those from n00. Subtracting the two established marginal double counts from A now gives n11. All inverse arguments were in one original lattice; no summation over the other rank-38 extensions is made.


**Independent reproduction.** Run `python3 -IB verify.py rank38-four-families.zip`. The pinned original archive and signed-236 row generator are the same as in the cited original-stock proofs. Five affine marginal count identities are then verified on every original coordinate; the order-two and order-three equalities are necessary physical equations, not asserted to follow algebraically from those margins.
