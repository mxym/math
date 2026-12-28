# Fano angle-one 230 receipts cannot have a root without two distinct angle-three 228 receipts

Zhang, Yongxian

Use the two remaining fourth-branch supports (no genuine 018 or 026, genuine 125 and 230 present; 228 may be present). The local implication does not need a binary-rank assumption. Write C_j for the number of **Fano–ordinary-016 line pairs at absolute inner product j**; this C_1 is not the one-opposition 016–016 count. Use the [odd Fano endpoint transfer](https://github.com/mxym/math/commit/7f0bef89): each angle-one pair has a uniquely oriented ordinary 016 f and one of its Fano's 22-point coclique endpoints h such that w=f−h is a true 230 with independent four-point positive set, and the transfer is injective. Similarly angle-three pairs inject into positive-charge true 228. Let R_1 count all actual 016 roots on the C_1 image (so a doubly rooted image counts twice). Then

```
2 R_1 ≤ C_3.
```

In particular when 228 is absent, **every** angle-one Fano–016 receipt is an actual **rootless** 230. If there are V true 230s, r true 230 roots counted with multiplicity, and T fields with two roots, the current at-most-two theorem gives C_1+r−T−V≤floor(C_3/2). This is a physical compatibility between inventories, not nonexistence of either whole support.

**Endpoint and blind sites.** Denote the Fano sign shores by F⁺,F⁻, their signed difference by F, their union by S and their 15 blind points by B; orient F so h is the indicator of F⁺∪B. For any signed ordinary 016 k, put s=k·1_S. Then k·1_B=3s (dot k with A1_S=2·1_S−2·1_B+2·1, using Ak=−4k), and |s|≤2. Its eight positive and eight negative sites are each independent; every one has exactly four neighbors of the opposite sign on its own 016. Every point of F⁻ avoids every blind point.

For the source f the angle-one transfer has s=1 and f·h=4; no negative of f belongs to h. Thus precisely three f positives are blind, one f positive is in F⁺, and the numbers of f positives and negatives in F⁻ are equal. Two f negatives in F⁻ would each need four positive neighbors in the same five nonblind f positives. Those two four-sets intersect in at least three points, impossible in the 99-graph. Consequently at most one of f's positives is in F⁻.

**Trade a true root against the same coclique.** A root on w has w=d_a+d_b−g−k for ordinary oriented 016s g,k with a,b distinct shared positive stations of w,g,k. Since w's positive shore is independent, a,b are nonadjacent, and they are positive in f and outside h. At an outside site t the Hoffman endpoint h has four neighbors there, so h·d_t=−4. Dotting the root identity with h gives (g·h)+(k·h)=22−4−8=10. Each summand is at most six since a,b are positive and not in h. Thus the only possibilities are 4+6 or 5+5 (up to order).

Let l be either mother, with m=l·h≥4. The field l−h has charge two and squared norm 38−2m≤30. A negative entry in h of l would give coordinate −2 at x. Adding d_x then has charge three, squared norm (38−2m)+3≤33 and coordinate +1 at x. A charge-three integral field has sum −33, so its squared norm is at least 33, with equality only for entries zero and −1, impossible. Thus none of the negatives of l is in h, and exactly m of its eight positives are there. With s=l·1_S the number of blind positives is 3s, the F⁺ positive count is m−3s, and l·1_{F⁻}=4s−m. In particular 0≤3s≤m and l·F=2m−7s.

* For m=5 or 6, s=0 cannot occur: the nonzero neutral integral −4 field l−F would have square 30−4m, at most 10. Here is a short elementary check independent of any short-vector catalogue. Any nonzero neutral integral −4 field of square ≤10 has absolute mass at most five on each side. A station of magnitude ≥2 would require at least eight units of opposite mass among its neighbors. So the field is signed-unit, every shore size is at most five, and every site needs at least four neighbors of the opposite sign. Select two sites of one shore; their two four-subsets in at most five stations share at least three neighbors, contradiction. The fields l,F have different norms, so their difference is nonzero.
* If m=6 and s=1, F⁻ contains at least two negatives of l, and the three blind positives leave only five possible opposite neighbors for each. This is the identical forbidden four-of-five configuration.
* If m=6 and s=2, six of the eight l positives are blind. No l negative on F⁻ can then have the four required 016 neighbors. Since l·1_{F⁻}=2, the two remaining positives are both on F⁻. These are precisely a,b because m=6 and a,b lie outside h. But a,b are both positive in the original f, which has at most one positive in F⁻. This rules out m=6 entirely.

Both mothers therefore have m=5 and s=1. Each has l·F=3, with h precisely its preferred endpoint in the angle-three transfer. The two fields u=g−h and v=k−h are genuine and distinct independent-positive 228s (g,k have inner product 2 and cannot coincide). Exchanging the displayed equality gives

```
u = d_a+d_b−f−k,             v = d_a+d_b−f−g.
```

Thus each is paid **at an actual blue 016 root**: f,k and f,g all contain a,b positively, and their products are +1 (the neutral sum d_a+d_b−u has square 50+28−44=34). They are not merely potentially available abstract 228 counts.

**Why no C₃ can pay twice.** Given either angle-three receipt u, recover its source g and Fano endpoint h by the odd endpoint injection; equivalently start directly with that particular Fano–016 line pair. The [all-rank shared-root exclusion for 228](https://github.com/mxym/math/commit/0870c0841863ffec1b4dc9b813b26b06c21f8c72) and its three positive sites give at most one unordered positive root pair. At this fixed a,b the two parents of a blue root are themselves unique: if f+k=f′+k′ then f·(f+k)=17, whereas neither summand equal to f could contribute more than four by the ordinary-016 angular bound. Subtract to recover the other parent as well. The two roots' parents have different endpoint products: one is 4 (the original f), the other 5 (k). We recover w=f−h, its marked root a,b, and both original mothers g,k. Therefore distinct root incidences cannot reuse a C₃ receipt, completing the two-to-one inventory bound.

Reproduce the small integer cases and incidence cardinalities with `python3 -IB verify.py`. No optimizer is involved.
