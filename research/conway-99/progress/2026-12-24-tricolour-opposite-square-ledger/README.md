# The balanced opposite-square ledger for two rank-free tricolour families

Zhang, Yongxian

Use the [rooted tricolour theorem](https://github.com/mxym/math/commit/431fd08ee6b03729164fabb845dae6ed7f6f0f28). A triple consists of three actual signed fields summing to d_t−d_p with p,t nonadjacent; count up to permutation and simultaneous sign/root reversal. Let A count triples of costs (18,18,18), and C triples of costs (16,16,18). They give **3A+C** rooted decompositions on marked cost-32 axes: all three constituents can be singled out in A, and just the 018 in C. This statement does not count the other two still possible tricolour families on that shelf.

For A take all three unordered pairs (f,g) of constituents. For C take its two mixed 016/018 constituent pairs. In each case, by the exact balanced-cell census, the two reverse remote cells P=f-positive/g-negative and N=f-negative/g-positive consist of two points apiece. The only common same-sign sites of f,g are the roots p,t. Put h=f−g and let W be the bipartite graph on P,N. These are the two positive and two negative doubles of h, with both shores independent. All other nonzero sites of h are singles. If (f,g) comes from A then |h|²=40 and otherwise |h|²=38: use f+g=d_t−d_p−third and its norm=14+cost(third). In *both* cases the signed small-pair decomposition of h is unique up to order, by [the actual shared high-shell theorem](https://github.com/mxym/math/commit/a7d3eb1f179a7f067168a126315fab877831d3c7). Thus h up to sign recovers f and g (flip one of its two summands); their two formerly opposite contacts in that decomposition distinguish p,t. Their signs there orient the triple up to simultaneous sign reversal; the third field is d_t−d_p−f−g. In particular h reconstructs the parent *and* its selected constituent pair.

### Charge a nonedge
Write P={u,u'}, N={v,v'}. For a nonedge uv in W, take z=d_u−d_v−h. It has norm |h|²−14, and z_u=1,z_v=−1. These two signed singles are the ticket. Reversing the chosen constituent order changes the sign of z and interchanges u,v. Consequently a ticket is one **unoriented** z and one **unordered** opposite nonedge, with no extra factor two. From it orient z positively at u, recover h and use the preceding inverse. Distinct marked nonedges cannot spend the same ticket.

Apart from u',v', all coordinates are signed unit: a positive single of h cannot be adjacent to u, as it belongs to the positive shore of f or the negative shore of g, both shared by u; similarly for negative singles and v. At u' we obtain −2+[u'~v], and at v' we obtain 2−[u~v']. The number of same-shore neighbors of u in z is exactly [u~v']; likewise v has [u'~v]. Indeed a positive z neighbor of u can only come from the other negative h-double, since near u the station difference has value −1 except at common neighbors of u,v, where h vanishes (such neighbors see both signs of each portion of h and cannot support f or g). The same reasoning applies at v.

For the A family write b_1,b_s,b_m,b_3,b_4 for the counts of W with one edge, two sharing a vertex, a two-edge matching, three edges and four edges. The zero-edge configuration is impossible: z would have opposite nonadjacent doubles u',v', whereas every double-double neutral 026 has its doubles adjacent by the [121 inverse](https://github.com/mxym/math/commit/5f21abfdbdc2d6eb9e20c8302c4f9a57eabd22f2). The signatures are as follows.

|W|one-double z|two-double z|unit z|full-block tickets|
|---|---:|---:|---:|---:|
|1|2|1|0|0|
|2-star|2|0|0|0|
|2-matching|0|0|2|0|
|3|0|0|1|0|
|4|0|0|0|2|

Orient a single-double z to make its double positive. One marked single is a positive single (necessarily far from the double), and the opposite marked single is one of the four far negative singles: it was of the same h-sign as the double. Of the 10×4 choices exactly 20 are nonedges: the 121 inverse gives precisely 20 edges between these two sets. In the double-double case both marks are far from *both* doubles; the positives and negatives have three such singles each, and exactly six of their nine cross pairs are edges, leaving three possibilities. There are respectively 3g and g such axes (g=G121, charge positive only). Hence
```
 b_1+b_s ≤30g,      b_1≤3g.
```
For every genuine unoriented 026 z let c(z) count nonadjacent opposite single pairs whose endpoints have internal shore degree exactly one. Then
```
 2b_m+b_3 ≤ Σ_unit026 c(z) ≤96T,
```
where T is the unoriented genuine 026 count. Each shore has 13 points, not all 13 can have internal degree one. For a degree-one mark the eigenequation forces five opposite neighbors, leaving eight opposite nonneighbors. One may use the exact c(z) or the smaller of 96 and the product of the numbers of degree-one sites on the two shores; no assumption about absence of 337 is used.

For the C family z instead has norm 24 and is signed unit (a double would yield a charge-one cost at most 19, excluded by the short-shell theorem). Thus any nonedge must have both opposite cross-neighbors. The only three W types are a matching, three edges, and four edges; count these by c_m,c_3,c_4. Now
```
 2c_m+c_3 ≤ Σ_unit024 c(z) ≤84 L024.
```
Here c(z) has the same actual definition and L024 is the unoriented population. On each 12-site shore, a degree-one site has only seven opposite nonneighbors; an independent shore pays nothing.

### Charge a full square
For a full W let b=d_u+d_{u'}−h. The two marked positive sites are u,u'; the other two v,v' are zeros. A common neighbor of u,u' must be v or v', as the diagonal's two common sites are exhausted. No positive single of h sees either positive double. These observations show that elsewhere b has only −1,0,+1. The two marked positives have **no positive neighbor**: any neighbor outside v,v' has b=−1−h there, hence zero or negative. The field has charge +2 and norm 50+|h|²−56: it is a true 234 for A or 232 for C. Reversing the sign of h yields a second receipt at v,v'. These are two distinct marked pairs, independent of which side was listed first. From the one-sign field and its marked positive pair recover the signed h, hence its parent and full block as above. The second orientation is counted here; there is no second copy of the positive charge inventory.

For a true +2 field b, let e count edges in its positive subset, and let J(b) count unordered pairs of isolated positive vertices having both physical common neighbors zero. Each receipt is such a J-pair. A 234 has 6 positive and 28 negative sites. All positives together use 48+2e negative incidences; their pairwise common-negative total is at least 20+2e. The same total is at most 2(15−J(b))−e by the true codegrees and since all J-pairs are nonedges. A 232 similarly has 5 positives and 27 negatives. Therefore
```
 2b_4 ≤ Σ_unit234 J(b),       2J(b) ≤10−3e      (234),
 2c_4 ≤ Σ_unit232 J(b),       2J(b) ≤ 7−3e      (232).
```
In particular the usable per-field floors in the 234 rows e=0,1,2,3 are 5,3,2,0; in the 232 rows e=0,1,2 they are 3,2,0. These are single-charge inventories. At rank 38 their unfractionated totals are [U234=G234−16g−2B and U232=G232−G335](https://github.com/mxym/math/commit/6341de19b9701d0b7975eb8bfef389bcd428c185).

Finally 3A=b_1+b_s+b_m+b_3+b_4 and 2C=c_m+c_3+c_4. For instance
```
 3A ≤30g+Σ_unit026 c(z)+(1/2)Σ_unit234 J(b),
 2C ≤Σ_unit024 c(z)+(1/2)Σ_unit232 J(b).
```
Keep the preceding separate rows when their sharper multiplicities matter. These two formulae use disjoint cost and charge labels, not fictitious additional copies of stocks already used elsewhere. If raw 026 is empty all three reverse blocks in A are full squares. If only true 026 is empty, the real single- and double-121 transfers still pay b_1,b_s. Other tricolour families and full nonexistence remain open.

Run `python3 -I verify.py` to check the sixteen reverse-cell masks and the integer price arithmetic.
