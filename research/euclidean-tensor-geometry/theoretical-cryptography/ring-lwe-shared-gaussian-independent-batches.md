# When one supplied Gaussian component can be shared without losing independent forward draws

The normalized Gaussian experiment in [Peikert–Regev–Stephens-Davidowitz (PRSD), Corollary 3.2](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) has one contribution from an initial Gaussian and another from added independent Gaussian noise. In a **prescribed forward benchmark**, where the base Gaussian is part of the generator and need not be returned, it can be useful to keep the exact same one-row law conditional on the base but to couple the added noises between rows. This note determines when the resulting rows can be independent unconditionally and gives a sharp spectral total-variation answer beyond that boundary as the batch grows. It does not treat a fixed unknown input or the use of a solver; it neither changes PRSD's GDP success proof nor replaces a decision oracle or its quantum outer step.

## 1. Exact resource budget

Let \(m\ge2\). Suppose that the forward experiment explicitly specifies \(X\sim N(0,I_r)\) and that row \(i\) must be
\[
        Y_i=H_i X+Z_i,\qquad Z_i\sim N(0,I_{d_i}-H_iH_i^{\mathsf T}).
\]
The positive semidefiniteness of all the displayed marginal covariances is assumed. The *entire* vector \(Z\) is independent of \(X\). Its internal coupling is free; we do not even assume joint Gaussianity. Put \(D=\sum_i d_i\) and stack the \(H_i\) into the \(D\)-by-\(r\) matrix \(H\). In particular, every output has its exact specified conditional one-row law and its standard Gaussian marginal.

**Exact criterion.** The joint law of \(Y\) can be \(N(0,I_D)\) if and only if
\[
                   \sum_i H_i^{\mathsf T}H_i\ \preceq\ I_r.                 \tag{1}
\]
In that event the unique innovation law is \(N(0,I_D-HH^{\mathsf T})\). Among linear Gaussian generators independent of \(X\), the minimum number of scalar normal inputs is \(D-\dim\ker(I_D-HH^{\mathsf T})\). This dimension assertion does not constrain nonlinear sources of randomness.

Indeed covariance necessitates \(I_D-HH^{\mathsf T}\succeq0\), equivalent to (1). For sufficiency the indicated Gaussian has the correct blocks on its diagonal. For uniqueness divide the characteristic function of \(Y\) by the nowhere-zero characteristic function of \(HX\). The rank bound is the elementary covariance rank bound on a linear image and is attained by using the positive eigenvalues of the innovation covariance. For identical maps with \(C=H_iH_i^{\mathsf T}\), the criterion is \(mC\preceq I_d\). In the isotropic case \(C=cI_d\) with \(c>0\), at most \(\lfloor1/c\rfloor\) rows can be independently generated with these exact conditional marginals from one common component. The constraint is meaningful only when this random common term is already mandated or is a separately priced resource; without that requirement, sample all the standard Gaussians directly.

When the \(H_i\) need not coincide, (1) is an exact rational PSD test in dimension \(r\), even when \(D\) is much larger. For generation, no \(D\)-by-\(D\) matrix square root is required. If \(H^{\mathsf T}H=V\operatorname{diag}(\lambda_j)V^{\mathsf T}\), set \(u_j=HV_j/\sqrt{\lambda_j}\) on the nonzero eigenvalues. For a standard \(U\in\mathbb R^D\), use
\[
       Z=U+\sum_{\lambda_j>0}(\sqrt{1-\lambda_j}-1)
                         u_j\langle u_j,U\rangle .
\]
The \(u_j\) are orthonormal, so direct squaring gives the required covariance, also at \(\lambda_j=1\). The formula costs \(O(D\,\mathrm{rank}(H))\) scalar operations after preprocessing. This is an arithmetic-count statement, not a claim about the number of bits spent by an exact real-number generator.

### Minimum number of supplied source draws in the exchangeable-cost model

Suppose the common term is not constrained to the **same value** in every row, but must always be obtained from a library of \(k\) supplied independent copies of the same \(X\), using only declared linear combinations with scalar weights and unit squared norm. Precisely, fix \(A\), put \(C=AA^{\mathsf T}\), let \(X^{(1)},\ldots,X^{(k)}\) be the supplied independent standard vectors, and prescribe
\[
        Y_i=A\sum_{a=1}^{k}w_{ia}X^{(a)}+Z_i,\qquad
        \sum_{a=1}^{k}w_{ia}^2=1.
\]
Each \(Z_i\) must still have law \(N(0,I-C)\), with the entire innovation vector independent of the entire supplied library. Omitting the library if \(C=0\), the minimum feasible \(k\) giving exact independent output is
\[
                            k_{\min}=\lceil m\|C\|_{\rm op}\rceil.        \tag{1a}
\]
Thus, in this model a mandated costly source draw need not be paid for separately in each row of a fully given simulation; only the independent auxiliary Gaussian inputs are still required. The statement does not save draws from a primitive which itself returns the entire output row and does not reveal a separately composable source.

For necessity, the common covariance is \(ww^{\mathsf T}\otimes C\), with \(\operatorname{tr}(ww^{\mathsf T})=m\) and rank at most \(k\). Its top eigenvalue is at least \(m\|C\|_{\rm op}/k\). For sufficiency at \(k\le m\), let \(V\) have \(k\) columns of the real orthonormal Fourier basis on the \(m\) row indices. Take entire sine/cosine pairs; for odd \(k\) include the constant column, and when \(m,k\) are equal and even use the whole basis (including both the constant and alternating columns). The selected squared row norms are exactly \(k/m\), because each pair contributes \(2/m\) and each singleton \(1/m\). This supplies all ranks \(0,\ldots,m\), for odd and even \(m\). Thus \(w=\sqrt{m/k}\,V\) has rows of norm one and \(\|ww^{\mathsf T}\|_{\rm op}=m/k\). Apply (1). In an already supplied diagonal chart of \(C\), its innovation square root acts independently on each output column: scale the selected row Fourier modes by \(\sqrt{1-(m/k)c_j}\) and leave the other modes unchanged. Both the source mixing and innovation step require \(O(md\log(m+1))\) scalar arithmetic in that chart by one-dimensional FFTs (padding a cyclic transform via chirp convolution works for general \(m\)). This is an arithmetic count for Gaussian linear operations with given source contributions \(AX^{(a)}\); it does not charge for generating those \(k\) contributions or assume any computational substitution for PRSD's input.

## 2. Optimal asymptotic error for equal covariance contributions

Now all rows have the same fixed map \(H_i=A\), the same dimension \(d\), and \(C=AA^{\mathsf T}\). Let \(c_1,\ldots,c_d\in[0,1]\) be the eigenvalues of \(C\). Write
\[
                \delta_j=(mc_j-1)_+,\qquad
                B=\operatorname{diag}(1+\delta_1,\ldots,1+\delta_d),
                \qquad T=\operatorname{TV}(N(0,B),N(0,I_d)).
\]
Let \(L_{m,C}\) denote the infimum TV of the joint \(Y\) from the independent target \(N(0,I_{md})\), over all allowed couplings of the innovations. For every \(m,d\),
\[
  T\ \le L_{m,C}\ \le
  T+\sqrt{\frac{m-1}{4}\sum_{j=1}^{d}
            \left[-x_j-\log(1-x_j)\right]},\quad
                  x_j=\frac{\delta_j}{m-1}.                               \tag{2}
\]
The upper bound is truncated at one, with its second term interpreted as infinite if some \(x_j=1\). If some \(c_j=1\), \(L_{m,C}=1\), because that coordinate is identical in all rows almost surely. If \(\max c_j<1\) and some \(\delta_j>0\), the lower bound in (2) is **strict at every finite batch size**, even over non-Gaussian couplings. Nevertheless (2) gives the asymptotically exact lower profile whenever \(m\to\infty\) and \(\sum_j\delta_j^2\) is bounded.

**Lower bound.** If no directions are expansive, \(T=0\) and (1) applies. Otherwise transform the coordinates by an orthogonal diagonalizer of \(C\). Project all rows onto just the coordinates with \(mc_j>1\), and then onto the normalized row mean \(m^{-1/2}\sum_iY_i\). Its law is that of \(G+W\), where \(G\) is centered Gaussian with respective variances \(mc_j=1+\delta_j>1\) and \(W=m^{-1/2}\sum_i Z_i\) on these coordinates is independent of \(G\). Let \(P\) be the standard Gaussian law and \(Q\) the law of \(G\) on these coordinates. Their optimal event of excess under \(P\) is the nonempty bounded open ellipsoid
\[
        E=\left\{z:\ \sum_{j:\delta_j>0}
                \frac{\delta_j}{1+\delta_j}z_j^2
                     <\sum_{j:\delta_j>0}\log(1+\delta_j)\right\}.           \tag{3}
\]
The mass of \(E\) under \(G+w\) is maximized strictly at \(w=0\). In this diagonal setting a proof uses only one-dimensional normal densities: with other coordinates fixed, each positive-length slice is an interval centered at zero. Its normal probability strictly decreases with the absolute shift in that coordinate. Removing shifts one coordinate at a time increases probability, strictly if there was a nonzero shift, since other coordinates have positive densities on the open projections of these slices. Integrate over \(W\). The gap on \(E\) is at least \(P(E)-Q(E)=T\); nonexpansive coordinates contribute identical factors in the two Gaussians defining \(T\).

**Upper bound.** In each spectral coordinate choose a Gaussian innovation in an orthogonal row chart with first vector \(\mathbf1/\sqrt m\). Give the first coordinate variance \((1-mc_j)_+\), and each of its \(m-1\) orthogonal contrasts variance \(1-x_j\); choose all these inputs independently of one another and of \(X\). The variance of each original row innovation in this spectral coordinate is
\[
        \frac{(1-mc_j)_+}{m}+\frac{m-1}{m}(1-x_j)=1-c_j,                  \tag{4}
\]
so all required conditional marginals are exact. The output first coordinates have covariance \(B\); its contrasts are independent of them and of each other, with variance \(1-x_j\). Tensor TV, the triangle inequality and the Gaussian relative entropy formula give (2), since the contrast relative entropy against independent unit variance is \(\tfrac12(m-1)\sum_j(-x_j-\log(1-x_j))\), and Pinsker divides this by two before taking a square root. Also \(-x-\log(1-x)\le x^2/(2(1-x))\) on \([0,1)\). For diagonal \(C\) this construction takes \(O(md)\) scalar operations and at most \(md\) fresh scalar normals. One can use a single initial row-space Householder transform that sends the first coordinate vector to \(\mathbf1/\sqrt m\); its application is one inner product and one vector update, not a dense factorization. It uses exactly \(md-|\{j:mc_j\ge1\}|\) fresh Gaussian scalars when all contrasts have positive variance. The claim is about supplied Gaussian components, not about total randomness saving if every component is generated from scratch.

**Why equality in the lower bound is impossible above the boundary.** The set of innovation couplings with the specified marginals is tight and weakly closed, hence weakly compact. Convolution with the fixed law of \(HX\) is weakly continuous, and TV against a fixed law is weakly lower semicontinuous by its bounded continuous test-function formulation. Thus the infimum is attained. If equality held, (3) and its strict translation property would force \(W=0\) almost surely. Restrict to the expansive spectral coordinates throughout; in the orthogonal row chart the first block then has law \(Q\) and is independent of all contrasts. Denote the contrast law by \(U\), and the target contrast law by \(V\), which is standard Gaussian. Equality in TV of \(Q\otimes U\) versus \(P\otimes V\) and of \(Q\) versus \(P\) implies \(U=V\): write their contrast densities relative to \(U+V\), say \(u,v\), and let \(r=dQ/dP\). Equality in the absolute-integral inequality says \(r(z)u-v\) has the sign of \(r(z)-1\), for \(P\)-almost every \(z\) and \((U+V)\)-almost every contrast. The positive-measure ranges \(r(z)\to1\) from both sides force \(u=v\) by Fubini. There is indeed such a range on each side of one by the explicit ellipsoid (3). But with a zero innovation row mean and standard contrast law, the marginal innovation variance in each expansive original coordinate would be \((m-1)/m\). The required value is \(1-c_j<(m-1)/m\), a contradiction.

## 3. Windows for arbitrarily heterogeneous dimensions

The following statements let \(m,d,C\) vary and require no relation between \(m\) and \(d\) beyond the stated limits.

* If \(m\to\infty\), \(\max_j\delta_j\to0\) and \(\sum_j\delta_j^2\to s^2<\infty\), then
  \[
       L_{m,C}\longrightarrow 2\Phi\!\left(\frac{s}{2\sqrt2}\right)-1.       \tag{5}
  \]
* If \(\sum_j\min(1,\delta_j^2)\to\infty\), or if \(\max_j\delta_j\to\infty\), then \(L_{m,C}\to1\).
* In the scalar-isotropic family \(C=cI_d\), with \(m,d\to\infty\), the nontrivial window is precisely \(\sqrt d\,(mc-1)_+=O(1)\). When this expression tends to \(s\), (5) applies. Thus exact one-row marginals do not imply approximate independent batches even for vanishing per-row shared variance \(c\).

For (5), let \(N_j\) be independent standard normals. Under the reference \(N(0,I_d)\) the log density ratio of \(N(0,B)\) is
\[
           \mathcal L=\tfrac12\sum_j
                    [-\log(1+\delta_j)
                       +\tfrac{\delta_j}{1+\delta_j}N_j^2].
\]
Its mean tends to \(-s^2/4\) and its variance to \(s^2/2\) by uniform Taylor expansions. For \(s>0\), the Lyapunov ratio tends to zero because the sum of third absolute moments of the centered summands is at most a universal constant times \((\max\delta_j)\sum_j\delta_j^2\). Hence the limit is \(N(-s^2/4,s^2/2)\). For \(s=0\), use the mean and variance to get convergence in probability to zero. The bounded continuous function \((1-e^z)_+\) integrates under the reference law to \(T\); integration against the limit gives the right side of (5). Equation (2) removes the contrast error. For the large-error regimes, the Hellinger affinity is the product of \([2\sqrt{1+\delta_j}/(2+\delta_j)]^{1/2}\); each factor is at most \(e^{-b\min(1,\delta_j^2)}\) for a universal \(b>0\), and it tends to zero as \(\delta_j\to\infty\). The overlap is bounded by the affinity, proving the claims.

The comparison is on the **whole unwrapped supplied batch**, with the common component averaged out. Any common prescribed measurable processing of that batch, such as a torus quotient or addition of independent known mean terms, inherits the upper error bound by data processing. The lower bound need not survive such a quotient. If the base value is fixed instead, the innovation contrast coupling generally leaves strong dependence; even in the exact case the conditional output has covariance \(I-HH^{\mathsf T}\), not the unconditional \(I\). If a prescribed external score is evaluated independently row by row, it can be used without error propagation in the exact case and with at most (2) total error in the approximate case; the number of evaluations is not reduced. This does not establish a stronger unknown-offset reduction, any recovery algorithm, or a general complexity result for Ring-LWE.

The use of negatively correlated Gaussian contrasts is ordinary antithetic sampling; for example [Wu, Goodman, and Ermon, §3](https://proceedings.mlr.press/v89/wu19c.html) impose a fixed batch mean and variance for a different variance-reduction goal. The results here concern an exact conditional one-row law with an independently supplied random common component, the optimum over *all* innovation couplings, and the near-independent **joint TV** window, rather than just a smaller variance of a batch statistic. The source comparison above draws only on PRSD's two-component Gaussian law. The accompanying elementary exact checker exercises the covariance identities and finite fixtures, not the general proof.
