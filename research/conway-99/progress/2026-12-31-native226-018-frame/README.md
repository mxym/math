# A native 22-set against an 018: exact 226 owners and a two-sided 028 refund

Zhang, Yongxian

Work in any hypothetical rank-38 Conway graph. All palettes are allowed, including genuine 026 and 226. Write C for a native Hoffman 22-coclique and b for an unoriented genuine 018 axis (nine positive, nine negative; each shore independent). Distinct native 22-sets intersect in 1 or 8 points; this uses the rank-38 exclusion of the native Fano. No arbitrary nonnative 22-sets are added. The native pairing gives |χ_C·b|=0 or 7.

**Physical contact.** If the absolute pairing is seven choose the unique sign b with χ_C·b=7. The field Y=b−χ_C has charge 2 and squared norm 18+22−14=26, so is a unit 226. (A nonunit double would shift to an impossible short shell.) Its two positives P are outside C and are in b's independent positive shore. Of the 24 negatives D of Y, exactly 15 are in C; the other nine form the negative shore of b. The other seven points of C are zeros of Y, all positive in b. Conversely fixed Y,C recover b=Y+χ_C. Define r(Y) as the number of these contacts. If P is an edge, r(Y)=0. Otherwise each point of P sees eight D; a point of D has as many D-neighbors as P-neighbors, by A Y=−4Y−4. Write c=|D∩N(p)∩N(q)|≤2 for P={p,q}. Thus D induces eight edges and exactly c vertices of degree two. Let G be the true 226 count, and G₂ its nonadjacent-positive subcount with c=2.

**Capacity.** Suppose distinct C_i give the same Y. Their subsets D_i=C_i∩D of size 15 intersect in at least six, so |C_i∩C_j|=8. Five contacts would require at most 80 pair incidences inside D, but 75 memberships on 24 sites have at least 81. For four contacts the corresponding bounds meet at 48, making twelve sites occur twice and twelve three times. Each threefold site shares a C_i with every other D site, hence is isolated within D. Yet at least 2·8−2=14 sites have a positive neighbor, hence positive D-degree. Thus r(Y)≤3.

Let A_i=C_i\D_i and B_i=D\D_i. A zero in two A_i has no neighbors in P (it is positive in each b_i) and hence exactly four neighbors in D. They would all lie in B_i∩B_j, of size at most two, because C_i and C_j are independent. Consequently the seven-element A_i are disjoint and |B_i∩B_j|=2. Both B_i and its complement inside D are independent, so every edge of D has complementary membership strings across the B_i.

For three contacts let t=|B_1∩B_2∩B_3|. Exactly 6−2t sites occur in at least two B_i. Every one of the eight D-edges has precisely one endpoint in that set, whose total degree is at most 6−2t+c. Hence t=0,c=2; the six sites with two memberships are all active and include both degree-two centers. In particular r(Y)≤2 except in this necessary c=2 structure. No existence is asserted. The exact total number M of |χ_C·b|=7 incidences therefore satisfies M=Σ_Y r(Y)≤2G+G₂.

**Exactly two owners.** Let Z range over the native unit 028 axes χ_C−χ_C′ from intersect-eight pairs of native 22-sets. These axes are different for different unordered native pairs: each size-14 shore identifies its native 22-set, as distinct native sets meet in at most eight. Let Q count the actual unordered genuine 018 splits on these axes, choosing signs so b−b′=χ_C−χ_C′, with b·b′=4. Sign and field exchange together do not create another split.

Each split satisfies b·(χ_C−χ_C′)=14 and b′·(χ_C−χ_C′)=−14. All four individual pairings are in {−7,0,7}, so the ordered pairs are (7,−7) and (−7,7). Hence
```
Y₊ = b−χ_C = b′−χ_C′,      Y₋ = −b−χ_C′ = −b′−χ_C .
```
Both are true 226s, each receiving the two specified contacts. They are distinct, since equality would give 2b=χ_C−χ_C′ with squared norms 72 and 28. Conversely two contacts at a single Y recover its native pair and its 018 split by subtraction. For a fixed split these two displayed assignments exhaust the choices: after orienting χ_C−χ_C′ the only remaining symmetry is (b,b′)↔(−b′,−b). This proves
```
2Q = Σ_Y binom(r(Y),2) ≤ G+2G₂ .
```
It is a count of actual owners and genuine splits, not raw 028 or 226 fields. In particular the reserved axes have no 018 splits when G=0, as in earlier no-226 applications.

**How to refund the reserved inventory when G>0.** In the additional absence of ordinary 016 and at least one of true 020,024, use the [orthogonal native 028 bounds](https://github.com/mxym/math/commit/18325fe0fb57390bdbddf0a81864853e5a0d4913). Write H=C028/2 for all native axes, h=6S₀−E₀ for their true nonunit count, q for the number of distinct reserved axes, a for the number of native 018 splits, U for the native orthogonal split-pair count. Each special axis has n≤3 splits, since it is unit. The other unit axes have cap 3 and actual nonunit axes cap 6. Consequently
```
q+h ≤ H,       a ≤ 3(H−q)+3h+Q,       U ≤ 3(H−q)+12h+Q,
2U−2j a+j(j+1)(H−q)+2jQ ≥ 0   (j≥0 integer).
```
The U bound uses binom(n,2)≤n on the special axes. The last bound sums (n−j)(n−j−1)≥0 on the remaining axes and restores the removed n's. One may use the upper bound (G+2G₂)/2 for Q. These cap-3/6 consequences, unlike the exact two-owner identity, require the indicated marker absences.

**A soft real-frame bound without any missing marker.** Choose any n≤J native sets and let e count their intersection-eight pairs. Let N count all genuine 018 axes and S₂=324N+2Σj²a_j their second-frame sum. In the 44-dimensional real eigenspace sum the outer products of one b per axis to get T, and of each u_i=3(χ_C−(2/9)1) to get R. Then tr T=18N, tr T²=S₂, tr R=154n. The scalar products of distinct u_i are −35 or 28, giving tr R²=22491n+1225n²−882e. Finally tr(TR) is 441 times the number of actual selected contacts, at most 441(2G+G₂). Applying 44·tr((T+xR)²)≥(tr(T+xR))², the sum-of-squared-eigenvalues bound, gives for every rational x≥0
```
S₂−81N²/11 + x[882(2G+G₂)−126nN] + x²[22491n+686n²−882e] ≥ 0.
```
The inequality uses an upper bound on the mixed trace, and thus has the stated direction. If e is not available, replace it by its integer lower bound from distributing 22n memberships on 99 sites: for 22n=99l+r the numerator 99l²+r(2l+1)−22n−n(n−1), divided by 14 and rounded up (or zero if smaller), bounds e below. For n=0 the displayed inequality reduces to the usual full-dimensional Welch bound. This does not assert 018 is perpendicular to native sets when 226 occurs.

Run `python3 -IB verify.py` for the exact finite count, orientation, refund and trace arithmetic. The combinatorial proof and the two inverse formulas above do not rely on a solver or a constructed graph.

