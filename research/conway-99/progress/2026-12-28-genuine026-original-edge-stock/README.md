# The actual internal-edge stock of true 026 axes in the original rank-38 coordinates

Zhang, Yongxian

Let T be the number of actual unoriented, signed-unit, neutral norm-26 axes. For each such axis y, let e(y) be the number of edges internal to one of its two 13-point shores (both counts agree by the field equation). Let E26=Σ_y e(y), counting one shore, not two. Let g=G121 be the number of all genuine **positive-charge-one** norm-21 fields (not unoriented directions at an edge). In the original 221-coordinate normalization one has

    2 E26 = 238392 a478 − 12 g.

In particular, for the two-direction 121 / through-016 ledger, the total true-026 payment is at most

    min(28 T, 7 E26) = min(28 T, (7/2)(238392 a478 − 12 g)).

These are necessary bounds, not an exclusion. They work regardless of the presence of genuine 018 and 337 and of native colors. The identification of the physical edge stock and the star argument below are graph-theoretic at any rank; the coefficient involving a478 is written in the rank-38 atlas normalization.

**Literal raw stock.** Count all ordered choices of an oriented raw neutral norm-26 field and an unordered physical edge with both field values exactly +1. This is neither the number of all axes nor a count of edges incident with +2. The [original atlas](../2026-12-21-rank38-six-type-convex) canonical marked-edge representative is [−7,89,2,2]; it has W coefficient index 478 and no C entry. Thus the raw total over 693 edges equals J_raw=693·344 a478. Each actual signed-unit axis contributes 2e(y), because its two orientations expose both shores.

**Remove the nonunit axes without losing an orientation or an edge.** Use the [rank-free inversion](https://github.com/mxym/math/commit/5f21abfdbdc2d6eb9e20c8302c4f9a57eabd22f2), or its [published isolated-star normal form](../2026-12-26-rank38-three-genuine-absences-no-hoffman). All nonunit axes consist precisely of 3g one-double axes and g opposite-double axes. A one-double axis has a unique orientation z=d_p−c with positive double +2 at p, an isolated positive of the genuine 121 field c. A positive single of z is exactly a c-negative point not adjacent to p. These ten are independent, since the negative shore of c is independent. The negative singles of z are the four other positives P0,P1,P2,P3 of c and the eight zero neighbors of p. The latter are M0,...,M5 and u,v in the [rooted star](../2026-12-26-121-positive-star-code): M_i is matched in N(p) to a c-negative tip Y_i, and u,v are matched to each other. The only edge between zero neighbors is uv. The only edge among P0,...,P3 is the primary edge P0P1. Their parent pairs in N(p) are (Y0,Y1),(Y2,Y3),(Y4,M_a),(Y5,M_b), hence the only interclass edges are P2-M_a and P3-M_b. These four edges are all charged once by −z and none by z; each one-double axis contributes four, for 12g in total.

If the axis has two opposite doubles, each of its two orientations has the form d_p−c with a genuine charge-one 121 field c and p an endpoint of its primary positive edge. Explicitly if the other endpoint is q, then (d_q−(d_p+d_q−c))=−(d_p−c); d_p+d_q−c is its genuine reflected 121. All positive singles belong to the independent c-negative shore, in both directions. Neither orientation contributes. This proves the equality.

The [rank-free through-source tariff](https://github.com/mxym/math/commit/42d5700fd5a54d9495b2b65bb103dba849256728) gives respective payment limits 0,2,10,18,28 for e=0,1,2,3,4. The comparison with 7e and the constant 28 is pointwise on the very same true axes. No 026 payment may be added a second time under another bank's name.

Replay: `python3 -IB check.py` from this directory in the repository, or pass the path to the published six-type replay.tar.gz. The checker validates the byte identity of the raw source, reconstructs its orbit key, and tests the count of named rooted-star cases. The proof of the underlying graph normal form is in the cited earlier results, not inferred by counting the 21 labels.
