# All-width discrete Gaussian sampling on integer circulation lattices

A fractional ideal whose canonical metric does not split into small orthogonal blocks can still have a useful forward structure. We show this for the full codifferent of cyclotomic fields with two varying odd conductor primes. The method works more generally on a given integer circulation lattice: the Jacobi triple product makes its Gaussian mass a degree-constrained matching problem. A separate rescaling handles tiny widths without storing numbers of exponentially large bit length.

This is forward sampling and evaluation of a stipulated Gaussian on a supplied lattice and at a supplied rational center. No noisy observations or unknown values are part of the input.

## 1. Main statement

Let \(G=(V,E)\) be a supplied finite loopless directed multigraph, \(m=|E|\), and \(A\) its signed vertex-edge incidence matrix (tail \(+1\), head \(-1\)). Put
\[
             L_G=\{x\in\mathbb Z^{E}:Ax=0\}.
\]
Equip its span with the ordinary Euclidean metric in the supplied edge coordinates. For a supplied rational center \(c\in\mathbb Q^E\) and positive rational squared width \(s^2\), let
\[
 Z_{G,c,s}=\sum_{x\in L_G}e^{-\pi\|x-c\|^2/s^2},\qquad
 \mathcal L_{G,c,s}(x)=e^{-\pi\|x-c\|^2/s^2}/Z_{G,c,s}.
\]

**Theorem.** For every \(P\ge1\), there is a classical randomized algorithm sampling from a law within TV \(2^{-P}\) of \(\mathcal L_{G,c,s}\), in time polynomial in \(P\) and in the binary input length. It can also estimate \(\log Z_{G,c,s}\) to additive error \(\varepsilon\) with failure probability at most \(\delta\), for \(\varepsilon,\delta\in(0,1)\), in time polynomial in the binary input length, \(1/\varepsilon\), and \(\log(1/\delta)\). These are distinct precision guarantees: the second does not give a bit-polynomial algorithm for \(P\) bits of the log mass. Disconnected graphs and the rank-zero case are allowed. There is no upper or lower numerical bound on \(s^2\).

**Cyclotomic corollary.** For \(K=\mathbb Q(\zeta_{2^b p^a r^d})\), \(p,r\) distinct odd primes, \(a,d\ge1,\ b\ge0\), the same statements hold on the **full codifferent** \(R^\vee\) in its canonical metric, given a rational center in algebraic coordinates and the width. Both odd primes may vary; no fixed rank or bounded-width block is assumed. The statements also hold for supplied positive rational scalings of this lattice by changing the width and center accordingly. Arbitrary fractional ideals and arbitrary nonseparable precision matrices are not covered.

## 2. The broad-width branch and a bounded center

Let \(W=\ker_{\mathbb R}A\). Orthogonal projection of \(c\) onto \(W\) is computable by rational linear algebra. Its orthogonal residual contributes only a known multiplicative constant \(e^{-\pi\|c-c_W\|^2/s^2}\) to \(Z_{G,c,s}\), so work within \(W\) until the final log-mass calculation. If \(W=0\), return zero and the log mass is just the residual exponent.

Choose an undirected spanning forest. Each non-tree edge defines a fundamental cycle with signed coordinate entries in \(\{0,1,-1\}\); choose its sign to give coefficient 1 on that particular edge. These cycles form an integer basis: subtract the appropriate multiple for each non-tree edge, and the remaining integral circulation supported on a forest is zero, by looking at a leaf. The same argument over the reals shows their span is \(W\). Their squared lengths and the squared Gram–Schmidt lengths are bounded by \(|V|+1\).

If \(s^2\ge C(|V|+1)(P+\lceil\log_2(m+2)\rceil)\), use the usual backward triangular Gaussian sampling in that basis. To see the guarantee directly, if \(\widetilde b_i\) are the Gram–Schmidt vectors, the mass factors into scalar terms \(e^{-\pi(z_i-\mu_i(z_{>i}))^2/u_i^2}\) with \(u_i=s/\|\widetilde b_i\|\). By scalar Poisson summation their conditional normalizers are uniformly \(u_i(1+O(e^{-\pi u_i^2}))\), independently of the conditional centers. The product of these normalizers thus differs from \(\prod_i u_i\) by a relative \(O(m e^{-\pi s^2/(|V|+1)})\). This yields both a near-target joint law by backward normalized sampling and a log-mass estimate by summing over all coefficient words. The scalar discrete samples admit finite accuracy in bit-polynomial time: truncate to a radius \(O(u_i\sqrt{P+\log(m+2)})\) about the center, then sample by uniform integral proposals inside, accepted with the relative Gaussian weight. Here \(u_i\ge1\), the acceptance is inverse polynomial, and even exponentially wide intervals have integer endpoints of polynomial bit length. Truncate the attempt counts and choose exp/rational-coin precisions to add at most \(2^{-P}/10\) total error; exact rational triangular computations keep the accepted coefficients and shifted centers of polynomial bit size. Increasing the constant or using a few guard bits in \(P\) budgets the other errors.

It remains to handle \(s^2<C(|V|+1)(P+\lceil\log_2(m+2)\rceil)\). Thus \(s^2\) is numerically polynomial in this branch, but its reciprocal may be exponentially large. Before using a probability bound, reduce the rational center in \(W\) by a known lattice vector of \(L_G\) so that
\[
                              |c_e|\le1\quad(e\in E).            \tag{1}
\]
Indeed \(c\) solves \(A x=0\) with \(\lfloor c_e\rfloor\le x_e\le\lceil c_e\rceil\). Total unimodularity of graph incidence gives an integral solution \(z\) in the same box. It can be found with an ordinary rational-capacity flow computation after subtracting the integer floor vector; the residual capacities are zero or one. Replace \(c\) by \(c-z\) and later add \(z\) back to samples. This uses polynomial bit arithmetic even if some original center entries were numerically huge, and \(Z\) is unchanged by the translation.

## 3. Jacobi factorization and *relative* truncation

Put \(\alpha=\pi/s^2>0\). Let \(X_e\) be independent scalar integer Gaussians of squared width \(s^2\) and centers \(c_e\). The desired law is the conditional law given
\(\mathcal C=\{AX=0\}\). Choose the nearest integer \(h_e\) to \(c_e\), so \(|h_e|\le1,\ \beta_e=c_e-h_e\in[-1/2,1/2]\). Jacobi's [triple product](https://dlmf.nist.gov/20.5.E9) gives the normalized probability generating function of \(X_e-h_e\) as the product of factors
\[
 \prod_{j\ge1}
 \frac{1+e^{-\alpha(2j-1-2\beta_e)} z}{1+e^{-\alpha(2j-1-2\beta_e)}}
 \frac{1+e^{-\alpha(2j-1+2\beta_e)} z^{-1}}{1+e^{-\alpha(2j-1+2\beta_e)}} .
                                                               \tag{2}
\]
For example apply the Jacobi product to \(\sum_k e^{-\alpha k^2+2\alpha\beta_e k}z^k\) and divide by its value at 1. Thus
\[
              X_e=h_e+\sum_{j\ge1}(B^+_{e,j}-B^-_{e,j}),         \tag{3}
\]
where the independent Bernoulli odds are the exponentials in (2). The sums are almost surely finite, since their tail success probabilities are summable. The identity holds for shifted centers and is not an approximation by a binomial.

Keep only \(j\le T\) for all edges, and let \(\mathcal H\) be the event that all omitted bits vanish. For a sufficiently large absolute \(C_0\) it suffices to take
\[
                        T=\left\lceil C_0(m+P+1)(1+s^2)^2\right\rceil .
                                                               \tag{4}
\]
To prove this *after conditioning*, let \(Z_e\) be the full scalar normalizer. From the integer sum by comparison to the real Gaussian integral,
\(Z_e\le C(1+s)\) uniformly in the center. Because \(X=0\) satisfies all circulation constraints and (1) holds,
\[
 \Pr(\mathcal C)\ \ge\ \Pr(X=0)\
          \ge e^{-\alpha m}\,[C(1+s)]^{-m}.
\]
On the other hand the sum of the success probabilities of all omitted bits is at most
\[
    \frac{2m e^{-2\alpha T}}{1-e^{-2\alpha}}
                     \ \le\ C' m(1+s^2)e^{-2\alpha T}.
\]
Dividing by the previous lower bound and using \(\alpha(1+s^2)^2=\pi(s^{-2}+2+s^2)\) gives \(\Pr(\mathcal H^c\mid\mathcal C)\le2^{-P}\) at (4), with extra constant guard bits when needed. In particular no lower bound of the form \(\Pr(\mathcal C)\ge 1/\operatorname{poly}(m)\) has been assumed. Independence of the omitted bits means that dropping them yields exactly the law conditioned on \(\mathcal H\). The corresponding output conditional on circulation differs from the desired output in TV by at most \(\Pr(\mathcal H^c\mid\mathcal C)\) by data processing. Its conditional-event probability, as measured under the *truncated* product, differs multiplicatively from the full one by
\[
     \frac{\Pr(\mathcal C\mid\mathcal H)}{\Pr(\mathcal C)}
               =\frac{\Pr(\mathcal H\mid\mathcal C)}{\Pr(\mathcal H)}.
\]
Both factors on the right are at least \(1-2^{-P}\) (the unconditional tail bound is also smaller than \(2^{-P}\)). Thus the log-mass error incurred by this truncation is \(O(2^{-P})\). The graph size from (4) is polynomial in the moderate/narrow branch.

## 4. A weighted perfect matching for the conditioned bits

For each edge, complement the negative bits \(B^-_{e,j}\). The truncated value then has the form
\[
 X_e=h_e-T+\sum_{j=1}^T (B^+_{e,j}+(1-B^-_{e,j})).
\]
Use a directed multigraph with one distinguishable edge for each of these \(2Tm\) bits, with the same endpoints and orientation as its original edge. Let \(A'\) be its incidence matrix. The constraint \(\mathcal C\) becomes \(A' b=d\), where \(b\in\{0,1\}^{2Tm}\) is the vector of retained bits after complementation and \(d=-A(h-T\mathbf1)\) is completely given. The odds of each bit are \(e^{\alpha k_e}\) with a **rational** \(k_e\) known from (2) and possibly negated after complementation. Conditioned on the constraints, assignments have weights proportional to \(\prod_{e:b_e=1} e^{\alpha k_e}\). The finite instance is feasible because \(X=0\) can be realized with the retained bits, e.g. by using at most one bit per original edge before complementation.

Construct a bipartite graph as follows. The left side has one vertex per retained bit \(e\). At each vertex \(v\) of the directed graph, create \(C_v=\operatorname{indeg}'(v)+d_v\) right-side clones. Connect bit \(e\) to every clone at its tail with activity \(e^{\alpha k_e}\), and to every clone at its head with activity 1. Existence of a feasible bit assignment implies \(C_v\ge0\) and the capacities sum to \(2Tm\). In a perfect matching record \(b_e=1\) when its vertex uses a tail clone. A bit assignment uses \(\operatorname{out}_b(v)+\operatorname{indeg}'(v)-\operatorname{in}_b(v)=C_v\) clones at \(v\) precisely when it satisfies the constraint. It then has exactly
\[
                                 J=\prod_v C_v!
\]
extensions to distinct labeled perfect matchings, all of identical activity. Thus the pushforward of the weighted perfect matching law is exactly the distribution of the finite conditioned bits. This weighted assignment construction is closely related to the [Tutte and \(0,1\)-flow reductions in Jerrum–Sinclair–Vigoda](https://www.math.cmu.edu/~af1p/Teaching/Markov_Chain_Mixing/Papers/permanent.pdf), §8; we do not claim a new matching-sampling result.

### Tiny widths: exact balancing before forming any activity

The activities \(e^{\alpha k_e}\) may be unencodable by a reasonable number of significant *relative* bits directly. Use rational costs \(k_e\) (and zero for the head choice), without multiplying by \(\alpha\). Maximum-cost bipartite perfect matching and its LP dual yield rational vertex potentials \(a_u,b_v\) with \(a_u+b_v\ge k_{uv}\) on all allowed edges, attaining equality along an optimal perfect matching. These data are computable in bit-polynomial time by the assignment polytope and rational linear programming (or weighted matching). Set \(d_{uv}=a_u+b_v-k_{uv}\ge0\). Every perfect matching's weight divided by the same factor
\(\exp(\alpha(\sum a_u+\sum b_v))\)
is now \(\prod_{uv\in M}\exp(-\alpha d_{uv})\le1\); some matching has weight exactly one.

Let \(N_0=2Tm\) be the number of vertices in each part and let
\[
                        K_0=P+N_0\lceil\log_2(N_0+1)\rceil+10 .
\]
For example drop all allowed edges with \(d_{uv}/s^2>K_0\), using only rational comparisons. Every matching with a dropped edge then has activity at most \(e^{-\pi K_0}\le2^{-K_0}\), while at least one retained matching has activity one. There are at most \(N_0!\) matchings, so both the relative lost mass and resulting TV error are at most \(2^{-P-9}\). For a retained edge the exponent lies in \([-4K_0,0]\). A positive dyadic approximation to its activity of relative error \(O(2^{-P}/N_0)\), keeping exponent-zero weights exactly 1 and clamping the others at 1, now has polynomial bit size since \(K_0\) is numerically polynomial. Multiplying the factors bounds the relative perturbation of every matching weight by \(O(2^{-P})\). Consequently its normalized law and log permanent change by at most \(O(2^{-P})\). This logic also applies if many of the original cost differences are exactly tied or exponentially small. It is the exact rational balancing and the positive unit-mass witness, not an approximation of huge original weights before optimizing, that provide the bit bound.

### Sampling accuracy versus counting accuracy

Use the weighted Jerrum–Sinclair–Vigoda construction to sample weighted perfect matchings within TV \(2^{-P}\), not repeated counting to precision \(2^{-P}\). Here are the relevant guarantees from that construction, to specify its precision dependence. One can replace the prohibited entries of the balanced, dyadic matrix by a sufficiently tiny common positive dyadic (e.g. \(2^{-K_0-5}\)); the total artificial matching weight is at most \(N_0!\,2^{-K_0-5}\) because all other activities are \(\le1\), and there is a matching of unit weight. The resulting log activity ratio is polynomial. In [JSV](https://www.math.cmu.edu/~af1p/Teaching/Markov_Chain_Mixing/Papers/permanent.pdf), §3, Lemma 3.2 and §7/Figure 6, slowly varying edge activities calibrates the aggregate weights of the near-perfect hole patterns to within a constant factor; the number of phases is polynomial in \(N_0\) and in the log activity ratio. At failure probability \(\eta\) the number of samples per phase is polynomial in \(\log(1/\eta)\), since the pattern probabilities are inverse-polynomial and only constant-factor estimates are needed. Following Figure 6, each phase changes only edges incident to a common left vertex, so any matching contains at most one changed activity. Use the fixed rational multiplier \(2/3\) instead of \(e^{-1/2}\) (stop decreasing at the given target weight). The paper's \(6/5\) accuracy then remains inside the factor-two invariant, and the activities are exact rational numbers of polynomial bit length. The initial hole weights are scaled as appropriate for the all-equal edge activities; a start of maximum perfect activity is available by matching. A simulation failure such as a zero observed pattern can simply return a fixed feasible output. After calibration, Theorem 3.1 bounds the mixing time polynomially in the log inverse accuracy and in the initial negative log stationary mass, which is polynomial here because all weights have polynomial log ranges. The aggregate perfect-matching mass is \(\Omega(1/N_0^2)\), and the stationary law *conditional on perfect* is exactly proportional to uncorrected edge activities because the hole weights enter only on near-perfect states. Lemma 2.1's bounded repetition then realizes the weighted version to any specified TV error in polynomial time in its log inverse. Transition probabilities are ratios of rational activities and calibrated weights of polynomial bit length; they can be sampled to accuracy \(2^{-P}\) divided by the deterministic polynomial bound on total steps, or with rejection against fair bits truncated with the same error budget. This justifies the stated log-precision sampling claim also for arbitrary positive rational weights in our bounded-encoding setting. If a rare artificial matching uses a former zero edge, output a known genuine assignment instead; the additional TV cost is at most its already bounded probability.

For a log-mass estimate in this branch, run the **counting** FPRAS of JSV Theorem 1.1 at a relative \(e^{\pm O(\varepsilon)}\) accuracy and confidence \(\delta\). Recover the probability of the circulation event for the truncated product by dividing its assignment partition function by the normalizations of all retained, possibly complemented Bernoulli bits. Explicitly, if \(\mathcal W\) is the balanced perfect-matching partition function,
\[
 \log\Pr(\mathcal C\mid\mathcal H)
     =\log\mathcal W+\alpha\Big(\sum a_u+\sum b_v\Big)
                       -\log J-\sum_e \log(1+e^{\alpha k_e}).    \tag{5}
\]
Use the unpruned value for this exact identity; the certified truncation and rounding change it by \(O(2^{-P})\). Each log sum is evaluated as
\(\max(0,x)+\log(1+e^{-|x|})\).
A huge numerical log with polynomial bit length is retained as a log, never exponentiated to a huge positive number. Compute \(\log Z_e\) in polynomial bit time by the scalar Poisson series when \(s\ge1\), or subtract the nearest-integer exponent then use the original rapidly decaying positive series when \(s<1\). The total \(\log Z\) is \(\sum_e\log Z_e+\log\Pr(\mathcal C)\) plus the previously removed known orthogonal residual exponent. All arithmetic accuracy loses at most polynomial guard bits from these sums and exact rational multipliers. Choosing \(P\) on the order of \(\log(1/\varepsilon)\) with a constant margin makes the deterministic error terms smaller than the requested accuracy. No part of (5) asserts high relative precision of \(\mathcal W\) in time polynomial in \(\log(1/\varepsilon)\).

For the sampler, combine TV errors by a triangle inequality and budget a few guard bits in \(P\). Map the selected bit assignment to (3) with only retained bits, then undo the lattice translation. The output always belongs to \(L_G\), including any fallback. Its integer entries have polynomial bit length in the inputs and the precision even if the requested center or width has large magnitude.

## 5. The codifferent chart and what the result removes

For a prime power \(p^a\) write \(\xi=\zeta_p\). The map
\[
 (u_i)_{i=0}^{p-1}\ \longmapsto\ p^{-a}\sum_i u_i\xi^i,\qquad
               u_i\in\mathbb Z,\quad\sum_i u_i=0
\]
takes the root lattice \(A_{p-1}\) onto \((1-\xi)\mathbb Z[\xi]/p^a\). The only relation among the \(p\) root powers is their sum; reducing at \(1-\xi\) says exactly that coefficient sum is \(0\bmod p\), and subtracting a common integer coefficient makes it zero. The full codifferent for \(p^a\) is an additive sum of its translates by \(\zeta_{p^a}^j\), \(0\le j<p^{a-1}\), using the standard different formula. Relative character orthogonality makes these blocks perpendicular; the canonical squared metric on each block is \(p^{-a}\) times the usual sum of squared integers (base Parseval gives \(p\), the relative trace gives \(p^{a-1}\), and the denominator is \(p^{2a}\)). The dyadic codifferent similarly consists of \(2^{\max(0,b-1)}\) orthogonal lines with squared step \(2^{-\max(0,b-1)}\). All these ideal and lattice identities use both conjugate embeddings in the metric.

Over coprime conductors, the full ring of integers and its trace dual tensor, and the canonical trace metric is the tensor metric by independent embedding choices. It follows that the codifferent in the corollary is an orthogonal sum of
\(2^{\max(0,b-1)}p^{a-1}r^{d-1}\)
copies of \(A_{p-1}\otimes A_{r-1}\), with squared scaling
\(2^{-\max(0,b-1)}p^{-a}r^{-d}\).
That tensor consists exactly of integer \(p\times r\) arrays with every row and column sum zero: the upper \((p-1)\times(r-1)\) entries are free, and the last row and column are then forced, which is precisely the tensor of the two standard difference bases. It is an integer circulation lattice of the complete bipartite graph oriented from rows to columns. All charts, scalings and center coordinates use polynomial-size rational arithmetic in the explicit field degree. Apply the flow theorem on each such copy with its proper squared width and projected center. The product sampler and log sum use the usual split TV/error budget and a union bound for evaluation failure. In particular an essential copy has potentially growing \((p-1)(r-1)\)-dimensional rank and is itself orthogonally indecomposable: its minimum squared length is four (every occupied row and column needs at least two entries), and the tensor difference basis consists of four-entry vectors of that length. Those vectors are indecomposable as lattice vectors by the minimum, and their nonorthogonality graph is connected, since all share the same final-row/final-column corner and their pairwise inner products are positive. The basis generates the whole copy. Thus this sampling mechanism is not an algorithm that relies on small orthogonal blocks.

The spherical, known-center sampler is an example of the discrete-Gaussian operation on a specified ideal lattice in [Peikert–Regev–Stephens-Davidowitz](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), Definition 2.10 and the Gaussian-stock premise around Lemma 6.6. Their theorem ranges over arbitrary supplied fractional ideals and uses an anisotropic family, so this corollary does not furnish that stock in general or remove the outer quantum stage. It neither supplies a distinguisher nor gives a search guarantee. For the field chart, [LPR's Toolkit](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf), §2.5.4, and the repository's [bipartite cycle torus](bipartite-cycle-torus.md) are prior sources for the tensor/cycle geometry; the latter addresses asymptotic theta and TV, not all-width conditional sampling. [Liu–Liang–Ding, Dimension Reduction for Theta Series of Ideal Lattices](https://opencryptology.org/2026/2028) treats a fixed-coset dimension reduction when the stated relative basis conditions hold. This result uses a different mechanism in the cut that couples an entire row/column zero tensor, with no retained outer sum. The matching subroutine, the triple product, the graph incidence integrality and the broad triangular Gaussian branch are standard. The mathematical increment is their combined exact-law reduction and polynomial bit bound across all widths, including rare conditioning and huge exponents. Three odd conductor primes lead to an array with more than two index directions; no matching reduction for that case follows.

The companion checks exact finite identities on generated graphs and cyclotomic charts, including the flow/matching multiplicities and weight relation. It is not an implementation of the weighted permanent sampler, a recovery procedure, or a validation on an actual cryptographic instance.
