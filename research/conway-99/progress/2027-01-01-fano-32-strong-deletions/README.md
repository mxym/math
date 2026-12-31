# Strong Fano contacts surviving one or two deletions

Zhang, Yongxian

Suppose a station-rank-38 Conway graph has 32 genuine Fano axes. On these 32 vertices let H be the graph of absolute inner products four, with h edges. Then

* **Deleting any one vertex leaves at least seven edges.**
* **Deleting any two vertices leaves at least six edges.**

In particular, when h=8 all eight edges form a matching. At h=9 the nontrivial components are a matching, or a single three- or four-vertex path and a matching. This constrains the 32-axis layer; it does not exclude that layer or establish any of these cases.

## A deletion test

Call the edges of H strong. Call products of absolute value two blue and of absolute value one red; both are weak. Use the [two finite obstructions and the lower bound h≥8](../2027-01-01-f32-at-least-eight/). Namely, there is no family of 26 with exactly one strong pair and ten common blue neighbors of that pair, minimum blue degree at least eleven and blue degree sum at least 368. Nor is there a weak family of 25 with a pair having ten common blue neighbors, minimum blue degree at least eleven and blue degree sum at least 336. These statements are about containing ten such neighbors, not requiring precisely ten. The total-degree hypotheses hold automatically on the indicated selected physical subfamilies by the spectral estimate there. Every red degree in the full family, hence also in any selection, is at most thirteen.

Take a selection of n=31 or 30 axes, and suppose the number g of strong pairs **in this selection** is at most n−25. Write B for its blue-degree sum. For a strong pair e, let c_e be its common-blue count in the selection and let r_e count the strong pairs inside that common neighborhood. Then

    c_e ≤ 9+r_e.

Otherwise delete an endpoint of each of the r_e internal pairs to obtain at least ten mutually weak common neighbors. Protect ten and both original endpoints. Remove one unprotected endpoint of every other surviving strong pair. This costs at most g−1 deletions altogether, including the initial ones, and g−1≤n−26. Trim extra unprotected axes to 26. The unique strong pair has at least ten common blue neighbors, and even its endpoints have blue degree at least 25−13−1=11. This violates the first obstruction.

Count common blue neighbors over the weak anchor pairs, retaining a weak subset at each by deleting at most one endpoint per internal strong edge. If β(B,n) is the minimum sum of binomial pairs on n nonnegative integers summing to B, the retained total is at least

    β(B,n) − Σ_e [binom(c_e+1,2) − r_e].

Indeed omitting strong anchors costs Σ c_e. Each internal strong edge e costs at most one deletion for each *weak* anchor pair among its c_e common blue neighbors; exactly r_e of all the pairs there are strong, so do not charge them a second time. This is the [cross-contact accounting](../2027-01-01-strong-pair-blue-clique/), without needing the clique bound. Since r_e≤g−1, each summand is at most binom(9+g,2)−(g−1). In particular the cost per edge is at most 100 for g≤6 and 87 for g≤5.

If the retained total exceeds 9(binom(n,2)−g), protect two weak anchors and ten of their mutually weak common blue neighbors. Remove an unprotected endpoint of each strong pair and trim to 25. This is possible as g≤n−25. Every blue degree is at least 24−13=11, contrary to the second obstruction.

## Blue degree after deletion

Use [the deficit identities](../2027-01-01-fano-32-two-high-layers/) in the **original 32-axis family**: δ=5 minus support occupancy, D=Σδ², v=(A+4I)δ/2−4·1 with A the physical adjacency. Then D is odd, v integral, and

    Σ v(v−1) = 14(D−h)−1090,    D≥78+h.

For an axis f let S_f be its support, W_f its blind set, s_f=Σ_{S_f}δ and d_f its original strong degree. Its original blue degree is 25−3d_f−s_f, the total is 565+D−6h, and δ(S_f∪W_f)=7−2d_f. If X is a set of t removed axes and g strong edges remain, then Σ_{f in X} d_f ≥ h−g. Removing twice the sum of the original blue degrees over X can only undercount the remaining degree sum, so

    B ≥ 565 + D − 50t − 6g + 2 Σ_{f in X} s_f.

For t=1, if g≤6 then D≥87 gives B≥566. Already β(562,31)=4815 and

    4815−100g > 9(465−g)    for 0≤g≤6.

The first deletion claim follows. In particular d_f≤h−7 for each f, proving the matching assertion at h=8.

For t=2 assume g≤5. If h=8 this contradicts the matching assertion. Otherwise h≥9. For D≥89 we have B≥524. The only possible smaller D is 87, requiring h=9. The two removed vertices must then both have degree two, because together they meet at least four edges and neither has degree above two. In this case Σ v(v−1)=2, so the sum of v over any subset is at least −1. For either removed f,

    Σ_{S_f} v = −16 + 2d_f + 4s_f = −12 + 4s_f.

To see this, use A1_{S_f}=2·1+2·1_{S_f}−2·1_{W_f}, Σδ=47 and δ(W_f)=7−2d_f−s_f. Thus s_f≥3, more than sufficient for B≥524 also here. Now β(524,30)=4318 and

    4318−87g > 9(435−g)    for 0≤g≤5.

The second deletion claim follows. At h=9 this forces any two degree-two vertices to be adjacent, since otherwise removing them erases four edges. The [strong graph is triangle-free](../2026-12-31-fano-four-contact-triangle-free/), so there are at most two such vertices. This gives precisely the listed component alternatives, ignoring isolated vertices.

Run `python3 -IB verify.py` for the small integer inequalities. The two finite obstructions used in the proof are separately reproducible in the linked source.

