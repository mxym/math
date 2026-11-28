# Prior work and scope

- Benjamin Jourdain and Gilles Pagès, [*Quantization and martingale
  couplings*](https://arxiv.org/abs/2012.10370), §1, especially (1.8),
  use stationary primal quantization and the conditional-expectation
  identity to preserve means and convex order. Primal centroids,
  the Jensen implication, and the second-moment identity in a
  martingale coupling are classical, not new claims here.
- Gilles Pagès and Abass Sagna, [*A general weak and strong error
  analysis of the recursive quantization with an application to jump
  diffusions*](https://arxiv.org/abs/1808.09755), and Benjamin Jourdain
  and Gilles Pagès, [*Convex order, quantization and monotone
  approximations of ARCH models*](https://arxiv.org/abs/1910.00799),
  develop recursive quantization/error estimates for Markov
  recursions. Our claim is not a new quantizer or a general
  stochastic-dynamics error theorem.
- Olof Hallqvist Elias, Michael Selby and Phillip Stanley-Marbell,
  [*Distributional Computational Graphs: Error
  Bounds*](https://arxiv.org/abs/2601.16250v2), Theorem 1.1 and
  Remark 1.1, already propagate finite-support compression errors
  through computational DAGs. Their W1 bound tracks input
  quantization, support diameter, paths and Lipschitz factors.
  Our model is narrower: a finite rational occurrence tree
  with separate local random choices after conditioning on a state,
  and linear or multilinear data maps. This lets us use the
  **original** conditional exterior seminorm with no products
  of pointwise Lipschitz constants, a reverse-martingale coupling,
  a variance-relative W2 guarantee, and a bounded-rank
  rational-bit algorithm independent of exact support cardinality.
- The [exact contextual
  compiler](https://github.com/mxym/math/tree/02d0284e9a94f3575b524bf60836cb2517aeb5d7/research/euclidean-tensor-geometry/theoretical-cryptography/observable-context-fibres)
  computes the outside observable row spaces. Guillaume
  Rabusseau, Borja Balle and Shay B. Cohen, [*Low-Rank Approximation
  of Weighted Tree Automata*](https://arxiv.org/abs/1511.01442v2),
  §3, give standard doubled tree/context Gram recurrences.
  We reuse those linear contraction ideas, not the
  singular-value truncation of an infinite real-weighted tree series.

This note is an exact rational analysis of an approximate output law.
It is not an exact atom-counting method, does not imply a TV bound,
and does not require estimating the original law by random samples.
Only the own proof and finite arithmetic fixtures are included.
