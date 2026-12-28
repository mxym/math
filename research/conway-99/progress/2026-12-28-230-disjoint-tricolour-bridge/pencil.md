# Angle-one contacts at a nonedge form components of order at most three

Zhang, Yongxian

Assume that genuine 018 and 026 are absent, with no assumption on 125, 228, or 230 and no rank restriction. Fix a physical nonedge ac. For each unoriented ordinary 016 that covers it on opposite shores, choose the representative x with x(a)=1 and x(c)=-1. On these t representatives join a pair exactly when their ordinary signed inner product is +1. Every component is an isolated vertex, a single edge, or a two-edge path.

Let delta=d_a-d_c, of norm squared 42. Each representative has inner product 14 with delta. For m distinct representatives let Z be their sum minus delta. Thus Z is a neutral integral field, Z(a)=m-3, and

    Z² = 42 - 12m + 2 sum_{i<j} x_i·x_j.

The smallest nonzero neutral norm is 14. Every neutral field of square 16 or 18 is signed-unit, by translating at a putative double: the resulting charge-one norm is at most 18+23-28<21. The ordinary pair products are in {0,±1,±2,±4}: magnitude 3 forces a genuine 026, and the rank-free higher-angle bounds apply. See [the angular inputs used in the global 230 root theorem](../2026-12-26-230-roots-global/README.md).

For a two-edge walk x--y--z with distinct endpoints write j=x·z. The displayed square is 10+2j. Even at j=-4 this is positive, and j<=1 would put it below 14. Value 4 would give a genuine 018. Hence j=2, and Z is a genuine Fano. In particular the graph is triangle-free. For three neighbors of a common center each leaf pair has product 2; the four-field Z would have square -6+2(3+6)=12 and coordinate +1 at a, impossible. There is no three-leaf star.

For a path on four distinct vertices in order, the two distance-two products are 2 by the same walk rule. If j is the end-to-end product then Z²=8+2j. Nonpositive or small values cannot give zero (Z(a)=1) or a norm below 14. The only remaining spectral value is j=4, yielding a true 016 Z. Its product with either inner path vertex equals 16+1+1+2-14=6. This is impossible for different 016 lines by the spectral ceiling four, and also impossible on a coincident line where the product is ±16. This rules out every length-three simple path, including embedded paths in longer cycles. Together these obstructions prove the component assertion.

**A bound using only D.** Let D be the unoriented 016 stock and B the number of disjoint double-root 230s. At each ac the angle-one graph has at most floor(2t/3) edges. Its +1 edges all qualify for the two K classes in [the actual 125 invoice](price.md); conversely each K pair has exactly one eligible opposite-shore nonedge and appears in one such graph. One physical 016 with eight points per shore and four opposite neighbors per site covers 8(8-4)=32 of the 4,158 opposite-shore nonedge pencils. Summing gives

    3(K_1+K_2) <= 64D,
    2B <= 5K_1+4K_2 <= (320D)/3,  hence 3B <= 160D.

Centre labels are fixed once per unordered physical nonedge (simultaneous reversal of representatives preserves products). None of these inequalities assumes a 020 crown or any unique 228 inverse. They do not exclude these disjoint roots.

**Reproduction:** `python3 -IB pencil_check.py` verifies all admissible scalar products, the four-field path and star obstructions, and every component count up through t=9. The short argument establishes the component claim for arbitrary t.
