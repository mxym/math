# Prior work and exact scope

- **[CD] Classical cotrees.** [Corneil, Lerchs and Stewart Burlingham,
  *Complement reducible graphs*, Discrete Applied Math. 3 (1981),
  163–174](https://doi.org/10.1016/0166-218X(81)90013-5) give the unique
  union/join tree for cographs. The unweighted cotree is not an
  identification novelty here; the full-size distinct pattern already
  gives the unweighted geometry.
- **[BD] Symbolic colours.** [Böcker and Dress, *Recovering symbolically
  dated, rooted trees from symbolic ultrametrics*, Adv. Math. 138
  (1998), 105–125](https://doi.org/10.1006/aima.1998.1743) give the
  canonical symbolic tree correspondence. Its precise discriminating
  tree statement is also reproduced in [Huber, Moulton and Scholz,
  *Three-way symbolic tree-maps and ultrametrics*, Theorem 2.1](https://ueaeprints.uea.ac.uk/id/eprint/65297/4/Published_manuscript.pdf).
  Section 1 gives the elementary connectivity argument for the
  specific representation used here, without claiming a new
  recognition characterization. Their conditions (U1)–(U2) already
  identify the rainbow triangle and bichromatic path as the forbidden
  configurations. The weighted path obstruction and its dependence on
  the real coefficient field are a separate assertion, not a new
  unweighted forbidden-pattern theorem.
- **[TAM] Component products.** [Tittmann, Averbouch and Makowsky,
  *The enumeration of vertex induced subgraphs with respect to the
  number of components*, arXiv:0812.4147v2 §5.1, Theorem 12
  (Multiplicativity)](https://arxiv.org/pdf/0812.4147v2) already
  factors a vertex-subset polynomial by connected components.
  Their polynomial retains only cardinalities and numbers of
  components. Here variables retain each connected coloured pattern
  type and allow an irreducibility test by a full-child marker.
  [Samanta, *Kromatic symmetric functions and cographs*, 2026,
  §§7–8](https://yau-assets.yau-science-awards.org/upload/202611/05/841308dcaf224f23ac04271f77217bb5.pdf)
  is another nearby product-factorization approach, from a different
  invariant, for reconstruction of *unweighted* geometry in a
  subclass. The present input is not the Kromatic symmetric
  function; no reconstruction conclusion about it is made.
- **[PT] Permutation-groupoid invariants.** [Pouzet and Thiéry,
  *Some relational structures with polynomial growth and their associated
  algebras II. Finite generation*, arXiv:0801.4404v2 §3.2,
  Proposition 3.4 and Theorem 3.12](https://arxiv.org/pdf/0801.4404v2)
  give the monomial orbit-sum basis and the general sharp
  n(n+1)/2 generator-degree bound. Their corresponding
  numbering in the journal version is shifted. The ring and
  its orbit-sum basis are prior. Here the identification as
  a (weak or semi)normalization is from the injective
  observations, and characterizes why polynomial completion can
  fail despite exact point identification.
- **[SP] Scheme facts.** [Stacks Project, Lemma 01S4](https://stacks.math.columbia.edu/tag/01S4)
  supplies the universally injective/radicial criterion, and
  [Lemma 0H3J](https://stacks.math.columbia.edu/tag/0H3J),
  [Definition 0H3R](https://stacks.math.columbia.edu/tag/0H3R)
  give the largest intermediate universal homeomorphism
  ring formulation of weak normalization. No general result
  about normalizations of arbitrary graph observation algebras
  is asserted.
- **[V, B, LLL] Standard algebraic tools.** [Vaccarino, *The ring of
  multisymmetric functions*, Theorem 1 and §1 equation (1.1)](https://www.numdam.org/item/AIF_2005__55_3_717_0.pdf)
  gives the elementary multisymmetric product and
  characteristic-zero generation. [Beauzamy, *How the roots of a
  polynomial vary with its coefficients: a local quantitative
  result*, §1 equation (1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C3E80A1ABD2CB5FFC72C93410E63948E/S0008439500007803a.pdf/how-the-roots-of-a-polynomial-vary-with-its-coefficients-a-local-quantitative-result.pdf)
  records Ostrowski's scalar coefficient-to-root pairing.
  [Lenstra, Lenstra and Lovász, Theorem (3.6)](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf)
  is used only for ordinary univariate rational factorization.
- **[U] Fixed monotone predecessor.** [*Finite ultrametric sampling:
  exact orders, positive denominators, and a sharp inverse exponent*,
  fixed research snapshot](https://github.com/mxym/math/tree/ed4da0d1145615dbfca391fe30f838bfec642980/research/euclidean-tensor-geometry/theoretical-cryptography/ultrametric-sampling-inverse-modulus)
  used repeated laws, linear root factors and positive rational
  denominators on the interior. Its wreath-orbit obstruction
  is reused expressly. The present theorem removes repeats
  from the input, allows nonlinear component factors and
  alternating colours, identifies the weak normalization, and
  gives denominator-free polynomial completion precisely as a
  positive result for the monotone case, with cograph obstructions
  to extending that assertion in general.

The bit bound applies to exact positive rational weights and explicitly
tabulated pattern masses. It does not cover estimating a law from
finite samples, arbitrary edge-coloured sets lacking the cotree
property, or polynomial extrapolation for every cograph.
