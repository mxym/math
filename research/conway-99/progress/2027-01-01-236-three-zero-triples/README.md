# At most three zero vertices seeing triples in any genuine 236

**Author: Zhang, Yongxian.** Assume only the strongly regular graph parameters (99,14,1,2). For a genuine charge-two field Y of squared norm 36, let P be its seven positive sites, and let T be all zero sites adjacent to three positives. Then
```
|T| ≤ 3,                 |T| + e(P) + e(T) ≤ 3.
```
Here e is the number of actual internal undirected edges. The three-subsets X_t=N(t)∩P form a linear triple system (no two share more than one point); if two share one, both their five-point union and their two zero centers are independent. The bounds apply to the entire 236 shell, not only to a field produced by three seven-shores or to rank 38. They do not assert that equality is realized.

For q-charged integer f we use the sign convention Af=−4f−2q·1, Σf=−11q, d_x=(3I−A)e_x, hence d_x·f=7f(x)+2q. For n distinct marks K one has d_K²=21n+2n²−14e(K); f²≥11q for positive q, with equality only for 0/−1 entries, and k positive entries would cost at least 11q+2k. A zero cannot see four positives, and a three-set seen from a zero is independent: translate d_{X+t}−Y. With four positives the charge is 3, cost 39−14e(X); an edge violates mass 33 and no edges give four marked +1's, requiring 41. With three the charge is 2 and cost 36−14e(X); a single edge would force equality 22 despite an unmatched positive +1, and two edges already violate mass.

**Global bound.** Select r triple centers, let K be these and the *whole* positive set P, j the sum of the two internal edge counts. Set F=d_K−2Y. There are 7+r sites, exactly 3r+j edges and d_K·Y=77+4r. Therefore F has charge r+3, squared norm 81−9r+2r²−14j. If r=4 the cost is 77−14j and the mass bound is 77. Thus P and the four centers are independent and F is pure 0/−1. The zero set is independent: at F(z)=0 its 14 neighbors must sum to −14 by the eigenfield identity. Each marked t has F(t)=0; at each p∈P, F(p)=1−d_T(p), for the selected four sites. The seven degrees d_T(p) must all be 1 or 2 and sum to 12, so some p is zero for F and is adjacent to its marked neighbor t, also zero. This contradiction eliminates any selection of four. Selecting T itself, r=0,1,2,3 gives by the same mass bound j≤3,2,1,0 respectively.

**Intersection.** The three positive neighbors determine t, since two distinct sites cannot have three common neighbors. If centers t,u share two positives, they are nonadjacent by λ=1. Let x,y be their respective third positives and K=X_t∪X_u∪{t,u}. Each of X_t,X_u is independent, and the only possible extra edge in K beyond the six incidences is xy. Here d_K−Y has charge 4 and cost 46−14[x~y]. With the edge this is below 44, and without the edge the two entries at x,y are +1, requiring at least 48. If instead the triples share one, the analogous seven marks give charge 5 and cost 71−14h, where h counts the edges between their four private positives plus [t~u]. For h≥2 the mass bound 55 is violated. For h=1 at least two of the four private positives are still +1, requiring 59 rather than 57. So h=0.

**When there are three.** Both P and T are independent by the global bound. Up to relabeling the three triples are exactly
```
012 234 456    chain on seven
012 034 135    three distinct pairwise intersections, covers six
012 034 056    common point, covers seven.
```
Indeed they are linear, so inclusion-exclusion and the seven-site size leave just these intersection patterns. In all three cases F has charge 6 and cost 72. In the middle case, its value at the uncovered positive p is +1. Consequently S=−1−F has charge 3, cost 39 and S(p)=−2; S+d_p has charge 4, cost 46 and is a genuine 446 with a unique positive at p. This is a necessary payment; no bound on its unmarked inverse multiplicity is used here.

Summing the main inequality gives at once a genuine physical inventory: the total number of marked zero triples over 236 plus the total positive-edge incidences is at most three per actual oriented field. One can retain the internal center-edge count as a further debit. This does not set either incidence count to zero.

**Replay:** `python3 -IB verify.py` (standard library). It computes charge costs from the original scalar products and checks local values directly, not an assumed disjointness bound; it independently enumerates all positive-set label families of size three and identifies the three isomorphism types. The short proof itself is rank free.

### Refinement by the type of a marked triple

The [isolated-triple reductions](./isolated.md) further split the case where none of the three positive sites has a positive neighbor. After removing a fixed-point-free involution, the number of remaining marked contacts, including the [nonisolated cases](../2027-01-01-236-339-triple-inverse/README.md), is at most seven times the number of actual independent-positive 339 fields plus three times the number of actual single-positive 446 fields. Type III(a) in the refinement can overlap either of the two other 339 classes. Run `python3 -IB isolated.py` to check the arithmetic and the inverse multiplicities for this refinement.
