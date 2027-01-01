# A second moment for arbitrary signed 018 families and two mixed four-point bounds

Zhang, Yongxian

In any SRG(99,14,1,2), take m different genuine 018 lines, choose their orientations arbitrarily, and write G for the sum of their signed vectors. Then
~~~
‖G‖² ≤ 8m² + 10m + 4 floor(m/2).
~~~
In particular, the number of 018s agreeing on **four specified independent vertices with prescribed signs** is at most **eight** for a 3:1 sign split, and at most **seven** for a 2:2 split. These estimates require no missing family, finite-field rank or common neighbour. For the monochromatic case see the [nine-line theorem](../2027-01-01-four-positive-nine/). All statements are upper bounds, not constructions.

## The cost of product ten

Join two selected vectors if their signed product is +10. Denote the number of edges by e and the number of unordered pairs at graph distance exactly two by p. If f is joined to both g and h, the differences f−g and f−h are actual 016s by the [018 support theorem](../2026-12-25-all-rank-018-slot-and-support/). They are different even up to sign: equality requires g=h, and opposite differences require g+h=2f, impossible by strict convexity of the sphere. Their ordinary product g·h−2 is [at most four](../2026-12-28-all-rank-016-product-three-excluded/). Hence the graph is triangle-free and every distance-two pair has product at most six.

At a nonisolated vertex v the number of vertices at distance two is at least deg(u)−1 for **each** neighbour u. Average over u, then sum over the n nonisolated vertices. Each edge contributes a ratio and its reciprocal. Therefore
~~~
2p ≥ Σ_{uv edge} (deg(u)/deg(v)+deg(v)/deg(u)) − n ≥ 2e−n.
~~~
Thus e−p≤floor(m/2). Products on all other pairs are at most eight since product nine is impossible. Expanding G² gives at most 18m+16 C(m,2)+4(e−p), as claimed. This argument does not assume a matching of tens, or exclude four-cycles by a separate theorem.

## Integral residuals

Let A be adjacency, D=3I−A and s the signed indicator of the four pins. Then D²=21I−7A+2J, DG=7G, G·Ds=28m and G has zero sum. Every line has two independent shores of size nine, with exactly four neighbours across at each support vertex. Thus every point touching pins of both signs is zero in every line. A point outside the pins touching neither sign can be used positively by at most one line, by [mixed quintet uniqueness](../2027-01-01-signed-independent-quintets/).

**Three positive pins and one negative p.** Suppose m=9. Then G²≤754. Let V=Ds+(2/9)1. We have V²=92−22²/99=784/9 and G·V=252. The integer residual
~~~
Z=28G−81Ds−18·1
~~~
satisfies Z²=784(G²−729)≤19,600. On the pins alone it spends 3·9²+27²=972.

Write q for degree to the three positive pins. Inside N(p) let b,c count the sites of q=2,3. The total q is six by the three common-neighbour counts, so there are x=6−2b−3c sites with q=1 and n=14−x−b−c with q=0. At the first three kinds (q>0) G is zero. On the last kind G is nonnegative with sum 36, since each of the nine lines has four positive neighbours at p. Thus the cost on N(p) is at least
~~~
18²x + 63²b + 144²c + min Σ_{i=1}^n (28r_i−99)²,   r_i nonnegative integers with sum 36.
~~~
The minimum uses numbers differing by at most one. At c≥1 or b≥2 the first terms already exceed 6,786. At (b,c)=(0,0) and (1,0) the bounds are 9,344 and 6,786 respectively.

The other 81 points have total q equal to 36. In the entire graph the three positive pins contribute six common-neighbour incidences. At most four of those are in N(p): b+3c≤4 since 2b+3c≤6 and c≤1. So in these 81 points some q≥2, giving at least 46 sites of q=0. There are also at least 24 sites with q=1, since sites with q≥2 use at most twice the six pair incidences in total q-degree. On the zero group at most 18 sites have G>0: a line places three positives on pins and four around p, leaving just two. At a zero-group site Z=28G−18, so the cost is at least 100 for positive G and 324 otherwise. At q=1 the residual 28G+63 is at least 7 in absolute value. Altogether
~~~
Z² ≥ 972 + 6786 + 18·100 + 28·324 + 24·49 = 19,806 > 19,600.
~~~
This rules out nine lines. Reversing all signs gives the same bound for one positive pin.

**Two positive and two negative pins.** Suppose m=8. We have G²≤608 and (Ds)²=84. Now Y=3G−8Ds has Y²=9G²−84·8²≤96. Let q count neighbours in all four pins. Then Σq=56 and Σ C(q,2)=12. A site with q=3 has both signs as neighbours and Y² contribution 64. In that case at least 35 sites have q=1 (each remaining pair incidence covers at most two units of q). Each costs at least one by reduction modulo three, impossible. A site seeing all four also leaves a contradiction: each like-signed pin pair then has only one other common neighbour. It must be used on all eight lines with the opposite sign, since eight contacts from the pair go into just seven nonpin opposite sites. These two forced neighbours are distinct and each costs 64. Hence neither type occurs.

Consider the positive pin pair. Its two common neighbours see no other pin. The four mixed pin pairs use eight distinct sites. Consequently there are 28−4−8=16 sites seeing exactly one positive pin and no other pin. Let T be the total negative frequency at the two common neighbours of the positive pins. Every line uses at least one of the two (eight contacts into seven points), so 8≤T≤16. All sites of these two kinds can only be negative or zero. The total negative frequency at the sixteen singles is 64−2T. The total number of negative occurrences on sites touching no pin is 8·7−(64−2T)−T=T−8. The same calculation applies with the two signs exchanged, with possibly a different T.

First ignore all sites touching no pin, so no assumption on simultaneous uses of opposite signs is needed. The two doubles and sixteen singles on one side cost at least
~~~
a(T) = min Σ_{16} (3r_i−8)² + min Σ_{2} (3s_i−16)²,
Σr_i=64−2T,   Σs_i=T.
~~~
By equalizing integer counts, the values of a(T) for T from 8 to 16 are
~~~
48, 39, 30, 39, 48, 75, 102, 147, 192.
~~~
Call the two totals T₁,T₂. Their payments are disjoint, so Y²≥a(T₁)+a(T₂)≥60. With n the number of nonisolated vertices in the product-ten graph, the moment proof gives Y²≤96−36(4−floor(n/2)). In particular n≥6.

**Each line with a ten partner must use both pure doubles on at least one side.** Indeed, for such a pair f,g there are five common positives and five common negatives. Their incidence board has e+4 edges, where e is the number of edges between the private four-sets of either field, and e∈{11,12} by the [angle-ten crossing bound](../2026-12-24-018-angle10-low-crossing-excluded/). Delete the four pins from the common board. The remaining three-by-three has at most seven edges by the common-neighbour bound. If each side has at most one pure double used in common, at most four edges on each side go from pins to the opposite three nonpins. Thus the upper bound is 7+4+4=15 and all are equalities. The three-by-three then has degrees 3,2,2 on both sides (a second degree three is impossible). On each side the unique shared double has degree two in this board and hence four in the common five-by-five. Each such vertex is blind to the difference f−g: its four opposite neighbours have already been spent on common sites and its own shore is independent. This contradicts [the dual-blind exclusion at e=11](../2026-12-24-angle10-dualblind/). This proves the assertion.

Exactly T_i−8 lines use both pure doubles for side i. Thus T₁+T₂≥16+n. For n=6 or 7 the upper bound on Y² is 60, requiring T₁=T₂=10, too few. For n=8 we need T₁+T₂≥24. The table gives a(T₁)+a(T₂)≥96, with equality only at T₁=T₂=12. Equality throughout the moment proof is now necessary. Every signed product is at least six, since every distance-two pair must attain six and every other nonedge eight. By the support theorem no station can be positive in one field and negative in another. The T₁−8=4 negative occurrences at sites touching no pin therefore give a strictly positive contribution to Y², beyond the 96 already used. This is impossible.

Run `python3 -IB verify.py` for the residual, integer and small-board checks. All estimates above are necessary conditions on actual fields, not assertions that the endpoint configurations exist.
