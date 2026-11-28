# Prior work and scope

- [Observable state compression for tree
  evaluations](https://github.com/mxym/math/tree/02d0284e9a94f3575b524bf60836cb2517aeb5d7/research/euclidean-tensor-geometry/theoretical-cryptography/observable-context-fibres)
  gives the disjoint quotient compilation and a sharp cardinality
  bound with one explicit common field, plus an invertible-matrix
  nonsplit variant. Its nonsplit argument crucially stores actual
  partial matrices, using invertibility to bound their degree. This
  note removes both restrictions simultaneously. It uses a trace of
  whole modules, not a trace of chosen representatives, stores only
  quotient signatures, and supplies a uniform polynomial bit bound
  for computing the module bases over arbitrary finite complex
  character spaces. The quotient idea and the ordinary union/product
  rank bookkeeping are credited there, not reclaimed.
- Stefan Kiefer, Ines Marusic and James Worrell, [*Minimisation of
  Multiplicity Tree Automata*](https://arxiv.org/abs/1410.5352v4),
  §3, use forward/backward spaces and their pairing rank in
  minimization of weighted automata. Guillaume Rabusseau, Borja Balle
  and Shay B. Cohen, [*Low-Rank Approximation of Weighted Tree
  Automata*](https://arxiv.org/abs/1511.01442v2), §3, Lemma 1,
  Theorems 4–5 and Algorithm 2, calculate real tree/context Grams via
  tensor-square contractions for singular-value approximation. We do
  not claim those span or double-layer operations as novel. The
  present finite, state-constrained occurrence model has a different
  problem: compute the rational bit complexity of symbolic nonsplit
  spans over complex embeddings, then enumerate the exact fibres of
  individual runs. The marked quadratic forms are only a
  height-certificate argument for deterministic rational elimination;
  they are not a positive complex covariance estimator or a
  convergence claim for an infinite automaton.
- [Exact sparse additive spectra on finite-algebra
  networks](https://github.com/mxym/math/tree/b94d6ac5e876ba30d00f75c7667ac05f855cf78b/research/euclidean-tensor-geometry/theoretical-cryptography/finite-algebra-sparse-additive-spectra)
  supplies the finite étale trace-adjoint and the calibrated trace
  coordinate-size argument for actual power-sum moments. Diego
  Cifuentes and Pablo A. Parrilo, [*Chordal networks of polynomial
  ideals*](https://arxiv.org/abs/1604.02618v2), §§4.1–4.3, provide
  prior graph decomposition methods for ordinary algebraic projection
  and exact cardinality. Here the trace adjoint applies to a
  submodule, and its image is a sum of compatible character subspaces.
- The polynomial nonvanishing estimate is the standard
  Schwartz–Zippel lemma. The distinguishing fact needed here is that
  independent variable labels give distinct marking monomials even
  conditional on a live inside or outside boundary; no generic
  noncancellation in the unmarked complex Gram is assumed.
  Rational polynomial factorization and complex root isolation are
  standard, as cited in the contextual compilation note. They are
  applied only to bounded local or signature field degrees.

Our comparison does not establish global priority for specific
subroutines. Only original proof and finite checks are included, and
no statement is made about cryptographic deployment or arbitrary
implicit algebraic inputs beyond the given occurrence structure.
