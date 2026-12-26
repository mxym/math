# Physical price 170 requires exactly four real defect directions on a 26–28-site container

Zhang, Yongxian

Assume the selected rank-42 determinant-49 no-Fano N333=412, (M,S)=(0,1) face with the short-shell and station hypotheses of the [price theorem](../2026-12-26-rank42-price156-excluded/). At the **physical** E=170 let H be the sites of nonzero residue (u=|H|) and S the sites with Δ_i equal to the unique extra charge-one field s of square 23 (m=|S|). Then
```
  m≤1,     25≤u≤27,     26≤n=u+m≤28,
  rank_R K=4, where K=Δ²−D².
```
The induced graph on H∪S must have 68–76 edges at n=26, 65–81 at n=27, or 63–85 at n=28. These are necessary ranges, not constructions. All four defect directions vanish off that common set; it is not claimed that every vertex of the container occurs in their support. Merely assuming **radial** C=170 still gives only 21≤u≤27 from the [two endpoint certificates](https://github.com/mxym/math/commit/2da9b9047b2864545748a0919a253a5f143d1225). The following improvement uses physical equality E=C=170, and does not exclude the full price or the graph.

## The exceptional short field cannot repeat

Each e_i=||Δ_i||²−23 achieves the minimum radial cost, at most 18. Thus the [station-pairing proof](https://github.com/mxym/math/commit/bb000d298c7b027eb0dce2bca97149687f79956a) applies verbatim: L, the complement of H∪S, carries a genuine involution f with Δ_x=d_{f(x)}, and K is zero outside (H∪S)². Briefly, Δ_x=d_y supplies Δ_y(x)=3; the neutral difference Δ_y−d_x has square e_y≤18, below the nonzero minimum 22. The source's proof of K-column vanishing then uses Δd_y=7Δ_y+2·1. By symmetry, for i∈S, x∈L we have s(x)=−A_{i,f(x)}. Thus all exceptional sites have the same L-neighborhood of size ℓ, which equals the number of negative s-sites in L. No positive s-site is in L.

The source's mixing bound for m≥3 still applies at u≤27: ℓ≤1, m≤41 (test the repeated entry at a positive s-site), b=99−u−m and m(29b−198ℓ)²≤49b(99−m)(99−b). All 546 triples (u=21,…,27, m=3,…,41, ℓ=0,1) violate it strictly. Now suppose S={i,j}, let a=A_ij. Then ℓ≤2−a, and the union of their H-neighborhoods has exactly v=26−a−ℓ members: each has 14−a−ℓ H-neighbors, with 2−a−ℓ common. In particular v≥24. Moreover s(i)=s(j) by symmetry of Δ.

The six positive sites of s form an independent set, its seventeen negative sites induce one edge, and its other 76 sites are zero, by the [unique extra theorem](../2026-12-25-rank42-unique123-high-footprints/). If i,j are positive, the four other positives in H cannot belong to their H-neighborhood union, requiring u≥v+4≥28. If they are negative, H contains at least 17−2−ℓ≥13 negatives and at most two of these can be adjacent to i or j, requiring u≥v+11. Both contradict u≤27.

Finally let both be zero, and denote their counts of positive neighbors by t_i,t_j. The field equation As=−4s−2·1 gives each t+2 negative neighbors. H contains 17−ℓ negatives, at most u−v of which can be outside the union. Thus t_i+t_j+4≥17−ℓ−(u−v)=43−a−2ℓ−u≥12. But for **all** zero sites z, Σ binom(t_z,2)=9. Indeed the 15 nonadjacent positive pairs have 30 common-neighbor incidences. The fifteen negatives off their single edge have two positive neighbors each and the other two negatives have three, using 15+6=21 incidences; no positive site contributes. Two zero sites with t_i+t_j≥8 already contribute at least 12, a contradiction. Thus m≤1.

## A fourth-moment multiplicity bound for actual induced subgraphs

For any n-vertex induced subgraph with adjacency B, write e for its edges, d_i for its degrees, M=Σd_i² and ℓ₀=3+n/9. Its largest eigenvalue λ satisfies √(M/n)≤λ≤ℓ₀. The lower bound follows from the nonnegative symmetric adjacency and ||B1||²=M; the upper bound from 3I+J/9−B being a compression of seven times the whole-graph −4 orthoprojector. The lower eigenvalue bound is −4. Applying the operator inequality (3I+J/9−B)²≤7(3I+J/9−B) to 1 gives the first of
```
 M ≤ (2ℓ₀−7)2e + nℓ₀(7−ℓ₀),     M ≤ (ℓ₀−4)2e + 4ℓ₀n.
```
The second follows from B²≤(ℓ₀−4)B+4ℓ₀I by its eigenvalue interval.

An adjacent distinct pair has at most one internal common neighbor and a nonedge at most two. Squaring codegrees in tr B⁴ hence yields tr B⁴≤3M−4e−tr B³: off-diagonal sums of codegrees total M−2e, and for ordered adjacent pairs each shared third vertex loses its own unit from the doubled bound. Their sum is tr B³. Therefore for p(t)=(3t²−7t−6)²,
```
 tr p(B)=9tr B⁴−42tr B³+26e+36n ≤ 27M−10e+36n .
```
This discards only a nonpositive triangle term. If k designated eigenvalues equal −4, they contribute 4900k. Put s₀=6e−6n−70k, the sum of 3t²−7t−6 on the other n−k eigenvalues. Removing a largest eigenvalue with z=3λ²−7λ−6 and applying Cauchy to the remainder gives
```
 4900k + z² + (s₀−z)²/(n−k−1) ≤ 27M−10e+36n.
```
The left side as a function of z is minimized at z=s₀/(n−k). If a lower bound l≤λ satisfies l≥3, also impose z≥3l²−7l−6. The checker uses l=max(2e/n, floor(1000 sqrt(M/n))/1000), always rounded outward with an integer square root.

For each n and 0≤e≤floor(nℓ₀/2), enumerate all eligible even M. With j=floor(2e/n), integrality of each degree gives M≥(2j+1)2e−nj(j+1); use the two upper bounds above. This is an exhaustive relaxation, with no assumed degree sequence. For n=21 through 28 no pair survives at k=5; at k=4 the only sizes left are 26,27,28 with respectively **116,420,853** formal (e,M) pairs and the edge ranges stated. The [physical ternary exclusion](https://github.com/mxym/math/commit/602ab16bb5f80a7c74d2cbcd02add09a2a24730a) forces rank K≥4, while each of its independent supported columns yields an ordinary −4 direction of B. Since 21≤u≤27 and m≤1, all claims follow.

Run `python -I -B verify.py` (standard library, exact rational arithmetic).

Independent standard-library cold replay: PASS, all 546 repetition exclusions, exact fourth-moment multiplicity ranges, rank exactly four and u25–27.
