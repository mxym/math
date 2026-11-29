# Spin inertia extensions and all classical length-two groups

Every complex character of the first congruence kernel of a spin group over a finite local square-zero ring of residue characteristic two extends to its inertia group. This includes the simply connected spin groups of both parities, all residue degrees, both ordinary even quadratic-form signs, and arbitrary finite ideal dimension.

The proof detects the central Clifford Lie direction that is invisible in the orthogonal quotient. The apparent mixed-characteristic sign in an affine primary-space exchange is cancelled by the norm-one correction; the remaining returning block defects have weighted trace zero. With the pinned special-linear and symplectic inputs, this settles the classical-root part of the arbitrary-prime degree comparison of Stasinski--Vera-Gajardo, including intermediate central isogeny types and unramified forms. A tame pinned triality corollary also gives split type G2 in characteristic two. Character-table equality, characteristic three for G2, the other exceptional bad-prime cases, and more than one square-zero layer are not asserted.

See [PROOF.md](PROOF.md), [UPSTREAM.md](UPSTREAM.md) and [RESULTS.md](RESULTS.md). The two independent, small arithmetic replays require Python 3 only:

    python3 -B verify_clifford_normalizer.py
    python3 -B verify_affine_phase.py

Neither replay is an exhaustive proof or a computation on an external system.
