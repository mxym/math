# Finite observations of rational tree grammars

For a finitely presented multilinear tree grammar over the rationals,
this package decides whether the observed image is finite. If it is,
the image and its inverse fibres can be constructed. If not, a single
genuine context, inner tree and exterior observation certify an
infinite one-parameter family. Ordinary rational weighted tree automata
and scalar polynomial observations of arbitrary CFG matrix products
are included.

Two additional outputs are the full subspace of finite-valued linear
observers (and any supplied polynomial degree analogue), and a
dimension-only subsequence deletion bound for arbitrary elementwise
periodic rational matrix monoids. The latter does not assert a bound
on the cardinality of an infinite periodic monoid.

See PROOF.md for the precise statement and proof, and UPSTREAM.md for
the distinction from finite-generator matrix monoid algorithms,
classical tree syntactic algebras, and monotonic weight structures.
No polynomial-time or general positive-dimensional joint affine closure
claim is made.

    sha256sum -c SHA256SUMS
    python3 -B verify_periodic_radical_fibres.py
    python3 -B verify_finite_tree_observers.py

The Python checks require no third-party packages and are finite
exact controls, not substitutes for the structural proof.
