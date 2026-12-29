# The two absolute 121 triangle angles sum to at most seven

Zhang, Yongxian

Let ij and ik be two sides of a triangle in a hypothetical SRG(99,14,1,2). Suppose ij admits the two different centered projective 121 directions u,v, and ik admits a direction z. Independently of rank or any absent fields,
```
                |z·u| + |z·v| ≤ 7.
```
In particular the pairs (5,5), (5,4), (5,3) and (4,4) cannot occur in either order. For the two-by-two absolute angle matrix when both sides are double, this bound applies to every row and column. It does not forbid either 4 or 5 singly.

**Wing contribution.** At ij the two dark six-cycles of u,v are disjoint and anticomplete by [the all-rank two-direction theorem](../2026-12-21-all-rank-two-direction-cap/). Each centered direction is half-unit on the two exclusive twelve-site wings and has six further signed dark sites, with no other nonzero coordinates. For either sign choice u±v there are exactly six nonzeros (units) on each wing. Indeed each physical matching across the ij wings pairs opposite half-signs for both 121s, since the 121 negatives and the reflected negatives are independent. The two wings therefore contribute the same amount to u·v. The disjoint darks contribute zero, and u·v=0, so the twelve shared half-products on either wing must split six agreeing and six disagreeing. This is also the [published component description of the two 024 companions](../2026-12-24-double121-true024-independent-line-cap6.md).

The support of z meets those wings only on the i-wing: its k-wing is disjoint from the i- and j-exclusive wings, and its darks are blind to the entire root triangle. The same blindness holds for the old darks. Thus the wing part of z·(±u±v) has absolute value at most 6/2=3.

**At most four common darks.** Let C be the physical dark six-cycle of z, and U,V those of u,v. If at least five of its sites are in U∪V, their induced subgraph is connected (a cycle with at most one vertex removed). There are no edges between U and V, so at least five must belong to one, say U. Each 121 direction pairs the twelve tips of the i-wing in a perfect matching, via its six darks: every dark sees its two opposite-signed tips, and every tip sees one dark. Any shared dark gives the very same tip pair, and each tip pair uniquely determines its dark because the two nonmate tips already share the root i. See [the shared-root triangle frame](../2026-12-24-121-triangle-dark-nine/README.md). Two perfect matchings on twelve sites agreeing on five edges agree on the sixth. Hence C=U. Signs alternate along the induced connected C6, so after a possible global reversal z=u on all six darks. The sign of each i-wing tip is determined by its unique dark neighbor, so z=u also on the shared wing. They have no other common support: the ordinary product would then be 6+12/4=9, contradicting the all-rank individual bound |z·u|≤5 from the cited triangle frame. This proves |C∩(U∪V)|≤4.

Now choose the signs in ±u±v to realize |z·u|+|z·v|. The common dark contribution is at most four and the wing contribution at most three. The same proof also bounds the absolute product of a centered adjacent-edge ray with **each** of the two physical companion 024s by seven. On a face without true 127, individual angle three is independently excluded by [the marked-127 theorem](../2026-12-29-allrank-triangle-angle3-genuine127/); this absence is not needed in the present proof.

Run `python3 -IB verify.py` for the finite matching, connectivity and signed-wing arithmetic checks. The deduction is a physical all-rank theorem, not an experimental assertion from a sample catalogue.
