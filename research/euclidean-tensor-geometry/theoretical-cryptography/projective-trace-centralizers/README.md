# Projective tensor atoms and centralizers in trace algebras

Nonzero polynomials of one letter-count vector, taken up to scalars, form a trace monoid of tensor atoms over any field. Its heap is effectively computable by fixed-count occurrence cuts and a sparse orientation identity, including signed inputs with zero augmentation.

[PROOF.md](PROOF.md) uses this structure to determine the entire centralizer of every multihomogeneous element: a polynomial ring in the primitive components of its atom heap, tensored with the trace algebra of independent complementary letters. A separate rank-one leading criterion gives commutativity and a sharp finite-module bound for some inhomogeneous elements, and an exact polynomial-ring answer when the leading root is primitive.

Run `sh replay.sh` to reproduce the two separate finite exact checks. See [UPSTREAM.md](UPSTREAM.md) for scope and classical ingredients. This is not a solution for all inhomogeneous trace centralizers.
