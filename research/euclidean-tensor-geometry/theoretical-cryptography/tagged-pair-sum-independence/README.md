# Exact tagged independent subspace decomposition

For explicitly tabulated finite laws with observed tags, a finite family of rational matrices gives the canonical finest shared independent decomposition. All other independent splits group its blocks. The algorithm uses grouped weighted differences for equal pair sums, a rational commutant, and the common signatures of the actual difference vectors, without evaluating a moment generating function or factoring a characteristic polynomial.

The proof also gives a condition-number bound for rounding approximate projectors, an upper and lower linear-order moment requirement, and a positive entropy–rank penalty for tilting away from known independent blocks. Conditional factors may have different supports and ranks in different tags. The paper does not infer hidden mixture labels or solve arbitrary entropy–rank minimization in an irreducible block.

See PROOF.md for the full theorem and UPSTREAM.md for distinction from prior independent subspace and joint block diagonalization methods. Both standard-library Python checks can be run directly; see RESULTS.txt.
