# At least 1,128 vertex-disjoint close 337 pairs on the low-018 face

Zhang, Yongxian

In the rank-38 branch with genuine 018 and no genuine 026, suppose at most 128 **unoriented actual** 018 axes exist. Join different genuine positive-charge 337s if they share a positive site and their squared distance is at most 34. **Every maximal matching of this graph has at least 1,128 edges, hence 2,256 distinct endpoints.** This replaces the [440-edge guarantee](https://github.com/mxym/math/commit/af4d7a903209c5441238e51f1b26b812c0cc3f83); it does not rule out the low-018 face.

Let B be the total genuine 337 population, M the size of a maximal matching, U=B−2M. At each site p, consider the survivors positive there; denote their number n_p. Their 99 populations sum to 2U. No two of these survivors have half squared distance r below 18. For their ordered root-marked pairs use the 240 possible (k,u,r,t) relations from the [rooted signed-slot and spherical certificate](https://github.com/mxym/math/commit/a198eb7b8b0d32737516bb2d287de2c770bc448d). Here k counts common matched tip pairs in their two four-zero-tip choices, u counts common tips with the same sign; t labels the finite inner-product relation (with t=7,8 reserved for equality and antipodes in the six-space).

**The high-radius sector is not homogeneous.** At r=31 or 32, H=d_p−1−b−c is an actual charge-four field of norm 46 or 44, respectively, zero at p. For fixed p and H, at most one unordered survivor pair occurs: two representations with the same sum give transverse half-distances adding to r, one at most 16. At r=31, the finite scalar product is 2. It has two relations, t=2 for a non-antipodal pair, t=8 for genuine finite antipodes. The latter is *equivalent* to H being native. Indeed H+4/9=(d_p+1/9)−(b+1/3)−(c+1/3); the first term is the centered native station, and the finite six-space used here is the actual quotient by the native centered lattice, not an extension of the lattice. See the [original projective pool](../2026-12-24-rank38-projective26-pool.md) and the [lossless sum/difference split](../2026-12-25-rank38-joint-native337-census/README.md). These quotient statements require rank 38 but not absence of 016. We do not equate a zero finite **norm** with a zero finite **vector**.

For sector a in {native, nonnative}, write P_a for the number of norm-46 fields with a single positive, D_a for the number with a double negative; subtract the native row from the entire physical row for the nonnative supply. From the physical root budget in the 440-edge certificate, (u=0,a) has at most 51P_a+42D_a distinct receipts, (u=1,a) at most 14D_a. On r32 the unweighted cap is 55G444 and the k−1 weighted cap is 33G444−3T444, where T444 counts actual negative triangles in actual norm-44 charge-four fields. A real receipt cannot be booked twice at the same (p,H). Capacities for the different root sectors are upper bounds, not existence statements.

**One certified joint kernel.** Use the 52 nonnegative integer coefficients in kernel.json on the already proved positive-semidefinite kernels (their diagonal is 1). Let Y be their sum, s the negative of its largest off-diagonal entry on r≤30 in the survivor relations. The verifier reconstructs all 240 entries, checks s>0, and checks the bounds for 1+Y/s:
* diagonal ≤ 41999/25;
* r≤30: ≤0;
* r31, in order (u,t)=(0,2),(0,8),(1,2),(1,8): ≤ 321/250, 28977/500, 0, 28169/500;
* r32: ≤ 704/125+(211/10000)(k−1).

The finite checks are exact rational arithmetic; no numerical sign is used. Denote by C the result of weighting the physical capacities above by these r31/r32 coefficients. In summing on both orders of a marked pair, n_p² is at most the sum of the entries of 1+Y/s, by positive semidefiniteness of Y. Cauchy over the 99 roots gives 2U²/99≤(41999/25)U+C. At U_0=86000 its tangent gives
~~~
       T U ≤ 2·86000²/99 + C,       T=4·86000/99−41999/25=4442099/2475 .
~~~
This tangent is valid regardless of the true U.

**Four original prices.** The original 221-coordinate bounds in the populations D=0..35, 36..75, 76..110, 111..141 (ordinary 016 count D, distinct from the norm-46 double notation) cover all 284 actual integer cells with native Hoffman count 0 or 1. They give uniformly
~~~
        B−C/T ≥ 1003027232512778433/11730695039200 .
~~~
The kernel inequality and four prices together imply M≥26459392512778433/23461390078400 >1127. This is a demand for actually compatible field pairs, not an upper bound on their number or a graph nonexistence claim.

Reproduce in a complete math checkout with `python3 -IB verify.py`. Alternatively pass the same five original files as in the 440-edge package: rank38 four-family ZIP, global-small-shelf verify.py, three-stock check.py, station replay.tar.gz, and complete337flags flags.py. Local spectrum.py and kernels.py contain the standard-library kernels from the [independently verified asymmetric tariff](https://github.com/mxym/math/commit/3e4fa3e3949c2946a06c8a8e8dc6db0799daa824); projected.py rebuilds the new coefficients and all 240 inequalities. The original-price verification expands the station archive, distinguishes native 446 fields from all actual ones, and checks the exact original-coordinate identities and nonnegative multipliers for each cell. No LP solver is needed for replay.
