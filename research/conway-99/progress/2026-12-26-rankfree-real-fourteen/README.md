# Every real +3 eigenfield on fourteen sites is the uniform double-H; the mixed fourteen-site mod-seven type is impossible

Zhang, Yongxian

In any SRG(99,14,1,2), every real +3 eigenvector of support exactly fourteen is, up to scaling and sign, the difference of the indicators of two copies of the same seven-vertex graph H, with one edge joining their centers and no other cross edge. In H, the center is common to two triangles. The two remaining vertices are adjacent and each touches one noncentral point of each triangle, in complementary ways. All vertices but the center have degree three; the center has degree four before the cross edge. Conversely an induced double-H with that cross edge is sufficient, by Rayleigh equality on the sum-zero subspace. This does not assert that such a subgraph exists.

**Arbitrary real coefficients** and all graph ranks are covered. In particular, the number of oriented integral +3 fields of squared norm 14 is twice the number of such induced supports: their joining edge is their unique bridge. A field of squared norm 14 must have at least 12 sites by the [real six-shore theorem](https://github.com/mxym/math/commit/d57b56e18322936b90e09be29cf0ceaa0e55a027), and a nonunit would already put its support at at most 11.

## The seven complete one-shore cases

The six-shore theorem makes the sign seats 7+7. Normalize each sign's total amplitude to 1, writing positive vectors a,b and induced adjacencies U,V and cross incidence B. They obey
```
 (U−3I)a=Bb,       (V−3I)b=Bᵀa.                              (1)
```
Each shore must have spectral radius at least three, has no isolates, and distinct square entries must satisfy `A_ij+(A²)_ij≤2`. We enumerate *unlabeled* shores without assuming vertex transitivity: add one vertex with every possible adjacency to each surviving smaller isomorphism class. The common-neighbor predicate is hereditary. Canonicalization partitions by iterated adjacency color refinement, then tests **all** remaining label permutations within equal colors. `3I−U` is not positive definite precisely when the largest eigenvalue of U is at least 3. Fraction arithmetic, not approximated eigenvalues, yields exactly seven types. Their codes are the bits of the upper triangle in lexicographic order of pairs, with bit 0 at (0,1). They are connected: otherwise each positive component in (1) would need at least six vertices.

|Code|Status|
|---|---|
|1723696|spectral radius 3; W = three triangles sharing a center, Perron weights (1,1,1,1,1,1,2)|
|1761496|spectral radius 3; T, Perron weights (2,2,3,3,3,3,4)|
|1499940, 1761944, 1972960, 1761497, 1428848|the five strict types; 1761497 is H|

If either radius is 3, its positive Perron vector times (1) forces B=0 and the other radius also 3; the rows are then W/W, W/T or T/T with no cross edges.

## Exact cross-edge cover for the five strict types

For each strict type the checker obtains `(U−3I)⁻¹=K/d` with d>0 and K entrywise **nonnegative**, and similarly `(V−3I)⁻¹=L/e`. This is verified, not assumed for arbitrary graphs. On a nonempty chosen subset of cross edges indexed by l=(i_l,j_l), set x_l=a_(i_l)>0. In any physical completion,
```
 X_lh=Σ_g K_(i_l,i_g) L_(j_g,j_h),        Xx ≤ de x.          (2)
```
This follows by applying the two nonnegative inverse matrices in (1) and retaining just the chosen edges. Thus a one-edge choice already requires `K_ii L_jj≤de`. The exact depth-first search builds all other edge subsets in order, rejects actual adjacency/common-neighbor violations, and tests (2). If a nonnegative nonzero integer word z has `Xz>de·z` at each of its positive coordinates, the subset cannot be completed: take a maximizer of z_l/x_l in (2). All other coordinates automatically have nonnegative image. The search tries finitely many powers starting at ones; if these do not certify anything, **it continues branching**, never treating an unresolved numerical sign as an exclusion.

For a putative *complete* subset, (2) becomes equality and normalization `Σa=Σb` adds one rational equation using the inverse formulas. A strictly positive z with `Xz<de·z` rules out equality only for that subset, not its extensions. Otherwise the checker computes the exact nullspace. Each nontrivial surviving normalized nullspace has dimension one; signs and strict positivity of the reconstructed full vectors are actually tested. All fifteen unordered pairs of strict one-shore types reduce to just three labeled choices, all H/H:
* one center edge (6,6) gives all magnitudes 1/7;
* (0,0),(1,1) or (0,1),(1,0) gives magnitudes proportional to (2,2,3,3,3,3,4). These two cases are isomorphic: H permits exchanging vertices 0 and 1.

## Resolving the exterior of each unwanted core

At the 85 remaining sites a binary neighbor mask m on the fourteen sites must satisfy weighted balance m·(a,−b)=0. For core pair i,j its exact required exterior common-neighbor stock is `c_ij=2−A_ij−(A²)_ij`. No mask may contain a pair with c_ij=0. Assign a nonnegative multiplicity to every remaining mask. Its column `(1,m_i,m_i m_j)` must sum to `(85,14−deg(i),c_ij)`. The standard-library checker regenerates *all* masks and three integer prices with every column product ≤0 and strictly positive right-side product:

|Core|Mask columns|Strict integer margin|
|---|---:|---:|
|anticomplete W/T|105|136|
|anticomplete T/T|129|66|
|two-edge nonuniform H/H|34|70|

For anticomplete W/W a short geometric contradiction is stronger than this pair relaxation. Write p,q for the two windmill centers, each of weight 2, and choose any of their two common neighbors u,v. Both are exterior by anticompleteness. They cannot be adjacent: then this adjacent pair would already have two common neighbors p,q. In the matching induced on N(p), let w be the unique mate of u. It is not v. Since all six positively weighted leaves are fully mated within the three selected triangles, w is not a selected leaf. Nor can it be in the negative windmill, and it is not adjacent to q (p,q have only u,v as common neighbors). The positive mass at w's neighbors is just 2 from p; it sees no selected leaf because its only neighbor in N(p) is u. Its two common neighbors with q already include u, an exterior site. Therefore w can see at most one negative leaf and cannot see the negative center. This contradicts balance at w.

Only the all-unit H/H remains. Its distinguished bridge, true eigen-extension, and amplitude are as asserted.

## Consequence for *all* weight-fourteen mod-seven fields

The finite [rank-free modular classification](https://github.com/mxym/math/commit/75e65d68a3f7edcf25c0db77473a641bd07f44e5) left two ordinary representatives up to scaling: seven +1/seven −1; or six +1/six −1 with one +2/one −2. It proved, **without presupposing an integral lift of h**, that the ordinary signed representative in the mixed case would itself be a true real +3 integer eigenvector: its integral +3 and −4 projections cannot both be nonzero at square 20, and it cannot be −4. That entire mixed case is now impossible since the amplitudes are unequal.

For the remaining uniform representative of square 14 the same integral projections make it a pure real +3 or −4 field; the former is the double-H just classified, the latter the [actual Fano](https://github.com/mxym/math/commit/e36b50c4ae8841513d9ad3de51a5a3bc40d3035a). Conversely these actual supports give modular eigenfields. This does **not** imply that an isotropic mod-seven reduction from double-H can never also admit a *different* integral −4 lift. Weight fifteen and larger supports are not excluded here.

Run `python3 -I -B verify.py`. All generating, canonicalization, positive-definiteness, matrix inversion, pruning, nullspace, and exterior tests use only the standard library and exact arithmetic. No external graph data or numerical optimizer is needed.
