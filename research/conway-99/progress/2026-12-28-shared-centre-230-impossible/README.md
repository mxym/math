# A genuine 230 has no two general roots sharing an endpoint

Zhang, Yongxian

**Theorem.** In every hypothetical srg(99,14,1,2), independently of rank and of which marker families occur, the positive-pair roots of an actual genuine 230 form a matching. These are the *general* same-shore 016 roots, not merely the alternating-square roots. Consequently every 230 has at most one root unless it has two disjoint roots. This does not eliminate the disjoint case in the two surviving rank-38 supports.

**Inputs.** Write d_v=3e_v-Ae_v. Suppose the roots xy and xz share x. By the [global inverse theorem](../2026-12-26-230-roots-global/), xy,xz are physical nonedges, yz is a physical edge, and the signed neutral 016 parents
```
f0+f1 = d_x+d_y-w,      h0+h1 = d_x+d_z-w
```
are distinct, with all six mutual signed products 2. On (x,y,z) the f parents have signs (+,+,-); the h parents have (+,-,+). Each physical 016 shore is independent and Af=-4f, so exactly four negative neighbors occur at any one of its positive points. Every genuine 230 has coordinates 0 or ±1 and precisely four positive stations.

For each cross pair fi,hj there are exactly two negative agreements. Indeed there is already one disagreement in each opposed-sign cell, at y,z, exhausting those two cells by the [two-common-positive budget](../2026-12-26-all-rank-016-angle-five-independent-339/) after negating one line. The product 2 therefore gives four agreements. Either same-sign cell has at most two sites, since a triple costs product at least five by the same reference. Thus precisely two of the agreements are negative and two positive.

**Eight distinct sites.** For any such negative agreement v, v misses y (negative in hj) and z (negative in fi). The differences of the two root equations now imply that the two group sums at v are equal. No further parent can be positive there, since there are no cross disagreements outside y,z. If a third parent is negative, then all four must be negative by equality of the sums. In that event the root equation at v gives w(v)=2-[xv], forcing xv to be an edge and w(v)=1. The four positive sites are x,v,y,z, inducing exactly the two edges xv and yz. This is precisely the case excluded by the [two-centre obstruction](../2026-12-28-shared-centre-230-no-matching/). Thus the two negative agreements for each of the four cross pairs give **eight distinct vertices**, each with exactly one negative f and one negative h. None is x,y,z.

At any one of the eight vertices v, the xy-root equation now gives w(v)=1-[xv]. Since x,y,z are already positive, at most one of these eight vertices can miss x. Therefore at least seven neighbors of x already require one negative f incidence each.

**Two additional caps.** Because x and y are nonadjacent, they have exactly two distinct common neighbors c. A field hj is positive at x and negative at y. Independence of its two shores implies hj(c)=0 for *both* h parents. The caps are therefore outside all eight sites just counted. At each cap,
```
f0(c)+f1(c) = d_x(c)+d_y(c)-w(c) = -2-w(c) <= -1.
```
At least one f parent is negative at each cap. We have forced at least 7+2=9 incidences (f_i, negative neighbor of x), whereas f0,f1 are both positive at x and have exactly 4+4=8 such incidences. Contradiction.


Run `python3 -I verify.py` for a standard-library finite check of the sign counts and final capacity. The earlier exact matching-positive elimination is a separate input with a full verifier in its linked folder.
