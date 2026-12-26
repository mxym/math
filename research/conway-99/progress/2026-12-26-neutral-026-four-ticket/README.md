# At most four 026 neutral-duplicate tickets per charge-one field without 337, and at most five unconditionally

Zhang, Yongxian

Use actual oriented W=d_p−f−g from the [four-family rooted receipt](https://github.com/mxym/math/commit/a68488b9af226455188f6685bfc494ee81c56ca8): g is the extra signed-unit 026 in the true independent four-neighbor slot; f its one frozen 016,018 or 026 founder. The root p and all its neighbors are W units; precisely four independent neighbors are positive, the remainder negative. Amongst all integral charge-one fields, each fixed W occurs at **at most five distinct such roots, without any rank/color exclusions; and at most four when 337 is absent.** Thus at rank 38 without genuine 018 or 337, the proven 98,344 rooted records imply **at least 24,586 distinct actual W**, all at odd cost 45 through 85. This improves 19,669 and is a lower bound, not an exclusion. The argument does not limit all charge-one fields, only those issuing the actual receipt.

## Initial integer possibilities

Write V for the set of r issuing roots of fixed W, t for its number of internal edges, s≤23 for positive mass, and a,b for the counts of positive and negative double sites; positive and negative single counts are s−2a and s+11−2b. The root degree in V is at most two: by the adjacent-root proof in the linked receipt, each q in V adjacent to p is on the negative shores of both sources at p, with own-shore degrees summing to three. One source therefore has q as its negative three-vertex-path center. Each source has at most one such center by the [actual 026 transfer](../2026-12-20-unit-26-37-transport.md); 016/018 have none. This accounts for at most two neighbors q for each p, so t≤r; if there is no 337 then t=0.

Pair common-neighbor counting inside V has total r(r−1)−t, one rather than two for each adjacent pair. The roots themselves receive 2t of the positive incidences, and the remaining positive singles receive 4r−2t. The negative singles receive 10r. The balanced integer pair minimum β therefore gives
~~~
β(4r−2t,s−2a−r) + β(2t,r) + β(10r,s+11−2b) ≤ r(r−1)−t.
~~~
Exhausting r≤s≤23, 0≤t≤r and all possible doubles gives r≤6. At r=6 only (s,a,b,t)=(23,0,0,3), with equality: every root has degree exactly one (the three edges form a matching); among the 17 positive nonroots, sixteen have one root neighbor and one has two; among the 34 negatives eight have one and 26 have two. With t=0 and r=5 the possibilities are the four cost-55/57/59 sign distributions already listed in the previous proof.

## Aggregate edge obstructions

Write h(x)=|N(x)∩V| for each vertex. All roots have a common V-degree d (zero for the five independent roots, one for the putative six). For five independent roots, over positive/negative singles outside V the two h histograms h⁺,h⁻ have totals s−2a−5 and s+11−2b, first moments 20 and 50, and combined second binomial moment 20. Doubles and zeros miss the entire root set. Enumeration by h=0,…,5 yields exactly twelve pairs of histograms. For six use the unique matching distribution just given.

Partition the nonroots by (W(x),h(x)), with populations n_i. Let e_ij be the number of oriented edges from i to j, retaining a single symmetric variable and taking e_ii to count both directions. For fixed i=(v,h), summing over all possible cells j yields
~~~
Σ e_ij = n_i(14−h),
Σ W(j)e_ij = n_i(−4v−2−h),
Σ h(j)e_ij = n_i(2r−(1+d)h).
~~~
The last identity follows from A²1_V=12·1_V−A1_V+2r·1, subtracting the h removed root neighbors of known height d. Ten of the twelve independent histograms, and the single six-root matching, have strict integer separating prices even with no upper bounds on any e_ij. The matching contradiction has only four nonzero multipliers and right side −40.

For the two remaining histograms (one true unit cost 57 and one with a negative double at cost 59), all nonroot heights are at most two and exactly two positive nonroots have height two. Record these two *unordered* pairs of root neighbors with multiplicity. Up to relabeling the five roots there are exactly three possibilities: the same pair twice, two pairs sharing one root, or disjoint pairs. Every root pair has exactly two common neighbors. Thus the two positive pairs specify all negative height-two populations, four/ten neighbor counts specify all height-one singles at each root, and the histograms give the remaining zero-height populations. There is no graph symmetry assumption.

Refine nonroots into signed cells carrying the actual subset Q of their root neighbors. Keep the first two equations above, and for each named root y enforce Σ_{j:y∈Q_j} e_ij = n_i(2−1_{y∈Q_i}), by A² at the nonroot and y. Remove only impossible edge variables: singleton loops; cell pairs with at least two common roots (an edge has only one common neighbor); and two positive sites with a common root (its four positive neighbors are independent). Ordinary nonnegativity of the remaining edge counts suffices. The six named systems have 154 or 168 rows each. Their strict right sides are −48,−96,−8 and −36,−72,−4. This excludes all five independent and all six arbitrary roots.

Run `python3 -IB verify.py` with cert.json alongside. The standard-library program regenerates all 12 initial histograms, six named refinements, the matching case, and all admissible edge columns. Each of the 17 signed integer prices is nonnegative on every column and strictly negative on the total row; no numeric solver or stored acceptance flag enters verification.
