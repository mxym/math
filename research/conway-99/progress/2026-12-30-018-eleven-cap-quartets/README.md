# The unique seven-product shape on eleven mixed sources, and two genuine charge-two quartets

Zhang, Yongxian

Fix the rank-38 [first-branch J=1 two-pin regime](https://github.com/mxym/math/commit/52f17574883d306c7e174c577669c8db7e68d6a6), a native Hoffman coclique C and a pair I={p,q} in C. Orient every participating genuine 018 positive on I. For distinct sources their products are 2,3,4,7; a 7 gives a genuine 022 difference. The C trace of each source balances t positives and t negatives, t=2 or 3. There is no genuine 016,020,024,026 or 226, but 228 is allowed. We do not set the raw neutral 026 shell to zero.

**Conclusions.** Every eight participants through the same one of the two common neighbors of I contain a product-seven pair; seven without such a pair need exactly four double-cap participants. Every ten on I with no seven have cap populations (4,4,2) or (3,3,4) up to cap exchange. They require a genuine 228 or 230 quartet receipt with C sum −8. In the first type there are two different such receipts.

For eleven, [at least one seven was already known](https://github.com/mxym/math/commit/52f17574883d306c7e174c577669c8db7e68d6a6). If there is exactly one seven, the **only remaining cap populations are (4,4,3)**, and that marked pair is between two of the three double-cap participants. Its two single-cap quartets give different actual 228/230 receipts. **At least one of these is a genuine 230 with no positive and exactly eight negatives in C.** That particular quartet also gives the genuine neutral 036 obtained by adding 1_C: it has fourteen positive and no negative sites in C. The reductions do not claim the final population exists or the whole pencil is impossible. Different pencils can reuse a field subject to the inverse limits below.

## Actual sites at the two caps

Call the two common neighbors a,b. They are nonadjacent, as otherwise the edge ab has both p,q as common neighbors. Write A,B for counts using respectively a alone or b alone as negative, D for the count using both, m=A+B+D. On the independent nine-shores of a true 018 each support vertex has four neighbors on its opposite shore. At p,q this implies at least one cap is used: their combined eight negative-neighbor incidences lie on at most 9−t≤7 exterior negatives. A single-cap source thus has t=2, all seven exterior negatives seeing I, and all seven exterior positives blind to I. For t=3 the three positive C marks have twelve neighbor incidences on six exterior negatives. No vertex sees all three: the complementary pairs of the three four-neighborhoods in those six negatives must be disjoint, since two of the four-neighborhoods intersect in at most two. Hence each sees exactly two. In particular a used cap sees p,q but no third C-positive source mark, even for t=3. For a double-cap source of type 2, one of its exterior negatives is blind to I; it cannot neighbor either cap. These assertions also follow from the [complete two-pin type split](https://github.com/mxym/math/commit/e0dc393c4998c0017fd2c9e2e18f5cdfc4dc7349).

Each exterior vertex has four C neighbors. At a cap there are besides p,q two extra C-neighbors. Its two additional neighbors seeing I are its mates on the p and q edges, since each edge belongs to exactly one triangle; both are exterior and each sees just one of p,q. This leaves eight exterior neighbors blind to I. The two caps have disjoint additional neighbor sets. Among exterior noncaps, each of the two exclusive I-wings has twelve sites, and the blind set has 51. After singling out in each wing its two cap-mates there are ten ordinary sites per wing. After the two four-point C blocks there remain sixteen ordinary C sites outside I; after the two eight-point far cap neighborhoods there remain 35 ordinary blind exterior sites.

Consider an A source. At its occupied cap a it has exactly two additional positive neighbors among the eight far leaves; none of its negatives neighbor a. At b it has value zero, so its numbers of positive and negative neighbors there agree. Negatives there can only be in the four slots (two mates and two extra C-neighbors). In addition to p,q there are ε positive neighbors there among the eight far leaves, with 0≤ε≤1: every zero site of a true 018 has height at most three, from its four-regular independent-shore support and the all-rank [height theorem](https://github.com/mxym/math/commit/459eba379d8986fe7e0fccf90afba0e0f6a32641). Thus this source uses 2+ε of the four slots at b. Define (u,v,r,e) for the A group by total occupancies of the p-mate, the q-mate, the two extra C situations combined, and the total ε. Then 0≤u,v≤A, 0≤r≤2A and 0≤e=u+v+r−2A≤A. Use capitals (U,V,R,E) for the same data of group B at a. Double-cap sources contribute zero on all eight of these singled-out slots. In particular they do not have a private positive C mark in either cap block.

## Exact integer mass

Let φ(s,n)=min Σx_i² for n integers of sum s. If s=nh+r, 0≤r<n, then φ=nh²+(2h+1)r, valid also for a negative s. Put S equal to the sum of the m sources. For fixed slot totals its squared norm is at least
~~~
2m²+(A+D)²+(B+D)²
+u²+v²+φ(r,2)+U²+V²+φ(R,2)
+φ(3m−D−u−U,10)+φ(3m−D−v−V,10)
+φ(2m−r−R,16)
+φ(2(A+D)+E,8)+φ(2(B+D)+e,8)
+φ(5m−3D−e−E,35).
~~~
For example the two-wing signed totals before subtracting special slots are each −(3m−D). Balance on C gives ordinary C total −2m+r+R even in the presence of type-3 sources. The 51 blind positions have total 7m−D: each single-cap field contributes 7, each double-cap field 6 (type 2 contributes 7 positive and 1 negative, type 3 contributes 6 positive and 0 negative). No negative occurs on either eight-point cap neighborhood. Subtracting both positive cap-neighborhood totals leaves the last displayed total. All groups of sites used here are disjoint; relaxing the subdivision of the two extra C slots using φ is safe.

On the other hand S²=14m+4m²+6e7−2e3−4e2. The verifier minimizes the preceding explicit bound by finite integer loops. For a set all using one cap, its minimum for each D=0,...,m is:
~~~
m5: 178 168 160 158 158 168
m7: 328 314 302 296 292 298 306 320
m8: 426 402 386 376 372 374 382 392 408
m9: 542 514 492 472 462 464 468 478 494 516
~~~
This proves the seven/eight assertions and every nine on one cap need at least two sevens. Five using only the same cap already need two. With no seven on ten, A,B≤4, both cap totals are ≤7, and a cap total seven forces D=4. This leaves (4,4,2) or (3,3,4). With just one seven on eleven, A,B≤4 and both cap totals are ≤8, so up to order only (3,3,5),(3,4,4),(4,4,3) remain. Their whole-pencil lower bounds are 646,644,642, while S²≤644. Thus the first is impossible and the second requires e2=e3=0.

In (3,4,4) take the eight sources S₈ consisting of B and D. Their one-cap lower bound is 372>368, so they contain the one seven and S₈²=374. The field
~~~
S₈−3(d_p+d_q)+d_b+2·1_C−1
~~~
is integral neutral of squared norm 24, impossible: a height of magnitude at least two would correct by a station to a charge-one field of cost ≤19, while a unit field would be a forbidden genuine 024. In (4,4,3) each of A+D and B+D has size seven and D=3, so each contains a seven. The unique seven is necessarily inside D. The earlier eleven mass also gives e2=0 and e3≤1.

## Reversible actual quartet receipts

Let a be occupied and b omitted by four single-cap participants with no pair at seven. Their pair products are 3 or 4 because their supports have no opposition: all C positives are exactly I, all exterior positives are blind to I and all exterior negatives see I. Define
~~~
K = S₄ − 2(d_p+d_q) − d_b + 1_C −1.
~~~
It has charge two, C sum −8, and cost 30−2e3 (e3 now counted inside the four). Its values at p,q,a are −1, at b zero, and at the p- and q-edge mates in the neighborhood of a are both +1. Indeed the four sources are zero on the latter two sites since both a and the site are adjacent and a is negative, and a positive source site cannot see p or q. Charge-two costs below 22, 24 and 26 are absent (24 is the universal empty shell, 26 would be unit by station correction and genuine 226 is absent); minimum 22 is nonpositive. Consequently e3 is 0 or 1 and K is genuine 230 or 228. For purity at either cost, a positive double would correct to charge one below 21, a negative double to charge three of cost ≤33 but with a positive pivot, impossible at its mass minimum.

For fixed K choose its unordered pair of indicated (exterior, nonadjacent) positives and one of at most two common neighbors a. The mates in its matched neighborhood determine p,q, hence determine the second cap b. Now K recovers S₄. Two different quartet representations must have a common line: if not their common sum has norm squared at most 16·7=112 but it is at least 118. Each shared line is identically oriented on I. Cancel it: three remaining fields still have norm squared at least 3·18+6·3>9·7, and two at least 2·18+2·3>4·7. Thus the entire quartet is unique. Each true 230 or 228 receives at most twelve or six single-cap quartet marks respectively, across the fixed C. This is not a cap on all decompositions into arbitrary 018s. For two four-element single-cap groups at the same I, their K are distinct: at a their values are −1 and zero.

In the ten-source (3,3,4) population, each seven-source cap group has cost ≥292, whereas its baseline all-fours cost is 294. The four double-cap participants therefore have no 2 and at most one 3. For this quartet
~~~
K' = d_p+d_q−d_a−d_b−1_C−S₄
~~~
is another genuine charge-two field of cost 30−2e3, C sum −8, zero at p,q and negative at both a,b. Given K', choosing its unordered pair of exterior negatives a,b recovers their common neighbors p,q and then the entire quartet by the same sum argument. There are at most 18 exterior negatives for 230 and 17 for 228, hence at most 153 and 136 such marks per actual field. The single-cap and double-cap inventories need not be disjoint.

Finally in the eleven (4,4,3) sparse population at least one of the two different K has cost 30. In fact at least one such 230 has **no C positive**. Recall T=S−4D_I+3·1_C−2·1 of charge four/cost 46−2e3. A positive C site of K must be an extra C-neighbor of its group's omitted cap b and be untouched by that group. No other source can be nonzero there (other single-cap sources are negative at b, as are double-cap sources, and a private type-3 positive cannot see b). Thus S vanishes there and T has +1 there. The two cap extra pairs are disjoint. If e3=1 then T is wholly nonpositive, so both K have no C-positive site. If e3=0 then both K are 230s while T can have at most one positive site by mass defect two. This proves the claim. Adding 1_C to the zero-C-positive 230 now has norm 30+22−16=36 and is unit, with fourteen positives and no negatives on C.

Run `python3 -IB verify.py`. No floating-point calculation or optimization solver is needed.
