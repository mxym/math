# Four two-cap 226s on a square require a short three-fold far overlap on L+226

Zhang, Yongxian

Work in an SRG(99,14,1,2). On the L+226 palette (018,020,125,127,226,337), any physical square carrying two genuine c=2 fields on each diagonal must have a pair at half-squared distance eleven on at least one diagonal. Moreover, for a c=2 pair at eleven **in any rank or palette**, its two ten-sets of far negatives have exactly three points in common, and their two sets of eight selected tips have exactly four points in common. No exclusion of four fields in the case with such an eleven is asserted.

Write Q for the number of four-occupied squares. With the [two-per-diagonal cap](https://github.com/mxym/math/commit/b9af7fa5126b4bbcf41abf30900354aba349494a) this implies
~~~
n2 ≤ 3·2079 + Q,       Q ≤ P11,       P11 ≤ 6 L22,ind   on L+226.
~~~
Here P11 counts all shortest unordered 226 pairs sharing their complete positive pair, a superset of the specialized two-cap pairs in the theorem. Each such pair belongs to a unique square determined by its positive pair and the two caps, so selecting one on every four-occupied square is injective. The [six bound](https://github.com/mxym/math/commit/1be08ee0974dc69427f60c066426701fde5429c6) uses D016=0 and the no-026 Fano bound F≤10 on L+226; it is per unoriented genuine 022 axis and counts actual source pairs, not squares. The factor six and the four-occupied-square conclusion are not stated for unrestricted palettes. There are 4158 nonedges, each defining a square, and each square has two diagonals, hence 2079 squares. No original-221 contradiction is claimed from these inequalities by themselves.

## The all-rank shortest pair

The notation is from the [far-reservoir theorem](https://github.com/mxym/math/commit/b9af7fa5126b4bbcf41abf30900354aba349494a). A c=2 mother has positives P={p,q}, opposite negative caps H, four negative leaves L, four selected tips in each root's V, and a ten-set X of negative T-sites. T contains at most 19 sites. Consider the two such mothers at P, with ten-sets X_1,X_2, r=|X_1∩X_2|, and d common selected tips (both positive-root zones together). The half-distance is s=18−r−d. The [long-pair transfer](https://github.com/mxym/math/commit/7a142fcea79038df849172e90a43af0b396f640a) proves s≤17, r=1 at s≥15 and r≤2 at s=14. If a c=2 exists on the opposite diagonal, s=17 would force a true 121 and is unavailable on L+226. The [same-positive spectrum](https://github.com/mxym/math/commit/42274052bbb80da291431cab142e1a459056cbeb) excludes other radii below 17 except 11,14,15,16 on that palette.

If s=11 the unit difference is an independent-shore 022 in every rank and palette, and each support vertex has exactly four opposite-shore neighbors. In a given mother its eight selected tips induce four disjoint edges. Each of those edges meets the common selected tips, since two private tips in one shore cannot be adjacent. Hence d≥4 and r=7−d≤3. In each private shore of the 022 let k=8−d=1+r be its number of tips and v=10−r its number of far negatives. If h is the number of edges between the two private tip sets, then the edge number between the two private far sets is precisely 44−8k+h=36−8r+h: subtract the two tip degree sums from the total 44 and restore their common edges. On the other hand it is at most 2v+3. Indeed each private far of the second field lies in W outside X_1 and its neighbors in X_1 lie among the first private fars (it avoids the common ones). By the [ten-isolate excess theorem](https://github.com/mxym/math/commit/58f268b89581e256f2eae2c6da5a4bce1783b650), the sum of (j−1)(j−2)/2 over W outside X_1 is at most three, where j is degree into X_1. Each point with j>2 pays at least j−2. At r=1,2 respectively the lower bound 28,20 exceeds 21,19. This proves r=3,d=4, every one of the four matching edges joining a private and a common tip. Each common tip has one private neighbor from each mother; those private neighbors are distinct.

## The two opposite multiplicity vectors

Assume four mothers exist and neither same-diagonal pair has s=11. Call them b_1,b_2 at P and d_1,d_2 at H. Label their far sets X_1,X_2 and Y_1,Y_2, and put r_A=|X_1∩X_2|, r_B=|Y_1∩Y_2| with d_A,d_B their respective shared tip counts. Each s_A,s_B∈{14,15,16}; r=1 or (only if s=14) r=2. The tip numbers are d=17−s∈{1,2,3} for r=1, and d=2 for r=2.

Put U=b_1+b_2−d_1−d_2−D_P+D_H, with D_P the sum of the two station fields (and similarly D_H). It is neutral, −1 on P, +1 on H, zero on L. In the two P-tip zones U equals one minus the number of b mothers selecting the tip; in the two H-tip zones it equals the number of d mothers selecting the tip minus one. On T it is the Y multiplicity minus the X multiplicity, zero on all other W sites. In particular its norm outside T is exactly 12+2d_A+2d_B. On both signed shores it has a same-sign physical edge (the respective square root joined to a shared tip); both d's are positive.

Each two-set union covers 20−r sites of T. On T its multiplicity vector equals one except for r doubles and at most r−1 holes. If U|T has no double, its squared norm there equals the number of its nonzero coordinates. For two r=1 sides it is at most two, for r=1,2 at most four, and for r=2,2 at most six, counting the exceptions on both sides. Thus in all three cases U would be signed unit with norm one of 16,18,20,22,24,26. This is impossible on L+226: 016,024,026 are absent, 018 has independent shores, and an internal edge of a genuine 020 or 022 forces respectively a genuine 228 or 230, both absent. For the last fact, for a positive edge ij the translation D_edge−U has charge two and norm n+36−28=n+8, hence is unit at n+8≤30 by the [charge-two unit lemma](https://github.com/mxym/math/commit/659ffdf4b32261ba1a2baa1a83e78409fcca55f2).

## A double forces a reciprocal edge of holes

A double on T is a site t selected by both mothers on one side and neither on the other. Interchange sides if needed, so t is selected by both b's but is not selected by either d. For the Y pair to miss t requires r_B=2 and |T|=19. The site t is the unique Y-hole o_B and d_B=2. Being in the two X sets it sees no site in their union. In either d field it is a far zero with four required negative neighbors, each in that field's Y or among its eight selected tips in V_h,V_z: t sees no square or leaves. It has just four H-tip contacts in total, and among them at most two can be negative in both d fields. The two fields together can therefore obtain at most 4+2=6 of the eight required incidences from tips. The remaining at least two must come from Y memberships of T-neighbors outside the X union. If r_A=1 there is no such available site; if r_A=2 the unique available site is the X-hole o_A. Hence r_A=r_B=2, both distances are 14, the holes o_A,o_B are adjacent, and o_A belongs to both Y fields. Each common double site of either side has no T neighbor except possibly its own hole on that side. In particular the two holes make an isolated edge in T. The two remaining repeated sites are a∈X_1∩X_2 apart from o_B, and b∈Y_1∩Y_2 apart from o_A. They are permitted to be equal.

## Both final cases are impossible

If a=b, put S=b_1+b_2+d_1+d_2. Then J=1+D_L+d_a+S has charge −9+4+1+8=4. Each of the four cross inner products is exactly |X_i∩Y_j| (−4 from corners and +4 from leaves cancel), and their sum is 20: the two exchanged holes contribute zero, the common site a contributes four, and 16 other T sites contribute one each. The same-side products are 26−14=12. Thus the Gram in (1,D_L,d_a,S) is
~~~
 99  −44 −11 −88
−44  116   8 −48
−11    8  23 −12
−88  −48 −12 192
~~~
using the independence of L and a blind to L. Its sum is 40; a charge-four field has squared norm at least 44 by absolute mass. This contradiction does not use any excluded-shell assumption.

If a≠b then a is selected in just one Y field. Choose the other, d. It misses o_B, selects o_A, and misses a. Use the actual marked 448 of the [s=14,r=2 translation](https://github.com/mxym/math/commit/7a142fcea79038df849172e90a43af0b396f640a):
~~~
K = b_1+b_2−D_P+d_(o_B)+d_a,     charge four, norm 48.
~~~
For the ten far negatives of d, o_A is the X-hole and the other nine have X multiplicity exactly one (o_B,a have both been avoided). Thus (b_1+b_2)·d=9. Its two P sites are negative giving −D_P·d=6; both o_B,a are zero sites giving d_(o_B)·d=d_a·d=4. Therefore K·d=23 and K−d has charge two and norm 48+26−46=28. It is necessarily a genuine 228, absent on L+226. This completes all doubles, including both orders of the reciprocal hole. The marked edge-reflection consequence at norm 23/25 is not needed for this proof.

Run python3 -IB verify.py for the complete small multiplicity/overlap arithmetic and both final exact prices.
