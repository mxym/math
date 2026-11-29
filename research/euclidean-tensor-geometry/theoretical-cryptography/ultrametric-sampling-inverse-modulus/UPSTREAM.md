# Prior work and scope

- **[GV] Infinite distance-law reconstruction.** [Vershik, Veprev and
  Zatitskii, *Dynamics of metrics in measure spaces and scaling entropy*,
  Russian Math. Surveys 78 (2023), §2.3.1, Theorem 2.32 and preceding
  discussion](https://www.mathnet.ru/links/ce5477f58554821bc2b24e1da0175a8e/rm10103_eng.pdf)
  state the Gromov–Vershik characterization by the law of the infinite
  matrix (equivalently, all finite orders). This supplies the ambient
  viewpoint, not a sharp one-order bound in terms of finite support.
- **[EL] Ultrametric tree sampling.** [Evans and Lanoue, *Recovering a tree
  from the lengths of subtrees spanned by a randomly chosen sequence of
  leaves*, Ann. Appl. Probab. 28 (2018), §4, Theorem 1.6 and Remark
  1.7](https://escholarship.org/content/qt7h93v9cx/qt7h93v9cx.pdf?v=lg).
  Their random length sequence samples the leaves uniformly without
  replacement and observes the lengths of the gradually spanned
  subtrees. It identifies the geometry for ultrametric edge-weighted
  trees, even by a lexicographic support element. Here all leaf
  probability weights are unknown, repetitions are retained, and
  the observed object is the full pairwise distance law.
- **[LV] Weighted graph identifiability.** [Lovász, *Large Networks and
  Graph Limits*, Chapter 5, Theorems 5.29 and 5.33](https://www-labs.iro.umontreal.ca/~hahn/IFT3545/lovasz.pdf)
  gives unweighted and twin-free weighted graph identification by
  homomorphism tests, including a finite bound in the weighted case.
  These tests and the root-product structure here are different.
  In particular the present (N)-order proof requires that the
  observed top distance marks cross-child membership exactly;
  it is not a statement for general weighted graphs or finite metrics.
- **[V] Multisymmetry.** [Vaccarino, *The ring of multisymmetric functions*,
  Ann. Inst. Fourier 55 (2005), Theorem 1 and §1, equation (1.1)](https://www.numdam.org/item/AIF_2005__55_3_717_0.pdf)
  presents exactly the classical elementary multisymmetric coefficient
  product for freely observed rows and its generation property in
  characteristic zero, with earlier work cited there. The increment
  here is recovering the full appropriate row products from the
  graded observation law using strictly positive availability markers;
  no new theorem about the unfiltered multisymmetric ring is claimed.
- **[B] Matching roots.** [Beauzamy, *How the roots of a polynomial vary
  with its coefficients: a local quantitative result*, Canad. Math. Bull.
  42 (1999), §1, equation (1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C3E80A1ABD2CB5FFC72C93410E63948E/S0008439500007803a.pdf/how-the-roots-of-a-polynomial-vary-with-its-coefficients-a-local-quantitative-result.pdf)
  records Ostrowski's root matching; the (1/b) exponent for a scalar
  monic polynomial is classical. The new exponent here comes from
  composing the matching steps along the actual tree orbits with
  Lipschitz coordinates supplied by the positive denominators, and
  from the corresponding nested sharp examples.
- **[GK] A different class of metric estimates.** [Gadgil and Krishnapur, *Lipschitz correspondence between metric measure spaces
  and random distance matrices*, arXiv:1110.6333, §§5–7](https://arxiv.org/abs/1110.6333)
  studies asymptotic comparison of Gromov–Hausdorff–Prokhorov and
  sample-law metrics, with finite-sample bounds in those metrics.
  The present observation error is total variation at a single fixed
  order, with exact matched finite geometry after any deletion;
  no conclusion in their general geometry setting is asserted.
- **[LLL] Univariate factorization.** [A. K. Lenstra, H. W. Lenstra, Jr.,
  and L. Lovász, *Factoring polynomials with rational coefficients*,
  Math. Ann. 261 (1982), Theorem (3.6)](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf).
  The bit algorithm uses this in two ordinary rational polynomial
  factorizations, not abstract invariant-ring computation.

The finite proof separates a capacity bound from a metric modulus.
For a given geometry the sharp inverse denominator is the size of
its largest automorphism orbit on leaves; it is not asserted to be
the exact least identifying order for that geometry. All tabular
inversion claims assume exact rational masses and an explicit
unlabelled histogram, not sample access or a succinct input oracle.
