# Choosing the deleted endpoints after anchoring forces thirteen common two-neighbors

Zhang, Yongxian

Suppose there are 33 genuine unoriented Fano axes in a station-rank-38 SRG(99,14,1,2). There is a subfamily of at least **30** with all pairwise absolute products in {1,2}, containing two anchors and at least **13 other axes** of absolute product two with both anchors. The mutual products among the thirteen need **not** all be two. This is a reduction for a finite-geometry search, not an exclusion of 33 axes.

Let h count the pairs at absolute product four and let z count physical vertices on no Fano support. The bound improves to **14** other axes if h≤1, or h=2 with z≥1, or h=3 with z≥3. The two anchors can have absolute product one or two. The assertion concerns the existence of some anchor pair, not a prescribed one.

## Counting before deletion

Use the [support and blind-set bounds](../2027-01-01-fano-five-at-a-vertex-33-total-510/) and the [deficit-graph bound](../2027-01-01-fano-33-defect-graph/). In particular four-contacts form a matching H of h≤3 edges. At each physical site let k be the number of Fano supports there and δ=5−k. The deficits sum to 33 and take values 0,1,2,3,5. If n₁,n₂ count deficits one and two, then n₁+n₂+h≤8. Hence

    Σ δ² = 3·33 − 2(n₁+n₂) + 10z ≥ 83 + 2h + 10z.

On the 33 axes form the graph B of absolute-product-two pairs. Write d(f) for the degree in B and r(f) for the degree in H. On the 14 sites of the support S_f, every other axis contributes 1,2,4 incidences according as its absolute product with f is 1,2,4. Therefore

    Σ_{x in S_f} δ(x) = 70 − 14 − 32 − d(f) − 3r(f)
                      = 24 − d(f) − 3r(f).

In particular d(f)≤21 for each endpoint of H. Summing over f gives

    Σ d(f) = 24·33 − 6h − Σ kδ = 627 + Σ δ² − 6h ≥ 710 − 4h + 10z.

Let C(x,y) be the common B-neighborhood of two distinct axes, counted for unordered anchors. As binom(d,2)≥21d−231 for every integer d, we have

    Σ_{x<y} |C(x,y)| = Σ_f binom(d(f),2) ≥ 7287 − 84h + 210z.

## Deletion adapted to the chosen anchors

Discard the h anchor pairs in H, losing at most 21h incidences. For any remaining anchor pair x,y retain both anchors and delete exactly one endpoint of every edge of H. An edge incident to an anchor must lose the other endpoint, which cannot be in C(x,y). From every other edge delete a nonmember of C(x,y) if possible. The choices are compatible since H is a matching. Thus exactly one common neighbor is lost per edge of H contained entirely in C(x,y).

For a fixed edge uv of H this loss is incurred for at most binom(|C(u,v)|,2) anchor pairs: both x and y must be common B-neighbors of u and v. This is at most binom(21,2)=210. The retained common-neighbor counts, summed over all 528−h eligible pairs, therefore total at least

    7287 − 84h + 210z − 21h − 210h = 7287 − 315h + 210z.

The minimum is 6342, greater than 12·528. Some anchor pair thus retains at least thirteen common two-neighbors in its own subfamily of 33−h axes. The same comparison against 13(528−h) gives the fourteen-neighbor cases stated above. Crucially, we average scores obtained by possibly different deletions and take only the best witness; no single deletion is asserted to work for all anchors.

Run `python3 -IB verify.py` for the elementary integer comparisons. The proof itself requires no search or numerical solver.
