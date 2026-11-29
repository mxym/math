# Torsion-root certificates for factorization of supplied wrapped Gaussian weights

Explicit scalar tables can be too large even to describe a wrapped Gaussian factor at a binary-encoded modulus. We show that exact factorization of these supplied analytic weights, simultaneously over a common heat scale, nevertheless has a deterministic bit-polynomial test. It accounts for cancellations between factors with different rational heat ratios. The test uses a finite sum of intersections of pairs of linear congruences, not enumeration of states, roots, Taylor degrees, or character values.

## 1. Model and theorem

Let \(G=\prod_{j=1}^b G_j\) be a product of supplied finite abelian groups, with invariant-factor coordinates for each block and all cyclic orders in binary. A character will be written additively as \(\chi:G\to\mathbb Q/\mathbb Z\), given by its coordinate numerators. We specify rational phases \(y_i\), positive rational heat ratios \(\lambda_i\), and characters \(\chi_i\), and study the family of **known weights**
\[
 W_t(x)=\prod_{i=1}^N f_{\lambda_i t}(y_i-\chi_i(x)),\qquad
 f_s(z)=\sum_{k\in\mathbb Z}e^{-s k^2}e^{2\pi i k z},\qquad t>0.    \tag{1}
\]
The normalization sum \(\mathbb E_{x\sim U_G}W_t(x)\) is a forward value. For example, expanding a fully given public ring multiplication array in coefficient coordinates and applying independent wrapped Gaussian noise gives precisely such a sum at a declared point when the prior grid is uniform. Any direct product decomposition of the supplied latent additive group may be used as the block chart.

There is a deterministic bit-polynomial algorithm for the following.

* It finds the graph on the supplied blocks whose absent edges are exactly the pairs with identically zero conditional mixed log interaction for **all** \(x\) and \(t>0\). Its components give the unique finest partition over which \(W_t\) factors for every \(t>0\).
* Given two lists as in (1), it tests whether \(W_t(x)/W_t(0)\) agrees identically for all \(x\) and \(t>0\), allowing different list lengths, phases, characters, and heat ratios. Equivalently, the normalized probability weights agree for all \(t\).
* If a tree decomposition of the recognized graph is supplied, one can compute the logarithm of the forward normalization at a given rational \(t>0\) to error \(\varepsilon\), in deterministic time polynomial in the input and \(\log(1/\varepsilon)\), times the total numerical number of states across the bags (with a polynomial dependence on the number of bags). Thus a polynomial bag-state bound gives bit-polynomial computation even when \(|G|\) and all named character windings are exponentially large.

The exact graph is also the single-scale graph at every \(t>0\) outside a locally finite exceptional subset, for each fixed supplied list. We do **not** decide whether a particular scale lies in that exceptional subset. The certified factors and separators apply at every scale regardless. This is for fully specified weights; it neither finds a hidden input nor supplies a general Ring-LWE decision, search or deployment result.

## 2. From theta identities to torsion incidences

A comparison of the weights will always have each heat ratio occurring equally many times on its two sides, after inserting the indicated anchor factors. In a pair test, all factors of (1) are used twice on each side. In normalized equality, each list occurs once on each side, evaluated at different arguments. Clear the heat ratio denominators: take \(D\) their least common multiple, set \(a_i=D\lambda_i\in\mathbb Z_{>0}\) and use \(u=e^{-t/D}\). All binary lengths are polynomial. Write \(e(z)=e^{2\pi i z}\). Jacobi's [triple product, DLMF 20.5.9](https://dlmf.nist.gov/20.5.E9) expresses a term with phase \(z_i(x)\) as
\[
  f_{\lambda_i t}(z_i(x))
     =\prod_{r\ge1}(1-u^{2r a_i})
       (1+e(z_i(x))u^{(2r-1)a_i})
       (1+e(-z_i(x))u^{(2r-1)a_i}).
\]
The first factors cancel in the comparison. Form ordinary polynomials \(P_+(u,x)\) and \(P_-(u,x)\) by multiplying the two phase binomials for \(r=1\), on the two respective sides. For each fixed \(x\), the log comparison near \(u=0\) is
\[
         \sum_{j\ge1,\ j\ {\rm odd}} L(u^j,x),\qquad
         L(u,x)=\log P_+(u,x)-\log P_-(u,x).                    \tag{2}
\]
These logs are analytic near zero with value zero there. The sum is normally convergent on smaller disks; this also follows by the absolutely convergent log expansion since \(|u|<1\) and the phases have absolute value one. If \(L\ne0\), its lowest nonzero Taylor degree has the same coefficient in (2), because the \(j>1\) terms start at strictly higher degree. Thus the all-scale comparison holds for every \(x\) exactly when \(P_+=P_-\) as polynomials for every \(x\). Conversely polynomial equality makes the grouped triple products cancel for all \(t>0\). This argument does not compute the lowest degree, which may be numerically huge.

Let \(m_j\) denote all cyclic orders in the given full block chart, and let \(M\) be the product of
\[
  \operatorname{lcm}(2,\{m_j\},\{\operatorname{den}(y_i)\})
       \quad\hbox{and}\quad
  \operatorname{lcm}(\{a_i\}).
\]
Every root of every elementary binomial in \(u\), for every \(x\), belongs to the \(M\)-th roots of unity. In fact, at the root \(u=e(v/M)\) the binomial \(1+e(z(x))u^a\) vanishes precisely when
\[
                 a v + M\chi(x) \equiv M(1/2-\beta)\pmod M,     \tag{3}
\]
where \(z(x)=\beta+\chi(x)\). Projections and sign flips still have this form. The fraction whose order determines a root has denominator dividing \(a\,\operatorname{lcm}(2,m_j,\operatorname{den}(y_i))\). All roots of a binomial are simple and nonzero, and the polynomials have constant term one. Therefore the polynomials are equal for a given \(x\) if and only if their root multiplicities match for every \(v\bmod M\).

Index the binomials of the two products by \(i\), with signs \(\sigma_i=+1,-1\) and congruence sets \(B_i\subseteq(\mathbb Z/M)\times G\) from (3). Test the exact integer
\[
  \sum_{v,x}\left(\sum_i \sigma_i\mathbf 1_{B_i}(v,x)\right)^2
               =\sum_{i,j}\sigma_i\sigma_j |B_i\cap B_j|.        \tag{4}
\]
It vanishes if and only if the multiplicity equality holds everywhere. Each intersection is a fiber of a homomorphism to \((\mathbb Z/M)^2\) specified by two linear congruences. Its cardinality is zero if the target pair is not in the image, and otherwise is the order of the domain divided by the order of the image. The image is generated by the columns obtained by evaluating at the standard cyclic coordinate generators. These computations, including exact zero testing, use [integer normal forms](https://doi.org/10.1137/0208040) and rational/bit arithmetic. One may equivalently work with the rank-two integer preimage lattice generated by these columns and \(M\mathbb Z^2\). There are quadratically many pairs, all logarithms of group orders and of \(M\) are polynomial in the inputs, and no factoring is needed. Formula (4) is distinctly different from representing a general polynomial at a binary-order root of unity.

## 3. Graph, equality, and the forward complexity

For a block \(j\) let \(\pi_j x\) reset that block to zero and leave the other blocks unchanged. The pair interaction is
\[
 \Delta_{jk}\log W_t(x)
   =\log W_t(x)-\log W_t(\pi_j x)-\log W_t(\pi_k x)
                                  +\log W_t(\pi_j\pi_k x).
\]
It vanishes identically exactly when the two products \(W_t(x)W_t(\pi_j\pi_k x)\) and \(W_t(\pi_j x)W_t(\pi_k x)\) agree. They have matching heat counts, so (2)–(4) decide this for each pair. The equality test of the theorem is the same comparison applied to \(W_{1,t}(x)W_{2,t}(0)\) and \(W_{2,t}(x)W_{1,t}(0)\). In both cases the coefficients needed in (3) use only phases and linear forms from the supplied data.

For details of the graph interpretation, a function \(\log W_t\) has a unique decomposition into anchored interactions \(g_T(x_T)\), one for every subset \(T\) of blocks, by the finite inclusion-exclusion on restrictions to coordinate subsets with the rest reset to zero. For \(T\ne\varnothing\) its interaction vanishes when any included coordinate is zero. Consequently \(\Delta_{jk}\log W_t=0\) for all \(x\) if and only if every interaction containing both \(j,k\) is zero: applying the anchored inclusion-exclusion to the mixed difference isolates each such interaction. Only clique interactions can remain in the recognized graph, at every scale. This also shows that any product partition must put both ends of each nonzero edge in one part, giving the asserted finest common partition. For each edge choose one \(x\) where the corresponding function of \(t\) is not identically zero. It is real analytic on \(t>0\), so its zeros form a locally finite subset there. The union over the finitely many edges supplies the exceptional set of scales in the theorem. The family graph is therefore not a claim of effective equality tests for arbitrary transcendental comparisons at one given heat value.

Let \(\mathcal T\) have bags \(B\). Write \(x_B^0\) for \(x\) restricted to \(B\), with all other blocks zero, and \(S_e=B\cap B'\) for each tree-edge separator. At the given \(t\) the product representation is
\[
             W_t(x)=
                \frac{\prod_B W_t(x_B^0)}
                     {\prod_e W_t(x_{S_e}^0)}.                \tag{5}
\]
Each clique lies in a bag, and the bags containing it form a nonempty subtree (the usual running-intersection and the Helly property for subtrees). The same statement for the empty clique uses the whole tree. Thus in the logarithm, the coefficient of every anchored interaction in (5) is the number of vertices minus edges of the corresponding subtree, equal to one. This proves (5) without needing to list the exponentially many interactions. It allows use of a certified graph even when the raw scopes of the input terms would not fit in the bags.

Evaluate every explicit bag and separator table in log scale by the ordinary scalar wrapped Gaussian formula: Fourier at heat at least one, periodized real Gaussian on the smaller at lower heat, subtracting the nearest lift exponent before summation. Gaussian tails and the leading rational-scale exponent give bit time polynomial in the argument and precision lengths, as in [the continuous forward tree calculation](ring-lwe-continuous-forward-tree.md). Form the positive product factors (absorbing the inverse separator table into a child bag), and use standard finite tree summation with the uniform measure on each block charged exactly once. Approximation errors in the tabulated logs and log-sum-exp messages are bounded additively by the allocated errors across all bags/edges; alternatively choose positive mantissas and separate binary log scales. There is no cancellation of numerical signs in this stage. This proves the forward complexity. We charge the given tree decomposition and do not assert the algorithm finds a low-width tree for an arbitrary recognized graph.

As an example beyond raw scopes, take \((\mathbb Z/2)^r\) and many odd cyclic groups of small numerical orders \(p_i\), all as separate supplied blocks. Put
\[
          z_i(x)=\tfrac12\sum_{j=1}^r x_j^{(2)}+x_i^{(\mathrm{odd})}/p_i.
\]
Use the two listed factors \(f_{\lambda_i t}(z_i)\) and \(f_{\lambda_i t}(z_i+1/2)\) for each \(i\), with arbitrary binary rational ratios \(\lambda_i\). Every raw scope includes all \(r\) binary blocks, but the two factors swap upon flipping any one of them; their product is independent of them and depends only on its own odd block. More generally the binomial check proves the identity \(f_s(z)f_s(z+1/2)=K_s f_{2s}(2z+1/2)\), where \(K_s>0\) depends only on \(s\), by pairing \(1+\alpha u\) with \(1-\alpha u\) in (2). The same cancellation can therefore appear across different heat ratios when comparing normalized weights. The whole numerical domain can be exponential while each recognized state table is small.

## 4. Comparison with the standard random shape

The exact all-scale criterion is not typical tractability for dense iid powers of a supplied dyadic design. Consider \(R_q=(\mathbb Z/q)[X]/(X^n+1)\), dyadic \(n\), and a fixed number \(k\ge1\) of input ring coordinates and at least one output row, with the public coefficients independent uniform in \(R_q\). Let the known forward sum be over the uniform input grid, split into individual scalar input coordinates. For any \(q\ge2\), with probability \(1-O_k(n^2e^{-c n})\) over the design, every pair of input coordinates is jointly in the nonzero scope of some scalar response form. Indeed fix a pair and use just one output row. Across all \(n\) positions the two multipliers are entries of two independent coefficient vectors, or two differently shifted entries of the same vector. In the first case the \(n\) pairs use disjoint draws. In the second the pairs form edges of a graph of maximum degree two, with a matching of at least \(n/3\) edges (the parallel repeated two-cycles can be treated as a single edge). Each independent edge has probability at least \(1/4\) of two nonzero entries. Take the union bound across the \(O_k(n^2)\) pairs. The twisted signs do not change this argument.

At the common choice \(y_i=1/2\), Jacobi's log expansion makes every nonconstant character coefficient of each factor nonpositive, and gives a strictly negative contribution at both its first character and its inverse when nontrivial. This follows directly by expanding \(\log(1-e(\pm\chi_i(x))u^a)\). Finite-group character aliasing only adds coefficients of the same sign. Therefore there is a nonzero log interaction for every pair in a common raw scope, for every scale. It follows also that for each fixed scale the exceptional continuous phases that cancel any such pair have Lebesgue measure zero: choose one witnessing \(x\) at the all-half phase, and use nontrivial analyticity in the phase vector. The generated continuous response for the supplied public design has the positive density \(\mathbb E_{U_G}W_t\) as a function of \(y\), so the same conclusion holds under that phase sampling (where the family graph is interpreted analytically even for irrational phases). This does not imply anything about exact equalities under a discrete rounding of the phase. In particular the raw and exact graphs are both complete generically in this standard coefficient chart, already at one equal heat; the constructive small-graph structure is a genuine restriction, not a solution of the standard computational problem.

The [explicit positive table decomposition](positive-group-weight-factorization.md) addresses true cancellation for a fixed finite table input. The [centered Gaussian log-harmonic result](gaussian-log-harmonic-factorization.md) uses a common sign to preclude cancellation in centered convolution laws. The result here instead handles rational phases, heterogeneous rational heat ratios, and implicit wrapped tables uniformly over a common scale. It uses elementary Jacobi factors and pairwise torsion incidence rather than fixed-heat full Fourier tables. The graph recognizes certain algebraic decompositions of a supplied forward sum; neither unrelated coordinate forms nor approximate low-width representations are ruled out.

The companion `verify_ring_lwe_torsion_factorization.py` uses Python 3 and mpmath. Its exact root enumeration checks the pair-intersection count on small supplied groups; modular determinants additionally verify heterogenous-width identities with hundreds-of-bits orders and heat ratios. Independent scalar theta evaluation checks the anchored separator formula and both sides of apparent cancellations. These are synthetic regression checks, not a substitute for the general proofs.
