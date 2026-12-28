# Unequal 444 and 446 prices on common-positive short 337 matchings

Zhang, Yongxian. In the rank-38 no-026 case let U=B−2M be the number of fields left by any maximal matching of genuine 337s whose half squared distance r is at most 17 and which share a positive vertex. The same bounds apply to any subfamily with no such joined pair. Write G444 and G446 for all actual integral fields in the indicated charge-four shells. The labels are not restricted to the native sublattice.

For every row simultaneously, with Z=55aG444+56bG446, one has

    4U²/99 ≤ 2KU+2Z,        U ≤ 99K/2+Z/K.

|a, the cost of r=32|b, the cost of r=31|K|
|---:|---:|---:|
|4|1|1718|
|6|2|1689|
|7|3|1661|
|9|4|1646|

The sums are alternatives, not independent supplies. In particular the second row gives U≤83605.5+(330G444+112G446)/1689. Replacing K by 1690 throughout the same proof is valid and gives U≤83655+(330G444+112G446)/1690. A positive uniform lower bound for B minus the applicable upper bound for U gives a matching of at least its half rounded up; ruling out an unjoined family is not by itself ruling out the graph.

**Proof.** Use the actual-root, signed-slot, residual-real and rank-38 finite kernels and inverse H=d_p−1−b−c of the [rooted harmonic theorem](https://github.com/mxym/math/commit/a198eb7b8b0d32737516bb2d287de2c770bc448d). For the 240 necessary pair relations with r≥18 let H0 be the supplied positive integral combination of these kernels. Put s=−max H0 over all r≤30 relations in this range. The exact certificate checks s>0, all diagonal values of the summands equal one, 1+H0/s has diagonal <K, and all its radius-31 and -32 entries are at most b and a, respectively. For n residents at p, positive semidefiniteness bounds n² by the sum of the values of this kernel including constant 1. The sum over 99 roots has diagonal contribution ≤2KU. A paid off-diagonal pair is unordered and counted twice at that root. For fixed (p,H) there is at most one inverse pair in the unjoined family: two diagonals of a common midpoint would form a rectangle whose adjacent half squared distances sum to r≤32 whereas both are ≥18. The actual charge-four field H is zero at p, of norm 108−2r. It has at most 55 or 56 zeros in the two shells, proving the claimed physical price without a native-only assumption. Finally use Cauchy on the 99 root populations of total 2U and take the parabola's tangent at U=99K/2.

Run python3 -IB verify.py beside kernels.py and mixed.json. Standard library only. Recreates the 14 signed-geometry idempotents, 16,856 finite-sphere points, fixed real tensors, and all 240 possible pair relations for each row, in exact rational arithmetic. No graph realization, solver, or floating point is assumed.
