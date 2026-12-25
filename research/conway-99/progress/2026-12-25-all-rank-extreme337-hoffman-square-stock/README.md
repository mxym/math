# Whole-graph extreme 337 flags and the four-Fano square bound

Zhang, Yongxian

All results are for actual fields of a hypothetical SRG(99,14,1,2), independent of modular rank or choice of extension. No rank is excluded here. Let j be the ones vector, J the ones matrix, D=3I-A, d_x=D1_x. A field of charge a has (A+4I)b=-2a j and sum -11a. Norms below are squared Euclidean norms. We use D²=7D+2J, the nonzero neutral minimum 14 and absolute-charge-one minimum 21. In particular a neutral field of square at most 24 is signed-unit: a double of either sign can be removed with a signed d_x to give absolute-charge-one square at most 24+23-28=19.

## 1. Two extreme Hoffman cocliques of the same 337 meet in at most ten sites

Fix a true charge-three unit 337, b (two positive sites P, 35 negative sites). Call a 22-coclique I **extreme** if b·1_I=2, equivalently if it contains both positive sites and avoids all 35 negative sites. This is in bijection with actual equitable 44-sets H at b·1_H=2, by 1_H=j+b-1_I. This old [extreme-flag correspondence and restricted projection estimate](../2026-12-21-337-positive-extreme-coclique-cap.md) is not the angle -23 flag and has no exchange-25 requirement. A 22-coclique has exactly four neighbors at every exterior site by the SRG two moments.

Take two distinct extreme I,I'. Write S=I minus I', T=I' minus I, k=|S|=|T| and Z=I intersect I'. S,T are independent, opposite cross-degree four. Z is independent, misses both shores, and contains P. On the 77-k sites outside I union I', let h count neighbors in either shore; the two counts agree, since each exterior point sees four in either coclique. Then sum h=10k and sum binom(h,2)=k(k-7). Hence k>=7, and sum (h-1)(h-2)=2(k-7)(k-11) gives the old unconditional [two-coclique gap](../2026-12-21-337-fano-switch-fibres.md): k=7 or k>=11. In our extreme family k=7 is impossible: both shores are b-zero and the positive roots are blind to them. Summing Ab=-4b-6j on S gives sum of h over the 35 negatives =6k. For k=7 all 70 exterior h are one, impossible.

We now rule out **k=11** even without any missing marker. All 66 exterior sites have h=1 or 2 by equality in the preceding moment. Write X for the 22 height-one sites and Y for the 44 height-two sites. A vertex in Z has 14 exterior neighbors with height sum 22 by A²=12I-A+2J evaluated against 1_S. It consequently sees six X and eight Y. An exterior vertex of height h sees h points on each shore, 4-h points of Z and 10-h exterior points. Its total neighbor-height, counting height four on T, is 22-h, hence its exterior neighbors have height sum 22-5h. It follows that X has internal degree one and eight neighbors in Y; Y has internal degree four and four neighbors in X.

All negatives lie in X union Y and their height sum is 66. Thus there are four negatives N_X in X, and 31 negatives N_Y in Y. No sign ambiguity occurs: all 13 other Y-sites are zeros. For each vertex x in this support, Ab=-4b-6j gives the number of negative neighbors as d_P(x)+6+4b_x. A positive root lies in Z, the roots are nonadjacent, and each has ten negative neighbors, at most eight in Y. Thus a=e(P,N_X)>=4. The four X negatives see a total of 8+a negatives; at most four incidences stay within N_X because X has internal degree one. Their total of 32 edges to Y therefore has at most 32-(8+a-4)<=24 ending in the 13 Y-zeros. Conversely each Y-zero needs at least six negative neighbors, at most four in Y, so these same edges number at least 26. Contradiction. We get k>=12, or |I intersect I'|<=10; the associated distinct 44-sets meet in at most 32 sites. The proof does not require both common neighbors of P to be negative.

### Whole-graph upper bounds, not per-extension bounds

Suppose both common neighbors of P are negative (as they must be in the absence of true 026 by the [135/337 double-profile theorem](../2026-12-20-conway-135-double-profile/README.md)). Let l be the number of edges among the eight b-zero neighbors of P. If m extreme flags occur at b, average their independent-set indicators and subtract (2/9)j to obtain U. The exact projection from the cited extreme-flag work (Gram from the centered b and projected indicators of P and its eight zero neighbors) gives l<=7 and
$$
 p_l=14(6492-665l)/(9(1932-265l)) \le \|U\|^2.
$$
This lower bound requires no common field extension. If every two distinct such 22-sets meet in at most a sites, their actual average gives
$$
 \|U\|^2\le a+(22-a)/m-44/9.
$$

| bound on pair intersection a | hypotheses in addition to the local negative caps | upper bounds on the graph-wide m in order l=0,...,7 |
|---|---|---|
|10|none|103,36,19,11,6,3,1,0|
|9|no true 024|11,9,8,6,4,3,1,0|
|8|no true 024 or 026 (both absent)|6,6,5,4,3,2,1,0|

A distance-12 (respectively distance-13) difference is an actual signed-unit 024 (respectively 026), hence the extra missing-type restrictions. The old cap six in a common eligible extension is now a genuine all-extensions-combined cap on the indicated absence face. Nothing asserts cap six in every palette.

## 2. At most four physical Fanos through a marked square

Fix a nonadjacent pair P and its two common vertices C; C is itself a nonadjacent pair (otherwise two common neighbors on an edge). P and C induce a square. Count physical Fanos f oriented with P in its positive shore and C in its negative shore. In fact requiring P positive already forces the common caps C to be negative: the complementary Fano-plane bipartite design on the two seven-site sign shores realizes both common neighbors for every same-shore pair. Rank-free Fano structure and the 2-(7,4,2) design follow by the 42-pair-incidence equality in the cited [Fano-switch note](../2026-12-21-337-fano-switch-fibres.md).

Different such Fanos share precisely the four named sites. First their positive shores cannot share a third point. The two common neighbors of every same-shore pair are intrinsic to the ambient graph, and belong to the other sign shore in both fields. Iteratively take all such common neighbors. In the complementary Fano plane the closure from any three points on one shore is the full 7+7 design: in the model where the Fano lines are the translates of {0,1,3} mod 7, simply closing the 35 triples proves this fact (see verifier). Apply the same argument with the signs reversed. Hence two distinct Fanos share exactly two positive and exactly two negative sites of the corresponding signs. They could share at most one additional site in each opposite-sign orientation, since in either 2-(7,4,2) design only one point on a shore misses both of a fixed pair of opposite sites. With a total of d=1 or 2 such opposite sites the squared norm of their difference is 20+2d, yet it has a double, contradicting the charge-one minimum as above. Thus d=0, their dot is four, and all ten remaining sites per Fano are pairwise disjoint between them.

Put K=1_P-1_C. DK has norm 140 and f·DK=28. For five such Fanos the neutral integral field sum f-DK then has norm 5*14+2*10*4+140-2*5*28=10: nonzero but below 14. This excludes five, hence every larger family by restriction. Each pair of these Fanos creates a true 020 (its difference); two have different private sites unless they are the same unordered pair. In particular, without 020 there is at most one. If exactly four Fanos occur, w=sum f-DK has norm 20 and is genuine 020; its value on the square is -K, distinguishing it from the six pair differences (zero on the square).

The four-Fano equality additionally needs **four different real 016s**. For the ith Fano, call s_i,t_i the unique point of each shore missing the two square sites of the opposite shore. These two are nonadjacent; in the Fano plane they are the third point of the line through P and that line itself. By the 7-by-7 checker this holds for all 21 choices of P. On these two sites w has values +1 and -1: DK vanishes there and the other Fanos have disjoint private sites. Write d_v=D1_v. Then
$$
        u_i=w+f_i-d_{s_i}+d_{t_i}
$$
is neutral of norm 16. Indeed w·f_i=-2, so w+f_i has norm 30 and the two sites carry opposite doubles; the nonedge station difference has norm 42. Thus 30+42-56=16, which is necessarily signed-unit. If u_i=u_j then the norm 20 of f_i-f_j would be that of D times a sum-zero integral vector, hence divisible by seven. If u_i=-u_j then compare their products with a third f_k: both are -2+4=2, impossible. Thus the four unsigned axes are different. This charges four distinct 016s and seven distinct 020s **per equality square**, not per graph: the same physical outputs need not be unique to the square. In particular no actual 016 gives at most three Fanos per square.

## 3. Payment for actual two-moving-root Fano exchanges

In the [two-moving-root bijection](../2026-12-25-all-rank-337-two-moving-root-inverses/README.md), each such swap b,c gives an extreme coclique I at the source b, a Fano-difference f, and an extreme 444 at b. Its old Fano shore S in I contains both positives P. A fixed source and a fixed I can give at most one swap: on a Hoffman 22-set the exterior neighborhoods form a 2-(22,4,2) design; any two different Fano seven-point subdesigns of its blocks have at most one common point (saturate both four-blocks of any common pair, obtaining six shared points, then the last point). Thus S is unique, as is the other shore; the sign is determined by b's positive pair. In particular the number of such swaps at b is at most min(4,m(b)), since each Fano involved uses the same square P,C and each determines its partner. Without true 016 replace 4 by 3; without true 020 replace by 1. Sum over graph-wide 337 sources and divide by two for unordered swaps. This bounds a two-moving-root subpopulation, not the same-positive short-pair count. With a single physical Fano retain the simpler degree bound one.

Verification: run python3 verify.py. The verifier exhausts Fano closures and fixed-square sign data, checks the full height identities and obstruction, recomputes the exact Gram projection, and computes the 3 by 8 integer upper bounds. No sampled graph is asserted to exist.
