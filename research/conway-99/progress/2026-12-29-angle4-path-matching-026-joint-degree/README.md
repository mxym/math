# Paths and matchings together spend degree at most two at a genuine 026 edge

Zhang, Yongxian

Use P and M for the unordered acute ordinary-016 pairs whose four common signed sites induce a three-edge path and a two-edge matching, respectively. With e(y) the equal number of internal edges on one shore of a genuine unoriented 026 field, the joint inequality is

    P + 2M ≤ Σ_y min(e(y)², 2e(y)).

This holds in every rank and palette. Both event sorts are in the **same** degree-two budget, not given separate budgets. The respective per-field capacities for e=0,1,2,3,4 are 0,1,4,6,8. No claim that the path is absent is required.

**Pole matching on a fixed auxiliary field.** For any actual charged field Z that arises in this proof, a representation Z=d_u+d_i−F uses a sum F=f+g of two genuine distinct ordinary 016s of acute inner product four and physical opposite-shore root configuration a path or a matching. Its named root poles u,i are the two positive agreements: they are physically nonadjacent, Z(u)=Z(i)=1, and F(u)=F(i)=2. The auxiliary field has charge two and squared norm 34, but **need not be unit** for a path.

The possible pole pairs on any one Z have no common endpoint. Indeed, suppose pairs {u,i} and {u,j} supplied real sums F,F′ with i≠j. Their squared norms are 40 and F−F′=d_i−d_j. In case i and j are nonadjacent, F′(i)=0+0−Z(i)=−1. Both contributing mothers of F are positive at i, while neither of F′'s is positive there (the two values summing to −1 are −1 and 0). All four are positive at u. Thus every cross comparison is between distinct unoriented lines. Their individual products are at most four, yet F·F′=40−42/2=19>16. The distinct-line angle bound is [recorded with its rank-free dependencies](https://github.com/mxym/math/commit/a71ca16304148ea382621e65b70d710c59a7c05d).

If i and j are adjacent then F′(i)=−2 and F(j)=−2. Again the cross comparisons are distinct, and each has an opposition. Positive product four is impossible with an opposition: the squared-norm-24 neutral difference with a double site would translate to charge-one squared norm 19, below the minimum 21. [Positive product three is excluded independently](https://github.com/mxym/math/commit/eac5d31ca95e2b789fd2dd6a778a86a2e35dd204). Each cross product is at most two, contradicting F·F′=40−56/2=12>8. Nothing in either argument uses any unmarked coordinate or a restriction on Z's double sites.

If u and i are both fixed, F=d_u+d_i−Z is fixed. The other two agreement sites are exactly its −2 coordinates. Thus one knows the actual four poles and their signs; choose a missing opposite diagonal (one for a path, either of the two for a matching), recover its genuine 026 and its two marked internal edges, and use the [fixed genuine-026 rectangle inverse](https://github.com/mxym/math/commit/033ae6b9) to reconstruct at most one unordered mother pair. This also prevents distinct decompositions at the same pole pair.

**Apply within each y, without moving any payments across axes.** Choose either orientation of a genuine 026 y and fix one of its positive internal edges E. Each actual invoice has a missing diagonal pq, positive parent poles p,r, negative ones q,s, and end edges ps and rq present. Its P4 or 2K2 class depends only on whether rs is also present (no other cross edge). With original mother sum F0, its normalized axis is y=d_p−d_q−F0, positive edge E=ps, negative edge rq. Hence
     
    Z=d_E−y=d_s+d_q+F0=d_s+d_q−(−F0).

Its selected pole pair is {s,q}; it uses **just s** on E. On the opposite orientation of that same y, positive E=rq instead, and d_E+y=d_r+d_p−F0 selects **just r** on E. These checks apply as well to the other missing diagonal of a matching after renaming the roles. In all cases Z for the *fixed* y and E is exactly d_E−y. Every path or matching invoice at this E must choose one of its two endpoints for a pole on Z. The pole matching and fixed-pair uniqueness allow at most one invoice for each endpoint. If both missing diagonals of one matching are reflected, they give two **different unoriented 026s**, by the [two-receipt product −2](https://github.com/mxym/math/commit/026b41fcb7326d1877ed5559a5d019e6ba6f83c0), so there is no second charge of the same source to this y.

For the fixed y, form a bipartite graph between its e positive and e negative internal edges, with a link for each receipt. The cited rectangle inverse makes it simple, so it has at most e² links. Its positive degrees are at most two by the preceding fixed-E argument, and its negative degrees also at most two by reversing y. It therefore has at most 2e links. Sum over the unoriented y: paths pay once and matchings twice, proving the advertised joint bound.

Run `python3 -IB verify.py` for both marker layouts, both field orientations, all labelled pole swaps and a complete check of the small bipartite capacity table.
