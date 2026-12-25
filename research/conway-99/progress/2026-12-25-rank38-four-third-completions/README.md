# A pair of genuine 022s has at most four cross-support signing-triangle completions

Zhang, Yongxian.

Work on the rank-38 **last seven-color palette**, with the additional physical native correction: at most one nonstation native 123 and no positive edge in it. See the [joint native correction and price certificate](https://github.com/mxym/math/commit/b0a7f2b92ee24f0840d5cd2fcc61dc675b88387a); the precise input assumption is that all nonunit native neutral square-28 lines are, up to sign, d_x-b for positive sites x of one actual native unit123 b, and its positives are independent. If there is no such b, there are no such lines. Here native means zero residue in the original rank-38 six-space. We do not use an independent-sample or random-sign assumption.

Fix two actual, commonly oriented, same-residue 022 fields f,g occurring as two edges f_12,f_13 of a signing triangle on an exchange-25 support having at least four different positive pairs. There are **at most four choices of the third actual 022 field across all such unsigned supports combined**. Each third one identifies the signing triple and its physical support. The other positive pairs are not charged as new copies. This is a cross-support bound on a *pair* of 022s, not a bound per single 022, and does not handle two-signing supports having no triple.

Write s_U for the number of neutral sign-lines on U and E for the number of unordered actual oriented-up-to-simultaneous-negation pairs f,g used in any such true triangle. Then
```
    3 sum_{U with >=4 positive pairs} binom(s_U,3) <= 4 E .
```
The left counts each triple through its three actual pairs, and each true triple of lines determines its unique U. In particular one cannot claim a contradiction merely by substituting the total number of individual 022 lines for E.

## The common and private coordinates

The [four-midpoint theorem](https://github.com/mxym/math/commit/1f3ed6a8b1e21216b0a1e7858724f8488959e4f1) establishes that the signings on any such U can all be oriented to the same finite norm-one vector, with real products -6. Their half-sums f_ij=(w_i+w_j)/2 are the 022s. Thus f,g have real product 8 and agree in sign on their common eight sites, with no opposite-sign overlap. Write c for their common signed part, f=c+u and g=c+v. The private arms u,v have size 14 each and are disjoint, so only 63 of the 99 sites are outside their 36-site union.

For any third h_i=f_23, its values on the union of f,g are prescribed by the three sign bits at each site: it agrees with c on its eight sites and vanishes on both private arms. Let h_i=c+v_i, where v_i is signed-unit of squared norm 14 on those remaining 63 sites. All h_i have the same oriented residue as f and g even if they come from different supports. Conversely w_1=f+g-h_i and cyclic permutations recover the three sign-lines. The native difference h_i-h_j=v_i-v_j is nonzero, with square a positive multiple of 14 and at least 28 (original native neutral floor). Therefore v_i·v_j can only be 0,-7,-14. The last is impossible: v_j=-v_i would make c=(h_i+h_j)/2 a nonzero integral neutral field of norm eight, below the global neutral minimum fourteen.

## A positive projection shared by all the private arms

Let M=(3I-A+J/9)/7 denote orthogonal projection onto the -4 eigenspace. If a is the number of positive sites of c, its coordinate sum is 2a-8. Let L and X count its like- and unlike-sign internal edges. Then
```
  w=||(I-M)c||² = [32+2L-2X-(2a-8)²/9]/7.
```
One has w>=8/7. To see this suppose by global sign reversal a<=4. For a=0,1,2,3,4 the upper bounds on X are 0,7,8,10,12. At a=2 the two positive sites have at most two common neighbors. At a=3 or 4, the sum of binomial(degree,2) on the other shore cannot exceed twice the number of positive pairs. Distributing respectively 11 edges over five vertices costs at least 7>6; 13 over four costs at least 15>12. At 4+4, attaining 12 edges forces degree three on both shores by the same balanced-count equality. The bound w<=56/43 in particular requires the 4+4 case with X=12 and L=0: otherwise the displayed bound at 4+4 is at least 10/7, and the smaller positive shores give still larger lower bounds. That exceptional common core is exactly a bipartite cube K4,4 minus a matching, with no internal same-sign edges.

Let c0=c-(4/15)(f+g). Its norm squared is 56/15 since c·(f+g)=16 and (f+g)²=60. Each v_i is orthogonal to c and f+g. For any mean y of the v_i with coefficients summing to one, (I-M)y=-(I-M)c since every c+v_i is neutral. Thus y·c0=0 and (My)·(Mc0)=w. Cauchy gives
```
  ||y||² >= w + w²/(56/15-w) >= 28/17 .
```
Here w<56/15 is forced by the nonzero product and the exact norm of Mc0. In particular ||y||²<=2 forces w<=56/43.

## Five completions are impossible

Assume five different v_i. Call a pair with product -7 a negative edge. If there are two disjoint negative edges, assign weights 2 at their four endpoints and 1 at the fifth vertex, divided by 9. The resulting mean has squared norm at most 126/81. If the two edges share a vertex, assign weights 3 at their common vertex, 2 at the two other endpoints, and 1 at both remaining sites, divided by 9. Its square is at most 98/81. Extra negative products only decrease either bound. Both violate 28/17.

If there is no negative edge, all v_i are pairwise orthogonal. Overlapping private supports of v_i,v_j must have equally many agreements and disagreements. Thus their difference is a **nonunit native 028**. Here is the sole use of the special seven-color native correction: orient every nonunit line as d_x-b for a positive site x of the single allowed native 123. Since those sites are independent, each line has just one double at x. Two different such representatives have product 7, since d_x·d_y=2, d_x·b=d_y·b=9, b²=23. All pair differences v_i-v_j in this orthogonal family identify different lines (the v_i are independent); two different lines so obtained have absolute product either 0 or 14, never 7. Hence only one pair of private supports can overlap at all. Its intersection has size exactly two by the single-double property. Five private 14-sets would consequently require at least 70-2=68 sites, but only 63 exist.

Finally suppose exactly one negative edge. Give its two endpoints weight 2 and the other three weight 1, divided by 7. The mean y has square exactly (14·11-14·4)/49=2, so the common core c must be the 4+4 cube found above. Any exterior site sees at most one corner of each sign: each same-sign pair already has two common neighbors in the cube. Exactly 20 exterior sites see one corner of each sign: the twelve adjacent opposite pairs have their unique common neighbor outside, the four missing opposite pairs have both their common neighbors outside, and an exterior site cannot be counted twice. There are 8·11=88 external incidences with cube corners. Consequently exactly 48 sites see just one corner. Ac equals +1 or -1 there and zero at the other exterior sites.

For *each* private arm p=u,v,v_i one has p·Ac=-8: c+p is neutral, p is disjoint from c, and c·(A+4I)c=32-24=8. In particular the first two disjoint private arms u,v use at least eight of the 48 singleton-neighbor sites apiece. At most 32 such sites remain. The mean y is supported only in those remaining 63 private slots, and y·Ac=-8. Cauchy on that restricted domain forces exactly 32 singleton-neighbor sites and equality, because ||y||²=2. Thus y equals -Ac/4 on those sites, with nonzero entries +/-1/4. This is impossible: by its explicitly chosen weights y is integral divided by seven. This excludes five and proves the bound.

Run `python3 -B verify.py` for exact finite arithmetic and corner-capacity checks. The global native correction is an input specifically of the last-seven result (or an explicit extra assumption); the no-negative-edge argument is not being claimed on arbitrary rank 38.
