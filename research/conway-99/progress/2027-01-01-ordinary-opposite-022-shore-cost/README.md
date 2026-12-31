# The three opposite-pencil receipts and the shore-edge inventory of 022

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), write Lⱼ for the number of unoriented genuine neutral 022 lines having j edges on one shore. Both shores have the same number of edges. Let E₂₃₀ count unordered positive edges in genuine charge-positive 230 fields, counted once per field and edge. Then, at **any rank and on every palette**,

    j≤2,   L₂₂=L₀+L₁+L₂,   E₂₃₀=2L₁+4L₂.

The subscript on L₂₂ denotes field norm, unlike the j in Lⱼ. At station rank 38 let P₃ count unordered physical nonedges that carry three opposite ordinary lines. On every palette,

    P₃ ≤ L₂₂,       P₃ ≤ 3L₀,      4P₃ ≤ 6L₀+3L₁,
    8P₃ ≤ 12L₂₂ − 3E₂₃₀.

In the [positive-edge original 221 convention](../2026-12-29-no127-230-isolated-positive/README.md) E₂₃₀=693·344·a471; the L₂₂ in this expression is the unoriented **neutral** population, not the count of 22-cocliques. The last row adds a positive-edge cost even when 230 is allowed; the two right sides 8L₂₂ and 12L₂₂−3E₂₃₀ are alternatives, not additive.

## Rank-free exterior census

Let P,M be the two eleven-site shores of a genuine neutral 022 eigenfield. For every support site i let xᵢ be its degree in its own shore. Its opposite-shore degree is 4+xᵢ by the eigen-equation, so counting cross edges from both shores gives the same internal edge number e. Each of the 77 exterior sites t has h(t) neighbors in each shore. Summing degrees of P gives Σh=110−4e. The eleven positive sites have 110−e unordered-pair common-neighbor incidences. The contribution from an M center i is binom(4+xᵢ,2)=6+4xᵢ+binom(xᵢ,2), and a P center i contributes binom(xᵢ,2). Therefore

    Σₜ (h(t)−1)(h(t)−2)/2 + Σᵢ binom(xᵢ,2) = 11−5e.

Here t runs over exterior sites and i over both shores. Every term is a nonnegative integer, including the term 1 when h=0, whence e≤2. This bound does not need a prior matching assumption.

The [positive-edge switch](../2026-12-28-230-disjoint-tricolour-bridge/two_edge_stock.md) sends an oriented neutral field δ with positive edge uv to Y=dᵤ+dᵥ−δ with marked positive edge uv. Norms are 22↔30, with dᵤ+dᵥ of norm 36. The cited shift proves both fields unit, their positive entries at u,v remain 1, and the switch is its own inverse. Counting both signs of each neutral line proves E₂₃₀=2ΣeLₑ. The same switch proves the 022 shores are matchings, without any rank restriction.

For example e=2 has exactly one exterior blind site, 50 height-one and 26 height-two sites, and no higher sites. Indeed the census plus the matching leaves exactly one unit of (h−1)(h−2)/2: either one zero or one three, never both. A three would have eight exterior neighbors, whose total height is at most seven: A²1_P at t is 22−3, and the three M neighbors alone contribute at least 12. It would therefore also have a blind neighbor. This proves the asserted distribution from Σh=102.

## Distributed cost of the three actual receipts

Use the [three marks per 022 theorem](../2027-01-01-ordinary-opposite-022-three-marks/README.md) and its [independent-shore 018 theorem](../2027-01-01-ordinary-opposite-triplets-edgeless-018/README.md). Fix a paid ordered pencil at blind roots x,y with oriented owner B and sources f₁,f₂,f₃ (positive at x, negative at y). Source i marks δᵢ=fᵢ−B. In δᵢ's positive shore the five f-only sites are x and the four f-positive tips adjacent to y; the six other sites are the B-negatives outside the three private negatives of i. Both classes are independent, and x is blind to B. Consequently the edges in this shore are exactly the incidences of these four tips with the six other B-negatives.

On a rooted ordinary C8 diagram those four tips have a total of 5+rᵢ incidences with their three private negatives, with rᵢ equal to zero or one. This is the 64-root table in the independent-shore proof, and is regenerated below. Across the three sources the tip sets partition the twelve exclusive neighbors of y. If c,d are the two other (common) neighbors of y and h is B-height, A²1_(B-negative) gives height sum 18 on N(y). Hence

    e(δ₁)+e(δ₂)+e(δ₃) = 3−Σrᵢ−h(c)−h(d) ≤ 2.

In fact c,d cannot both be blind: distinct common neighbors of the blind roots x,y would give a four-cycle in B's blind graph, which the cited theorem forbids. In particular at least one of the three marks is on an e=0 line, and Σᵢ(2−e(δᵢ))≥4. The unmarked inverse allows at most three of all such marks per fixed physical 022. Summing these two nonnegative prices gives P₃≤3L₀ and 4P₃≤6L₀+3L₁. Twice the latter right side equals 12L₂₂−3E₂₃₀. Nothing in this argument bounds generic unmarked 016/018 decompositions by three.

Run `python3 -IB verify.py` (Python standard library only). It checks the source table, the counting identities, all feasible marked cost triples and the e=2 boundary.
