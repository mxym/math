# Every green unit 036 from a true 016 is conformally indecomposable

Zhang, Yongxian

In any strongly regular graph with parameters (99,14,1,2), each physical 016 gives twenty distinct signed-unit neutral fields of squared norm 36 by the [four-root construction](https://github.com/mxym/math/commit/56e2de3f7d914fa33ff2618896f8f0e50a29b1a0). None can be written as a sum of two nonzero integral neutral fields without cancellation of signs. This applies to every rank and every palette. It also implies the two-field contact restriction below. This is not a bound on every decomposition involving cancellation, nor does it exclude any entire rank.

Let f be a signed-unit 016 with F its 16-point support, and let P,R be the two positive and two negative green roots (four independent vertices). Write D=3I−A. Then g=D(1_P−1_R)−2f is a signed-unit 036, and (A+4I)g=0. Its intersection with F has four agreeing roots and eight opposite wings. In a conformal split of g, the summands are signed unit fields on disjoint supports. A nonzero neutral integral field has even squared norm at least 14, so there are only 014+022, 016+020, and 018+018 possibilities. The last was [excluded separately](https://github.com/mxym/math/commit/a365dff7f52fe7c41fff22c124c62178e298bc04).

For the two remaining cases let the smaller summand x have k positive and k negative entries (k=7,8). Then
2k=x·g=7x·(1_P−1_R)−2x·f. Since −8≤x·f≤4 this forces x·f to be −k or 7−k. For k=8, −8 is forbidden by [the all-rank 016 angle-eight exclusion](https://github.com/mxym/math/commit/4bb935c3e54cd4da7ce2c55e4407d96ceafb1f89); it remains to screen −1. For k=7 screen both −7 and 0.

## Root screen and exact Fano reconstruction

Rebuild the complete 2,506 one-parent footprint signatures from [the first green 036 package](https://github.com/mxym/math/commit/3b1f937cc1332fed09bfed45cf4400f13a76da79). For each choose every k-subset of the 18 positive sites of g and every k-subset of the 18 negative sites. Keep iff (A+4I)x=0 holds on all 16 named sites of F and the selected signed dot product x·f matches. Enumerating the two shores separately and joining their integral row signatures in C++ implements exactly the same test; there is no exchange of summands of different sizes. The k=8/−1 and k=7/−7 cases have zero survivors. For k=7/0, 94 signatures retain 128 ordered splits. Restoring every original full F-footprint multiset that maps to these signatures gives 253 input charts and 311 candidate splits.

For a true 014, write its two shores as X+,X− (seven each). On a positive vertex v one has d_−(v)=4+d_+(v). Counting pairs of its negative neighbors over all seven positive vertices gives at least 42 pairs, but the SRG bound on common neighbors gives at most 42−e(X−). Hence both shores are independent and each same-shore pair has exactly two common neighbors in the opposite shore, by symmetry. An exterior point sees equally many sites from either shore and at most one from each. The cross adjacency is the complement of a 2-(7,3,1) design: the complementary neighborhoods have size three and each pair occurs once. The checker generates every such labeled system on seven positive vertices by exact cover and verifies the complete 30 systems coincide with all relabelings of the cyclic Fano plane. It assigns the seven individual blocks to the seven negative vertices and checks their required edges and nonedges.

Testing the true Fano restrictions at the original F sites rejects 94 of the restored 311 splits. Each of the 217 remaining candidates has exactly four common sites between F and X. On their 26-site union all adjacencies incident to F are known. Only edges between X-only vertices need completion. Of these 217, 25 admit no Fano completion and each of the other 192 admits eight 26-site tables passing all named internal codegree bounds. This gives 1,536 labeled tables. Hold all 16 original vertices fixed, and permute new vertices only inside identical (F-neighbor footprint, x sign) classes. Canonicalizing the induced adjacency yields eight cores. Retain all 384 different (core, residual F-mask multiset) combinations.

Each remaining exterior vertex chooses a F-mask from the allowed stock for its core and an X-mask which is empty or has one positive and one negative X-vertex. These must agree on the four common sites. Reject a mask only when a named common-neighbor quota would be exceeded. Its incidence column has entries for 26 residual degrees, 325 pair codegrees, the count of 73 exterior vertices, and its exact F-mask. The right side for each restored stock is determined by SRG parameters and its true exterior F-multiplicities. For each core the stored integral row has nonnegative price on every allowed column and strictly negative price on every right side. Hence the 014+022 case also has no realization. No floating-point LP result is required.

## All-rank corollary: a complete diagonal for any two true 016s

For two actual oriented 016s f,h, label the four overlap cells by their (f,h) signs. Either the ++ cell is completely adjacent to the −− cell, or the +− cell is completely adjacent to the −+ cell (an empty cell satisfies the assertion). Previously this was proved only for orthogonal f,h.

Suppose both diagonals contain a nonedge. Choose p,r from (+−),(−+) nonadjacent and p',r' from (++),(−−) nonadjacent. All other root pairs share a same-sign shore of f or h and are therefore nonadjacent. These independent four roots are a genuine green marking on f: the two positive roots of an 016 have four neighbors each on its eight negative sites, and since both negative roots are missed their neighbor sets intersect in at least two points; the SRG bound is two, so the common missed sites are precisely r,r'.

Orient h so t=f·h≥0 (reversing h swaps the two diagonal conditions). The integral fields x=h−f+D(e_p−e_r) and y=−h−f+D(e_p'−e_r') are neutral. By D²=7D+2J and Df=7f, Dh=7h, their squared norms are 18−2t and 18+2t and their sum is g. The first field is nonzero: at the root p, x_p=−2+3=1. Likewise y at p' is 1. Since g is a signed-unit vector on 36 sites and the two integer squared norms sum to 36, equality holds in the coordinatewise bound x_i²+y_i²≥1 at every occupied site and ≥0 elsewhere. Thus the split is automatically sign-conformal, contradicting the theorem, without any assumption on t. In particular the statement depends on no rank-specific field counts or color exclusions.

## Reproduction

Pass the directory of the first green 036 package (the one containing profiles.py at commit 3b1f937c). Python 3.10+ standard library and a C++17 compiler suffice:

    python3 -B verify.py /path/to/first-green-036-package

Expected end: eight exact 26-site core prices, 384 restored stocks, 6,767 regenerated columns, least strict margin one. Neither the original root masks nor the Fano deck nor the external columns are accepted as precomputed proof oracles.
