# Prior work and scope

- Stefan Kiefer, Ines Marusic and James Worrell, [*Minimisation of
  Multiplicity Tree Automata*](https://arxiv.org/abs/1410.5352v4), LMCS
  13(1:16), 2017, §3 (forward and backward spaces and rank of their
  pairing). Forward/backward space algorithms and context equivalence are
  standard. Their problem minimizes a weighted automaton for a whole
  series on arbitrary trees, with weighted arithmetic semantics. This
  note instead takes a finite explicit tree of possibly different rule
  tables, groups **individual runs** by root observation, and uses
  actual contexts whose outputs lie in the attainable spectrum. The
  novelty claimed is the exact simultaneous fibre compilation with the
  sharp cardinality bound, not a new minimization of weighted automata.
  Our bit bound for explicit occurrences has no implication for their
  identity-testing barrier for unbounded trees or succinct circuits.
- Antoine Amarilli, Florent Capelli, Mikaël Monet and Pierre Senellart,
  [*Connecting Knowledge Compilation Classes and Width
  Parameters*](https://arxiv.org/abs/1811.02944v2), §4, especially
  Theorem 4.2, already use bounded Boolean circuit treewidth to obtain
  deterministic decomposable compilations. Disjoint product/union DAGs
  and their standard counting and enumeration are not new here. We
  compile each exact numerical observation fibre under the algebraic
  quotient bound; the equality to a chosen algebraic vector has not
  been assumed to have a bounded-width Boolean encoding.
- Diego Cifuentes and Pablo A. Parrilo, [*Chordal networks of polynomial
  ideals*](https://arxiv.org/abs/1604.02618v2), §§4.1–4.3, provide graph
  decomposition methods for ordinary coordinate projection and exact
  cardinality of varieties. Tree-decomposition consistency trimming is
  standard. The nonsplit result here instead tracks distinct products
  (or sums) after a nonlocal observation and returns their individual
  representation fibres; it uses a joint conjugate-degree bound after
  trimming. The [previous sparse additive spectrum
  result](https://github.com/mxym/math/tree/b94d6ac5e876ba30d00f75c7667ac05f855cf78b/research/euclidean-tensor-geometry/theoretical-cryptography/finite-algebra-sparse-additive-spectra)
  used moment matrices for the scalar case with a supplied support
  bound, where it avoided even local root isolation. Here the bound need
  not be supplied for complex outputs, but the nonsplit arm uses exact
  embedded algebraic numbers.
- Nick Fischer, [*Sumsets, 3SUM, Subset Sum: Now for
  Real!*](https://arxiv.org/abs/2410.21953), Theorem 1.1, gives a much
  faster real-RAM output-sensitive primitive for the independent real
  sumset problem. We claim no competitive running time in that model
  and no new unconstrained real-sumset routine. The present models
  include state-dependent feasible contexts, ordered matrix operations,
  exact algebraic input and fibre witnesses.
- Polynomial-time rational factorization is classical
  [Lenstra–Lenstra–Lovász](https://doi.org/10.1007/BF01457454). For
  isolating/approximating all distinct complex roots of a rational
  polynomial, see Kurt Mehlhorn, Michael Sagraloff and Pengming Wang,
  [*From Approximate Factorization to Root Isolation…*](https://arxiv.org/abs/1301.4870v2),
  §2, and the earlier Pan–Schönhage results located there. We use only
  polynomial bit complexity in the polynomial degree and coefficient
  size after squarefree decomposition. Each requested precision is
  polynomial by algebraic root separation and the displayed coordinate
  bounds.
- The negative example for unparameterized injectivity is exactly
  Gerhard J. Woeginger and Zhongliang Yu,
  [*On the equal-subset-sum problem*](https://doi.org/10.1016/0020-0190(92)90226-L),
  IPL 42(6), 299–302, 1992, translated into a width-zero observation.

No global firstness is asserted. Only the authors' own proofs and finite
verification fixtures are included. The model is entirely abstract and
in particular there is no general method for making an arbitrary
inversion input satisfy its structure.
