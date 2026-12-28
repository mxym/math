# Angular receipts at all single or double centers: one per edge, with joint dark-count tariffs

Zhang, Yongxian

Let a genuine signed-unit neutral 026 axis occur in an SRG(99,14,1,2). Its two shores have 13 sites each and each induces exactly e edges. Count **all** ordinary 016 / centered 121 product-one incidences paying this 026, irrespective of whether the through edge carries one or two distinct centered directions. Let Iₖ count the incidences with exactly k occupied dark sites. For W the **total number of degree-two vertices in the two induced shores together**, write W₊,W₋ for its summands. Without any rank or palette restriction,

    2 I₀ + I₁ ≤ 4e − 2W,       I₁ + 2 I₂ ≤ 2W,
    I₀ + 2 I₁ + 4 I₂ ≤ e²,     I₀ + I₁ + I₂ ≤ 2e.

There are no other occupied-dark counts. In particular a single 026 with e=0,1,2,3,4 can pay **at most 0, 0, 2, 3, 0 one-dark** receipts, respectively. More sharply, the following are coordinatewise upper frontiers for (I₀,I₁,I₂), up to exchanging the two shores. Every actual triple must be bounded coordinatewise by at least one triple in its row. These are necessary bounds, not constructions.

| e | {W₊,W₋} | upper triples |
|---|---|---|
|0|0,0|(0,0,0)|
|1|0,0|(1,0,0)|
|2|0,0|(4,0,0)|
|2|0,1|(0,2,0), (2,1,0)|
|2|1,1|(0,2,0), (1,1,0), (2,0,0)|
|3|0,0|(6,0,0)|
|3|0,1|(4,2,0)|
|3|1,1|(1,2,1), (2,1,1), (2,3,0), (3,2,0), (4,0,1)|
|4|0,0|(8,0,0)|
|4|0,1|(6,0,0)|

### Why there is just one ticket at any one physical edge

Fix a sign of F and let p be the F-positive endpoint, q the F-negative one. Write a=(d_p−d_q)/2. The genuine unit transfer is F=a+w−f, with the ordinary f(p)=1, f(q)=−1, oriented center w satisfying w·f=1. Simultaneous sign reversal and endpoint exchange make this normalization unique for a given incidence. Since w·a=0 and w²=12, we have w·F=11. For one direction this selects at most one sign of w, which fixes f. If two *different* directions w,w′ both paid F at this edge, they would be orthogonal by the [physical two-center geometry](../2026-12-28-rank38-double121-ordinary016-incompatible-small-angles). But the through field f would then obey w′·f=w′·(a+w−F)=−11, contradicting the unconditional [single-center angle bound](https://github.com/mxym/math/commit/63ec87200346086344be5a11706f4f241b24866a). We only invoke a second center if two directions actually pay: every single-centered edge is included. Distinct receipts at fixed F and p therefore use distinct ordinary axes: the sign-normalized sum F+f=a+w has just two coordinates of absolute value two, at the endpoints, and F·f=−8 fixes the sign relative to F.

### Degrees, marks and available rectangles

The [whole-026 shore inventory](https://github.com/mxym/math/commit/5ec1ab629018caf82e249ae32e01457f62669d82) gives e≤4, maximum shore degree two, and W≤0,0,2,2,1 as e=0,1,2,3,4. The [physical endpoint proof](../2026-12-28-genuine026-double121-payment-cap) uses only the ordinary nucleus and the paying center: at p the degree dₚ on the F-positive shore equals the number of the three ordinary p-tips with positive center sign, and d_q counts negative center signs on the three q-tips. Their angular contributions sum to 3−dₚ−d_q; every occupied dark contributes 1 because the transfer is unit. Thus dₚ+d_q=2+k. At least two of the three tips have a paired cross mate among the three on the other side. Their center signs switch; dₚ=0 would force d_q≤1, impossible, and conversely. The endpoint types are therefore (1,1), (1,2) in either order, and (2,2) for k=0,1,2 respectively.

For completeness, recall the endpoint packing proof of the [two-edge tariff](../2026-12-28-026-through-payment-degree). At a fixed p of degree d, the ordinary shore containing p has at least 6−d other sites in a fixed set of 9−d opposite F-shore sites, all nonneighbors of p: F and −f have ten agreements, two oppositions (the two roots), and the three same-core neighbors of p besides q bound the agreements on its F-shore by 4+d. More explicitly use g=−f, so g(p)=−,g(q)=+, F·g=8. Of its eight positives exactly one is q, a are agreements on F-positive sites, and the remaining 7−a sites are outside F. The other three positive neighbors at p lie among the d own-shore neighbors or these remaining sites. Thus a≤4+d and the g-negative agreements on F-negative sites number at least 6−d; these avoid p's 4+d neighbors there because g is independent on each shore. Different ordinary axes have at most two agreements in any one signed shore, by the independent-triple inequality and the rank-free absolute angle ≤4 for distinct ordinary axes: see the [unrestricted angle-six and larger exclusions](../2026-12-26-all-rank-016-angle-six-exclusion) and the [unrestricted angle-five exclusion](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513). They already agree at p, so any two of these subsets intersect in at most one point. Two 5-subsets cannot do this on eight points, and three 4-subsets cannot on seven. Thus at most d receipts use p; there are no payments at d=0. The same applies on both shores with the sign reversed. This uses no double-center hypothesis after the edge uniqueness above.

There are 4e−2W degree-one stations overall, and the sum of the degree-two capacities is 2W. Counting their endpoint uses gives the first two inequalities; summing over one shore gives the fourth. The universal [one-receipt-per-rectangle theorem](../2026-12-28-026-payment-rectangle) also holds for singly centered payments. An actual paid edge with degrees dₚ,d_q uses dₚd_q rectangles, indexed by the two internal edges at its ends. None is shared. The products are 1,2,4 for the three dark counts, proving the third inequality. The [single-dark classification](https://github.com/mxym/math/commit/62cb6b8f01b01ff8e6a82171d8f46cef886944d3) requires e=2 or 3 when k=1, and [the double-dark theorem](https://github.com/mxym/math/commit/6e15ad8600390a33f0b2015dc5dd5526f63dac5f) requires e=3 when k=2.

### Finite sharpening, including at most two/three one-dark tickets

Here is why the nontrivial components of each shore are edges or 3-vertex paths, without assuming an induced-graph atlas. If c has two neighbors a,b in its own shore, the opposite-shore neighbor sets of c,a,b have respective sizes 6,4+dₐ,4+d_b. If a~b, each of the three pairs already has a common neighbor in that triangle, so by λ=1 their opposite neighborhoods are disjoint, impossible on 13 sites. Otherwise the c,a and c,b pairs have at most one common opposite neighbor by λ=1, and the a,b pair also has at most one since c is already common and μ=2. The union on 13 sites has size at least 6+(4+dₐ)+(4+d_b)−3. Both dₐ,d_b≥1; equality forces dₐ=d_b=1. This proves the component assertion.

For each of the two shores form Wₛ paths (two distinct internal-edge labels apiece) and e−2Wₛ separate internal edges. Give each nonisolated vertex its set of incident labels. Choose possible paid edges from each positive vertex to up to dₚ distinct negative vertices, never exceeding their degrees, never reusing a label pair from an earlier paid edge or within the same row. Classify each choice by k=dₚ+d_q−2, retaining only k compatible with e. The exhaustive standard-library dynamic program `python3 -IB check.py` constructs the upper triples in the table; for e=4 there can only be k=0 and the number of degree-one endpoints on the smaller side suffices. No unknown physical edge is set to absent for any other reason.

In particular, for e=2 the rectangle budget gives I₁≤2. For e=3, if both shores have a path, each also has only one remaining internal-edge label outside that path. To obtain four one-dark payments, both path centers must pay twice. Each must use two different labels on the opposite shore, at least one of which belongs to the opposite path. The two centers' payments then use a common rectangle, impossible. With a path on at most one shore the bound is already two by endpoint capacity. This proves I₁≤3 also without relying on the finite enumeration. These estimates constrain all marked incidences; they do not exclude rank 38 or any genuine 026.
