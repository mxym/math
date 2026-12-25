# At every rank a physical 032 has at most four generating 016 parents

Zhang, Yongxian

This is an absolute bound on generating parents of one actual unoriented signed-unit 032, not an assumption about the ambient residue or the palette. In the physical image graph every actual 016 edge gives two distinct 032 endpoints, so the true 032 stock satisfies **2L032≥L016**. The nontrivial input is the [canonical 016 construction and parent inverse](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701). No nine-source or rank-38 result is needed for the four-parent theorem.

Fix the signing g and orient each generating parent f so f·g=8. Its 16-site core has four positive and four negative *selected roots* in the support G of g, where f agrees with g. Its other four positives and four negatives are outside G. Every g site has exactly one selected neighbor of opposite g sign for this parent. If it is itself selected it has exactly four G neighbors, all opposite in g sign. If a positive g site is outside this parent, it sees just two core stations: one selected negative and one unselected positive. The sign-reversed statement holds at a negative g site. These are the height-one and root properties in the parent inverse above, not additional hypotheses.

**The eight unselected points of different parents are disjoint.** For an unselected positive station r of a parent, the canonical four-by-four core blocks give it exactly three adjacent selected negatives. These are **all** its neighbors on the negative g shore: a negative g site outside the parent cannot see an unselected positive, as its height-one footprint is selected positive plus unselected negative. Consequently if r were unselected positive in two different parents, those parents would have the very same three selected negatives. In the cited inverse any three same-sign selected roots at g uniquely determine the parent. Likewise no unselected negative can be shared as a negative.

The cited inverse also gives that two distinct parents have inner product two and exactly two common selected roots. These two agreements already exhaust their inner product; now that no same-sign agreement outside G is possible, no opposite-sign coincidence there is possible either. Hence the two unselected eight-sets really are disjoint, and the true 016 difference at any such edge of parents is a **signed-unit native 028**, without a cap on the ambient doubles. Moreover the two shared selected roots have different signs. If they were both positive, the two selected positives in either parent's canonical deck have two distinct common neighbors in its unselected negative four-set (two of the three-of-four neighborhoods intersect in two places). These exhaust their two physical common neighbors and would thus be shared unselected negatives across the parents, impossible. The negative case follows by negation.

**Local degree forces the bound.** Let m be the number of parents, and h the number selecting a given g site x with h>0. Within G it has four neighbors. Each of the h selecting parents supplies three unselected neighbors of opposite sign to x, while each of the other m−h parents supplies one unselected neighbor of the same sign. They lie outside G and all these stations are distinct. Thus

    m+2h≤10.

If m≥6 then h≤2. On either g shore the m four-root sets have every pair meeting in exactly one point. They have total incidence 4m; if all multiplicities are ≤2, this implies 2·C(m,2)≤4m, impossible for m≥6. If m=5 then h≤2 again, and equality 2·C(5,2)=4·5 forces every multiplicity on both shores to be 0 or 2. But each g site sees exactly one opposite selected root of every parent, so the sum of their multiplicities over its neighbors is five, not even. Therefore **m≤4**.

## At most eight edges in a seven-family tree

This numerical consequence additionally uses the seven-family face of rank 38. Its 032 graph is a forest by the [nine-cycle exclusion](https://github.com/mxym/math/commit/747c60d1f8d2a25d1034e22c3609e787b866d2b6). A tree of ≥9 edges contains a connected nine-edge subtree. Its smaller color class has size p, its other class q=10−p. The case p≤2 is impossible by degree four, and p=q=5 is impossible by the independently proved [balanced saturated tree exclusion](../2026-12-26-rank38-unit032-balanced-saturated-tree/README.md).

For p=3 or 4, orient the nine source fields f_i in their common residue bin; let S=Σf_i. Its squared length is 288 since every pair has ordinary product two. Let H=Σ_x|S(x)|. On the seven-family face H≥142 by the [one-defect bin theorem](https://github.com/mxym/math/commit/f72d6fc91b54133873b7d2bd588352c0a70ab405). At root z in the p-side, the [exact tree projection](https://github.com/mxym/math/commit/01072bff454ca417f0ba19af18a956e1abe4f503) says that

    W=16z−16Σ_(i∈A_z) f_i+(q+3)S
    W²=14·16·[16−(p−1)(q−1)].

A_z is the set of edges whose farther endpoint from z is on the q-side. Coordinatewise |W(x)| is at least d(h), the least absolute residue of (q+3)h modulo 16, where h=|S(x)| in 0,…,9. For (p,q)=(3,7) the ten scalars obey 3d(h)²≥64h−20h². Thus 3W²≥64H−20·288≥3328, but the exact 3W²=2688. For (4,6) the ten scalars give 35d(h)²≥96h−13h²; here 35W²≥9888 but its exact value is 7840. This eliminates every nine-edge tree on the face. In particular **every component has at most eight source edges**, and L032≥L016+ceil(L016/8); earlier stronger aggregate inventory tangents can still be used.

At *arbitrary* rank, when the same nine-edge subtree does exist, its source products in the common bin are still two by the all-rank absolute-angle-five exclusion. The last two inequalities force H≤132 or H≤120 respectively (H is even). Hence at least six or twelve cancellations (144−H)/2 must occur in actual coordinates. Each is covered by a pair of oppositely signed 016 entries there and hence by a double of its actual native 028 difference. Across edge-disjoint chosen subtrees these receipts are disjoint by the global 016 difference uniqueness theorem. This is a conditional cost, not an arbitrary-rank exclusion of those subtree shapes.

Run `python3 -B verify.py` for the finite deck, degree and nearest-residue prices.
