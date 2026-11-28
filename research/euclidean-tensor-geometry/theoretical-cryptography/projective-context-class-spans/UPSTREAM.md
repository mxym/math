# Prior work and scope

- The [nonsplit vector compiler](https://github.com/mxym/math/tree/2aff1129ae5caa0d1459476ba1e3a6a109fa1d8c/research/euclidean-tensor-geometry/theoretical-cryptography/nonsplit-observable-submodules)
  gives the deterministic inside/outside submodule computation,
  bounds canonical basis height using formal marks, and handles
  scalar-linear quotient signatures via synthetic lifts. This
  projective note uses that submodule machinery after a standard
  tensor double, but synthetic scalar-linear lifts cannot simply
  be transferred to projective direction. The additional ingredients
  are exterior context classes, actual-member class spans, and
  trace descent of the sum of field-valued span pieces.
- Stefan Kiefer, Ines Marusic and James Worrell, [*Minimisation of
  Multiplicity Tree Automata*](https://arxiv.org/abs/1410.5352v4),
  and Guillaume Rabusseau, Borja Balle and Shay B. Cohen,
  [*Low-Rank Approximation of Weighted Tree Automata*](https://arxiv.org/abs/1511.01442v2),
  give the underlying context/inside spaces and doubled tensors.
  Jason P. Bell and Daniel Smertnig, [*Computing the linear hull:
  Deciding Deterministic? and Unambiguous?*](https://arxiv.org/abs/2209.02260v2),
  Theorem 3 and Corollaries 4 and 6, compute finite unions of
  linear subspaces as linear Zariski closures for weighted
  automata. Our class spans are not the components of an
  unbounded-word linear hull. They are tied to actual conditional
  exterior directions and retain **individual configuration counts**
  in an explicit finite occurrence tree. We do not reprove a
  weighted-automaton minimization/decidability theorem or claim
  the exterior-square identity is new.
- The earlier [projective pencil theorem](https://github.com/mxym/math/tree/c49facb2ab4d263e1f63f2d1c3e4c5d1902cfdfb/research/euclidean-tensor-geometry/theoretical-cryptography/projective-pencil-fibre-counts)
  handles zero-free **additive** rational observations with an
  affine line incidence algorithm; its stronger linear dependence
  on a fixed power of r in that model is not replaced by a smaller
  exponent here. The present result permits complex nonsplit
  coordinates and arbitrary specified bilinear operations.
  The [real projective support theorem](https://github.com/mxym/math/tree/60a65694cbc4b0ce194690304890ff236eabd00c/research/euclidean-tensor-geometry/theoretical-cryptography/finite-algebra-real-projective-support)
  allows hidden zeros in a real additive model but recovers only the
  support, not true multiplicities. Its original-chart counting
  obstruction applies also to zero removal here by homogeneous
  augmentation of additive observations.
- Weil-height arithmetic and polynomial bit algorithms for dense
  univariate factorization and complex root isolation are standard.
  We use the usual product formula height (the logarithmic Mahler
  measure of the primitive polynomial divided by its degree);
  the small-embedding construction is supplied in the vector
  compiler and reused here. The issue is not symbolic root
  isolation itself, but proving bounded degrees and heights before
  individual algebraic quantities at intermediates are stored.

No global priority claim is made about classical span or projective
constructions. The result is a pure mathematical structured-fibre
algorithm with an explicit nonzero promise.
