# Prior methods and scope

- The [Stacks Project, Lemma 58.8.3](https://stacks.math.columbia.edu/tag/0BQB)
  is the standard uniqueness/equivalence of finite étale liftings
  across a nilpotent thickening. Its
  [Lemma 49.3.1](https://stacks.math.columbia.edu/tag/0BJF)
  describes the nondegenerate trace pairing. The proof uses
  elementary monogenic Hensel lifts with an explicitly chosen
  auxiliary base extension. It neither claims a new lifting theorem
  nor assumes that an arbitrary small finite base field is large
  enough for every finite product to be monogenic.
- Stuart J. Berkowitz, *On computing the determinant in small
  parallel time using a small number of processors*, Information
  Processing Letters 18 (1984), 147–150,
  [DOI](https://doi.org/10.1016/0020-0190(84)90018-8), supplies the
  division-free characteristic polynomial over the finite precision
  ring. Rational factorization of the recovered **integer**
  characteristic polynomial uses the standard
  [Lenstra–Lenstra–Lovász algorithm](https://doi.org/10.1007/BF01457454),
  not factoring over a small characteristic field.
- Rina Dechter, *Bucket elimination: A unifying framework for
  reasoning*, Artificial Intelligence 113 (1999), 41–85,
  [DOI](https://doi.org/10.1016/S0004-3702(99)00059-4), for
  graphical elimination and compatibility on bounded separators.
  Our application does not enumerate a common finite-field state
  space: explicit **algebras** in the diagram represent all their
  geometric labels, and only extendible partial sums are retained.
- Daqing Wan and others' finite-field point counting studies
  p-adic methods in rather different input regimes. See
  [Lauder–Wan, *Counting points on varieties over finite fields
  of small characteristic*](https://people.maths.ox.ac.uk/lauder/papers/LWZetaOct26MSRI.pdf)
  for Frobenius/cohomological algorithms. This result is about
  geometric fibres of bounded-width finite algebras, not the number
  of base-field points of general varieties or root lifting of
  nonreduced schemes.
- Repository precursor [length-weighted spectra over Q](https://github.com/mxym/math/tree/01957cd213cb52eac7be18df500308e5fd2b9af7/research/euclidean-tensor-geometry/theoretical-cryptography/artin-separator-weighted-spectra)
  uses characteristic-zero finite algebra messages including genuine
  local Artin lengths. The current theorem instead counts reduced
  states with arbitrary finite étale arrows in characteristic p;
  trace values computed directly in that field could lose all
  information when counts are multiples of p.

The new combination claimed here is finite-width support compression
and exact integer fibre sums from a common finite precision diagram,
including grouping root labels whose counts coincide modulo p.
Classical lifting, trace pushforward, determinant and interpolation
identities are not claimed new. The prior search is bounded.
