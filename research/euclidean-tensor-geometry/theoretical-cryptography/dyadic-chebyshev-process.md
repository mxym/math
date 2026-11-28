# A growing-matrix spectral fluctuation process across dyadic places

An array over a dyadic power basis has many complex embeddings. Although each fixed small tuple of embeddings looks asymptotically Gaussian, the errors across embeddings are too dependent for that observation alone to prove a central limit theorem for their sum. The dependence that survives in the growing-matrix limit is explicit: only the first shifted Chebyshev mode changes, and for constant-modulus real coefficients its process becomes a Brownian bridge. No relation between the ring dimension and the growing matrix dimensions is needed.

This is about fully specified forward random matrices and their archimedean spectra. No hidden parameter, actual encryption instance, inference, or computational hardness assertion is involved.

## 1. Statement

Let \(n\) run over powers of two tending to infinity and \(N=n/2\). Put \(\zeta=e^{\pi i/n}\) and take one representative of each conjugate pair of primitive \(2n\)-th roots, written \(\zeta^{a_\ell}\), where \(a_\ell\) ranges over the odd integers \(1,3,\ldots,n-1\) in any deterministic order. Independently for every matrix entry \(e=(u,v)\) and \(0\le j<n\), draw a real symmetric coefficient \(\xi_{e j}\) of variance one. Within each array they are iid. The law may vary with \(n\) and the matrix dimensions, provided every fixed absolute moment is uniformly bounded and
\(\kappa_n=\mathbb E\xi^4-3\to\kappa\).
Let \(r,m\to\infty\) with \(r/m\to y\in(0,\infty)\), and define
\[
 Z_{\ell,e}=n^{-1/2}\sum_{j=0}^{n-1}\xi_{e j}\zeta^{a_\ell j},
 \qquad W_\ell=\frac1m Z_\ell Z_\ell^*,\qquad Z_\ell\in\mathbb C^{r\times m}.
\]
For each real polynomial \(f\), form the continuous piecewise-linear interpolation of the prefix sums
\[
 \mathcal X_f(t)=\frac1{\sqrt N}
       \sum_{\ell<\lfloor Nt\rfloor}
        \big[\operatorname{Tr}f(W_\ell)-\mathbb E\operatorname{Tr}f(W_\ell)\big],
                  \qquad t\in\{0,1/N,\ldots,1\}.
\]
Use the real Fourier coefficient convention
\[
 c_h(f)=\frac1{2\pi}\int_0^{2\pi}
        f(1+y-2\sqrt y\cos\theta)\,e^{-ih\theta}\,d\theta .
\]

**Theorem.** For any fixed finite list of polynomials the processes converge jointly in distribution in \(C([0,1])\) to centered Gaussian processes with covariance
\[
  \operatorname{Cov}(\mathcal X_f(s),\mathcal X_g(t))
    =\min(s,t)\sum_{h\ge1}h c_h(f)c_h(g)
                       +\frac{\kappa}{2}st\,c_1(f)c_1(g).          \tag{1}
\]
The same conclusion holds for any finite list of \(C^2([0,\infty))\) functions with \(f,f',f''\) of at most polynomial growth if the coefficients \(\xi\) are uniformly bounded almost surely. Each prefix uses its true expectation, so no centering error is amplified by \(N\).

Equivalently, take independent standard Brownian motions \(B_h\) for \(h\ge2\), a standard Brownian bridge \(B_1^\circ\), and a standard normal \(G\), all independent. The limit for \(f\) is
\[
  \sum_{h\ge2}\sqrt h\,c_h(f)B_h(t)
             +c_1(f)\left(B_1^\circ(t)+\sqrt{1+\kappa/2}\,tG\right).
                                                                    \tag{2}
\]
Here \(1+\kappa/2=(\mathbb E\xi^4-1)/2\) in the limit and is nonnegative. For \(C^2\) tests the series converges uniformly almost surely, since \(c_h(f)=O(h^{-2})\) and the Brownian sup norms have bounded first moment. In particular symmetric Rademacher coefficients remove the first mode at time 1 but not at intermediate times. Later spectral modes keep the complex Wishart covariance. The endpoint of the linear statistic has a direct check: real Fourier Parseval gives
\[
 \sum_\ell\operatorname{Tr}W_\ell=\frac1{2m}\sum_{e,j}\xi_{ej}^2 ,
\]
so under constant-modulus coefficients it is deterministic, whereas the prefix fluctuations are not. The proof also works for general even \(n\) if the places are interpreted as all conjugate pairs of roots of \(X^n+1\), not as the embeddings of one irreducible field.

## 2. The two independent counts for polynomial cumulants

Use the complex-multilinear cumulant convention, with a sign on each slot marking whether the entry was conjugated. Different matrix entries \(e\) are independent, so an entry-level block can contribute only if all its slots have the same \(e\). Odd cumulants vanish by symmetry. For an even block of size \(h\), with place representatives \(a_{\ell_j}\) and signs \(\epsilon_j\in\{1,-1\}\), its cumulant is exactly
\[
        \kappa_{h,n}\,n^{1-h/2}
                   1_{\{\sum_j\epsilon_j a_{\ell_j}=0\bmod 2n\}}. \tag{3}
\]
Indeed multilinearity across independent coefficient indices reduces the sum to one coefficient index in all slots. The resulting geometric sum on \(j=0,\ldots,n-1\) is zero unless the signed integer sum is \(0\bmod 2n\), because that sum is even. In particular a nonzero pair block must be a \(Z_{\ell,e},\overline{Z_{\ell,e}}\) pair at the same place, and has value 1. Distinct chosen representatives are neither equal nor negatives modulo \(2n\).

Let the \(p\) traces involved have positive degrees \(k_1,\ldots,k_p\), total \(K=\sum_i k_i\). A monomial of \(\operatorname{Tr}W_\ell^k\) is
\[
      m^{-k}\prod_{a=1}^k Z_{\ell,u_a v_a}\,
                       \overline{Z_{\ell,u_{a+1}v_a}},
                      \qquad u_{k+1}=u_1,                         \tag{4}
\]
with row and column indices summed. Each trace's slots form a closed walk on the bipartite row-column graph. The cumulant-of-products formula keeps exactly the partitions of all \(2K\) entry slots whose blocks, when added to the partition into traces, connect all traces. To see this, expand the defining cumulant as the alternating sum of products of joint moments, expand each moment into its entry cumulants, and sum over partitions coarser than the induced connection of the traces; the Möbius sum vanishes unless that connection is the one-block partition. This argument is valid for complex multilinear cumulants as well.

Here and below a pattern specifies which indices, places and blocks coincide, but not their labels. For fixed \(p,k_i\) there are finitely many patterns. For any nonzero connected pattern with \(p\ge2\), let \(v\) be the number of distinct row and column vertices together. Then
\[
                             v\le K.                              \tag{5}
\]
In fact the union walk graph is connected, since traces joined by a cumulant block share an edge. Each distinct edge is used at least twice by the absence of singleton blocks, so the graph has at most \(K\) edges. If \(v=K+1\), the graph would be a tree with \(K\) edges, every edge used exactly twice in the whole collection. A closed walk on a tree traverses any edge an even number of times. Hence an edge could not connect two traces through an entry block, contrary to the connectedness of the pattern. This proves (5). Since \(r/m\) stays bounded above and below, the normalized label count \(m^{-K}O(m^v)\) is bounded uniformly, and is \(O(m^{-1})\) when \(v<K\).

For the place count, let \(s\) be the number of different places of the \(p\) traces and let
\[
                  \beta=\sum_{B}(|B|/2-1)=K-\#\{B\},
\]
where the sum is over entry cumulant blocks. Equation (3) bounds the pattern weight by \(O(n^{-\beta})\). After summing arbitrary bounded weights on the places and normalizing each trace by \(N^{-1/2}\), the total bound for this pattern is \(O(n^{s-p/2-\beta})\). If the signed sums in (3) for some block have a nonzero coefficient when the same-place slots are collected, the bound gains one more factor \(n^{-1}\): fixing all other place representatives, a congruence with a fixed nonzero bounded coefficient has only \(O(1)\) choices for that one variable.

When \(s\ge2\), every place must meet a cross-place block by connectedness. Each place contributes an even number of slots to cross-place blocks, since the total at a place and the sizes of its within-place blocks are all even. If \(T\) is the total number of cross-place slots then \(T\ge2s\), and every cross-place block has size at least four by the pair calculation. Consequently
\[
                   \beta\ge T/4\ge s/2.                           \tag{6}
\]
For \(p\ge3\), this already gives decay unless \(s=p\) and equality holds throughout. In that equality case every place has two cross slots, every cross block is a quartet, and all other blocks are pairs. Unless one signed sum is nontrivial, each quartet must be two slots with opposite signs from each of two places: signed count zero at a place requires even multiplicity, and a cross quartet cannot be all at one place. Each place is then incident to exactly one such block, so the graph on the \(p=s\) traces would be disjoint pairs, not connected. Therefore a nontrivial congruence occurs and the extra \(n^{-1}\) applies. For \(s=1\) the factor \(n^{1-p/2}\) already gives decay. Combining (5) and (6), all cumulants of order at least three of bounded weighted trace sums vanish, without using a relative rate for \(r,m,n\).

## 3. Covariance: single-place Wishart plus a marked tree gluing

For two traces at the same place, all blocks other than pairs have combined weight \(O(n^{-1})\) in the normalized matrix-index sum by (3) and (5). The pair-only expansion is **exactly** the finite-size covariance for one matrix with independent standard complex Gaussian entries: all same-entry \(Z\overline Z\) pair coefficients equal 1, and the other pair coefficients vanish. Thus the single-place contribution converges to the standard complex Wishart covariance
\[
                   \Sigma_{f,g}=\sum_{h\ge1}h c_h(f)c_h(g).        \tag{7}
\]
For example one may use [Kusalik–Mingo–Speicher, Proposition 40 and Theorem 1](https://arxiv.org/pdf/math/0503169): their monic shifted Chebyshev polynomial at degree \(h\) is \(2y^{h/2}T_h((x-(1+y))/(2\sqrt y))\) up to an additive constant. Its centered trace has limiting variance \(h y^h\) and the different degrees are uncorrelated. Their matrix realization \(G^*G\) with variance \(1/m\) has the same nonzero eigenvalues as \(GG^*\); deterministic zeros affect neither centered traces nor covariances. Replacing their finite-size aspect ratios by \(r/m\to y\) needs no offset assumption on \(r-ym\) for the covariance: the finite pair expansion has bounded monomials in \(r,m\) after normalization and its surviving coefficients are continuous in \(r/m\).

For two traces at distinct places, the only terms left after summing over places have \(\beta=1\). They have one cross quartet and all other blocks pairs, with two slots per place in the quartet. Terms with \(v<K\) vanish as well after summing, by the extra factor \(O(m^{-1})\). In a surviving pattern, the union graph must be a tree with \(K-1\) edges: the quartet uses its one common edge four times, hence there are at most \(K-1\) different edges; with \(v=K\) connected vertices that is exact, so the other edges are used twice. Each trace therefore traverses a tree, each of its own edges being used twice, and the traces share exactly the marked edge. They cannot share any additional vertex; the unique path to the marked edge in the union tree would otherwise force another shared edge. Traversals on the marked edge are in opposite directions within each trace, which by (4) yields one \(Z\) and one \(\overline Z\). Thus (3) gives precisely \(\kappa_n/n\) for every distinct pair of places in the surviving patterns. This avoids any uniform generic-place assumption.

Write \(\mu_k=\int x^k\,d\mathrm{MP}_y(x)\) for the Marchenko–Pastur law of \(ZZ^*/m\) with normalized trace \(r^{-1}\mathrm{Tr}\). For one trace, the normalized label sum of its tree patterns is \(r(\mu_k+o(1))\). This is the usual first Wishart moment expansion: the expectation has bounded-block pair formula and the tree walks with each edge twice are exactly the maximal vertex count \(k+1\), with other diagrams lower by at least one power of \(m\). It also follows by expanding the complex Wishart first moment in the same normalization as (7). Marking one of the \(k\) edges multiplies this leading sum by \(k\).

To glue two marked trees along their edge, the leading label product is divided by \(r m\), because its one row and one column vertex must be identified. More formally, products of the fixed falling factorial label counts are multiplied asymptotically by \(1/(rm)\) after merging those vertices and requiring all remaining labels to be distinct in each part. Label collisions beyond the edge remove at least one power of \(m\). Thus for test monomials of degrees \(k,l\) the normalized count supplying the cross-place covariance, apart from the factor \(\kappa_n/n\), tends to \(y k l\mu_k\mu_l\). There is no multiplicity of the cross quartet beyond choosing the edge in each trace: all four marked occurrences form its one cumulant block. For general polynomials the count is
\[
       y D_fD_g,\qquad  D_f=\int x f'(x)\,d\mathrm{MP}_y(x).
\]
The continuous density of \(\mathrm{MP}_y\) on the positive interval \([(1-\sqrt y)^2,(1+\sqrt y)^2]\) is
\(\sqrt{((1+\sqrt y)^2-x)(x-(1-\sqrt y)^2)}/(2\pi y x)\).
Its possible atom at zero gives no contribution to \(D_f\). Substitution \(x=1+y-2\sqrt y\cos\theta\) and one integration by parts give
\[
                      c_1(f)=-\sqrt y\,D_f.                       \tag{8}
\]
The argument includes \(y=1\), since the factor \(x\) cancels the density's denominator.

For prefixes of lengths \(\lfloor Ns\rfloor,\lfloor Nt\rfloor\), the one-place count divided by \(N\) tends to \(\min(s,t)\). The two-place count divided by \(Nn\) tends to \(st/2\) since \(N=n/2\). Terms with \(\beta\ge2\), or with \(v<K\) in the cross-place term, have total error \(O(n^{-1}+m^{-1})\) for bounded fixed-degree weights. This yields (1) from (7) and (8). In particular this correction persists even though a fixed pair of distinct places has covariance of order \(1/n\).

More generally, finitely many bounded deterministic weights on the places have a joint centered Gaussian limit when their normalized products and means converge, with the \(\min(s,t)\) and \(st\) coefficients respectively replaced by those normalized inner products and products of means. The high cumulant bounds in Section 2 and the covariance calculation apply to such weights directly. Convergence of moments to the Gaussian implies convergence in distribution (also for singular limiting covariances), so this in particular proves convergence of all finite-dimensional distributions of the processes.

## 4. Polynomial tightness

For a block \(I\) of \(L\ge1\) successive places, the variance of its centered normalized sum is \(O(L/N)\): use the two-place bound \(O(L^2/(Nn))\) in addition to the \(O(L/N)\) same-place term. For its fourth cumulant, without using any extra congruence saving, a pattern with \(s=1\) is \(O(L/N^2)\); one with \(2\le s\le4\) is \(O(L^s/(N^2 n^{\lceil s/2\rceil}))\) by (6). Each is \(O((L/N)^2)\) for \(1\le L\le N\). The fourth centered moment is the fourth cumulant plus three times the squared variance, and hence is \(O((L/N)^2)\). Linear interpolation gives the bound \(C|t-s|^2\) for the fourth moment of any increment: split into the whole grid block and the two fractional cells, using the \(L^4\) triangle inequality; within a cell use \(N|t-s|\le1\). The usual tightness criterion now applies in \(C([0,1])\), and a fixed finite list inherits tightness coordinatewise. Together with the finite-dimensional limit this proves the polynomial part.

## 5. Passage to smooth tests under bounded coefficients

Assume \(|\xi|\le K_0\) almost surely. Set \(A_\ell=Z_\ell/\sqrt m\) and let \(H_\ell=\left(\begin{smallmatrix}0&A_\ell\\A_\ell^*&0\end{smallmatrix}\right)\). For \(g(u)=f(u^2)\),
\[
   \operatorname{Tr}f(W_\ell)
       =\tfrac12\operatorname{Tr}g(H_\ell)-\tfrac12(m-r)f(0).
\]
For a set of \(L\) places define \(F_I=N^{-1/2}\sum_{\ell\in I}\operatorname{Tr}f(W_\ell)\).
Let \(b_j(R)=\sup_{|u|\le R}|g^{(j)}(u)|\) for \(j=1,2\).
The gradient is with respect to all \(nrm\) real coefficients. If \(D_\ell\) denotes the upper-right block of \(g'(H_\ell)\), real Fourier orthogonality gives
\[
 \|\nabla F_I\|_2^2
    =\frac1{2Nm}\sum_{\ell\in I}\|D_\ell\|_F^2
    \le \frac{C}{N}\sum_{\ell\in I} b_1(\|H_\ell\|)^2.             \tag{9}
\]
Indeed differentiating one coefficient with phase \(\zeta^{a_\ell j}\) gives its real inner product with \(D_\ell\), divided by \(\sqrt{Nnm}\). For all \(j\), the sum of squares of the real part of a Fourier combination uses the factor \(n/2\), since conjugate places are not both included. This establishes the identity before the Hilbert–Schmidt bound.

Changing one coefficient by at most \(2K_0\) changes each \(H_\ell\) along that line by operator norm at most \(2K_0/\sqrt{nm}\). The second derivative of \(\operatorname{Tr}g(H)\) in a Hermitian direction \(J\) is bounded in absolute value by \(\sup|g''|\,\|J\|_F^2\) over the spectral interval: for simple spectrum this follows from the eigenbasis expression with divided differences of \(g'\), and then by continuity (or first for polynomials and approximation of \(g''\)). The square of the Hilbert–Schmidt norm of the direction in \(H_\ell\) for one coefficient is \(2/(nm)\). Taylor's formula therefore gives a deterministic bound, for every array, on the sum of squared differences under any separate single-coordinate replacements:
\[
 \sum_i|F_I(\xi)-F_I(\xi^{(i)})|^2
 \ \le\ C_{K_0}\left[
       \|\nabla F_I\|_2^2+
       \frac{r}{Nnm}
        \left(\sum_{\ell\in I} b_2(\|H_\ell\|+2K_0)\right)^2\right]
 \ \le\ \frac C N\sum_{\ell\in I}
        \Big[b_1(\|H_\ell\|)^2+b_2(\|H_\ell\|+2K_0)^2\Big].       \tag{10}
\]
In the final inequality use Cauchy–Schwarz, \(L\le n\) and bounded \(r/m\).

The spectral norms \(\|H_\ell\|=\|A_\ell\|\) have uniform moment bounds of every order, and for a sufficiently large constant \(R\) their moments on \(\{\|H_\ell\|>R\}\) tend to zero uniformly in \(\ell\) as \(m\to\infty\). For completeness each fixed unit-vector bilinear form of \(A_\ell\) is a sum of independent bounded-coefficient variables with complex weights of total squared norm \(1/m\). Hoeffding's inequality for the two real parts and \(1/4\)-nets in the two complex spheres give
\(\Pr(\|A_\ell\|>u)\le C\exp(C'(r+m)-c m u^2)\).
Taking \(u\) larger than a fixed \(R\) and integrating the tail gives the assertions, without a union over all places.

The variance bound from Efron–Stein and (10) is \(O(L/N)\); the fourth centered moment is \(O((L/N)^2)\) by the moment version of the same bound. Here is a direct explanation of the latter step. If \(D_i\) are the martingale differences for revealing the independent coordinates in order, \(D_i^2\le\mathbb E[V_i\mid\mathcal F_i]\) with \(V_i=\mathbb E[(F_I-F_I^{(i)})^2\mid \xi]\), by conditional Jensen and independent replacement. Duality and Doob's \(L^2\) maximal inequality show
\(\|\sum_i\mathbb E[V_i\mid\mathcal F_i]\|_2\le2\|\sum_i V_i\|_2\): test against a nonnegative \(h\) and dominate the conditional expectations of \(h\) by their maximum. The martingale fourth-moment inequality \( \mathbb E|\sum_i D_i|^4\le C\mathbb E(\sum_i D_i^2)^2\) proves the claimed estimate with (10), by Cauchy–Schwarz across the \(L\) places and the norm moment bounds. This gives tightness just as in Section 4.

For finite-dimensional convergence approximate \(f\) in \(C^2\) on \([0,(R+2K_0)^2]\) by polynomials. Such approximation follows by approximating \(f''\) uniformly and integrating twice while matching the first two constants. For a fixed polynomial \(p\) with approximation error at most \(\epsilon\), apply (10) to \(f-p\). On \(\{\|H_\ell\|\le R\}\) both derivative terms are \(O_R(\epsilon^2)\), and for this fixed \(p\) their expectations on the complement are \(o(1)\), by polynomial growth and the uniform norm tails. The variance of a centered normalized prefix for the difference is therefore \(O_R(\epsilon^2)+o(1)\), independent of the relation of \(m\) to \(N\). The Gaussian covariance computed for these polynomials converges to (1) by the same \(C^2\) approximation on the spectral interval and the \(h^{-2}\) Fourier bound. Letting \(\epsilon\to0\) proves the smooth finite-dimensional limits and completes the proof.

## Sources and checks

- [Kusalik–Mingo–Speicher, Theorem 1 and Proposition 40](https://arxiv.org/pdf/math/0503169) and [Mingo–Speicher, Theorem 3.5](https://arxiv.org/abs/math/0405191) give the single-place Gaussian Wishart formulas, not the cross-place fourth-cumulant term. [Najim–Yao](https://arxiv.org/abs/1309.3728) capture fourth-cumulant corrections in a single covariance matrix; here at each place alone that correction is \(O(1/n)\), but the cross-place contributions survive with a different normalization.
- [Loubaton–Rosuel–Vallet](https://arxiv.org/abs/2501.04371) treat frequency-smoothed periodograms of multivariate Gaussian time series under a specified dimension/sample-size regime. The present model uses unsmoothed negacyclic transforms of independent coefficient arrays, allows non-Gaussian symmetric inputs, and proves the joint prefix process with no additional relative growth restriction.
- The earlier [dyadic log fluctuation theorem](dyadic-log-fluctuations.md) uses fixed matrix shape, seeks log-determinant fluctuations and a joint hard edge, and allows regimes specific to that goal. The present result is for growing proportional matrix shapes as well as growing ring dimension, polynomial/smooth trace statistics, and an entire prefix process. It does not extend that hard-edge joint theorem to growing shape or cover the singular log test at \(y=1\).
- Run **verify-dyadic-chebyshev-process.py** for finite Fourier, tree gluing, Chebyshev and exact Parseval covariance identities. The checks are finite sanity tests; the cumulant and tightness proofs supply the limit claims.
