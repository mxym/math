# Dependencies and prior scope

- [WS] *Length-weighted spectra without building the global algebra*,
  [fixed proof](https://github.com/mxym/math/blob/01957cd213cb52eac7be18df500308e5fd2b9af7/research/euclidean-tensor-geometry/theoretical-cryptography/artin-separator-weighted-spectra/PROOF.md),
  SHA-256 `4a47e64ca4ed81658e51f4166c460036b4c6d3b55ac4a2afac9ae2d2dc2af0d7`.
  Used only for the exact scalar support oracle of Section 2.
- [J] *Full Jordan spectra through reduced separators*,
  [fixed proof](https://github.com/mxym/math/blob/ce145d2be4fdb24504165c36968abb1ee2292d67/research/euclidean-tensor-geometry/theoretical-cryptography/artin-reduced-separator-jordan/PROOF.md),
  SHA-256 `2fb277e80314d02fd72e7eb6b65b4dd9d0a3346d403aa539e7fa69856f17bbd7`.
  Solves one additive observation at a time. We maintain precisely
  its reduced ambient separator hypothesis, including in every
  exceptional call.
- Anthony Iarrobino, Pedro Macias Marques and Chris McDaniel,
  *Artinian algebras and Jordan type*,
  [arXiv:1802.07383](https://arxiv.org/abs/1802.07383),
  Lemma 2.43 and Lemma 2.54 in the linked version describe
  semicontinuity and generic Jordan type for explicit nilpotent
  operators over their parameter spaces. Rank-characterization of
  the generic stratum is classical. The present result certifies
  global constancy using local ranks even when the implicit
  global operator has exponentially many rows.
- Robert M. Corless, Marc Moreno Maza and Steven E. Thornton,
  *Jordan Canonical Form with Parameters from Frobenius Form with
  Parameters*, MACIS 2017, pp. 179–194,
  [DOI](https://doi.org/10.1007/978-3-319-72453-9_13).
  Their input is an explicitly given matrix in parametric
  Frobenius form and they use regular chains. We do not claim
  parametric Jordan forms or constructible decompositions as
  new; the two input models and complexity parameters differ.
- Yacine Bouzidi, Sylvain Lazard, Marc Pouget and Fabrice Rouillier,
  *Rational Univariate Representations of Bivariate Systems and
  Applications*, [arXiv:1303.5042](https://arxiv.org/abs/1303.5042).
  A separating projection and rational reconstruction of coordinates
  via characteristic-polynomial derivatives are classical. Here the
  known data are finite projected visibility polynomials, not an
  explicit bivariate input ideal. The adaptive stopping bound and
  several-degree interpolation recover full univariate trajectories
  without assuming their number in advance.

The bounded-prior comparison concerns the combination of implicit
bounded-width inputs, local generic rank certificates, trajectory
reconstruction without a supplied support count, and an algebraic
exception table via one shared separable parameter. It does not claim
a generally new Jordan invariant, interpolation, or rank test.
