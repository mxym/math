# Norm 28 in the −4 eigenspace: a one-point contact capacity

Zhang, Yongxian · 2026-12-20. This note gives necessary conditions on a hypothetical simple strongly regular graph with parameters (99,14,1,2). No assumption is made about automorphisms, modular rank, grid counts, or the presence of prisms.

## An integral field of squared length 28

Let A be its adjacency matrix, and f an integer column with Af=−4f, ∑fᵢ²=28. Positive and negative masses coincide, say m, since A is regular of degree 14. Then

    2m = 28 − Σᵢ |fᵢ|(|fᵢ|−1).

If |fᵢ|≥3, then m≤11. At that point the eigen-equation demands at least 12 units of opposite-sign mass among its neighbors; impossible. Hence |fᵢ|≤2. Write a=#(+2), b=#(−2). Then m=14−a−b. If two points both have value −2, each needs at least eight units of positive neighbor mass (any negative neighbors only increase this requirement). Their common positive neighbor mass is at least 16−m=2+a+b by inclusion-exclusion, but at most four: any two vertices have at most two common neighbors, each of weight at most two. This forces a+b=2 and b=2, so in fact each positive neighbor has weight one and the common positive mass is at most two, a contradiction. Replacing f by −f handles +2. Thus **a≤1 and b≤1**. The complete list of permitted marginal profiles (#(+1),#(−1),a,b) is (14,14,0,0), (11,13,1,0), (13,11,0,1), or (10,10,1,1). These are necessary profiles, not existence claims.

## Every nine points spanning exactly sixteen edges

Use M=3I−A+J/9. The strongly regular identity A²=12I−A+2J gives AM=−4M and M²=7M. For any nine-set S with e(S)=16 the column f=M1_S is integral and its squared length is 7(3·9−2·16+9²/9)=28. On S the value is 4−d_S(v); off S it is 1−d_S(v). Consequently all induced degrees of S lie between 2 and 6, with at most one of degree 2. Every external point has at most three contacts with S, and

    #{outside points with three contacts} + #{inside points of degree six} ≤ 1.

This applies to **every** such nine-set independently of its induced isomorphism type. If T=Σ_{s∈S} binom(d_S(s),2), c is the number of external triple contacts, and n_j the number of external points with j contacts, ordinary first and second incidence moments sharpen to n₂=56−T−3c and n₀=52−T−c (and n₁=90−n₀−n₂−c). Indeed the degrees out of S sum to 94; the total over all common neighbors of pairs from S is 16·1+20·2=56. 

## Locally aligned six-site ladders around any triangle

Fix a triangle root, with its three 12-site wings and 60 remaining far sites. The standard root decomposition follows from λ=1, μ=2: in each wing there is a mate matching, each pair of different wings has a matching, and a far site meets exactly two sites of each wing, never both ends of a mate pair. Select one mate pair from each of the three wings, such that P↔Q and Q↔R carry the chosen pairs to each other. Only these two **local** bridges must be aligned. Let S be the root plus the six sites. It spans 16+k edges, k=0,1,2 the number of terminal R↔P links among these six. For k=0, root and Q sites have degree four, the two pairs of P/R sites degree three. Each of the four outgoing terminal endpoints in other P/R sites is distinct; their field values are −1 and all 26 other old sites off S have value zero. Write n for a far point's number of contacts with the six sites; 0≤n≤3. Its field value is 1−n. The four +1 and four −1 old values leave squared norm 20 on the far part, and the latter sums to zero. Thus the far contact histogram (n₀,n₁,n₂,n₃) is either (10,40,10,0) or (9,43,7,1); in particular **at most one far point three-hits this local axis**. The two other terminal cases must not be conflated: k=1 gives the [already excluded nine-point seventeen-edge pattern](https://github.com/mxym/math/commit/748dd7e7232be197563801b2de4aa4627f92a008), while k=2 yields M1_S=0, so every far site meets exactly one of these six sites. These assertions do not assume any such local alignment occurs at every root.

For a complete double alignment with six open axes, each axis has at most one triple; all 60 words collectively have at most six triple occurrences, with at most three double-triple words. The [oriented coarse matrix #364](2026-12-20-rank38-m364/README.md) is one example of this conditional input. A forbidden triple collision does not alone eliminate that or any other shell.
