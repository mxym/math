# Normal closures and optimal Galois lift fields

For a finite rational projective group in fixed coordinates, let D be its group of positive determinant-magnitude classes. PROOF.md gives the normal closure of every phase-generated lift field, the exact intersection of the degree-minimum Galois lift fields, and closed formulas and a common finite ambient field for all the degree-minimum Galois lifts. The exact relative degree, count and a symbolic catalogue can be obtained in polynomial bit time from binary radical generators without factoring input integers. The distinction from the absolute-degree problem is exact: in the binary-exponent model the latter needs Euler's totient, which is small to compute when the rational generating matrices are explicitly given.

Replay with Python 3.10 or later:

    sha256sum -c SHA256SUMS
    python3 verify_normal_hulls.py
    python3 verify_effective_cores.py

RESULTS.txt records both outputs. The independent checks use finite radical actions and reduced coprime coordinate arithmetic, respectively. The lattice elimination in the second verifier is for finite checks; the bit-complexity theorem uses standard polynomial-time integer normal-form algorithms. UPSTREAM.md records the comparison scope.
