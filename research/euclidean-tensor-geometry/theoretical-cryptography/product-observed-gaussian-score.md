# Which weak Gaussian differences survive independent block observations?

An observation applied separately to blocks can remove most of a covariance perturbation, but entrywise moment comparisons alone do not determine the loss. For small operator-norm perturbations with bounded total quadratic size, the entire observed likelihood has a dimension-uniform \(L^2\) approximation. Its geometry is calculated from only two conditional Gaussian moments per block. This applies to arbitrary fixed or varying observation kernels, including scalar wrapping, signs, absolute values, randomized erasure, and arbitrary maps within bounded blocks.

This article compares completely specified forward laws and transformations. It is not an inference procedure, a cryptographic assumption, or a statement about a deployment.

## 1. Model and theorem

Partition a real Euclidean space into blocks of dimension at most a fixed \(b\). Under \(Q\), let the input \(X_i\) at each block be independent \(N(0,I)\). The output \(Y_i\) is drawn from a supplied Markov kernel of \(X_i\), independently across blocks given \(X\). Outputs can have arbitrary standard Borel spaces and the kernels can vary with the dimension. Denote the output reference by \(Q_Y\).

A supplied alternative is indexed by \(\theta=(u,A)\), with input \(N(u,I+A)\), real symmetric \(A\), and the same output kernels. Write \(L_\theta(Y)\) for its output density relative to \(Q_Y\). Assume
\[
   \|u\|_2+\|A\|_{\mathrm F}\le M,\qquad
   \|A\|_{\mathrm{op}}+\max_i\|u_i\|_2\le\epsilon.
\]
Here \(M,b\) are fixed and \(\epsilon\to0\); in particular all the covariance matrices are positive definite eventually. Every conditional moment below is under \(Q\). Define
\[
 m_i=\mathbb E[X_i\mid Y_i],\quad
 H_i=\mathbb E[X_iX_i^{\mathsf T}-I\mid Y_i],\quad
 \Gamma_i=\mathbb E[m_i m_i^{\mathsf T}],
\]
\[
 D_i(\theta)=u_i^{\mathsf T}m_i+\tfrac12\langle A_{ii},H_i\rangle_{\mathrm F},
 \qquad
 S_\theta=\sum_iD_i(\theta)+\sum_{i<j}m_i^{\mathsf T}A_{ij}m_j .
\]
A block of all erased coordinates is allowed; its two moments are zero. Put
\[
 \begin{split}
 K(\theta,\theta')&=\mathbb E[S_\theta S_{\theta'}]\\
 &=\sum_i\mathbb E[D_i(\theta)D_i(\theta')]
       +\sum_{i<j}\operatorname{tr}
            (\Gamma_i A_{ij}\Gamma_j A'_{ij}{}^{\mathsf T}),
              \qquad \theta'=(u',A').                             \tag{1}
 \end{split}
\]
The equality uses centeredness and independence of the observed blocks. Two disjoint edges, or two edges sharing only one endpoint, have zero cross expectation. A block-linear term has zero cross expectation with a two-block term.

**Theorem.** Uniformly in the dimension, block kernels, and supplied directions obeying the two norm bounds,
\[
 \begin{aligned}
 \left\|L_\theta-\exp\{S_\theta-\tfrac12K(\theta,\theta)\}\right\|_{L^2(Q_Y)}
                         &\le C_{M,b}\sqrt{\epsilon},\\
 \mathbb E_{Q_Y} L_\theta L_{\theta'} &= \exp K(\theta,\theta')+O_{M,b}(\epsilon).
 \end{aligned}                                                     \tag{2}
\]
For any fixed number of these directions whose Gram matrix \(K\) converges, the vector of observed scores converges to the centered Gaussian with that covariance, and the likelihood vector to its coordinatewise normalized exponentials. In particular
\[
 d_{\mathrm{TV}}(P_{\theta,Y},P_{\theta',Y})=
    2\Phi\!\left(\frac{\sqrt{K(\theta-\theta',\theta-\theta')}}{2}\right)-1
              +o(1).                                             \tag{3}
\]
This includes directions with vanishing observed norm. Formula (3) does not require the Gram matrix to converge; the error tends to zero along every such array.

An immediate mixture corollary is uniform over **any** specified probability measure \(\pi\) on admissible directions in each dimension. The mixed output density is within \(C_{M,b}\sqrt{\epsilon}\) in \(L^2(Q_Y)\) of the \(\pi\)-average of the exponentials in (2), and its \(\chi^2\) divergence from \(Q_Y\) is
\[
        \iint \exp K(\theta,\theta')\,d\pi(\theta)d\pi(\theta')
                                     -1+O_{M,b}(\epsilon).         \tag{4}
\]
There is no claim that computing this integral is efficient for general descriptions, or that a growing collection of score coordinates is jointly approximated in a high-dimensional metric.

## 2. An exponential replacement lemma for block scores

We use a quantitative elementary normal approximation suited to exponential moments. Let \((U_i,V_i)\) be independent centered real vector blocks of uniformly bounded dimension. Within each block the two vectors may be dependent. Assume \(U_i\) are uniformly sub-Gaussian in every linear direction and \(V_i\) uniformly sub-exponential in every linear direction. Equivalently, there are fixed \(C,t_0>0\) with
\(\mathbb E e^{a^{\mathsf T}U_i}\le e^{C\|a\|^2}\) for all \(a\), and
\(\mathbb E e^{a^{\mathsf T}V_i}\le e^{C\|a\|^2}\) for \(\|a\|\le t_0\).
Let \(F=\sum_{i<j}U_i^{\mathsf T}M_{ij}U_j+\sum_i d_i^{\mathsf T}V_i\), where \(M\) is the symmetric block matrix with zero diagonal blocks. Suppose
\(\|M\|_{\mathrm F}^2+\sum_i\|d_i\|^2\) is bounded, and
\(\|M\|_{\mathrm{op}}+\max_i\|d_i\|\le\epsilon\). For any fixed real \(t\), one has
\[
                    \mathbb E e^{tF}
                         = e^{t^2\operatorname{Var}(F)/2}+O_t(\epsilon).
                                                                    \tag{5}
\]
Constants also depend on the fixed sizes and tail/Frobenius bounds.

First the exponentials of both the full expression and any subcollection of its blocks have bounded expectations for fixed \(t\), including in any array where some blocks have been replaced by centered Gaussian blocks with the same covariance. The single-site sum has that bound by multiplying its small-argument moment bounds. For the quadratic part \(F_2\), take an independent random split, assigning each \(i\) to a set \(I\) with probability \(1/2\). The directed cross sum over \(i\in I,j\notin I\) has conditional mean \(F_2/2\) given the \(U\)'s. By convexity of the exponential it suffices to bound
\(\mathbb E\exp(2t U_I^{\mathsf T} M_{I,I^c}U_{I^c})\).
Conditioning on \(U_{I^c}\) bounds this by
\(\mathbb E\exp(C_t\|M_{I,I^c}U_{I^c}\|^2)\).
Linearize the squared norm with an independent standard Gaussian \(g\):
\(e^{C_t\|v\|^2}=\mathbb E_g e^{\sqrt{2C_t} g^{\mathsf T}v}\).
Applying the linear sub-Gaussian bound again gives an upper bound
\(\mathbb E_g\exp(C'_t\|M_{I,I^c}^{\mathsf T}g\|^2)=O_t(1)\).
The last equality follows from the determinant product since the squared singular values have bounded sum and maximum \(O(\epsilon^2)\). Cauchy–Schwarz combines the quadratic and single-site estimates. This is the independent-block form of the classical decoupling proof for quadratic forms.

Now replace one block at a time by its matching covariance Gaussian. Remove the terms involving block \(i\); the residual \(F_0\) is independent of that block. The removed part, conditionally on the other blocks, is
\(W_i=a_i^{\mathsf T}U_i+d_i^{\mathsf T}V_i\) where \(a_i=\sum_{j\ne i}M_{ij}U_j\). Matching the first two moments cancels the constant, linear, and quadratic terms in the Taylor expansion of \(e^{tW_i}\). The expectation of the absolute remainder is bounded conditionally by
\[
            C_t(\|a_i\|+\|d_i\|)^3\,e^{C_t\|a_i\|^2}.
\]
Indeed the scalar remainder is bounded by \(C_t |W_i|^3 e^{|t W_i|}\); Cauchy–Schwarz, the sixth moment bound, and the linear sub-Gaussian and small-argument sub-exponential bounds give the displayed estimate, without requiring \(U_i,V_i\) independent. This applies also to the Gaussian replacements. Each \(a_i\) is sub-Gaussian in fixed dimension at scale
\(\tau_i=(\sum_{j\ne i}\|M_{ij}\|_{\mathrm F}^2)^{1/2}\).
Hence \(\tau_i=O(\epsilon)\), and the \(L^2\) norm of the displayed remainder is at most \(C_t(\tau_i+\|d_i\|)^3\): use the fixed-dimensional sub-Gaussian moment and squared-norm exponential bounds at this small scale. Cauchy–Schwarz with \(e^{tF_0}\) makes this also a bound on the effect on the full exponential moment. The sum over \(i\) is \(O(\epsilon)\), since the sum of \(\tau_i^2+\|d_i\|^2\) is bounded.

For the resulting Gaussian array, after factoring the block covariances, \(F=g^{\mathsf T}B g+h^{\mathsf T}g\) for standard Gaussian \(g\), with \(\operatorname{tr}B=0\), \(\|B\|_{\mathrm{op}}=O(\epsilon)\), and bounded \(\|B\|_{\mathrm F},\|h\|_2\). The determinant identity
\[
 \mathbb E e^{tF}=\det(I-2tB)^{-1/2}
                   \exp\big(\tfrac12 t^2 h^{\mathsf T}(I-2tB)^{-1}h\big)
\]
has log equal to \(t^2(2\|B\|_{\mathrm F}^2+\|h\|_2^2)/2+O_t(\epsilon)\).
The variance matches the original: at most the same unordered edge, or same block-linear term, survives when forming second moments. Thus (5) follows. In particular any fixed number of such sums converges jointly to its Gaussian covariance limit whenever linear combinations also have the stated small norms.

## 3. Projecting the full Gaussian likelihood in \(L^2\)

Write \(\ell_\theta(X)\) for the full input density relative to the standard Gaussian. Its first score and variance are
\[
 T_\theta=u^{\mathsf T}X+\tfrac12(X^{\mathsf T}AX-\operatorname{tr}A),
 \qquad \sigma_\theta^2=\|u\|^2+\tfrac12\|A\|_{\mathrm F}^2 .
\]
Under a product kernel the conditional expectation of \(T_\theta\) given \(Y\) is exactly \(S_\theta\). We must project the **likelihood**, not just this first score. Direct Gaussian evaluation gives a uniform estimate
\[
   \left\| \ell_\theta-e^{T_\theta-\sigma_\theta^2/2}\right\|_{L^2(Q)}
                                      =O_{M}(\epsilon).           \tag{6}
\]
Here are details of the remainder. The quadratic matrix of the full log density is \(A(I+A)^{-1}\) in place of \(A\); their difference has Frobenius norm \(O_M(\epsilon)\). Its centered quadratic form is \(O_M(\epsilon)\) in \(L^4\), by the Gaussian quadratic fourth-moment formula. The analogous linear coefficient difference is \(((I+A)^{-1}-I)u=O_M(\epsilon)\) in Euclidean norm. The non-random remainder after subtracting \(-\sigma_\theta^2/2\) is \(O_M(\epsilon)\): the covariance series uses
\(x/(1+x)-\log(1+x)+x^2/2=O(|x|^3)\) summed over the eigenvalues, and the mean term uses \(\|(I+A)^{-1}-I\|_{\mathrm{op}}=O(\epsilon)\). Both full and approximating exponentials are uniformly bounded in \(L^4\) by the same Gaussian determinant formula (the expansion of the centered quadratic removes its trace term). Use \(|e^v-e^w|\le |v-w|(e^v+e^w)\) and Hölder to obtain (6).

Take a conditional replica \(X'\), independent of \(X\) given \(Y\) with the same base conditional law. Since the base joint law is a product of block experiments, \((X_i,X'_i,Y_i)\) are independent across \(i\). The marginal replica input is again standard Gaussian. All off-block linear coordinates of the vectors \((X_i,X'_i,m_i)\) are uniformly jointly sub-Gaussian: conditional Jensen gives the bound for \(m_i\) and Hölder combines a bounded number of coordinates. The single-block coordinates in \(X_iX_i^{\mathsf T}-I,\ X'_iX'_i{}^{\mathsf T}-I,\ H_i\), as well as the linear terms, are uniformly sub-exponential in bounded dimension, by the Gaussian bounds and conditional Jensen. These are exactly the independent blocks allowed in (5); \(T_\theta,T_{\theta'}(X'),S_{\theta'}\), and their fixed linear combinations have off-block operator norms \(O_b(\epsilon)\) and uniformly bounded Frobenius norms. Removing the block diagonal from \(A\) costs at most another \(\|A\|_{\mathrm{op}}\) in operator norm, and the coefficient of every single-block term is \(O_b(\epsilon)\).

In particular
\[
  \mathbb E[T_\theta(X)T_{\theta'}(X')]
   =\mathbb E[T_\theta(X)S_{\theta'}(Y)]
   =K(\theta,\theta').
\]
The first follows from conditional independence and the second from conditional expectation. Projection of the two full likelihoods gives
\(\mathbb E_{Q_Y}L_\theta L_{\theta'}=\mathbb E[\ell_\theta(X)\ell_{\theta'}(X')]\).
Replacing each by (6) costs \(O_{M,b}(\epsilon)\) by Cauchy–Schwarz and the marginal Gaussian \(L^2\) bounds. Then (5) for \(T_\theta(X)+T_{\theta'}(X')\) yields \(\exp K(\theta,\theta')+O_{M,b}(\epsilon)\), because the two full variances cancel the two exponential normalizations. This proves the pair identity in (2).

Set \(E_\theta=\exp(S_\theta-K(\theta,\theta)/2)\). The same argument, now using \(T_\theta(X)+S_\theta(Y)\) and then \(2S_\theta(Y)\), gives
\(\mathbb E L_\theta E_\theta=\mathbb E E_\theta^2+O_{M,b}(\epsilon)
 =e^{K(\theta,\theta)}+O_{M,b}(\epsilon)\).
Together with the pair identity this proves the squared \(L^2\) error \(O_{M,b}(\epsilon)\) in (2). It is a relative-likelihood statement, not merely a quadratic Taylor approximation in an observable.

Finally apply (5) to linear combinations of the \(S\)'s for the stated joint Gaussian convergence. The likelihoods are uniformly \(L^2\)-bounded by (2), so first absolute moments of their differences converge. Represent a limiting Gram matrix by vectors \(v_\theta\) in finite Euclidean space; the Gaussian normalized score exponentials are the densities, against standard Gaussian, of Gaussians with means \(v_\theta\) and identity covariance. Their TV is \(2\Phi(\|v_\theta-v_{\theta'}\|/2)-1\), by integrating over the likelihood comparison half-space. Compactness of the bounded Gram matrices and subsequences removes any assumption of convergence for (3). For mixtures the likelihood is the average of the supplied likelihoods; integrate the uniform \(L^2\) error by Minkowski and the uniform pair estimate by Fubini. This proves (4).

## 4. Examples on scalar blocks

A scalar block has the first retention \(p_i=\mathbb E m_i^2\in[0,1]\) and the second retention \(q_i=\mathbb E H_i^2\in[0,2]\), and there can be a mixed term \(\mathbb E[m_iH_i]\) for asymmetric channels. In covariance-only comparisons the formulas are especially simple: an off-diagonal coefficient \(A_{ij}\) contributes \(A_{ij}^2p_i p_j\) and a variance coefficient \(A_{ii}\) contributes \(A_{ii}^2 q_i/4\).

- If only \(\operatorname{sgn}X_i\) is retained, then \(p_i=2/\pi\) and \(q_i=0\). Thus a zero-diagonal covariance perturbation with a common sign channel has observed score variance \((2/\pi)^2\) times the full one. If instead \(|X_i|\) is retained, \(p_i=0,q_i=2\); in the bounded-Frobenius window the entire output TV for zero-diagonal perturbations tends to zero, even though the output still detects the local variance directions. This last conclusion is not asserted on larger perturbation scales.
- For wrapping a real standard Gaussian modulo a fixed period \(\ell>0\), let \(p(y)=\sum_{j\in\mathbb Z}\phi(y+j\ell)\) be the density in Lebesgue measure on a period. The two supplied moments are \(m=-p'/p\) and \(H=p''/p\), since \(\phi'=-x\phi\) and \(\phi''=(x^2-1)\phi\). The mixed term is zero by symmetry. The two retentions are \(\int_0^\ell (p')^2/p\) and \(\int_0^\ell(p'')^2/p\). As \(\ell\downarrow0\), put \(a=e^{-2\pi^2/\ell^2}\); the leading values are respectively \(2(2\pi/\ell)^2 a^2(1+O(a))\) and \(2(2\pi/\ell)^4 a^2(1+O(a))\), by the first harmonics of the periodized Gaussian and orthogonality. As \(\ell\to\infty\), retaining the nearest representative approximates \(X\) and \(X^2-1\) in their respective \(L^2\) norms by Gaussian tail bounds, so these retentions tend to \(1\) and \(2\).

## 5. A genuinely different scale when the first score is erased

The assumption of bounded full Frobenius norm cannot be dropped just because the effective norm is small. A simple exactly checkable boundary is supplied by \(m\) independent bivariate standard normal pairs with common correlation \(r_m\to0\), observed only through their two coordinate magnitudes. The reference pairs are independent with correlation zero. The score in Section 1 for this correlation has observed norm zero at every dimension. Nevertheless, if \(\sqrt m\,r_m^2\to\lambda\in[0,\infty)\), the TV of their entire magnitude laws tends to
\[
                              2\Phi(\lambda/2)-1.                 \tag{7}
\]
If \(\sqrt m\,r_m^2\to\infty\), the TV tends to one.

For the proof, lift one magnitude output to standard real coordinates with independent fair signs; this does not change comparisons, because the lifted density relative to independent standards is even in each coordinate. It is the average of the likelihoods for correlations \(r,-r\). The [Mehler expansion](https://dlmf.nist.gov/18.18.E28), in probabilists' Hermite polynomials \(\operatorname{He}_j\), gives the one-pair likelihood as
\[
  L_r=1+r^2 h+R,\qquad h=\tfrac12(X^2-1)(Y^2-1).
\]
After averaging, only even Hermite degrees remain. Orthogonality gives \(\mathbb E h=0,\ \mathbb E h^2=1,\ \mathbb E R=0,\ \|R\|_2^2=r^8/(1-r^4)\), and \(\mathbb E L_r^2=1/(1-r^4)\). In the finite window the sum of the \(m\) independent remainders is \(o_{\mathbb P}(1)\) under the reference; so is the sum of their squared values, by \(m\,O(r^8)=o(1)\). Also the maximum of \(|r^2 h|\) tends to zero by its finite third moment and \(m r^6=o(1)\). Thus Taylor expansion of the product log likelihood gives
\[
       \log\prod_{i=1}^m L_r^{(i)}
          =r^2\sum_{i=1}^m h_i-\tfrac12 r^4\sum_{i=1}^m h_i^2+o_{\mathbb P}(1)
          \ \Longrightarrow\ N(-\lambda^2/2,\lambda^2).
\]
The discarded cubic part is bounded by a constant times the maximum perturbation times the squared sum, on the event the former is small. The product likelihoods are bounded in \(L^2\) by the exact one-pair formula. This proves (7). In the diverging window, retain only \(\lfloor c/r_m^4\rfloor\) pairs for any fixed \(c>0\), apply the finite-window result with \(\lambda=\sqrt c\), and then let \(c\to\infty\), using data processing for the lower bound on TV. Thus the fourth-power scale here comes from an explicit next Hermite moment, not from a first-score formula with a larger radius.

## Attribution and reproducibility

- [Barnes–Han–Özgür, Lemma 1](https://arxiv.org/pdf/1902.02890v2) records the conditional-score Fisher information identity for quantization. That identity is not enough by itself to replace the exponential of the full likelihood by an exponential of the observed score. Here the \(L^2\) result uses two conditional replicas and bounded-block exponential replacement, and applies to dense prescribed weak coupling.
- [Rudelson–Vershynin](https://arxiv.org/abs/1306.2872) use split decoupling for sub-Gaussian quadratic forms. Section 2 uses this standard method for the uniform exponential bound and then replaces entire blocks, permitting correlation between their linear and quadratic coordinates.
- [Han–Jiang–Shen](https://arxiv.org/abs/2101.11086) consider high-dimensional Gaussian contiguity without this product-output likelihood projection. The earlier [covariance mixture study](gaussian-covariance-mixture-window.md) concerns supplied unwrapped profiles whose relevant radii can grow with the mixture size. Formula (4) here is only uniform at bounded Frobenius size and includes arbitrary independent block observations.
- Run **verify-product-observed-gaussian-score.py** for generated normal determinant, projected-moment, and wrapped scalar checks. These fixtures do not use any external data or an unknown system.
