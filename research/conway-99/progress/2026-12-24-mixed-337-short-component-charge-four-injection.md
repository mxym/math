# Distinct charge-four root tickets for the pairs of short components at a mixed slot

Zhang, Yongxian

Work on any actual SRG(99,14,1,2), with no absence assumption. At each anchored slot s=(p,Q) of the (possibly trimmed) unrestricted 016/018/026/337 cover, fix a single retained oriented neutral u. Thus u(p)=1, its four negative neighbors of p are exactly the independent set Q, its other neighbors of p are zero, and ||u||²=2m with m=8,9,13. A slot occupant b below is a genuine 337 field with b(p)=1, zeros on Q and negatives on the other ten neighbors. Write
```
r_ij = ||b_i−b_j||²/2,
h_i=b_i+u−d_p,   D_i=(||h_i||²−22)/2.
```
Take the components in the actual graph of slot occupants, with an edge when r_ij≤19, before removing or identifying any occupant. In particular if two occupants in different components are linked via another actual occupant that contradicts the component definition. One may pick any one representative per component. Every distinct pair has r_ij≥7 by the neutral norm floor, and every pair in different components has r_ij≥20.

For each unordered pair in different components form the actual field
```
W_ij = d_p − 1 − u − b_i − b_j.
```
Its charge is 4 (the constant 1 has charge −9), W_ij(p)=−1, and the complete N(p) values are −1 on Q and zero elsewhere. Thus the ticket (W,p) reads the slot Q from its four negative neighbors, recovers the preselected u, and fixes the literal vector sum S=b_i+b_j. For the norm, b_i·u=1+D_i−m by expanding ||h_i||²; ||d_p−1||²=144 and (d_p−1)·(b_i+b_j+u)=99 from the station charge, sum and p-evaluation. Therefore
```
||W_ij||² = 98−2m+2(D_i+D_j)−2r_ij.
```
Since every charge-four integer vector has sum −44, its norm is at least 44, independently recovering r_ij≤27−m+D_i+D_j. The new point is inverse multiplicity, not this cost lower bound.

**The rectangle inverse.** If c+d=S is a second unordered physical decomposition in this slot, either both decompositions coincide or all four fields are different. Their norms all equal 37, so (b_i−c)·(b_i−d)=0: after subtracting S/2, use the equality of both centered radii. Thus r_ic+r_id=r_ij; the lengths on the opposite sides of the rectangle coincide as well. If r_ij≤26 then each summand is at least 7 and hence at most 19. All four fields would belong to one actual component. Therefore a true cross-component pair with r_ij≤26 is uniquely determined as an **unselected physical pair** by the ticket. 

For every grade there is a bound r_ij≤28 at a common slot: the common p and ten fixed negatives contribute 11 to the product; the second positive of each field can contribute at worst one opposite sign each. All other contributions are nonnegative. Hence b_i·b_j≥9. Throughout this larger interval, a second decomposition of S must still have a short side (otherwise both summands would be at least 20). The equal opposite short side puts c,d in the *same two components* as b_i,b_j, respectively or exchanged. Thus **no two distinct unordered component pairs can use the same (W,p)**, at any grades. With one preselected representative per component this is an actual injection of all their unordered pairs. We do not assert uniqueness of the unselected physical pair at distances 27 or 28. A purported collision from a different slot does not bypass the proof: (W,p) itself determines Q and the predetermined u. Counting W without the station p would require a separate bound on usable p.

For example two different components represented by grade 226 (D_i=D_j=2) have r_ij≥20. For m=8 the only possibilities (r_ij,||W||²) are (20,50),(21,48),(22,46),(23,44). For m=9 they are (20,48),(21,46),(22,44). For m=13 the upper bound is 18, so this pair of selected grades cannot occur across components. Every one of the listed pairs lies in the unique-unselected-physical inverse range. These are necessary alternatives, not existence assertions. Cost 44 is an actual negative 44-set; higher raw costs are not silently counted as unit fields.

**Using the global ledger.** Write c_s for component counts (at most three), A for the number of anchored slots and A_3 for those anchored slots with three components. If J_T counts actual (charge-four cost-T field W, actual station p with W(p)=−1 and its open neighborhood consisting of four independent negatives and ten zeros), then
```
Σ_anchored binom(c_s,2) ≤ Σ_T J_T,
Σ_anchored c_s ≤ A + Σ_T J_T − A_3.
```
This controls extra components, not A itself or every internal forest edge. For a selective variant retain the complementary K_i charge-two tickets of [the unrestricted component packing](2026-12-24-unrestricted-global-mixed-component-packing.md), whose costs are K_i²=4m+18−2D_i. For an actual cross-component pair
```
K_i²+K_j²+W_ij² =134+6m−2r_ij ≤94+6m.
```
Pay cheap representatives (K_i²≤46) by their own distinct tickets. If t≥1 expensive representatives remain in a slot, pay one by the prior (h_i,u) fallback and the other t−1 by the W tickets of the edges of any tree on the expensive representatives. The injections above make these W tickets globally non-repeating. This only uses the original K and fallback receipts on disjoint representatives, and counts charge-four tickets separately from charge-two fields. For m=8 an expensive K requires D=0 (no charge-two cost 24); two are impossible by r_ij≤27−m. For m=9 expensive K's are even costs at least 48, hence the joint expensive-pair W has cost ≤52. For m=13 it has cost ≤76. This changes one from requiring an expensive fallback for every expensive representative to at most one such fallback per slot, at the price of **actual** W stations. One can instead pay all three components by their three distinct W tickets if that is cheaper; do not simultaneously count K or fallback payments for those same components. These are general joint prices, not a numerical rank exclusion.