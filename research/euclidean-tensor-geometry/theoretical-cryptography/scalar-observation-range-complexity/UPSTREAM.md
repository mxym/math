# Prior work and scope

- Jianer Chen, Xiuzhen Huang, Iyad A. Kanj and Ge Xia,
  [*Strong computational lower bounds via parameterized complexity*](https://doi.org/10.1016/j.jcss.2006.04.007),
  JCSS **72** (2006), 1346–1367, Theorem 5.5 in the
  [author PDF](https://www.cs.lafayette.edu/~gexia/research/jcss72_8.pdf),
  gives linear-parameter clique hardness and rules out f(k)m^{o(k)}
  unless SNP admits subexponential algorithms. The usual ETH
  formulation of the same clique bound is also stated as Theorem 2 in §2.2.2
  of [*Characterizing Polynomial Ramsey Quantifiers*](https://arxiv.org/abs/1601.02258).
  Our translation preserves a linear parameter: at most k+1 root
  values, because the observations count successful roles, not
  edges. No new lower bound for the original clique problem is claimed.
- Jörg Flum and Martin Grohe, [*The Parameterized Complexity of
  Counting Problems*](https://doi.org/10.1137/S0097539703427203),
  SICOMP **33** (2004), 892–922, supply the parameterized counting
  hierarchy and standard clique counting hardness. The graph reduction
  here is also directly parsimonious from colourful clique with
  disjoint explicit domains, or a single-query metric counting
  reduction (division by k factorial) from uncoloured clique.
- Guillaume Rabusseau, Borja Balle and Shay B. Cohen,
  [*Low-Rank Approximation of Weighted Tree Automata*](https://arxiv.org/abs/1511.01442v2),
  §3, use the standard tensor-square of a tree model; arbitrary
  tensor powers and ordinary exact Hankel/Prony recovery are
  classical constructions, not new algorithms claimed in isolation.
  We use them for the matching-order positive complexity bound in
  the scalar-support parameter on explicit occurrence trees.
- The [contextual compiler](https://github.com/mxym/math/tree/02d0284e9a94f3575b524bf60836cb2517aeb5d7/research/euclidean-tensor-geometry/theoretical-cryptography/observable-context-fibres)
  gives a complementary exact positive result when actual context
  dimension is controlled. Its sharp explicit quotient size example
  alone is not a lower bound on all algorithms. The present
  parameterized reduction gives a separate, conditional running-time
  obstruction, even with independent choices. It does not contradict
  the earlier exponent-one result for **full**, invertible products.

The result is limited to the stated observation fibres. The conditional
no-sublinear-exponent bound assumes deterministic ETH and the standard
clique consequence; no unconditional running-time lower bound is
asserted. The proof and fixtures use only abstract graph and rational
matrix data.
