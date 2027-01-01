# Charging a short gap to its matched near pair: at most 1,312 black norm-14 axes

Zhang, Yongxian

Consider an SRG(99,14,1,2), without any rank or palette assumption. Let B count unoriented integral +3 eigenvectors of squared norm 14, and Π count unordered induced triangular prisms. Then
```
    19 B + 18 Π ≤ 24948,        B ≤ 1312.
```
The first bound is stronger than the [triangle stock](../2027-01-01-black14-prism-bank/) bound 18(B+Π)≤24948 when B>0. It does not improve the pure upper bound on Π.

Use the same definitions of induced seven-shores and their lifts. Write a₁,a₂ for the numbers of fields with one and two shores, and t₀,t₁,t₂ for the numbers with three shores and respectively zero, one and two edges on the seven double hits D. Then B=a₂+3(t₀+t₁+t₂). A more precise inequality is
```
    4 a₁ + 8 a₂ + 24 t₀ + 20 t₁ + 19 t₂ + 6 Π ≤ 8316.             (1)
```
Only the published [matching theorem](../2027-01-01-three-seven-shores-matching/) and [at-most-one saturated end](../2027-01-01-three-shores-two-saturated/) are needed beyond the triangle stock. In particular there is no assumption that the whole two-edge layer has been excluded.

## One marked occurrence, two sides

In the horizontal cycles of the three wings at each physical triangle, first reserve the 6Π vertices of the 3-cycles over all triangles. Each seven-shore has one marked chord occurrence at each of its two triangles. On a cycle of length at least nine give this mark two units and one more on either side where the next gap is not two. This is affordable simultaneously: each gap is two or at least four, so it pays two as baseline plus a unit at each end in the latter case. On a 6-cycle there is at most one diameter, and if present its two marks get three units each. This is the accounting of the triangle stock proof.

Call the difference from **eight units per shore** its discount. For long cycles this counts its short sides across the two triangles. If there is a 6-cycle at one of the triangles, there is a 6-cycle at the other, and the discount is two. In particular an arbitrary shore costs at least four.

## Each discount uses an actual end in an actual shore

Take a field with three equal-lift shores. In one of them use the notation of the triangle stock: 0 is the center, 12 and 34 the pairs of near leaves, 5 and 6 the far leaves. The seven D sites are labelled by the pairs they see in this shore. Of these the **only** near-near labels are 14 and 23. They see nonadjacent leaves. Labels belonging to different shores are different labellings of the same seven sites.

The four possible short sides at this shore require, respectively, the four edges
```
    D23–D15, D14–D26, D14–D35, D23–D46 .
```
Charge the discount to the first endpoint of its edge. A matched endpoint cannot be charged twice at this shore: the edges displayed for the same first endpoint have different second endpoints, and D induces a matching. In the 6-cycle case the complementary diameter path requires the edge D14–D23. Charge the two units to its two ends, once each, not again as short sides. Thus each unit of discount on the three shores uses a different (nonisolated D site, shore in which it has a near-near label).

## Aggregate the three labellings before taking a bound

A matched site x can be near-near on **at most two** shores. Indeed, by the [double-hit counts](../2026-12-31-three-seven-shores-double-edges/) its neighbours are six in the shores, its D mate, three blind sites and four single-hit sites. If near-near in all three, the six shore neighbours are independent: within a shore its pair is nonadjacent, and the only cross edges are between centers. The neighbourhood of x is seven disjoint edges. The six would need six distinct mates; none can be blind, leaving at most five candidates. This is impossible.

With no edge the total discount is zero. With one edge it is at most 2+2=4. With two edges the saturated-end theorem gives at most one endpoint near-near twice; hence at most 2+1+1+1=5. Subtract these discounts from 24, not from eight: they were counted on the **whole triple**. The 231 physical triangles have 36 wing sites each. Adding up gives (1).

Multiplying (1) by three gives
```
    19 B + 18 Π + 12 a₁ + 5 a₂ + 15 t₀ + 3 t₁ ≤ 24948.
```
Hence B≤1313, but at 1313 only one unit is left and a₂ must vanish. That would make B a multiple of three, a contradiction. No attainability of the new endpoint is claimed.

Run `python3 -IB verify.py` with the Python standard library. It constructs both orientations of the chord at each triangle, checks the endpoint charging on all 127 matchings of size at most two on D, combines the three local service masks, and checks the integral endpoint. It uses the cited saturation theorem rather than repeating its search.
