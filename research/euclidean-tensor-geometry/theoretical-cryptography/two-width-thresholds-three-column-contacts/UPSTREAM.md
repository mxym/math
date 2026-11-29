# Sources and scope

- Jun-ichi Igusa, [*An Introduction to the Theory of Local Zeta Functions*](https://rcluckers.perso.math.cnrs.fr/prints/Igusa.pdf),
  AMS/IP Studies in Advanced Mathematics 14 (2000), §10.1, printed
  pp. 163–164, computes the zeta function of one square determinant:
  the proof already separates a column's content and sends its primitive
  part to \(e_1\) by an integral basis change. Neither the ordinary
  determinant integral nor this basic invariance is new. The separator
  kernel here keeps simultaneous edge and triple wedge observations
  for arbitrarily many overlapping triangle bags.
- Donald J. Rose, [*On simple characterizations of \(k\)-trees*](https://doi.org/10.1016/0012-365X(74)90042-9),
  Discrete Mathematics 7 (1974), 317–322, gives classical completions
  by clique elimination. Hans L. Bodlaender,
  [*A partial \(k\)-arboretum of graphs with bounded treewidth*](https://cgi.di.uoa.gr/~sgk/teaching/GT/Bodlaender98-bt.pdf),
  Theoretical Computer Science 209 (1998), 1–45, §7, especially
  Theorems 34–36 (printed pp. 16–17), gives the precise partial-\(k\)-tree
  and elimination-order equivalence; this is not a new graph-theoretic result.
- Ezra Miller and Bernd Sturmfels, [*Combinatorial Commutative Algebra*](https://sites.math.duke.edu/~ezra/cca.html),
  Springer GTM 227 (2005), §8.2, Theorem 8.20, printed pp. 156–157,
  gives the standard multigraded Hilbert series denominator obtained
  from the polynomial variable degrees. The proof here uses
  that denominator with a finitely generated lattice-point shift
  module on the **original** recession rays. The bounded-part
  plus cone decomposition is the classical Minkowski–Weyl theorem
  (for instance Conforti–Cornuéjols–Zambelli,
  [*Integer Programming*](https://doi.org/10.1007/978-3-319-11008-0),
  Theorem 3.13). Half-integrality from signed active two-variable
  equations is also elementary; the new step is that these are the only
  active equations for the angular diagonal cone in this model.
- David G. Glynn, [*Rings of geometries II*](https://doi.org/10.1016/0097-3165(88)90027-1),
  Journal of Combinatorial Theory A 49 (1988), 26–66, notably
  Lemma 3.14 and the small-arc examples (§3), develops
  projective incidence counting and the first field-dependent
  small configurations. Nathan Kaplan, Susie Kimport, Rachel
  Lawrence, Luke Peilen, and Max Weinreich, [*Counting arcs in
  projective planes via Glynn's algorithm*](https://arxiv.org/pdf/1612.05246v2),
  Journal of Geometry 108 (2017), 1013–1029, author v2
  Lemma 2.10 (printed pp. 11–13), explicitly derives the
  constant, one-line and two-line one-point extension counts
  from fixed labelled collinearity data. These local incidence
  operations, and field-dependent small examples as such,
  are **not** new here. Section 6 converts the full extension
  profile, including repeats and negative incidences, into a
  separator message independent of the field size at any
  number of labels, and proves the exact primal-width boundary
  even across extensions of a single fixed prime.
- Prakash Belkale and Patrick Brosnan,
  [*Matroids, motives, and a conjecture of Kontsevich*](https://math.umd.edu/~pbrosnan/Papers/motivesduke.pdf),
  Duke Mathematical Journal 116 (2003), 147–188,
  DOI 10.1215/S0012-7094-03-11615-4, §10 (Theorem 10.1,
  Remark 10.2, and equation (10.1)),
  construct partial-rank realization spaces by projective
  incidence arithmetic on a frame. The frame arithmetic in
  the width-six mask belongs to that line of work, and the
  ratio multiplication is used in the coordinate-two-minor
  dossier below. The calculated width and the comparison to
  the all-instance width-five bound are essential here.
- Related repository work:
  [graphical edge-wedge contacts](https://github.com/mxym/math/tree/a76aff69171cc43bd4d0b07928cd7c51a1897671/research/euclidean-tensor-geometry/theoretical-cryptography/graphical-wedge-contact-zeta)
  treats observations of size two on arbitrary graphs, with a sharper
  factor classification there. It does not give the joint three-wedge
  transition or the half-integral common-level pole.
  [Coordinate two-minor contacts](https://github.com/mxym/math/tree/6f573ae5acb3ce9f2739b0d7349d5641b8dc2b5c/research/euclidean-tensor-geometry/theoretical-cryptography/coordinate-two-minor-contact-laws)
  uses individual row-pair minors, which may introduce torsion and is
  not the same observation. [Sparse framed three-column contacts](https://github.com/mxym/math/tree/7f06c74388e3a006cd3e4dc06d1612f12fb8931d/research/euclidean-tensor-geometry/theoretical-cryptography/sparse-three-column-contact-universality)
  allows bounded degree but no primal width-two restriction. Its
  much larger guarded pole periods are not counterexamples here.

The mixed-row reduction in Section 7 uses the standard Smith
normal form over a DVR: the sum of the invariant exponents is
the depth of the maximal-minor ideal. The integral cross-product
identities and Smith counting themselves are not new. The new
step is the full four-depth table for a shared triangle,
valid even when those depths do not classify its orbits, and
its sharp failure as a local state for four parent labels.
The deep counterexample uses the classical affine pentagon
with each side parallel to a diagonal. For the parallelism
and the golden-section quadratic in the real setting, see
Titu Zvonaru's [solution to problem 2 of the first Bulgarian
selection test for IMO 48](https://cms.math.ca/wp-content/uploads/crux-pdfs/CRUXv37n6.pdf),
Crux Mathematicorum 37 (2011), printed p. 355.
The new part is its finite residue realization by two depth
layers of full wedges, with exact mass and primal width four,
not the affine pentagon's quadratic equation.

Prior screening covered determinant zeta functions,
joint wedge depths, partial \(k\)-trees and the width of
projective incidence configurations. The deep scope is
a uniform sharp candidate pole form under primal width
two, with an actual simple quadratic pole; it is not
a full denominator classification or a new general
fixed-field rationality theorem. Width three adds exact uniformity and a local state criterion,
not a quadratic pole claim. Width four breaks joint full-depth
uniformity already within extensions of residue prime three;
the first-layer width-six obstruction fixes residue prime two. The shallow scope
is a polynomial point-count bound for bounded primal
width, not a bound using matroid treewidth (which is
a different invariant).
