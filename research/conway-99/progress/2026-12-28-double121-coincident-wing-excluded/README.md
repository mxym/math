# A doubly centered 121 edge cannot have coincident colored wing signatures at mod-seven rank at most 38

Zhang, Yongxian

Let an edge of a putative strongly regular graph with parameters (99,14,1,2) have two distinct centered genuine 121 directions. In the [39-site physical panel](https://github.com/mxym/math/commit/f9c2ad505a1a55f4bc6f0c219b24c0a3f1339ddf), each of the 12 tips in each endpoint wing sees exactly one vertex of each of the two dark hexagons. Each wing gives 12 distinct ordered pairs in their 6-by-6 product. **If the mod-seven rank of K=27I+J−9A is at most 38, these two twelve-element sets cannot coincide.** This is invariant under permuting the rings, changing signs, or swapping endpoints. No condition on ordinary 016 lines, absence of a palette color, prism completion or automorphisms of the graph is imposed. This does not exclude all double-centered edges or a whole graph.

## Exhaustive domain

Start from the cited 39-site colored atlas. Restrict its splits to equal U,V masks before wiring: 18 splits survive the published necessary wiring and real spectral tests, with 4,016 residual labeled representatives (not claimed non-isomorphic). The verifier reconstructs the entire restricted list and checks its SHA-256. [Every actual board has real rank 37](../2026-12-28-double121-real-rank-exactly-37). A good prime in the explicit 21-prime list has rank 37; if none does, a hypothetical positive semidefinite rank-37 K[H] would have a nonzero positive principal 37-minor ≤28^37 by Hadamard, divisible by the product of the 21 primes, which is larger. A higher modular rank would already contradict real rank 37. The good-prime modular nullspace test and the two centered equations give the necessary exterior columns exactly as in the published real-rank package. There are 60 mandatory signatures on each wing: 12 singles and 48 pairs. All exterior vertices have distinct left and right signatures. At this stage 1,932 panels cannot have real rank 37. No numerical tolerance causes an exclusion.

## Exact geometric tests

Both real matrices vI+fJ+gA, for (v,f,g)=(27,1,-9) and (44,-2,11), are positive semidefinite (multiples of the −4 and +3 spectral projections). For either old panel matrix H the floating-point computation merely proposes an integer 39-square matrix W. It cannot certify a rejection. Set s=128, Q=WᵀHW−s(W+Wᵀ). For the mask of a proposed external vertex i put k_i=f·1+g·mask_i. The diagonal d_i=k_iᵀQk_i+s²(v+f) must be nonnegative. For any possible adjacency b of two different external vertices,

    (k_iᵀQk_j+s²(f+g b))² ≤ d_i d_j .

These are exactly the one- and two-vector PSD tests for the integral witnesses (Wk_i,−s e_i), with arbitrary W. The program checks the stated bounds on W and Q; all products here are exact signed integer computations (128-bit for the last square). Exact old degree/codegree tests are imposed. For example, if two marked external vertices are joined, they have at most one common old neighbor, and each of their old neighbors cannot overfill the codegree with the other new vertex.

Over F7 select a maximal nonsingular principal minor B of the current old panel (column pivots of the symmetric matrix suffice). If it has rank r the residual Gram has rank at most 38−r. For r=35,36,37,38 put d=38−r. Any symmetric matrix of rank at most d over F7 can be represented by vectors in one of the two nondegenerate d-dimensional orthogonal spaces: diagonalize and pad missing dimensions. For d=0 there is one space. Both types and every vector of the prescribed norm are covered by the code. The Gram between two residual vectors must equal 1−kᵢᵀB⁻¹kⱼ or −8−kᵢᵀB⁻¹kⱼ, with a permitted adjacency flag. Here k denotes the actual mod-seven K-column restricted to the pivots (not the real PSD test columns).

Old nonpivot residual vectors pair to zero mutually, including their norms. In dimensions ≤3 their span has dimension at most one. Each new mask fixes the vector of its products with these old radical vectors. If all chosen product vectors vanish we may ignore the old radical (a relaxation). Otherwise they are nonzero multiples of a single normalized coefficient vector, which occurs among the masks in the selected left groups; the verifier loops over all such types. The corresponding isotropic vector of the ambient space may be sent to a fixed nonzero null vector by an isometry. Stabilizers used to quotient subsequent vector choices preserve both the coordinate subspace and the fixed null vector. This is safe even for a degenerate completed Gram matrix. For r<35, choose a required left wing signature, branch over every candidate mask and every permitted 0/1 adjacency to that newly assigned vertex; then recompute the principal minor. No branch is rejected merely for not increasing the rank.

The search requires only 21 selected left groups with mutually distinct right groups; every actual completion must pass this weakening. Both possible ambient isometry types, stabilizer orbits and all surviving mask extensions are covered. Running out of a node/anchor budget returns OPEN, not a contradiction, and the verifier accepts no such record. The two-sided numerical proposal for W may change witness trees on different machines but every pruning inequality is re-evaluated exactly.

| rank of old K[H] mod 7 | excluded by real-rank test | excluded by physical finite search |
|---:|---:|---:|
|31|4|0|
|32|184|0|
|33|1,284|20|
|34|460|248|
|35|0|1,816|

Replay with Python 3.10+ and a GNU-compatible C++17 compiler: python3 -IBu verify.py. To supply the old published atlas source separately use --archive <directory containing atlas.cpp, wires.cpp, gram.cpp>. --gram accepts the full published 1,389,170-line raw gram table or its gzip; the restricted input hash is always checked. --reverse replays the full list in reverse order.
