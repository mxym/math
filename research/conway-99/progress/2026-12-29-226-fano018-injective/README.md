# A genuine unoriented 018 pays at most one common-positive Fano difference of two 226s

Zhang, Yongxian

Suppose that a hypothetical SRG(99,14,1,2) has no genuine 026 (no modular-rank assumption). Let P7 count **unordered pairs** of distinct genuine 226 fields sharing a positive vertex whose difference has squared norm 14, and N count actual **unoriented** 018 axes. Then **P7≤N**, regardless of the number of Fano lines. Combined with the [common-positive matching prices](https://github.com/mxym/math/commit/3759e857e44884a5008ba2ae9b4c0e1e598d7b31), the L+226 low-N regime needs at least **527** disjoint non-Fano pairs at half-distance ≤16 when N≤500, or **335** when N≤550. These are lower bounds on genuine other near pairs, not a contradiction by themselves.

**The marked 018.** For a Fano difference of two 226s with a common positive, the [actual Hoffman-to-018 inverse](https://github.com/mxym/math/commit/3759e857e44884a5008ba2ae9b4c0e1e598d7b31) gives an oriented 018 U with exactly one positive in each seven-shore of the Fano, **six** positives in its 15-point blind set D, and one remaining positive p in its 70 bright sites. Every one of its nine negatives is bright. Explicitly the mothers are U minus the indicator of either 22-point Hoffman endpoint I = D union one of the two seven-shores. They are recovered unordered from U and the Fano line. To see the six rather than merely a lower bound, the 226s differ at positive sites x,y, one per Fano shore, have p as common positive, and share 18 negatives R. A bright exterior site sees one of each seven-shore; a blind site sees neither. Summing a mother's equation over one seven-shore gives |R intersect bright|=8+[p bright]. The Hoffman translate is U=1_p+1_x+1_y+1_D−1_R and has norm 18. A double at p would be impossible in norm 18 by its station translate, so p is bright, |R intersect D|=9, exactly six D sites are positive, and all nine private negative coordinates of U are bright. The earlier [fixed full positive shore theorem](https://github.com/mxym/math/commit/e3967acf397abde42eb85f1161c44bf72d200dd2) excludes identical positive pairs in this Fano case.

**At most one per sign.** In the [physical Fano contact table without 026](../2026-12-21-fano-endpoint-injections/no026-fano-small.md), also using the [all-rank exclusion of orthogonal Fanos](../2026-12-24-no-orthogonal-fano/), two distinct Fano lines are light or heavy. Light lines have support intersection 2, blind/support intersection 2 both ways and blind/blind intersection 2; heavy lines have respective counts 4,0,0. Thus two different blind sets cannot each hold six of the same nine signed positive points (their intersection would have size at least three). A single Fano already inverts the pair uniquely as above. In particular even if there is only one actual Fano, there is no alternative scalar multiple paying a second mother pair at this sign.

**No payment with both signs.** If U and −U pay via F,G, the lines are distinct since U's negatives are all F-bright whereas a reverse payment would require six blind. In particular U's positives are all G-bright, a constraint on *all nine sites*, not just on the six F-blind ones.

For any Hoffman endpoints I of F and J of G, V=U−1_I+1_J is a neutral field. It is unit: none of U's positives lies in J and none of its negatives in I; the endpoint terms cancel on their overlap. Since the endpoint sums on U are +7 on I and −7 on J,
~~~
||V||² = 18 +44−2|I intersect J| −28 = 34−2|I intersect J|.
~~~
In the light case [the signed cell counts](../2026-12-20-norm14-support-and-zero-set.md) are one aligned support point for each sign and zero opposed, after orienting the Fanos. Each blind set contains one point of each other's seven-shores. Thus the four endpoint intersection sizes are 2 (common blind) +1+1 (the two support/blind cells) +(one or zero aligned support point), namely 5,4,4,5. An off-diagonal endpoint choice gives a genuine 026, forbidden. This does not assume genuine 024 is absent.

**The heavy case, even without palette restrictions.** Write F/G roles as +,−,D,O for the two supporting seven-shores, 15 blind, 70 bright. Orient so the four common square sites are two ++ and two −−. Each support and blind set entirely misses the other's blind set; all sites of both D sets are opposite-bright. Thus the two nonbright intersections are precisely ++ and −−, while each private supported sign leaves five. Color further by U. The complete nonzero population is:
~~~
F,G     U+  U−  U0
+,+      0   0   2
−,−      0   0   2
+,O      1   0   4
−,O      1   0   4
D,O      6   0   9
O,+      0   1   4
O,−      0   1   4
O,D      0   6   9
O,O      1   1  43
~~~
These are **17 actual classes**; no vertex orbit, graph symmetry, arrangement of the free vertices, or joint realization is assumed. The one-Fano neighbor counts into (+,−,D,O) are (0,4,0,10), (4,0,0,10), (0,0,0,14), (1,1,3,9), respectively (the Fano support and Hoffman layer identities cited above). In addition a true 018 has independent shores [at all ranks](../2026-12-25-all-rank-018-slot-and-support/); its neighbor signed sum is −4U(x). For each of the 17 vertex classes the verifier assigns a nonnegative integer neighbor count to each population class, at most its population less the vertex itself when applicable, subject to the two four-way margins, the 018 signed equation, and no same-sign U edge. These are all necessary. Over all vertex classes there are 550 candidate local rows.

An actual graph supplies one row per vertex. For each vertex class i with population n_i let d_i(v) be its row count at v. In addition to the 17 population equalities and the 136 edge handshakes for i<j, use the 153 codegree equalities for i≤j:
~~~
sum_v [d_i(v)(d_j(v)−[i=j]) + [v belongs to i] d_j(v)]
    = 2 n_i (n_j−[i=j]).
~~~
The edge term restores the one-unit discount for adjacent pairs; for i=j the convention counts ordered distinct endpoints. The 306 integers in price.json weight these equalities, in the order in verify.py. On every one of the 550 complete physical columns the result is nonnegative, while on the required margins it is **−28**. This excludes the full heavy case, not just a model with prescribed internal graphs. Run python3 -IB verify.py (standard library only). Hence the map to unoriented 018 axes is injective as claimed.
