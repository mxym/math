# A real exchange-25 support has at most six positive pairs; linked squares produce a true 333

Zhang, Yongxian.

Assume no genuine signed-unit 024 or 026. On a fixed unsigned 50-point support U of a genuine co-positive exchange-25 pair of 337s, **there are at most six distinct realizable positive pairs**, without any rank assumption. This improves the former [bound eight and Cartesian-product theorem](https://github.com/mxym/math/commit/751547e7ea217672432a4fe361229d87ee9a7bf4). It concerns one actual support across the whole graph, not just a fixed signing or one already completed rectangle. It does not exclude the entire seven-color rank-38 palette. On that palette the previous actual 020/030 or 022/028 splits can therefore be charged with coefficient six, not eight, per actual pair of complementary axes. No claim of nativity of a general 028 axis is implied.

## The ten common negatives

Use the notation of the [eight-cap station certificate](https://github.com/mxym/math/commit/763c5061cc79ae8aa172b184199012e7e0ce7a21): R is the union of the m admissible positive pairs, t is the number of links (two positive pairs joined by an actual K2,2), O is the complement of R and U. Choose any genuine neutral signing of U; e is the number of edges within either of its 25-site sign shores. At x in U let s be its own-shore degree (so its U-degree is 4+2s); off U the U-degree is 2s. Each positive root sees 8 U sites. For a particular positive pair P write T for its ten common negative sites, necessarily the two hats and eight private neighbors outside U. Denote the number of neighbors in a specified set by d with that set as subscript.

The sum of the corresponding two 337s is F=2·1_P-2·1_T-1_U and satisfies (A+4I)F=-12. Thus on U one has s=2+d_P-d_T, and on T one has d_U=4+2d_P-2d_T. As sum_U d_P=16 and sum_T d_P=12, counting U--T edges in both directions gives
```
    4e = 116 - (64-4e(T));      e=13+e(T).
```
In particular e>=13. For an O site adjacent to exactly one root of this P, it belongs to T with d_T=3-s; when adjacent to both roots it belongs to T with d_T=4-s. Each such degree is between zero and e-13. Use r=d_R(x) and n the number of full positive pairs among the neighbors. Across all m common negative sets, the contribution of this O site to the sum of internal degrees is therefore (r-2n)(3-s)+n(4-s). No U site belongs to T; an R site in another T is a hat in a linked square, where s=4 and its T-degree is zero. This proves the exact further row
```
  sum_O [(r-2n)(3-s)+n(4-s)] = 2m(e-13).
```

Impose these local degree restrictions and this single row on the previously published whole-support station cone. For m=7,8 the exact routine `python3 -B verify.py` needs only the standard library and the files here. It replays the old integer domain and rational two-direction projection (base.py); enumerates every t=0..floor(m/2), e=0..28, excludes e<13 by the new identity; and checks every column of each remaining priced stratum. Over 13 such strata and 808 individual site types, all are strictly infeasible except the unresolved **m=7,t=3,e=13**. All m=8 are excluded already. In the remainder we disprove that last stratum by constructing its eighth root-pair.

## What a linked square produces

Let two linked realizations have root-pairs P,P' and square S=P union P'. Each has a true equitable 44-set Q_P, with AQ_P=8-4Q_P. It is binary, equals 1-n_P on U, and outside U contains P and those sites seeing just one member of P. On the opposite two roots, which are the common hats, it is zero. Here and below n_P means the number of neighbors in P at the indicated vertex.

The Hamming distance of Q_P and Q_P' is 44, by [the closed-neighborhood parity count](https://github.com/mxym/math/commit/763c5061cc79ae8aa172b184199012e7e0ce7a21). Directly, the odd-incidence sites of the four closed neighborhoods have count 60-2(2·2+4·3)+4·4=44: each complete triple comes only from a root of S (each nonedge's common hats are already in the square). Put D=3I-A and
```
    J_S = (Q_P+Q_P'-D1_S)/2,         H_S=1-J_S .
```
This is integral: on U, Q_P+Q_P'=2-n_S and D1_S=-n_S, so J_S=1. On S itself the two sums are both one, and on all other sites J_S=n_S (no exterior site can see both members of either pair). Its sum is 66. Its squared norm is also 66: the norms squared of Q_P+Q_P' and D1_S are 132 and 60; their product is -36, since DQ_P=7Q_P-8 and the two Qs contribute four incidences on S. Thus J_S is a 0/1 indicator, forcing every off-U neighbor of S outside S to see exactly one root. Write L for those neighbors: J_S=1_(U union L), with |L|=16. As (A+4I)D=-2J, we get (A+4I)J_S=12, hence **AH_S=6-4H_S**. The negative of this true 33-point indicator is an actual 333 field. Its induced graph is 2-regular, and S is an entire four-cycle component. The original square is not counted as a 333 field itself. In particular every other admissible positive root lies in H_S: outside S it is anticomplete to S, and no root is in U.

For completeness, different linked squares on this same U give the **same** H. If S and T are two such squares, all four inter-square distances of the corresponding Qs are 36: the root quadruple is anticomplete; no root of S or T witnesses a closed triple, and an exterior triple would include both members of a pair of S or T whose only hats are its opposite roots. Let w=1_S-1_T and Z=(Q_1+Q_2)-(Q_3+Q_4). Then ||Z||²=4·36-2·44=56, ||Dw||²=56 (D²=21I-7A+2J, w²=8 and w·Aw=16), and Z·Dw=7Z·w=56. Thus Z=Dw, so J_S=J_T. Any fixed true 333 can have at most seven four-cycle components (eight would leave one site in a 2-regular graph); this does not cap the number of supports U on the same physical 333 and square.

## Finishing the last seven-pair stratum

There are three linked squares and one isolated admissible P={p,q} in the selected seven. Take H=H_S from any linked square and its 16-site L. Since e=13, all T are independent. Every x in L is singly adjacent to an S-root and in that root-pair's T; hence s(x)=3 and its U-degree is six. Both members of P are in H as above. The two common hats of P form a nonadjacent pair P* outside U and the selected R (otherwise P was linked). They belong to T_P and have s=4, since d_T=0 and d_P=2. Thus neither lies in L, so both lie in H. The four sites S*=P union P* form another full C4 component of the 2-regular graph H. All four have U-degree eight and exactly two neighbors in H. They therefore have 16 total incidences with L. Each x in L can have at most one such incidence: it cannot see both members of either nonedge, whose two common neighbors are exactly its opposite two roots; if it saw one member from each, it would be a member of the independent T_P adjacent to a hat in that same T_P. Consequently **every x in L sees exactly one member of S***.

Now Q*=D1_(S*)+2(1-H)-Q_P has (A+4I)Q*=8. On U it is 1-n_(P*), which is binary; on L it is n_(P*) because every site there sees exactly one member of S*. On H it is the indicator of P*: outside S* there are no edges to S* inside H. Thus Q* is the exact binary 44-set of the partner P*. The two hats of P* are p,q; each member of P* sees eight sites of U, with disjoint U-neighborhoods. For any signed neutral w on U, the fields (D1_(P*)-Q* +/- w)/2 are the two genuine 337s: off U they have two positive roots and ten negatives (two hats plus eight private sites), and on U they split its 25/25 signs between 0 and -1. This is a new eighth admissible pair on U. But the integer certificate already rules out eight, contradiction. A larger set contains a seven-subset, so the theorem follows.
