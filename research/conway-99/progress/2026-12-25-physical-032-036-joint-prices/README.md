# The physical 016, 022, 032 and capped 036 inventories: a third-edge price and two disjoint long sums

Zhang, Yongxian

Write Lₙ for the number of *unoriented, signed-unit* neutral fields of squared norm n, and C₃₆ for actual unoriented neutral fields of norm 36 having no coordinate larger in absolute value than two (they need not be unit). These are necessary conditions on the hypothetical graph without a rank or palette restriction; none is a contradiction by itself.

## A third-edge price, including the integral improvement

Use the [two genuine 032 endpoint construction](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701) and [the graph of its true images](https://github.com/mxym/math/commit/1b566c77573011c2371e74480b42695a992320e8). Within each residue pair ±r of 032 images choose r; all 016 edges in that bucket are oriented to residue 2r and equal the sum of their two oriented 032 endpoints. The residues are nonzero and multiplication by two permutes them. For the m parent fields in one bucket make a *second* graph A: two distinct parents are linked exactly at scalar product −5. All other parent pairs have product +2. Each such link pays one different real 022 line even across buckets by the cited uniqueness theorem. Let e be the number of its links. The physical Gram is G=14I+2J−7A, writing A also for its adjacency matrix. If g is the number of actual 032 endpoints used by this bucket, rank(G)≤g because the parent vectors are sums of endpoint vectors. For every v in the kernel of G,
    
    vᵀAv = 2‖v‖² + (2/7)(Σvᵢ)².

Thus the number of eigenvalues of A at least 2, including equality and multiplicities, bounds nullity(G) by the min–max principle. On each tree component of A with t edges, symmetry of the bipartite spectrum gives the sum of squares of positive eigenvalues equal to t, so at most t/4 eigenvalues are at least 2. On every other connected component of order n and size t one has n≤t and trace((A+I)²)=2t+n≤3t; every eigenvalue at least 2 costs at least 9, giving at most t/3 such eigenvalues.

In fact **3(m−g)≤e−1 for every e>0**; for e=0 simply m≤g. Equality 3(m−g)=e>0 would require every component containing an edge to be a triangle: nontrivial tree components give strict inequality, and equality for a cyclic component requires n=t and all eigenvalues either 2 or −1. A connected simple graph with this spectrum has average degree 2 equal to spectral radius, hence is regular of degree 2; its only such cycle is a triangle (alternatively use (A−2I)(A+I)=0 and connectedness). But when A is a union of triangles and isolates, 2I−A is positive semidefinite; the added 2J in G removes at least one dimension from its nullspace, since that nullspace contains a triangle indicator. This contradicts equality. Summing with K the number of buckets with at least one −5 link gives the claimed all-rank inequality

    3 L₁₆ + K ≤ 3 L₃₂ + L₂₂.

All image buckets are disjoint even for unoriented 032 lines, and we have not counted every pair in a bucket as an 022. Without any −5 links in a bucket its parent Gram is positive definite. Each connected image component is then a tree or an odd unicyclic graph: its edges, being linearly independent vectors, are no more numerous than its vertices, and the alternating sum around an even cycle would vanish. On an odd cycle of length c the alternating sum of its successive edges is twice an endpoint; its square is therefore 128, while the Gram 14I+2J gives 14c+2. So **nine** is the only possible cycle length in such a bucket; no existence is asserted.

## Two disjoint nonunit receipts in the same capped norm-36 shell

Let b₂ count unordered pairs of physically distinct unoriented 016s of absolute product two, and x₁ mixed 016/018 pairs of absolute product one. Give both positive product; then the unoriented sum is determined. Each sum has norm 36 and a double coordinate (there is a same-sign overlap), and all other coordinates have absolute value at most two. For b₂ the [long-sum theorem](../2026-12-21-norm16-long-sum-and-unit028-marks.md) makes the sum unique globally.

For x₁ fix the orientation of q=f+u with f²=16 and u²=18. Then q·f=17, q·u=19. In two distinct decompositions f+u=f′+u′, distinct 016s have product at most seven (the [last angle-eight case is excluded](https://github.com/mxym/math/commit/4bb935c3e54cd4da7ce2c55e4407d96ceafb1f89)); an 016/018 product is at most ten by the neutral minimum norm fourteen. Thus 17=f·f′+f·u′=7+10 and the same holds on switching the decompositions. This leaves u·u′=19−10=9, impossible by the [physical angle-nine exclusion for two genuine 018s](https://github.com/mxym/math/commit/bae7f7c414e2ed78ac92581b54b116fcf463504d). Antipodal summands cannot occur, since both orientations pair positively with the fixed q. Nor is such a sum a two-016 sum: a norm-16 summand of the latter has q-product 18, but with f+u it can obtain at most 7+10 if different from f, or exactly 17 if equal to f.

The [twenty different genuine unit 036 lines for every 016](https://github.com/mxym/math/commit/56e2de3f7d914fa33ff2618896f8f0e50a29b1a0) are disjoint from both nonunit receipts. Consequently

    C₃₆ ≥ 20 L₁₆ + b₂ + x₁.
    C₃₆ + L₃₂ ≥ 22 L₁₆ + (b₂ − b₂ⁿ) + x₁,

where b₂ⁿ is the number of b₂ pairs whose positive alignment gives a native difference. For the second inequality use 2L₁₆≤L₃₂+b₂ⁿ from the 032 endpoint theorem. These are two reconciled counts, not permission to charge extra unrelated 018+018 decompositions separately.

The main argument uses exact linear algebra; python3 -B verify.py rechecks all graphs on at most five vertices, representative equality graphs, the odd-cycle Gram calculation and the small dot-product bounds (no numerical eigensolver).
