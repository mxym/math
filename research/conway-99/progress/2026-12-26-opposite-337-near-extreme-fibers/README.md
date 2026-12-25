# Near-extreme opposite-square 337 matches: one global fiber per 228, at most two per 230

Zhang, Yongxian

At every rank consider genuine good 337 fields b,c positive on opposite diagonals P,H of a square T, and negative at the other two corners. In particular this scope includes all 337s if true 026 is absent. Let K be their shared negative population and fix K=23,24 or 25. A physical **fiber** is a square together with the translation d=b−c, reversing its sign when P,H are interchanged. Its elements are the actual extreme or near-extreme matches with this translation, not merely solutions of a residue condition.

* The total numbers of active fibers at K=23,24,25 are at most **G230, floor(G228/2), floor(G226/2)** respectively. In fact every 228 occurs as an endpoint for at most one such fiber in the whole graph; every 230 in at most two. These are bounds on fibers, **not** on the total number of matched 337 pairs.
* For a fixed fiber the short graph joins two matches if the radius between their P-ends is ≤18 (the H-end radius is the same). At K=23 its independence number is at most three; if three, all three radii are exactly 19. At K=24 it is at most four, with total excess over 19 at most two for an independent four. At K=25 use the [stronger dedicated budgets](https://github.com/mxym/math/commit/2138ca68b78d8132fddf01b93de635c585ce2a2b).
* Across all three K values one fixed pattern of the two eight-site private wings on a square supports at most one realized translation, even if the dark switches were not prescribed.

## Dark switches are the only possible near-extreme defect

Write D=3I−A, D_X=D1_X. From the [opposite-square calculation](../2026-12-21-opposite-square-337-overlap-matching.md), u=D_P−d and v=D_H+d are real charge-two fields of squared norm t=76−2K, respectively 30,28,26. The [unit-shell theorem](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/short-shell-moments.md#when-the-nonzero-labels-must-all-be-signed-units) makes both signed unit. They sum to D_T, whose four corner values are +1, four edge-mate values are −2, forty private-wing values −1, and 51 dark values zero. The prescribed u,v are +1/0 at P, 0/+1 at H. Therefore each is −1 on every edge mate, so d vanishes there. On a private wing one is zero and the other −1, forcing d nonpositive on the P-private region, nonnegative on the H-private region. On dark sites the nonzero entries of u and v are opposite. Write h=25−K. The extra h positives of each u,v are all dark; they give two disjoint h-sets of dark switches. The four-block populations of b,c therefore make the two private asymmetric sets have size exactly eight each, irrespective of h. In fact four come from the private sites of each corner, by its integer row on b,c. The occupied edge mates of b,c coincide, their private sets are nested in the appropriate direction, and their dark sets differ in precisely h places on each side.

Thus a fixed private wing pattern and fixed square determine d except for h signed switches each way in the dark. If two different such d occurred, their difference would be a nonzero neutral integer field supported at most on eight sites, with squared norm ≤16 by the triangle inequality since each dark difference has squared norm ≤4. The nonzero neutral floor is 14; at cost at most 16 the entries must be signed unit (a double would shift by its station to charge-one norm at most 11). This cannot have support ≤8. This proves the wing uniqueness.

In the four variable blocks (edge mates, unoccupied private wings on each side, remaining dark) there are respectively 4,12,12,51−2h available sites; the common negative sets of each physically matched pair have populations e_i,8−e_i,8−e_i,9+e_i−h. For m selected matches let W=sum_(i<j)(r_ij−19); each r equals K minus the intersection of the two common-negative sets. With T_n(k) the balanced pair floor, this gives

    W ≤ (K−19) choose(m,2) − min_[0≤s≤4m] {T4(s)+2T12(8m−s)+T_(51−2h)((9−h)m+s)}.

At K=23 the upper bounds for m=2,3,4 are 4,0,−4; at K=24 for m=2,3,4,5 they are 5,3,2,−5. This proves the short-graph claims.

## Genuine charged endpoint reuse

Once a charged endpoint u and its chosen positive pair P are fixed, T and d are fixed: recover H as their two common neighbors and take d=D_P−u. Conversely if a second fiber uses the same u on a different positive pair, the two partners are v_i=D_(T_i)−u. Its other positives are dark to T_i, so P consists of isolated vertices in the positive support of u. With two distinct choices from a positive quadruple, the whole quadruple must be independent: if there were any positive edge, its two endpoints would have to be exactly the complementary pair for every choice. At cost 28 the positive triple is independent even for a single use. For each T_i, u·D_(T_i)=7 sum_(x in T_i) u_x+4·4=30.

For two choices sharing a positive site a, the two squares intersect only in a. Indeed their nonshared positive sites are dark for the other square; a hat shared by both would be adjacent to one of those forbidden sites. The number e=1_(T_i)^t A 1_(T_j) of ordered cross incidences is at least four, two incidences from each square to their common a. All further cross-edges are between their two hat pairs. The station Gram identity D²=21I−7A+2J gives

    v_i·v_j = t−28 + 21|T_i intersection T_j| − 7e.

For cost 28 this is at most −7 for overlapping choices. The squared norm of v_i+v_j would be at most 42, below its absolute sum 44 (integer entries). Since any two 2-subsets of a triple intersect, each true 228 occurs at most once.

For cost 30 and overlapping choices the partner product is at most −5; any extra cross-edge would lower it to at most −12, again forcing a charge-four norm below 44. Thus it is exactly −5 and there are no cross-hat edges. If the positive pairs are disjoint, the squares are entirely disjoint by darkness, with no positive-to-square cross incidences. Their product is at most 2, and only cross-hat edges can lower it.

Four distinct choices on a positive quadruple would have at most two disjoint pairs of choices. Add the four partners, then add the all-ones vector. This has charge −1 and square at most 4·30+2(2·2−4·5)+99−176=11, below 21. Three mutually intersecting choices similarly yield charge −3 and norm 3·30−30+99−132=27 below 33. Thus three choices could only form a length-three path ab,bc,cd. Its one disjoint pair can have no cross-hat edge: one such edge would give the same impossible charge-minus-three cost 27 or lower. The three opposite fields now give

    g = v_1+v_2+v_3+1 = D_(T1)+D_(T2)+D_(T3)−3u+1,
    sum g = 33,   norm² g = 41.

Both a and d lie on one positive pair and are dark extras on the other two, so g(a)=g(d)=−1. Each of b,c has six u-zero neighbors since the four positives are independent and a positive vertex sees eight negatives. Four of these six are the hats of the two chosen squares containing that vertex. The two other zeros are outside the entire three-square union: hats of the remaining square must miss that positive vertex since it is a dark extra. The two extras for b and the two for c are different, because the two common neighbors of b,c are already its square hats. At each of those four outside sites z, the nonpositive station sum D_(T1)+D_(T2)+D_(T3) is at most −2 since a neighboring internal vertex of the path occurs in two squares, and u(z)=0. Hence g(z)≤−1. This gives six distinct entries contributing at least one each to sum g_x(g_x−1)/2, but the entire budget is (41−33)/2=4. The three-choice case is impossible.

Each active fiber uses the two different charged fields u,v. The 228 and 230 reuse caps above give the stated global supplies. The K=25 supply was previously obtained because each 226 has a unique positive pair. Independently the unordered *pair* of physical charged fields determines its sum D_T and hence T (the positive sites of D_T), and P consists of the two positive corners of its endpoint. No square pair is double charged. Ordinary short 337 pairs can appear in several different fibers at K=23/24: one cannot sum their within-fiber short counts and compare with a single global short-pair stock without paying for these actual parallel rectangles.

Run `python -I verify.py` for the balanced floors and exhaustive positive-pair selection, products, and charged budgets.
