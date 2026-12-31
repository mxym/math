# True 121 root-edge contacts inject globally into 337 fields at native Hoffman labels

Zhang, Yongxian

In a hypothetical rank-38 SRG(99,14,1,2), select any family of j original-native Hoffman 22-sets, and let m_v count its members at vertex v. No marker assumptions are imposed. Write l_e∈{0,1,2} for the number of actual centered genuine 121 reflection lines on edge e=pq, g=2 sum_e l_e for the number of positive-charge genuine 121 fields, and B for the number of positive-charge genuine 337 fields. Then
~~~text
sum_{e=pq} l_e(m_p+m_q)
    = #{true 337 fields with trace −19 on at least one selected native set} ≤ B.
~~~
In particular if B=0 the union of all native 22-sets avoids **every endpoint of every true 121 positive edge**, even a singly marked edge. The fixed-C translation of high 121s to trace −19 was already given in [the earlier trace theorem](https://github.com/mxym/math/commit/80299fe07cff696149b2626497fc56052f7fa28e). The points here are the full edge test on *all* palettes, uniqueness across all native labels for a fixed target, and the resulting global incidence, rather than just fixed-anchor counts.

**The actual two-field reflection.** Use the convention that charge a has mass −11a and satisfies (A+4I)Y=−2a·1. Put d_v=(3I−A)e_v. A [genuine 121](../2026-12-21-all-rank-two-direction-cap/) has five positives with one edge pq, sixteen negatives forming an independent set, and a reflected partner Y′=d_p+d_q−Y of the same type on that edge. A native label with indicator c has c·Y≡3 modulo seven: c·d_v=7c(v)−4 and integral neutral fields pair to zero modulo seven. Also c·Y≤4 since C cannot contain both ends of the positive edge.

If c·Y=3, then W=Y−c has mass −33 and squared norm 37. A negative double at v would give W+d_v of mass −44 and cost 37+23+2(−14+6)=44, but its coordinate at v is +1, impossible. No positive double was introduced. Thus W is a genuine signed-unit 337; C contains precisely three positives of Y and none of its negatives. The two remaining positives of Y, which are W's positive sites, are nonadjacent. Indeed at any putative positive edge uv of a true 337, subtracting d_u+d_v gives a charge-one field of square 37+36−2(13+13)=21 with a negative edge uv, impossible for a genuine 121. Here and below all charge-one fields of cost 21 are signed-unit: a positive double shifts to neutral square 12 below the nonzero floor 14; a negative double shifts to charge two of square 20 below mass 22. Larger entries are ruled out by the same shift bounds. Thus at trace three C must meet pq.

The two reflected traces sum to 7(c(p)+c(q))−8. When C misses pq both are at most two; both are 3 modulo 7, so both are −4. When C meets pq exactly one trace is 3 and the other −4, by their sum −1 and upper bound four. This proves an exact high-field count of **one per selected label meeting the edge, per centered line on that edge**.

**Global inverse uniqueness.** At trace three the 337 W has 19 of its 35 negatives in C and three of its zero sites in C. Conversely if c·W=−19 then W+c is a genuine 121 by its charge-one cost 21; the two fields determine one another for this fixed label. Suppose two distinct selected labels C,D own the same W. Their 19-sets among 35 negatives overlap in at least three stations, so their actual intersection is eight (original-native intersections are one or eight at rank 38). Consider X=−W−c−d with d the indicator of D. Its mass is −11 and its square is 37+44−76+2|C∩D|=21, hence X is a genuine 121. But each positive of X must be a negative of W outside C∪D, hence a negative of Y=W+c. This makes the entire positive shore of X independent, whereas its positive edge is compulsory. This excludes two owners. In fact the same argument has a rank-free incidence version: any two distinct, not necessarily native, actual label owners of one W in this trace must meet in at least nine sites. At smaller intersections k<8 the same X has charge one and square 5+2k<21, and k=8 was excluded without a rank assumption.

**Complement budgets.** For any selected subfamily with union U write h_0 for the number of physical edges on the complement. A centered line whose edge meets U has been charged at least once; its multiplicity is at most two on every edge by the cited unconditional theorem. Consequently g/2≤B+2h_0. There are 385 complement edges for one label. For two labels meeting in k sites there are 165+10k≤245: the union contains 4(22−k) edges, and for any U the complement has 693−14|U|+edges(U).

For three labels let s be the sum of the three pair intersection sizes and z their triple intersection size. The union has 66−s+z sites. Every edge in the union joins disjoint membership masks of sizes 1,1 or 1,2. There are exactly 4(s−3z) of the latter, since each double site sees four in the one label it misses, all singleton sites. Summing the three two-label internal-edge counts gives 4(66−s), counting every 1,1 edge once and every 1,2 edge twice. Thus
~~~text
h_0 = 33+6s−2z ≤171.
~~~
For s=24 use the [rank-free all-eight triple theorem](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md), z≥3; if any pair meets in one then s≤17. Finally, average the actual charge inequality over all subfamilies of size r=1,2,3 among j: a true (line,label) incidence appears in exactly binom(j−1,r−1) such subfamilies. With H_1=385,H_2=245,H_3=171 this yields, for every j≥r,
~~~text
                      j(g−4H_r) ≤ 2rB.
~~~
In particular B=0 implies g≤1540/980/684 as soon as j≥1/2/3 respectively. If genuine 024 is absent a double edge is impossible (it would have genuine 024 companions), and the same argument replaces 4H_r by 2H_r. None of these are whole-graph exclusions.

Run `python3 -IB verify.py` to check the exact short-field arithmetic, possible reflected traces and all complement-intersection values. No numerical search is involved.
