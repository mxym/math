# Fixed dependencies and prior scope

- [E] *Exact integer fibres by lifting finite étale observation
  diagrams*, [fixed proof](https://github.com/mxym/math/blob/a82c42f8279752a9988006edba5c2de750421097/research/euclidean-tensor-geometry/theoretical-cryptography/finite-etale-integer-fibres/PROOF.md),
  SHA-256 `ad32db40ec1355c46863c6f0ebdde2970d487fb4546c48e9005d3b0f64795ab8`.
  Sections 2–4 implement integer arithmetic on a reduced state diagram;
  Section 5 builds the pruned additive support. It counts geometric
  points, not local scheme lengths. The present theorem introduces
  the exact thick multiplicity decorations before invoking it.
- [Q] *Length-weighted spectra without building the global algebra*,
  [fixed proof](https://github.com/mxym/math/blob/01957cd213cb52eac7be18df500308e5fd2b9af7/research/euclidean-tensor-geometry/theoretical-cryptography/artin-separator-weighted-spectra/PROOF.md),
  SHA-256 `4a47e64ca4ed81658e51f4166c460036b4c6d3b55ac4a2afac9ae2d2dc2af0d7`.
  Its characteristic-zero result already combines child elementary
  divisors and local quotients at monogenic Artin separators.
  We do not claim that elementary-divisor gluing is new. Here
  finite-field rank decorations and the finite étale lift replace
  rational lengths, without requiring a separator generator over
  the original small base field or factoring there.
- [J] *Full Jordan spectra through reduced separators*,
  [fixed proof](https://github.com/mxym/math/blob/ce145d2be4fdb24504165c36968abb1ee2292d67/research/euclidean-tensor-geometry/theoretical-cryptography/artin-reduced-separator-jordan/PROOF.md),
  SHA-256 `2fb277e80314d02fd72e7eb6b65b4dd9d0a3346d403aa539e7fa69856f17bbd7`.
  Its reduced-only fan and nilpotent accumulator are reused in the
  short positive-characteristic consequence. The finite differences
  there are computed on exact integer groups, not modulo p.
- For the classical univariate square-free multiplicity decomposition
  over finite fields, see [FLINT, Squarefree factorisation](https://flintlib.org/doc/algorithms/polynomials/squarefree.html),
  Algorithm 2 and its source references to Musser and von zur Gathen–Gerhard.
  Only multiplicity groups are needed; factoring into irreducibles
  is not part of this step.
- The classical linear algebra of Jordan partitions and ranks of
  powers is summarized by Iarrobino, Macias Marques and McDaniel,
  [*Artinian algebras and Jordan type*](https://arxiv.org/abs/1802.07383),
  Lemma 2.3. The local finite-field coefficient-algebra section in
  our proof is the elementary high Frobenius image in a finite
  algebra, not a new lifting theorem.

The scope is explicit bounded-width finite algebra systems. The
increment is a factorization-free finite-characteristic realization
of thick local cyclic-type messages, with exact ordinary integer
scheme multiplicities instead of modular dimensions. No claim is
made about general cohomological point counting, irreducible
finite-field factorization, or lifting an arbitrary nonreduced scheme
to characteristic zero.
