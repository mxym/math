# Prior work and scope

1. Christiane Frougny,
   [*Representations of numbers and finite automata*](https://doi.org/10.1007/BF01368783),
   Math. Systems Theory **25** (1992), 37–60, and the
   [1991 author conference paper](https://www.acsel-lab.com/arithmetic/arith10/papers/ARITH10_Frougny.pdf),
   §2, Definition 2.2, Proposition 2.5 and Theorem 2.1. The bounded
   division property for the coefficient norm is equivalent to absence
   of unit-circle roots, and bounded quotients support finite
   automata. Neither this criterion nor its automata consequence
   is new here. We use a product-of-gaps bound explicitly to control
   *uniform* state counts for varying integer coefficients.
2. Shigeki Akiyama, Jörg M. Thuswaldner and Toufik Zaïmi,
   [*Comments on the height reducing property II*](https://doi.org/10.1016/j.indag.2014.07.002),
   Indagationes Mathematicae **26** (2015), Theorem 3 and the
   following minimal-height discussion in
   [arXiv:1403.7480](https://arxiv.org/pdf/1403.7480).
   This gives a finite automaton for bounded-coefficient zero
   representations of an algebraic number with no unit-circle
   conjugate, and explicitly explains how to compute its minimum
   annihilator height; it is not restricted to monic minimal
   polynomials. Another close version is Paulius Drungilas, Jonas
   Jankauskas and Karolis Šiurys,
   [*On Littlewood and Newman polynomial multiples of Borwein polynomials*](https://doi.org/10.1090/MCOM/3258),
   Math. Comp. **87** (2018), [arXiv:1609.07295](https://arxiv.org/pdf/1609.07295),
   §4, Theorem 18, using a remainder graph for monic polynomials.
   Finite-state computation of a minimum height in the homogeneous
   case is an existing idea; it is not the main contribution
   of this note.
3. Mark Giesbrecht, Daniel S. Roche and Hrushikesh Tilak,
   [*Computing Sparse Multiples of Polynomials*](https://arxiv.org/pdf/1009.3214),
   full preprint §4.3, Algorithm 4.1 and its proof. They already
   multiply a height-bounded multiple of the cyclotomic-free part
   by a disjoint-shift binomial for squarefree cyclotomic parts.
   Our short relative height observation uses that same device,
   iterated with disjoint copies for multiplicities. We do not
   claim the binomial construction or existence of height-one
   cyclotomic multiples as new.
4. Ravindran Kannan and Achim Bachem,
   [*Polynomial algorithms for computing the Smith and Hermite normal forms of an integer matrix*](https://doi.org/10.1137/0208040),
   SIAM J. Comput. **8** (1979), 499–507. Leonid G. Khachiyan,
   [*Polynomial algorithms in linear programming*](https://doi.org/10.1016/0041-5553(80)90061-0),
   USSR Comput. Math. Math. Phys. **20** (1980), 53–72.
   These are the classical exact algorithms for the integer
   equality and rational box-feasibility steps. Compare the
   more general but differently parameterized LP/ILP proximity
   theory in Friedrich Eisenbrand and Robert Weismantel,
   [*Proximity results and faster algorithms for integer programming using the Steinitz lemma*](https://arxiv.org/abs/1707.00481).
   The bound used here is an elementary convolution inequality
   locating **every** boxed integer solution around a rational
   solution, not a new general proximity theorem.
5. David Harvey,
   [*Faster polynomial multiplication via multipoint Kronecker substitution*](https://doi.org/10.1016/j.jsc.2009.05.004),
   J. Symbolic Computation **44** (2009), 1502–1510, §3.2: reciprocal
   evaluations give two overlapping encodings and carry recovery.
   The [repository reciprocal companion](https://github.com/mxym/math/tree/68360dd557f4a201dcf605efe862dc957c517958/research/euclidean-tensor-geometry/theoretical-cryptography/reciprocal-radix-raw-products)
   gives a sharp endpoint for symmetric coefficient lists and a
   specialized greedy decoder. Here the orbit can have more
   than two points and the symmetry can mix coefficients;
   the rational box recentering is a separate inversion argument.

The claimed synthesis is the oriented and skew exact coefficient-height
formulas, the scale-controlled bit bounds, and the inhomogeneous
observation procedure using integer cosets, rational recentering
and short convolution lists. The factor theorem, Gauss's lemma,
bounded division, automata, normal forms and linear programming
are standard ingredients. The literature comparison is bounded,
not a claim of global priority or a theorem for arbitrary symmetry
or arbitrary coefficient boxes.
