# Every ten bad 337 sources at one positive pair force at least six short exchanges

Zhang, Yongxian

**Entire binary rank 38**, independent of any palette and of which other sources are good. Among ten genuine bad 337s on a common positive nonedge, there are at least **six** physical pairs of radius at most 18. In particular the bad-source short graph contains no induced matching of size five. For any number b≥10 of distinct bad sources,
    
    Nbb,P ≥ ceil(b(b−1)/15) ≥ b−4.

Here Nbb,P counts actual unordered short pairs **between two bads**, once each. For b=10,11,12,13 this gives at least 6,8,9,11. It strengthens the [earlier b−5 large-fiber bound](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f) and may be combined by taking a maximum with other whole-fiber cuts, not by summing the same pairs. It does not establish any particular fiber reaches size ten.

## Five short edges can only be five disjoint switches

Assume ten selected bads cost at most five edges in the short graph. The earlier result already gives at least five: its only exceptions to b−5 have sizes six and seven. Also independence is at most six, and six mutually cross-long groups of bads cannot include **two switchable groups**, by the same result (the two choices in a switch need not be long to one another).

A vertex of degree at least three gives a vertex cover of size ≤3: choose it, then an endpoint of each of the at most two unhit edges. This would leave seven independent vertices. Similarly any two degree-two vertices with no edge between them cover four edges, yielding the same contradiction. Thus the degree-two sites form a clique, and their number is 0,1,2 or 3. With exactly five edges, the nonmatching cases are precisely:

* one path of two edges, three disjoint edges, one isolate;
* one path of three edges, two disjoint edges, two isolates;
* a triangle, two disjoint edges, three isolates.

In the first two cases pick two nonneighbors from the path; together with the isolated vertices and the other edge groups these are six mutually cross-long groups, with at least two actual double groups. In the triangle case keep one triangle vertex, both entire edges and all three isolates, with the same contradiction. Only five disjoint short pairs can remain.

## Exact obstruction to their normalized Gram matrix

For ten bad 337s on a fixed P let L be the sum of r−19 over all 45 pairs. The [whole-domain four-region incidence inequality](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) gives L≤−49; the attached checker independently specializes its balanced sums to regions of sizes 4,20,20,51. Every actual radius-seven switch has **both ends good**, by that same rank-38 result. In particular each short radius r_i of a bad pair is ≥8; all underlying radii are ≥7.

Write x_ab=r_ab−19≥0 on the 40 cross pairs and u_i=r_i−8≥0 internally. Then

    Σ x_ab + Σ u_i = L + 5(19−8) ≤ 6.

In the normalized six-dimensional native space over F7 the ten source labels have square two and pair products r−19 modulo seven. Thus their symmetric ten-by-ten Gram **must** have rank ≤6. Sort the five u_i by permuting groups. Enumerate each of their 29 sorted shapes of sum ≤6. In every shape enumerate all 40 named nonnegative x_ab under the remaining budget, allowing arbitrary entries and costing every unit. Fill the Gram with diagonal two, matched entries (8+u_i−19) modulo seven, and these cross entries. Ordinary Gaussian elimination over F7 finds **0** rank-at-most-six matrices out of **10,901,705**. No determinant-square-class, signed layout or orthogonality sufficiency claim is required: even the necessary rank condition fails. Position order for nonzero entries is strictly increasing, so each possible tuple is visited exactly once for each sorted internal shape.

Finally sum the proved six-edge bound over all ten-subsets of b actual bads. Each edge is included in exactly binom(b−2,8) subsets: the result is 6 binom(b,10)/binom(b−2,8)=b(b−1)/15. Its comparison to b−4 follows from (b−6)(b−10)≥0.

Reproduce: `c++ -O3 -std=c++17 verify.cpp -o /tmp/conway-ten-bad && /tmp/conway-ten-bad`. Standard library only. No release or whole-rank exclusion follows.
