# Two-diagonal 337 centroid bounds and globally distinct middle-overlap translations

Zhang, Yongxian

Take an induced square with opposite nonedge diagonals P,H in a hypothetical SRG(99,14,1,2). Choose m genuine positive-charge norm-37 fields b positive on P and negative on H, and n genuine fields c with the opposite signs at those four corners. These are the good fields of the [root-square census](../2026-12-25-rank38-all-palette-short-pairs/README.md); without a genuine 026 they include every 337. Each field belongs to just one such square, since its two positives have exactly two common neighbors. Count actual fields, not their finite residues.

Write r for the half squared distance of a same-diagonal pair; write K for the common-negative count of an opposite-diagonal pair. At every rank,
~~~
(65 sum_cross K - 751 mn)^2
  <= (1186 m² - 130 sum_P r)(1186 n² - 130 sum_H r).
~~~
Each same-diagonal sum is over unordered distinct pairs. Both factors are nonnegative. Let x=b+1/3 and y=c+1/3: these are real −4 eigenvectors of norm squared 26. Same-side centered inner products are 26−r; opposite-side products are K−15 (four opposite-sign corners and the common centering correction 11). The real orthogonal projector onto the −4 space is (3I−A+J/9)/7. Its principal four-corner Gram has eigenvalues 5/7 on (+,+,−,−) and 13/63 on the constant direction. The restrictions of the two vectors to the four sites are (+4/3,+4/3,−2/3,−2/3) and its diagonal swap. The projected vectors along the span of the four site vectors therefore have norms squared 28/5+28/13=504/65 and mutual product −28/5+28/13=−224/65; these are projections within the −4 space rather than coordinate truncations. Apply Cauchy to the sums of their residuals; multiply the norms and the inner product by 65. This proves the displayed inequality, including for subfamilies independently chosen on each side.

**One-sided bounds.** Now assume rank 38 and within each chosen diagonal all distinct pairs are long (r≥19). Independently on each side m,n≤18 by the [all-palette short-pair theorem](../2026-12-25-rank38-all-palette-short-pairs/README.md). The [norm-five six-space kernel](../2026-12-25-rank38-common-positive-residue-cost/README.md#a-finite-inequality-with-a-genuine-diagonal-two-kernel) uses just rank 38: every multiset of m norm-five vectors costs at least m²/3 including diagonals. Each diagonal costs 2. Off-diagonal cost is r−19 exactly, since 19≤r≤25. Hence the P factor is at most
~~~
 A(m)=1186m² - 130[19 binom(m,2)+max(0,ceil(m²/6−m))].
~~~
The H factor has the same formula. If every mixed K≤k<751/65, or every mixed K≥k>751/65, then (65k−751)²m²n²≤A(m)A(n). Checking the 18 possible values on each side gives m+n≤18 in the mixed case for k=10 or 13; the bound is 15 for k=9 or 14. No assumption excluding 018 was made. For one fixed c, at most four of its opposite long-family partners have K≤4; at most five have K≥19. Apply the same inequality to each selected part, not to an average of the two opposite tails.

**One intermediate overlap, not a disjunction of unrelated tails.** On all the good fields in each square put an edge between any same-diagonal short pair (r≤18) and between any opposite-diagonal pair with **5≤K≤18**. Any independent set on one side has size at most 18. If it has both sides, fix one vertex on H: its P-neighbors in the two allowed tails together number at most 4+5=9. Fixing a vertex on P likewise gives n≤9. Thus the independence number is at most 18 on each of the 2079 physical squares, not 18 on each of 4158 diagonals. Separately, replacing the middle interval by K≥11, or separately by K≤12, again gives a graph with independence number at most 18, but these two counts alone do not force an individual pair with K=11 or 12.

Let B count good fields and S the total number of true same-diagonal short unordered pairs in this population. Let T count the different actual *unoriented translations* ±(b−c) among all opposite pairs in the middle range 5…18. Then, for every integer l≥1,
~~~
 l S + T >= l B − 37422 binom(l+1,2).
~~~
Indeed, remove at most S vertices (one endpoint per short edge) to remove all same-side shorts in the entire graph. Apply the independent-set bound and the balanced complement-Turán count to the remaining fields, separately on each square; the usual tangent on its 18 bins gives at least l(B−S)−2079·18 binom(l+1,2) intermediate edges. Their translations are **globally distinct up to sign**: the signs of the four double positions identify the two diagonals; away from the four doubles the difference is 0 or ±1. Orient the difference consistently with a prescribed diagonal of each square. In two representations by (b,c),(b′,c′) of the same difference, the negative set of b is the disjoint union of locations fixed by the difference (including H) and the K common negatives, where the difference vanishes. Also K is fixed by ||b−c||²=82−2K. If the representations differ, r(b,b′)≤K≤18, impossible after deletion. The same reasoning does not allow identification of the full undeleted number of pairs with T.

For each translation let u=D_P−(b−c), v=D_H+(b−c), D_X=(3I−A)1_X. They have charge two and norm squared 76−2K: D_P²=D_H²=50 and D_P·(b−c)=28. At P,H, u has (+1,+1;0,0) and v has (0,0;+1,+1). Marking the indicated two nonadjacent +1 positions recovers the square and its oriented difference. Thus each distinct translation has two different, nonreused **raw** charge-two, norm-40 to 66, positive-pair flags. This does not identify these fields with signed-unit fields, nor give an upper bound by unmarked shell sizes.

The numerical example B≥86373 would imply 2S+T≥60480, not T≥60480; no such population is asserted without independent assumptions. Run `python3 -IB verify.py` for the exact projector, kernel rounding and finite comparisons. No LP or third-party dependency.
