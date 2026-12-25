# Real short-pair codegrees in the exchange-25 graph; a graphwide price without a free center

Zhang, Yongxian

Work on the rank-38 residual seven-family face 016,020,121,125,127,226,337. Let u,v be genuine 337s with a common positive pair P and one-sided negative exchange radius r<19. Let μ be the number of *other genuine 337s on P* at exchange 25 from both u and v. The following are ceilings, not attained examples or a palette exclusion:

| r | 7 | 10 | 11 | 14 | 15 | 16 | 17 | 18 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| μ at most | 142 | 274 | 316 | 396 | 174 | 161 | 164 | 171 |

At r=14 a nonnative difference gives at most 106. At r=10 or 11, if neither root sees either sign shore of v−u, the maxima improve to 19 or 42. At r=10, unordered root heights (0,4),(3,4),(4,4) admit **no** common center, and at r=11 (4,4) admits none. Nothing here says an r=10,11 source pair without a common 25-center is itself impossible.

For each actual 337 b on the graph, put d_b=its number of actual radius-25 neighbors. With F and E25 as in the [zero-defect 337 × 444 matching identity](https://github.com/mxym/math/commit/9485b13b3adef9ab7f758950156afe35e5f44691), and Q the [genuine short weight](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109), write E_r for the number of physical pairs at radius r. If K_r denotes this table, then
    sum_b max(0,ceil((19 binom(d_b,2)−F(d_b))/7))
       ≤ sum_(u<v, r<19) ceil((19−r)/7) μ(u,v)
       ≤ sum_r ceil((19−r)/7) K_r E_r ≤ 396 Q,
    Q = sum_r ceil((19−r)/7) E_r   (r<19),     sum_b d_b = 2 E25.

The first inequality counts actual short pairs inside each 25-neighbor star. Each pair has one specific positive pair and no fresh overall B factor. Use the blind and nonnative discounts on the appropriate terms if their stocks are known. The two displays do not force E25>0, and a lower bound on Q must not be substituted for an upper bound.

## Three physical blocks and their real dimension

On this face a 337 has a nonadjacent positive pair P={p,q} and both common hats negative by the [no-026 transfer](../2026-12-20-unit-26-37-transport.md). Encode it by its four *zeros* on each 12-site private wing and its seventeen far *negatives* on the 71 far sites. A pair's label intersection has size 25−r. Its actual 25-neighbors have disjoint labels. If h,g are the numbers of private exchanges in each wing (we may sort them), then every common neighbor of u,v chooses four zeros from 8−h and 8−g stations and seventeen negatives from 54−r+h+g stations. All other coordinates are fixed. For variance computations one may instead encode private *negatives*, of cardinality 4−h,4−g on those blocks. Let n=70−r be their total length. Distinct common fields exchange at least seven by the neutral minimum. Radius eight forces 230, nine gives 018, twelve gives 024 and thirteen gives 026, all forbidden here (see the [337 midpoint](../2026-12-20-conway-337-common-pair-midpoint/)). A radius-seven difference is an actual Fano and has h=g=1 by the [root-height midpoint and Fano restriction](https://github.com/mxym/math/commit/8fc5fd32fec30917ac6030ad5f3c096c6482a583). Hence r=7 common-neighbor pairs themselves exchange at most 23. On all other source radii it suffices to allow exchanges up to 25.

Their differences are real −4 adjacency eigenvectors supported on these n sites. The orthogonal projector is Π=(3I−A+J/9)/7. Let H be its n-site compression, k the multiplicity of eigenvalue 1. Any supported −4 eigenvector restricts into this eigenspace, so the affine dimension of the fields is ≤k. In the induced subset write e for its number of edges, τ for its triangles, d_i for its degrees. With totals t=tr H, v=tr H² and w=tr H³, we have

    t=4n/9,    v=(783n+n²+126e)/3969,
    343w=27n+18e−6τ+(1/3)sum_i(3−d_i)²+(n/27)(3n−2e)+n³/729.

The largest nonprincipal adjacency eigenvalue is 3, so 2e≤3n+n²/9 by projecting the indicator off constants. Every neighborhood is seven disjoint edges; 3τ≥max(0,2e−7n). A²=12I−A+2J and Cauchy on the 99−n exterior degrees give sum_i d_i²≤12n−2e+2n²−(14n−2e)²/(99−n). Substituting bounds w from above. The positive contraction H has rank ≤44, the real multiplicity of −4; removing the k unit eigenvalues gives (t−k)²≤(44−k)(v−k) and (v−k)²≤(t−k)(w−k). The checker scans each feasible integer e. For the table's eight radii the resulting ambient spherical dimensions (one plus the affine upper bound) are respectively **20,19,18,17,16,16,15,15**.

With block sizes n_j and negative occupancies k_j the points lie on a sphere of *squared* radius V=sum k_j(n_j−k_j)/n_j about the three uniform densities. Any radius upper bound used below is legitimate in the same spherical dimension: project this center onto the affine span of the points and adjoin one constant perpendicular coordinate to reach the chosen radius. For a pair exchanging s the normalized product is 1−s/V.

## Physical height radius; genuine independent shores only

For r=7,10,11 both sign shores S,T of the difference f are independent. At 7 each vertex's opposite degree is 4+k, with k its same-shore degree; a vertex in a seven-shore cannot have k>0 by the standard Fano structure. At 10 or 11 a same-sign edge produces a genuine 228 or 230 by subtracting its two station vectors, impossible here; see the [independent-shore switch proof](https://github.com/mxym/math/commit/12d1a59f30838071745fb5136c91c0afe1210e1d). Thus each shore has four opposite neighbors at every vertex. Outside both shores write t(x)=d_S(x)=d_T(x). Its total is 10r, its square-sum 10r+2r(r−7), using A² on the S indicator and subtracting 16r on T. Each t≤7 since S is independent and each link is a matching.

Outside S,T and P let M be the 35−r common negatives of u,v and O the 62−r remaining sites. The sums of t on M and O are respectively 2r+h+g and 8r−2h−2g. For the first formula sum the field equation of the endpoint negative on S and zero on T over S, with roots contributing h+g; the second follows by subtraction. A common 25-center c is negative at all the h+g near sites on *each* difference shore, and at neither of their far sites. The same equation summed over S now gives total t over its exterior negatives 6r−7(h+g).

Let H be the total t on the two hats (not the projector compression in the preceding section). Write z,w for the heights summed over the variable private M blocks of sizes 8−h,8−g. The heights on the fixed private O blocks of sizes 4−h,4−g are o=2r−5h−H−z and p'=2r−5g−H−w. Indeed the sum of A1_S over each root's neighbors is 2r−h or 2r−g by A², with the T-neighbors contributing 4h or 4g. The fixed far M block of size 17−r+h+g has total f'=2r+h+g−H−z−w; the variable far O block has total l=8r−2h−2g−o−p'. The common center is negative on both hats and the two fixed private O blocks, not at any fixed far M. Its count-weighted height on the variable blocks is s=6r−7(h+g)−H−o−p'.

For variable block totals v_j=(z,w,l), the dot product of the centered common field with the block-centered height vector is s−sum k_j v_j/n_j. The squared norm of that vector is at most

    L=10r+2r(r−7)−h²−g²−sum_balanced_fixed_squares−sum v_j²/n_j.

The balanced-square term equalizes the integer heights on each fixed block at its specified size and total. If the bound on variable squares is below the necessary balanced sum, discard this case. After projection the squared radius is at most V−(s−sum k_j v_j/n_j)²/L. For L=0 the numerator must vanish. Exhaust 0≤H≤14 and nonnegative z,w within the two root totals. A negative squared radius rules out a center altogether. For other r only the three-block radius bound is used; no independent shores are presumed.

## Two genuine finite anchors

Use the [rank-38 six-dimensional square-discriminant residue space](../2026-12-20-rank38-337-seven-common-pair.md). Center an actual 337 by adding 1/3 to every coordinate. Its norm is 26=5 mod 7 and two such same-root fields at radius s have finite product 5−s. Thus any common 25-center has finite product 1 against each anchor. Distances of two centers in the following reduced spaces have squared length 2s mod 7.

* If r is neither 0 nor 3 mod 7, the anchor plane is regular of determinant r(10−r). The projection onto it is (u+v)/(10−r). Its orthogonal complement has dimension four and determinant square class that of r(10−r); residual centered points have norm q=5−2/(10−r).
* If r=0 mod 7 and u−v=0 natively (possible only at 14 here), subtract u/5, leaving dimension five, nonsquare determinant, q=2. If u−v is an actual nonzero isotropic residue, all centers are orthogonal to it. Divide its perpendicular by its radical, then separate the norm-five image of u. The result has dimension three and square determinant, q=2. Removing a hyperbolic plane changes the determinant class by −1. A true Fano at rank 38 cannot be original-native, since the native nonzero neutral minimum is 28.
* If r=3 mod 7, n=u+v is a **nonzero** isotropic vector (a common center has product two with it). The orthogonal difference u−v has norm 2r=6. All center differences lie in n-perpendicular; divide by its radical and then restrict perpendicularly to u−v. This gives a three-dimensional square-determinant translation space, with the same squared distances modulo seven. Two centers with identical projected points have identical original residues: their difference would be a multiple of n, and their equal norms and common product two with n force that multiple to vanish.

Differences projecting to zero in the regular case or with natively coincident anchors are original-native. No radius-seven pair can have that property. When q=0 (r=11,18), count the nonzero residual points and the single zero residual class separately. In the latter physical family distinct radii can only be 14 or 21. The norm-zero four-space is nonsquare, with Witt index one: two nonzero orthogonal isotropic vectors must therefore be proportional. Repetition of a residual point is permitted: we count physical fields, not residue labels. At 14 use the larger bound over the two possible anchor cases.

## Positive kernels and finite exact certificates

For unit vectors in a real Euclidean D-space, the normalized spherical harmonic kernels G_j(x·y) are positive semidefinite. Here G_0=1, G_1=x, and (j+D−2)G_(j+1)=(2j+D−2)xG_j−jG_(j−1). For recall, the reproducing kernel of the degree-j harmonic restrictions is the sum of Y(x)Y(y) over a real orthonormal basis. Orthogonal invariance makes it zonal; its differential equation (1−x²)G''−(D−1)xG'+j(j+D−2)G=0 with diagonal normalization G(1)=1 gives the displayed polynomials. This supplies the required positive kernel, not just norm power inequalities.

The finite side also uses only Gram matrices. In the translation space with quadratic dot define a fixed integer wave w=(1002,623,−223,−901,−901,−223,623) on F7. For each probe norm a use coordinates w(p·x−i) over all nonzero probes p of norm a and all shifts i∈F7. Their normalized Gram entry is computed from the autocorrelation of w and the counts of p with specified p·(x−y). It depends only on the norm of the difference and whether it is actually zero. Where the centered points have a fixed finite norm q and are nonzero, also use coordinate weights w'(p·x) on all probes p of fixed norm a, where w' is any particular seven-integer vector printed in the receipt. Their diagonal norm is constant by finite orthogonal symmetry (or by the one-slice formula below). Entrywise products with any real spherical kernel are Gram matrices by the tensor product.

Details for the finite integer counts, including the degeneracies: N(d,δ;a) counts norm a under diag(1,…,1,δ) over F7, by convolution of seven entries. For a probe p of norm a with p·x=i, x nonisotropic of norm t, the count is N(d−1,δ/t;a−i²/t) by projecting off x. For nonzero isotropic x it is 7N(d−2,−δ;a) at i=0 and 7^(d−2) otherwise, by a hyperbolic pair. At x=0 only i=0 is possible. For two norm-q points with product p0 and specified probe heights i,j: if y=λx require j=λi and use the one-point count. Otherwise for q nonzero remove x, using residual y−(p0/q)x of norm q−p0²/q and required product j−p0 i/q. If q=0 and p0≠0 their plane is hyperbolic; its projection has norm 2ij/p0. The remaining count is N(d−2,−δ/p0²;a−2ij/p0). These are also the tests for permissible proportional/nonproportional columns; none require enumerating an ambient collection of large vectors.

For a family of N actual centers let x_j be the average per center of its ordered off-diagonal partners in each allowed physical finite/real relation. It is nonnegative and 1+sum x_j=N. Each normalized kernel gives sum K_j x_j≥−1. The extra linear row says the average number at radius 7 is at most two (at most one for source r=7): the face has [at most two physical Fanos](../2026-12-23-last-seven-fano-016-angle-two-price.md), and each offers at most one partner to a given field at fixed roots. For source r=7 its own Fano cannot be reused among common centers, which agree identically on its support.

Each receipt contains only positive integer row multipliers. Write each row as A x≤b and sum; the checker verifies the minimum left coefficient m is positive, proving N≤floor(1+sum b /m). No floating-point solve is part of the proof. Where q=0, add the two checked physical subpopulation bounds, not a product. Run `python3 -B verify.py` (standard library).
