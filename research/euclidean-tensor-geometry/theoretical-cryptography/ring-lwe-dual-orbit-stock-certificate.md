# A dual-orbit certificate for the classical Ring-LWE Gaussian stock

The [known integer-Gaussian influence calculation](integer-gaussian-reachable-influences.md) evaluates the exact Dobrushin coefficients on a rational grid of attainable centers. A separate [single-width lifting theorem](ring-lwe-single-width-widened-stock.md) needs a sampler at **every prescribed center** at the spherical radius, not just at one favorable arithmetic grid. This note supplies a center-uniform check at the radius **already given to the classical reduction**. It uses only a trace Gram matrix and a single specified vector in the metric dual ideal. It need not estimate the shortest dual vector or the smoothing parameter.

All inputs to the resulting sampler are given forward distributions. This is a stock-generation condition, not a procedure for Ring-LWE decision, secret recovery, or decoding.

## 1. A radius already forced by the lattice

Let \(K\) be a cyclotomic field with a specified root of unity \(\xi\) of order \(m\), and let \(I\) be a full fractional ideal with a given exact basis. Use the standard Euclidean canonical embedding, counting both members of a complex pair. The rational Euclidean Gram matrix in the supplied basis is \(G\); let \(I^*\) denote the **Euclidean** dual, not the trace-dual with an unnotated change of conjugation. Give any nonzero \(v\in I^*\) and a rational upper bound
\[
  B\ \ge\ \|v\|^2\max_i G_{ii}.
\]
These are exactly checkable in rational coordinates: \(v\) pairs integrally with the basis, and its squared norm is the associated rational quadratic form. Also put
\[
 \beta=\max_i\frac{\sum_{j\ne i}|G_{ij}|}{G_{ii}},\qquad
 X=\frac{2q^2}{B}\log(m/\epsilon).
\]
Here \(q\ge2\) is merely the abstract modulus and \(0<\epsilon\le1/8\) is the given rational smoothing budget. For the smoothing parameter use the convention
\(\sum_{w\in I^*\setminus\{0\}} e^{-\pi\eta_\epsilon(I)^2\|w\|^2}\le\epsilon\).

**Stock criterion.** Suppose \(r\ge\sqrt2\,q\,\eta_\epsilon(I)\), as in the input of [Peikert–Regev–Stephens-Davidowitz (PRSD), Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), and suppose a supplied \(0<\eta\le1/2\) obeys
\[
   X\ge1,\qquad
   \beta \left(1+\frac{4X e^{-X}}{(1-e^{-X})^2(1-e^{-2X})}\right)
        \le 1-\eta .                                                    \tag{1}
\]
Then a sampler at the **same** radius \(r\), valid at every prescribed center, is classical in bounded bit time polynomial in the input length, \(P\), and \(1/\eta\), with TV error \(2^{-P}\). One can generate the whole prescribed PRSD Gaussian stock to this precision by the single-width lifting theorem. There is no need to assume a second, larger radius to obtain sampling, or to test every new ellipsoidal chart for diagonal dominance. Assume \(r^2\) is given rationally, or polynomial-bit approximable with supplied positive binary scale bounds. Widenings have the analogous polynomial-bit inputs of the lifting theorem.

This test is sufficient and computable with a strict numerical margin. A proposed right-hand margin can, for example, be certified by upper intervals leaving a factor of two slack, rather than by deciding an exact equality involving exponentials. The actual algorithm can instead directly check the row sums of the all-center secants described below, without the witness \(v\). The witness is useful for *certifying a whole range of permissible \(r\)* without solving a shortest-vector or smoothing-parameter problem. Inequality (1) does not on its own certify the opposite inequality \(r\ge\sqrt2 q\eta_\epsilon(I)\), which remains a separate input promise.

**Proof.** In the Euclidean canonical embedding, multiplication by \(\xi\) is orthogonal and preserves \(I\), hence also \(I^*\). The \(m\) distinct vectors \(\xi^jv\) have the same norm. Distinctness uses \(v\ne0\) in a field. Therefore
\[
     \eta_\epsilon(I)^2\ \ge\ 
                 \frac{\log(m/\epsilon)}{\pi\|v\|^2}.
\]
In the basis chart the precision in the \(\exp(-\pi\,\text{quadratic})\) convention is \(H=G/r^2\). Its conditional at coordinate \(i\) is a scalar lattice Gaussian with \(h=G_{ii}/r^2\) and with an affine center. The change of that center per unit at coordinate \(j\) is \(|G_{ij}|/G_{ii}\). By stochastic order, the \(W_1\) change of the scalar law equals the corresponding change of its mean. The maximum derivative of the mean, over all real centers, is
\[
 {\cal L}(h)=1+4u\sum_{k\ge1}
                \frac{e^{-(2k-1)u}}{(1-e^{-(2k-1)u})^2},
       \qquad u=\pi/h .
                                                                    \tag{2}
\]
This is the half-integer curvature formula; it follows by Poisson summation and the [Jacobi product](https://dlmf.nist.gov/20.5), or the earlier influence proof's moving-window identity. No arithmetic-grid assumption is being used. Bounding each denominator by \((1-e^{-u})^2\) and summing the geometric series gives the factor in (1) with \(X\) replaced by \(u\). Since \(u\ge X\ge1\), the numerator \(u e^{-u}\) does not increase and the two denominator factors do not decrease. Thus the maximum absolute row sum of the full matrix of all-center coefficients is at most \(1-\eta\).

The first-moment coupling proof from the integer-Gaussian note applies with all weights one. Its only extra normalization here is the common factor \(\pi\) in the exponent. This factor does not affect any rational ratios or centers; certified evaluation of the unary exponentials and the rational spectral bounds for \(H\) suffice. In particular the stationary first absolute moment has a computable bound with polynomial logarithm, by the rounded atom lower normalizer and a scalar product Gaussian tail. A polynomial number of sweeps therefore reduces the ideal total variation error to \(2^{-P-1}\). Approximating each conditional at \(P+O(\log(\#\mathrm{updates}+1))\) bits and taking a hybrid gives the requested bound. To make explicit that even unlucky finite trajectories have polynomial bit length, choose the scalar rejection/truncation implementation whose outputs lie within a deterministic radius \(D\) of their conditional centers (a radius \(O(\max(1,h^{-1/2})\sqrt{P_{\rm loc}+1})\) suffices). If the current integer state is at coordinatewise distance at most \(R\) from its specified center, every conditional center is at distance at most \(\beta R\) from the corresponding specified coordinate. Thus a box of radius \(\max(1,D/(1-\beta))\) is invariant, and its logarithmic size is polynomial. One can use rejection with a uniform integer proposal on the cut interval, whose cardinality can be exponentially large but has polynomial bit length: acceptance is \(\Omega(1/\sqrt{P_{\rm loc}+1})\) from the central \(O(h^{-1/2})\) integers for broad \(h\), and from the nearest atom after normalizing weights for narrow \(h\). Cutoff failures output the nearest atom; capped rational draws and comparisons give the stipulated local error. This proof invokes neither a partition function oracle nor a lattice nearest-point oracle.

For a directly evaluated certificate one can replace the derivative in (2) by the true all-center finite secant. For a shift \(p+\delta\) with \(\delta\in[0,1)\), it is \(p+m_h(1/2+\delta/2)-m_h(1/2-\delta/2)\) by the known moving-window lemma, and is computable to absolute accuracy without a grid. This gives a sufficient test, not a necessary condition for stock generation. An exact center-specific grid certificate is not interchangeable with this uniformly shifted one.

## 2. Precision and the exact proof interface

For a specified nonrational \(r^2\), round it *up* to a rational \(r'^2\) at working precision. The row-sum guarantee above still holds since it holds for every larger baseline. If the target width-square operator was \(S=r^2\mathrm{Id}+TT^*\), use the same factor and add \((r'^2-r^2)\mathrm{Id}\) to the **target** as well; rounding the baseline alone could otherwise put \(S\) below the lifting premise.

Here is a uniform guard for this perturbation. For the law with exponent \(-\pi(z-c)^{\mathsf T}H_t(z-c)\) on \(\mathbb Z^n\), along a differentiable interpolation of precisions, its \(\ell^1\) derivative is at most
\[
  2\pi\|H_t'\|_{\rm op}\ \mathbb E_t\|z-c\|^2.
\]
This follows by differentiating the normalized masses. If the precision eigenvalues lie in \([\ell,u]\) throughout the interpolation, the rounded-center atom lower bound and the tail beyond \(\sqrt{un/(2\ell)}\) used above also bound this **second** moment: outside the ball, integrate the shifted product Gaussian envelope \(e^{-\pi\ell\|z-c\|^2/2}\) with the quadratic factor. The logarithm of the bound is polynomial in the binary spectral bounds and \(n\), uniformly in \(c\bmod\mathbb Z^n\). The inverse-matrix identity \(A^{-1}-B^{-1}=A^{-1}(B-A)B^{-1}\) in the canonical metric, and the binary trace Gram bounds, control the corresponding change of coefficient precision. Hence polynomial guard bits make the change of law \(2^{-P-O(1)}\), including for a specified widened target. This is a comparison of two discrete laws, not TV approximation of a continuous law by a dyadic grid.

The single-width lifting theorem uses \(r\ge2\eta_{1/8}(I)\), which is implied by the stated source radius, \(q\ge2\), and \(\epsilon\le1/8\). The proof of the lifting theorem in ideal coordinates uses the rational trace Gram inner product for comparisons, Gram–Schmidt, and the acceptance coin; the auxiliary factor is computed to working precision in that chart. It does not require a rational real-embedding matrix. The one-place enlargements in PRSD Definition 6.4 are exactly of the form \(r^2\mathrm{Id}+TT^*\). Their known archimedean factors may use real approximations as in the lifting theorem. Separate runs produce independent stock draws; for \(M\) draws budget \(P+\lceil\log_2 M\rceil+O(1)\) bits per draw.

Thus one can replace the **pre-sampled Gaussian stock** on these certified inputs, not the condition on the source radius, the supplied factorization of the abstract modulus in Lemma 6.6, its decision oracle, or the quantum Lemma 6.7. This does not establish the certificate for every input ideal or basis. It gives no classical solution to ordinary search or decision Ring-LWE.

## 3. A family with a genuinely coupled trace Gram matrix

Take \(R=\mathbb Z[Y]/(Y^n+1)\) with \(n\) dyadic, \(I=(1-aY)R\), \(0<a<1\) rational. Use the declared generator-power basis, and the canonical Euclidean metric. Its Gram is
\[
  G=n[(1+a^2)\mathrm{Id}-a(U+U^{\mathsf T})],
\]
where \(U\) is the signed cyclic shift. In particular the row ratio is at most \(2a/(1+a^2)\), and \(G_{ii}=n(1+a^2)\). For an explicit Euclidean dual vector choose
\[
                    v=\frac{1-Y}{n\,\overline{1-aY}}.
\]
Indeed \(R^*=n^{-1}R\), and multiplication by \(1-aY\) has adjoint multiplication by its conjugate. At each embedding,
\[
       \left|\frac{1-Y}{1-aY}\right|^2
             =\frac{|1-Y|^2}{(1-a)^2+a|1-Y|^2}
             \le\frac{4}{(1+a)^2}.
\]
The denominator has the same magnitude when \(aY\) is conjugated. Thus take \(B=4(1+a^2)/(1+a)^2\), with \(2\le B\le4\), and \(m=2n\). At the input radius \(r\) in the original proof, the correction factor in (1) is \(1+O(\log(2n/\epsilon)/(2n/\epsilon)^2)\), uniformly for \(q\ge2\) (monotonicity reduces the estimate to \(X\ge2\log(2n/\epsilon)\)). For any fixed \(0<\gamma<1\), if \(1-a\ge n^{-\gamma}\) the gap in (1) is therefore \(\Omega((1-a)^2)\) as \(n\to\infty\). There is no extra width loss, and the runtime remains polynomial. The input can be rescaled to an integral ideal by clearing denominators; the product in \(B\) and all normalized claims are unchanged. This illustrates the criterion on a coupled fractional-ideal basis with potentially growing condition number. It is not a claim that this family was inaccessible to other stock samplers.

## 4. Relation to other classical certificates

The stock criterion above is a new sufficient bridge between the previously separate systematic-scan and stock-lifting statements, not a new proof of arithmetic-grid influences. In the wider setting of known rational Gaussian fields the arithmetic-grid criterion is provably different from the [diagonal spectral-theta sampler's certificate](ring-lwe-spectral-theta-stock-sampling.md), even allowing a diagonal chosen freely in the given basis. This is a separation of **certificates**, not of all polynomial algorithms.

For example take the earlier 3-regular Gaussian example on a bipartite graph, with diagonal \(3\) and positive edge precision \(3/4\) in the \(\exp(-\text{quadratic})\) convention. Let \(H\) denote that matrix divided by \(\pi\). The earlier exact reachable-grid computation gives \(\rho(C)<99/100\) at the zero center. The other certificate asks for \(H\preceq D=\operatorname{diag}(d_i)\) and
\[
       H^{-1}-D^{-1}
          \preceq \operatorname{diag}\big(1/[d_i({\cal L}(d_i)-1)]\big).
\]
By inversion the latter implies \(H\succeq\operatorname{diag}(d_i-d_i/{\cal L}(d_i))\). Since the half-integer variance is at least \(1/4\), \({\cal L}(d_i)\ge\pi d_i/2\) and \(H\succeq D-(2/\pi)\mathrm{Id}\). Test \(H\preceq D\) on the all-ones vector; test the last lower bound on the bipartition sign vector. Both test vectors have identical squares, but the two quadratic forms of \(H\) differ by \((9/2\pi)n>(2/\pi)n\). No such \(D\) exists in this basis. If rational precision in the \(\exp(-\pi\,\text{quadratic})\) convention is required, choose a fixed rational diagonal \(h\) sufficiently near \(3/\pi\) and edge entry \(h/4\). The arithmetic grid is unchanged and the row sums, given by the same scalar secant in every graph, vary continuously with \(h\); the two strict tests persist simultaneously for all dimensions. These narrow fixed-center graph examples do **not** establish an all-center contractive regime or a stock radius for an actual ideal. The all-center condition (1) is what feeds the PRSD interface.

There is also older general work on [coordinate Gibbs sampling of lattice Gaussians](https://arxiv.org/abs/1405.1623) and on [systematic-sweep Wasserstein contraction](https://arxiv.org/abs/1410.4329). The exact influence formula, its bit calculation, and the first graph separation from continuous phase bounds are already in the linked integer-Gaussian note. The incremental results here are the finite-root-orbit sufficient test at the original stock radius, its all-center composition and precision accounting, and the different certificate separation in the chosen basis.

The companion finite verifier checks the geometric-series bound symbolically at rational nome fixtures, the signed trace Gram and dual witness in small dyadic fields, and the two sign-vector tests. It is not a sampler; the analytic tail and precision claims follow from the proofs above.
