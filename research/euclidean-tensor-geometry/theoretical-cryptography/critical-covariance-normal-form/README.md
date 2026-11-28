# Simultaneous covariance normal form on critical quotient lattices

The averaged conditional covariance of a finite integer law has a common normal form over all its entropy-critical difference flats. There is no conditional centering requirement. One flag-preserving unitriangular map removes exactly the linear regressions on block innovations. What remains is an innovation baseline plus positive-semidefinite increments. Each increment is supported on the common strict lower blocks of its upper-set label and is activated when the hidden ideal hits that label.

The tuple is invariant up to blockwise congruence, and an explicit rational representation gives it in polynomial bit time without enumerating ideals. Every allowed rational matrix tuple has an exact integer realization with the full prescribed nonempty critical lattice and block ranks. In the realization the baseline and generated difference lattices can be chosen independently of the matrix tuple.

The intrinsic log-determinant square separates its arithmetic index, the increment shared only after the two ideals separate, and exclusive increments overlapping in the correct inverse metric. This supplies exact global modularity tests and a polynomial-bit minimum for the determinant objective with rational logarithmic element penalties, once the critical representation is supplied. These do not assert a method to discover the representation or to compare arbitrary transcendental objectives.

See [PROOF.md](PROOF.md), [UPSTREAM.md](UPSTREAM.md) and [RESULTS.md](RESULTS.md). Both checks need only standard-library Python.
