# Missing four-contact squares also pay identifiable mixed and single-colour axis pairs

Zhang, Yongxian

In every putative Conway graph, with no rank or spectrum assumption, let P and M count unordered pairs of distinct ordinary 016 axes whose four agreements in acute orientation induce respectively a three-edge path or a two-edge matching. Let X count actual unoriented 016/026 line pairs with absolute product six, exactly eight agreements in acute orientation and two oppositions, one of either sign. Let Y count unordered pairs of genuine 026 lines of absolute product two which, in negative-product orientation, satisfy the double-site test below. Then

    2P+4M ≤ X,       M ≤ Y.

These are simultaneous additional receipts, not a sum of unrelated budgets and not an exclusion. The [previous genuine 026 rectangle theorem](https://github.com/mxym/math/commit/033ae6b9) already gives P+2M≤Σ_y e(y)²; that bound remains available.

**Mixed inverse.** Orient the two ordinary fields f,g to agree positively at p,r and negatively at q,s. At each missing opposite edge pq for which p~s and r~q hold there is a genuine 026 y=d_p−d_q−f−g by the [explicit coordinate and norm proof](../2026-12-27-opposite-cap-three/). Here d_x=(3I−A)e_x. There is one such root in a path, two in a matching. In the given orientation y(p)=+1, y(q)=−1, y(r)=−1, y(s)=+1. At a private positive station of f, p is nonadjacent (same shore), and y=−1+[adjacent to q], so there is no positive agreement. At a private negative station of f, q is nonadjacent and y=1−[adjacent to p], so there is no negative agreement. Thus the **only** agreements of y and f are p and q. Also y·f=14−16−4=−6, requiring eight oppositions; the roles reverse in acute orientation. Fixing either orientation of y fixes that of f by the negative product; from the two agreements, distinguished by sign, find p and q. Recover g=d_p−d_q−y−f. Reversing signs merely reverses the sources and swaps p and q. This works separately for each of the two distinct ordinary mothers; the reconstructed marked mother/receipt shows there is no overlap in these mixed pair charges.

**Matching inverse.** For a matching, the two unoriented 026 outputs are distinct: with consistent parent orientations write y₁=d_p−d_q−f−g and y₂=d_r−d_s−f−g. Then

    y₁−y₂ = d_p+d_s−d_r−d_q.

The two indicated physical edges ps and rq are anticomplete to one another. The norm of this difference is 56, by d_x²=23 and off-diagonal products −5 on an edge, 2 otherwise; since each y has norm 26 it follows that y₁·y₂=−2. For the stated test forming Y, orient an unordered axis pair to have product −2. In the difference look at its +2 coordinates and its −2 coordinates. Each class must consist of an edge, optionally accompanied by a single vertex isolated in that class; the two edges must be anticomplete.

Indeed the first edge's endpoints have difference +2 and the second edge's endpoints −2. Outside those four, +2 would require adjacency to both negative-edge endpoints and to neither positive-edge endpoint: there is at most one such point because a physical edge has only one common neighbor. The same holds for −2 with signs reversed. Hence on either sign of the difference its double coordinates determine a **unique actual edge**. Reordering the axes or reversing both signs only exchanges the two recovered edges. On the first 026 the two edges are respectively a positive and a negative internal edge. By the prior [fixed-axis rectangle inverse](https://github.com/mxym/math/commit/033ae6b9), these two internal edges determine at most one receipt for this 026, in particular at most one matching. This proves the second inequality on *unoriented* pairs. The opposed-site count in negative orientation is 4, 5, or 6; its total intersection size is respectively 6, 8, or 10. Nothing asserts that every tested pair has an inverse.

Run `python3 -IB verify.py` for a finite check of both sign orientations, the two marked layouts and the cap possibilities. The inequalities themselves follow from the explicit inverses above.
