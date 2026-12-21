# One tight-six shape, with disjoint supports, on every 337 shore without unit 026

Zhang, Yongxian

Let b be a 337 in a hypothetical SRG(99,14,1,2), and suppose there is no signed-unit 026. A **tight six-set** T consists of six negative sites of b spanning seven edges. Every tight six-set has shape **(1,3,3)** (three paths between its poles, lengths measured in edges), and *any two tight six-sets are vertex-disjoint*. There are at most five on the entire negative shore. No rank, component-size or negative-triangle hypothesis is imposed. Local absence and eligibility in a fixed maximal extension suffice as in the [tight-six transfer](SIX.md).

**A 121 neighbor identity.** The cited transfer shows that T is either a (1,3,3) or a (2,2,3) theta. Put D=3I−A and u=b+1+D1_T. Its only doubled entry is −2 at an original zero z that sees three sites in T, and v=u+De_z is a signed-unit 121 with z an isolated positive. Call a T-site **selected** if it is adjacent to z. On T, u_i=3−deg_T(i). At an original negative outside T it is −h; at an original zero it is 1−h; and at an original positive it is 2−h, where h counts neighbors in T. Each original positive has h≥1 because u has no positive double.

Let K be an unselected T-site of degree two. Then K is positive in v and is nonadjacent to z. The [121 positive-pair count](../2026-12-20-unit-26-37-transport.md#the-charge-one-obstruction-to-a-doubled-entry) says z shares exactly one negative with an isolated positive K and exactly two with a positive-edge endpoint K. Therefore, in both cases,
```
(number of positive neighbors of K in v)
+ (number of nonnegative common neighbors of z,K in v) = 1.
```
A degree-two T-neighbor of K contributes exactly one to the sum: it is positive if unselected, a zero common neighbor if selected. Poles contribute zero (unselected poles are zero but do not see z; selected poles are negative). An original negative or zero outside T adjacent to K has u≤0 and cannot contribute: if adjacent to z it becomes negative, otherwise it is not positive. An original positive adjacent to K has u=1 exactly when its only T-contact is K. It then contributes one regardless of selection by z; if it has at least two T-contacts it contributes none. Hence, for every such K,
```
# degree-two T-neighbors of K
+ # original positives whose only T-neighbor is K = 1.                 (*)
```

**No (2,2,3).** Each pole has degree three in T and so has an original positive neighbor: its full negative degree is 2 plus its number of original positive neighbors. In a (2,2,3) theta the two nonadjacent poles already share both short-path midpoints, and cannot share a positive. Thus each original positive touches one of the two poles. Neither can have a short-path midpoint as its only T-neighbor. Either midpoint has no degree-two T-neighbor, so (*) forces it to be selected. Both midpoints cannot be selected: they already share the two poles, and z would be a third common neighbor. This contradiction excludes the whole shape.

**Disjointness and packing.** By the [tight-set intersection theorem](PACKING.md), two distinct tight sets intersect in at most two sites, and an intersection of size two requires shape (2,2,3) on both. Thus two remaining tight sets meet in at most one site. Any shared site would use at least two distinct negative neighbors in each of the two sets, so would have full negative degree four, be internal in each theta, and be adjacent to both original positives. But an internal site on a (1,3,3) theta has two common T-neighbors with its opposite (nonadjacent) pole: one through the pole edge and one through its containing long path. The opposite pole has at least one original positive neighbor, which would be a third common neighbor. This rules out even a single shared site. In particular there are at most floor(35/6)=5 tight six-sets. The same argument shows no internal site of any remaining tight set is adjacent to both roots.

The previous triangle charging proof shows all six vertices of a (1,3,3) tight set are uncovered by negative triangles: none of its edges can lie on such a triangle, and its internal four-cycles rule out a triangle corner at any of its sites. Consequently, writing a for the number of tight six-sets and θ for the number of all-negative triangles,
```
6a+3θ≤35,    a≤2(7−θ),
```
the second bound being the prior uncovered degree-excess inequality with no (2,2,3)s left. These bounds do not assert that any tight set exists.

**Location of the exceptional zero in the remaining shape.** In a (1,3,3) theta the exceptional zero z cannot select a pole. If it selected pole A, it could not also select either internal vertex on the B-side, since A already shares two T-neighbors with each such vertex. If it also selected B, no internal vertex could be a third selection, by the same argument at B. If it missed B, both A-side internal vertices would have to be selected, giving the edge Az two common neighbors. Thus z selects three of the four internal vertices, inducing exactly one edge. The fourth internal vertex is another isolated positive of the transferred 121: its only degree-two neighbor was selected, and (*) leaves no original positive whose only T-contact is that vertex. Nothing here rules out this last shape globally.

## An injective marked transfer and a population bound

Let U121 count genuine charge-one cost-21 markings. The total number of tight-six flags (b,T) satisfies
```
sum_b a(b) ≤ 6 · U121.
```
In fact the map (b,T) ↦ (v,z,K) is injective, where z is the exceptional zero and K the one unselected internal vertex. The two are distinct isolated positives of the 121, so there are only 3·2 ordered choices for each v.

For the inverse bound, an isolated positive of a 121 sees six independent negatives and eight zeros; its seven matched neighbor pairs therefore contain exactly one zero-zero edge. Call its endpoints F,G at z. These are exactly the selected internal pair joined in T. The third selected internal W is the unique nonnegative common neighbor of z and K, since W is the mate of K on the other long path and the 121 pair count gives exactly one negative and one nonnegative common neighbor. Thus the four T internals F,G,W,K are fixed.

There are just two possible pole matchings, according as the pole attached to W also sees F or G. For the first choice W and F already share z, so their other common neighbor, if it exists, uniquely determines pole A. Then A and G already share F, so their other common neighbor uniquely determines pole B. Test the required T-edges; the opposite choice works the same way. Both choices cannot be valid: their alternative poles A',B' would be attached respectively to W,G and K,F instead of W,F and K,G. They are outside the first T. Same-end pole equality would give the adjacent pair F,G a second common neighbor besides z; cross-end equality would make the first pole also adjacent to its opposite internal K or W contrary to the induced theta. In the first input b=v−d_z−1−D1_T, each alternative pole, having v=0, missing z, and seeing two first-T internals, would therefore be positive. But A',B' are adjacent and both positives of a 337 are nonadjacent. This proves uniqueness of the pole matching as well. With T determined, the formula recovers b. The result also holds among the eligible fields inside a fixed maximal extension; it does not say any particular 121 has six preimages.
