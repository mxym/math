# Prices of avoiding actual native Hoffman cocliques on 121 edges

Zhang, Yongxian

Write g=G121 and B=G337 for physical fields in positive charge, J for the number of original (residue-zero) Hoffman 22-cocliques. For any chosen original block family put h(e)=number of its blocks meeting the physical edge e; each independent block meets e in at most one vertex. The following bounds require no missing 018,016,026, or 337 unless expressly stated.

By the [rank-free, physical two-direction theorem](../2026-12-21-all-rank-two-direction-cap/README.md) each edge supports m(e) at most 2 reflection lines, hence n(e)=2m(e) at most 4 charge-one 121s, with sum n(e)=g. For each original block H and fixed reflection pair on e the literal 121 angle against -1_H is either -3 or 4: their angle sum is 8-7|H cap e|. Thus exactly one of the pair is extreme if and only if e meets H. This applies to every actual 121 because it is eligible in some extension, its physical reflection stays in that extension and every original H is eligible in it. Adding -1_H sends each extreme to a genuine 337 at its extreme Hoffman angle 19; given that 337, its unique extreme coclique recovers H and the original 121, across all chosen blocks. See [the exact physical incidence argument](../2026-12-21-337-original-coclique-price.md), [the 121 reflection](../../unpublished-neighbor-sieve/shared-norm-18/cost21-hoffman-edge.md), and [global uniqueness](../2026-12-21-337-global-extreme-cocliques.md). Therefore 2B >= sum_e h(e)n(e). The factor two comes only from counting the two fields on each ray; there is no averaging over 7-extensions.

**Any one or two original blocks.** A block meets 308 edges, leaving 385, so 2B >= (g-1540)_+. For two distinct blocks with intersection s (s=1 or 8 at rank 38), exactly 14s+4(22-s)=88+10s edges meet both: the first term counts edges through a common vertex; the other edges run from the first exclusive part to the second, with exactly four from each of the 22-s first exclusive vertices into the second (Hoffman regularity; no such neighbor is common). Consequently the number of edges of weights 0,1,2 respectively is (165+10s,440-20s,88+10s). Filling the lowest weights first at capacity four proves
```
2B >= (g-4(165+10s))_+ + (g-4(605-10s))_+.
```
For J>=2 summing the right side over unordered pairs costs at most 2(J-1)B: each one-block incidence is then counted exactly J-1 times before applying the one-337 inverse. In particular when B=0, any two blocks force g<=700 if s=1, or g<=980 if s=8.

**Whole rank-38 face with three genuine absences.** In the absence of true 016, true 026 and true 337 the [published 221-coordinate exact lower bound](../2026-12-24-rank38-026-redfree-22/README.md) gives physical g>=1088 (raw G026=8g is not assumed absent). Therefore J<=1: **the entire subface with two or more original Hoffman cocliques is impossible, overlap unrestricted**. With J=1 we further have 1088<=g<=1540. The J=0,1 cases are not excluded by this comparison; no whole-face nonexistence claim is made. No assumption on 018 has been used.

**Common-center original four-spread (any B).** Suppose p belongs to the four native Hoffman blocks that partition its 84 far sites into the four disjoint 21-sets H_i minus p. No member of N(p) belongs to the union. Its 14 vertices form seven disjoint matching edges by lambda=1; these seven are exactly the zero-weight edges. Link-to-far edges each hit one block, totaling 14*(14-1-1)=168. The 14 edges through p have weight four. All remaining 504 edges are between distinct far colors (each color is independent), hence have weight two. The weight-by-edge histogram (0:7,1:168,2:504,4:14) yields
```
2B >= (g-28)_+ + (g-700)_+ + 2(g-2716)_+ .
```
If B=0 the only possible 121 positive edges are the seven matching edges at N(p), so g<=28. If also g>0 fix one such edge. Any other original spread center must be the unique common neighbor of its two endpoints (lambda=1), hence is p. This is uniqueness of the **center**, not necessarily uniqueness of the spread at p.

The attached standalone check verifies the closed-form integral price at all 0<=g<=2772; proofs of physical eligibility and inverse uniqueness are the published mathematical inputs above.

