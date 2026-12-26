# Four independent real −4 eigenfields require at least 27 vertices

Zhang, Yongxian

In any strongly regular graph with parameters (99,14,1,2), a four-dimensional real minus-four eigenspace cannot be supported on 26 vertices. The [earlier unrestricted moment bound](https://github.com/mxym/math/commit/bd1df341a5f7c5cffc498367d474ea1e97b13651) rules out smaller supports and shows a prospective 26-set spans at most one triangle. The new proof eliminates both triangle counts. It assumes neither a specific modular rank, extension, symmetry nor a Conway-graph existence conclusion.

## An eigenvalue test that couples the two actual shores

Write B for the adjacency induced by a shore of n vertices, e for its edge count, M=Σ deg², t for its triangle count and c for its four-cycles. Reuse the two-shore counting and moment proof in [the 29-site elimination](https://github.com/mxym/math/commit/55c7677524bc62f5bef8b308ecb34d1217e03152). If t need not vanish, the opposite shore with o=99−n has
```
e'=693−14n+e,  t'=231−7n+e−t,  h=14n−2e,
M'=196o−28h+12n−2e+2n²−M,
c'=2079−84n+binom(n,2)+11e−(M−2e)/2+3t+c.
```
The +3t term subtracts the triangle wedges from the length-two paths used in inclusion-exclusion. The fourth trace on each shore is 2M−2e+8c using its own variables. For the (n,k) test the opposite shore carries ≥44−n bottom and ≥54−n+k plus-three eigenvectors, orthogonal to the top when it exceeds three. All spectra except the largest lie in [−4,3].

Now the top root on either shore is determined by the *other* adjacency, not an independent interval parameter. With A the full adjacency, A²+A−12I=2J gives
```
(xI−A)^−1 = ((x+1)I+A+2J/(x−14))/((x−3)(x+4)).
```
For the top root x on a shore, x≥4 (a negative-four eigenvalue is present, and the adjacency is nonnegative) and x<14 (the full connected regular graph and a proper principal submatrix). Jacobi's complementary principal minor identity, the determinant lemma and invertibility of (x+1)I+B on the opposite shore give
```
14−x=2·1ᵀ((x+1)I+B)^−1 1 .
```
In the following formula n,e,M refer to that **opposite** B. Put h=x+1, d=2e/n, V=M−(2e)²/n and U=3+n/9 (compression of A≤3I+J/9). For its orthonormal eigenvectors weight each eigenvalue y by its squared all-ones projection. Total weight is n, residual centered second moment V. The scalar identity
```
1/(h+y)=1/(h+d)−(y−d)/(h+d)²+(y−d)²/((h+d)²(h+y))
```
and −4≤y≤U give the rigorous bounds
```
2n/(h+d)+2V/((h+d)²(h+U)) ≤ 14−x ≤
2n/(h+d)+2V/((h+d)²(h−4)).
```
When keeping an entire bin for x, evaluate the decreasing left bound at the upper endpoint and the decreasing right bound at the lower endpoint, comparing with the outer range of 14−x. Apply both ways, followed by the five-power moment/Hankel constraints on the residual spectra in [the earlier proof](https://github.com/mxym/math/commit/55c7677524bc62f5bef8b308ecb34d1217e03152). The standard-library replay uses integer outward comparisons at scales 1, 8, 64, 2048, over every eligible e, every eligible even M, every eligible c and the two possible t. For t=1 nothing remains. For t=0 only these 19 tuples (e,M,c) survive, grouped by their number r=(M−2e)/2−4c of nonadjacent pairs with exactly one common neighbor inside:
```
r=0: (73,858,89) (73,866,90) (74,860,89) (74,868,90) (75,870,90) (75,878,91)
r=1: (74,862,89) (74,870,90) (75,872,90) (75,880,91)
r=2: (74,864,89) (74,872,90) (75,874,90) (75,882,91)
r=3: (74,874,90) (75,876,90)
r=4: (75,878,90)
r=5: (75,880,90)
r=6: (75,882,90)
```

## The sparse parity graph

The 26-site graph B is connected. No vertex can be inactive (25 sites are insufficient). Each active component attains the bottom eigenvalue −4 and has a Perron root ≥4, while at most one eigenvalue can exceed three. Let S be the graph on the r odd pairs and H its active sites. With D the diagonal of degree parities, B²=D+S over F₂; in particular B commutes with D+S. S-edges are not B-edges because B is triangle-free. At r=0, connectedness forces all degrees to have one parity. All odd would give B²=I modulo 2, impossible since B has the even integer eigenvalue −4 (reduce its characteristic polynomial or a primitive integral eigenvector). All even requires M≡2Σdeg=4e modulo eight, which is false on all six r=0 rows.

Here is the finite argument for r>0. It is given in full in parity.py. Its rejection logic uses only upper bounds on possible neighbors or lower bounds on squared-degree cost, never a heuristic feasibility decision.

1. Enumerate all simple unlabelled S on its active vertices, by building each connected component by adjoining a leaf or one absent edge, canonically relabelling inside degree classes, then assembling all multisets with the specified number of edges. Choose all parities on H up to its genuine automorphisms. A vertex outside H with neighborhood mask z on H satisfies (D_H+S_H)z=pz over F₂, with p its own degree parity. In any particular connected component every nonempty mask contains at least two sites: at a neighbor of a singleton the outside equation would fail.
2. For distinct i,j∈H the total common-neighbor capacity is at most 2−S_ij. A set of witness sites meeting every eligible mask containing i outside i bounds the number of exterior neighbors of i by the sum of its pair capacities. Minimize that finite hitting-set price. A separate upper bound per component on total H-to-outside incidences uses nonnegative integral pair prices: verify for every eligible mask that the sum of its internal pair prices is at least its size. In this second bound all masks satisfying the off-support parity equations are included even if the full equations would reject.
3. The inside H edge bound combines Mantel, the compressed 3I+J/9 bound and the degree-square codegree bound on triangle-free subsets. Check the full squared degree budget Σ(deg−6)²=M−24e+936 with the individual caps/parities on H, the H total cap, and the remaining degree sum. Dynamic programming retains the minimum attainable squared cost on H for each sum; outdoors the balanced integral minimum is a lower bound. Discard only if even this is too high.
4. The internal symmetric unknown T=B_H has zero diagonal and vanishes on S edges. It must commute with D_H+S_H. Gaussian elimination over F₂ lists the entire kernel. On each resulting actual zero-one matrix, check its degrees/edge count, and the residual common-neighbor caps: adjacent H pairs allow zero because B is triangle-free; S-edges require exactly one; others at most two. Reconstruct the permitted exterior incidence masks, require every still-unfilled S-edge to have a potential filler, and price the individual H degrees again using the remaining pair capacities after T. The integral variance test now eliminates every nonmatching matrix.

Exact replay fingerprints (r; uncoloured topologies; coloured cases after early cap; pure matching cases extracted; actual nonmatching binary matrices inspected; survivors):
```
1: 1,0,0,0,0
2: 2,0,0,0,0
3: 5,1,0,2,0
4: 11,1,0,8,0
5: 26,31,0,1217,0
6: 68,363,4,2297689,0
```

## The six independent odd pairs

The four extracted colourings are all r=6, (e,M)=(75,882), and |H|=12. The graph on the other 14 sites is not assumed connected. Nevertheless the whole B is connected. The blocks of D+S on pairs have characteristic polynomial a power of X, a power of X+1, or the irreducible X²+X+1 according as their two degree parities agree or differ. Singletons outside H carry X or X+1. Blocks with relatively prime minimal polynomials cannot be joined by a nonzero block of the commuting B (Bezout). Thus all pairs must have common parity p at both their endpoints and the *same* p across all six pairs; all outside sites have parity 1−p. Indeed the equal-parity block pI+swap has sole eigenvalue 1−p; an irreducible pair cannot connect to any singleton.

Between two pairs a commuting zero-one 2×2 block commutes with swap. Its only possibilities are zero, one of two perfect matchings, or the entire square. The last would give the two members of one S-pair two common neighbors rather than one. Thus B_H is a two-fold matching lift of a simple six-site base. Every S-pair has exactly one common neighbor outdoors, none indoors. Each individual outside neighbor of a member of that pair must be adjacent to both members (the pair eigenvector equation); hence H has exactly 12 incidences to the outside. In the base, each adjacent pair can have at most two common neighbors. Each common base neighbor supplies a common lift neighbor to the *nonmatching* endpoints: supplying one to the matching endpoints would make a triangle. Three would violate the codegree bound on that nonmatching pair. A six-site base with 13 edges or more is a complete graph missing at most two edges, hence has two universal adjacent vertices sharing four others. Thus it has at most 12 edges, and Σ_H deg≤4·12+12=60.

There are 150 total degrees and the exact variance Σ(deg−6)²=18. On H this is at least 72−Σ_Hdeg≥12 (use a²≥−a for integral a). On the rest it is at least Σ_out deg−84≥6. Equality is mandatory. All twelve inside degrees are five, and exactly six of the 14 exterior degrees are seven, the others six. This contradicts the single exterior parity forced by commutation. This discharges the matching case as well as all 19 moment rows.

Run `python3 -I -B moments.py` and `python3 -I -B parity.py`, standard library only. The theorem is unconditional at all ranks; it does not assert existence of a 27-site four-dimensional support or of the graph.
Independent cold replay: both exact entry points exit 0. The moment mother counts are 19/0 for t=0/1; all nonmatching kernel counts 2, 8, 1,217, 2,297,689 yield zero surviving matrices, with four matching colorings discharged by the proof.
