# A repeated exterior role has difference 022 and pays a genuine 234

Zhang, Yongxian

Let C be a Hoffman 22-coclique in a hypothetical SRG(99,14,1,2). A high crossing 121 has its unique positive edge pq with p in C, q outside; two additional C positives and an exterior isolated positive z. Its C-restriction is the indicator of the three-set T. Select at most one high at each actual crossing edge. Assume genuine 016,020,024,026 are absent. No rank assumption is needed in the doubleton statement. In the applicable J=1 layer the C is native; only the *exhaustive list of possible 337 traces* below needs nativity.

For an ordered exterior pair (q,z), the [fixed exterior roles theorem](../2026-12-30-high-121-fixed-exterior-primary-isolate/README.md) gives at most two selected highs. If there are two, then **their product is exactly 10** (not 7), their difference is a genuine 022, and together they give a genuine 234 field with precisely two positive C sites and trace −8. Each such 234 pays at most two doubletons across this entire selected family and fixed C, not two per exterior vertex. This alone does not bound the load at one z when q varies.

Let the distinct primaries in C be p1,p2, write Y1,Y2 for the two highs, and j=Y1·Y2. By the linked paper their traces are disjoint, their difference is signed-unit, and j is 7 or 10. For exterior v let B_v be its four C-neighbors. B_q and B_z are disjoint: the two common neighbors of q,z are negative in either field, hence exterior. Among the six C trace sites, only p1,p2 meet B_q and none meet B_z; this follows from the unique positive edge. Define

    K=d_p1+d_p2+d_q+d_z−Y1−Y2,     d_x=3e_x−A_x.

The four sites induce just qp1,qp2. For D their station sum, D²=88, D·(Y1+Y2)=58, and K has charge two and norm 14+2j. On C its values +1 occur at p1,p2 and its ten −1 sites are the other two B_q, the four B_z, and the four additional trace sites. Thus s=K(C)=−8, c²=12. In the [exterior projection identity](../2026-12-30-hoffman-exterior-star-atlas/README.md), alpha=(6−s)/7=2. Its integral neutral residual has squared norm

    9(K²−8)−21(12−4) = 12 if j=7, 66 if j=10.

A nonzero integral neutral field has squared norm at least 14. Thus j=7 is impossible without any condition on genuine 228.

For j=10 it remains to prove that norm 34 really gives a signed-unit field; one cannot use purity of the whole raw 234 shell. We use the following auxiliary fact. **A genuine 337 having C-sum −12 has no positive in C** when genuine 024,026 are absent. It has two nonadjacent positive sites and 35 negatives; the absence of a positive edge follows also from subtracting both station columns at a putative positive edge: the result has charge one and norm 37+36−2(13+13)=21, but its adjacent endpoints would both be negative in a genuine 121, contrary to the independence of its negative shore. If k=2 C positives, its C-restriction has norm 12+2k and alpha=3, so its integral residual has squared norm 108−42k=24. A double in a neutral norm24 would station-shift to a charge-one field of norm at most 19; hence this is a forbidden genuine 024. If k=1 with positive p on C, write H for that 337. Then H+1_C−d_p is neutral of norm 26. Indeed H+1_C has charge one and norm 35, value two at p, and product 16 with d_p. The result is signed-unit: at p the +2 becomes −1; elsewhere on C the values are 0 or 1; on the exterior the only positive of H is not a neighbor of p. Thus a genuine 026 would exist.

At any positive double x of K (necessarily exterior), K−d_x has charge one and norm at most 21; minimality forces K(x)=2 and the shifted field to be a genuine 121. Its C-sum is −4, and both p1,p2 remain positive (unitness prohibits them increasing to 2). This contradicts the [integral norm-24 obstruction for a 121 of C-sum −4 with two C positives](../2026-12-30-hoffman-exterior-star-atlas/README.md). At a negative double y, K+d_y has charge three and norm at most 37. For magnitude ≥3 its norm is at most 23, below 33; for value −2 its norm 37 is [universally signed-unit](../2026-12-29-no026-complete337flags/README.md) (alternatively subtract a positive double to get charge two of norm ≤20 or add a negative double to get charge four of norm ≤44, with the corrected site positive at the all-negative minimum 44). Its C-sum is −12, so y must be a common neighbor of p1,p2 by the preceding paragraph. These common neighbors are q and a second site k. The [complete q-root word construction](../2026-12-30-high-121-fixed-exterior-primary-isolate/README.md) puts k in the negative wing of both primaries. Direct substitution gives K(q)=−1 and K(k)=−[k adjacent z] (q and k cannot be adjacent since they share p1 and p2). Neither is a double. This proves K is genuine.

For fixed C and K the unordered pair p1,p2 is read off as its only two positive C-sites. Hence q is one of **two** common neighbors. Upon choosing q the two marked physical root edges determine both selected highs, and each high has only one exterior isolated positive, which determines z. This proves the asserted global multiplicity. It gives no injectivity among different anchors C or arbitrary repeated choices on the same root edge.

## The four possible traces of a genuine 337, at a native anchor

In the usual native convention an integral charge-a field has C-sum congruent to 3a modulo 7 (equivalently subtract a times a station and use that the native Hoffman field pairs to zero with every integral neutral field). As there are only two independent positives, the possible sums are 2,−5,−12,−19. These are necessary trace classes, not an existence assertion.

* Trace −19: inverse signed translations H ↔ H+1_C identify the fields with high crossing 121s, *before* selecting one per occupied edge. The translate is a genuine norm-21 field; any C-positive of H would give a +2. It therefore has three C positives, and its unique positive edge crosses since the two exterior positives of H are nonadjacent.
* Trace −12: using the purity argument above, H ↔ H+1_C identifies them with genuine 135s of C-sum 10. The reverse translate has charge three, norm 37 and hence is genuine.
* Trace 2: there are two positive and zero negative C-sites. The map H ↔ 1_C−1−H is a bijection to genuine 444s (negative indicators of size 44) having exactly two of their negatives in C. The inverse has charge three and norm 37; the formula is involutive.
* No restriction on trace −5 is asserted here.

Run `python3 -IB verify.py` for the integer field arithmetic and inverse-role bounds. The proof does not presume small numerical budgets for the 234, 337, 135 or 444 shells.
