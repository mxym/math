# The exact product-approximation profile of weak quadratic interactions

An interaction with vanishing operator norm can leave order-one dependence when its Frobenius norm does not vanish. We give the exact total-variation error of approximating such a known law by **any** product law, without assuming the approximating factors are smooth, close to the reference, or have moments. The same formula applies to continuous, discrete, or mixed subgaussian reference blocks. A separate Gaussian calculation extends the result when the Frobenius norm diverges.

The problem is the approximation of a fully specified forward distribution. Nothing is inferred from unknown observations, keys, or scheme data.

## 1. Statement

For each dimension, let \(R=\bigotimes_i R_i\) be a product of centered laws on real coordinate blocks \(X_i\in\mathbb R^{d_i}\), with \(\sup d_i<\infty\), and with a fixed subgaussian bound
\(\mathbb E_{R_i}e^{u\cdot X_i}\le e^{K^2\|u\|^2/2}\).
Let \(\Sigma=\operatorname{diag}(\operatorname{Cov}_{R_i}X_i)\), in block notation. Let \(E=E^{\mathsf T}\) have zero diagonal blocks and satisfy, along the sequence,
\[
               \|E\|_{\rm op}\to0,\qquad \|E\|_{\rm F}=O(1).
\]
From the known reference define
\[
   S(x)=-\tfrac12 x^{\mathsf T}Ex,\qquad
   Z=\mathbb E_R e^S,\qquad dP=e^S dR/Z,\qquad
   v=\tfrac12\|\Sigma^{1/2}E\Sigma^{1/2}\|_{\rm F}^2 .                 \tag{1}
\]
These constants may depend on the dimension. Then
\[
       \inf_{Q\text{ product over the same blocks}} d_{\rm TV}(P,Q)
          =2\Phi(\sqrt v/2)-1+o(1).                                   \tag{2}
\]
The reference product \(R\) is asymptotically optimal in this fixed-error window. All product laws \(Q\) on the same real coordinate space are allowed, including singular ones. No mesh or density assumption on an \(R_i\) is needed.

For the Gaussian specialization \(R=N(0,I)\), \(P=N(0,(I+E)^{-1})\), the requirement \(\|E\|_{\rm F}=O(1)\) can be removed; (2) still holds with \(v=\|E\|_{\rm F}^2/2\), with error tending to one if \(v\to\infty\). An arbitrary positive definite diagonal-block normalization of a Gaussian precision can be reduced to this formulation by invertible changes within each block.

## 2. The reference quadratic score

For each fixed real \(u\), \(\mathbb E_R e^{uS}=O_{K,u}(1)\) uniformly (the constant also uses the stated Frobenius bound). To verify this without a distributional density assumption, independently split the blocks into two sets \(J,J^c\) with fair signs. The quadratic form \(x^{\mathsf T}Ex\) is the conditional expectation of \(4x_J^{\mathsf T}E_{J,J^c}x_{J^c}\) over the split. For fixed \(M=E_{J,J^c}\), use Jensen, the subgaussian bound on the second side, a standard Gaussian auxiliary \(g\), and then the subgaussian bound on the first side:
\[
 \mathbb E e^{4u X_J^{\mathsf T} M X_{J^c}}
 \le \mathbb E e^{8K^2u^2\|M^{\mathsf T}X_J\|^2}
 = \mathbb E e^{4Ku X_J^{\mathsf T}Mg}
 \le \mathbb E e^{8K^4u^2\|Mg\|^2}.
\]
The last determinant moment is bounded by \(\exp(C_{K,u}\|M\|_{\rm F}^2)\) once \(\|E\|_{\rm op}\) is sufficiently small. This also proves eventual normalizability and bounded second moment of \(dP/dR\), since \(Z\ge e^{\mathbb E_RS}=1\).

Along any subsequence with \(v\to v_0\), \(S\) converges under \(R\) to \(N(0,v_0)\). One proof is to replace the independent blocks one at a time by centered Gaussian blocks of the same covariance. For a fixed characteristic-function argument, \(S\) is affine in the block being replaced, and matching means and covariances cancels the first two Taylor terms. The third-order remainder is bounded by \(C\|E_{i,*}\|_{\rm F}^3\) by the uniform subgaussian moments of the block and of the linear coefficient in the other blocks. Their sum is at most \(C(\sup_i\|E_{i,*}\|_{\rm F})\|E\|_{\rm F}^2=o(1)\), since block sizes are bounded and the operator norm tends to zero. In the Gaussian replacement the diagonalized score is a centered weighted sum of independent squares: the trace of \(\Sigma^{1/2}E\Sigma^{1/2}\) is zero, its operator norm tends to zero, and half its squared Frobenius norm tends to \(v_0\). The characteristic-function expansion or the Lindeberg theorem gives the assertion. The same argument allows degenerate variances.

By the exponential moment bound \(Z\to e^{v_0/2}\). The law of \(S\) under \(P\) tends to \(N(v_0,v_0)\) by exponential tilting and uniform integrability. For \(v_0>0\) the likelihood-ratio test between \(P,R\) is \(S>\log Z\), whose two limiting tail probabilities differ by \(2\Phi(\sqrt{v_0}/2)-1\). If \(v_0=0\), \(e^S/Z\to1\) in \(L^1(R)\) by the same moment bound, so the distance tends to zero. This proves the upper bound of (2).

## 3. Locating the overlap of an arbitrary product approximant

For probability laws \(U,V\) write \(A(U,V)=\int\sqrt{dU\,dV}\) for their Hellinger affinity, and \(h(U,V)^2=2(1-A(U,V))\). If a sequence of product approximants \(Q\) has TV from \(P\) tending to one, the desired lower bound is immediate. On any subsequence bounded away from one, say \(d_{\rm TV}(P,Q)\le1-\delta\), we obtain a quantitative restriction on the sum of its marginal Hellinger deficits, not any separate restriction on its moments.

In fact \(A(P,Q)\ge1-d_{\rm TV}(P,Q)\ge\delta\). For \(L_P=dP/dR\) and \(u=\sqrt{dQ_{\rm ac}/dR}\) relative to \(R\), Hölder and interpolation give
\[
  A(P,Q)=\mathbb E_R\sqrt{L_P}\,u
    \le (\mathbb E_R L_P^2)^{1/4}\|u\|_{4/3}
    \le C A(R,Q)^{1/2},
\]
since \(\|u\|_2\le1\) and \(\|u\|_1=A(R,Q)\). The factorization of affinity for products gives
\[
       \sum_i h(R_i,Q_i)^2=2\sum_i(1-A(R_i,Q_i))
                 \le -2\log A(R,Q)=O_\delta(1).                      \tag{3}
\]
These formulas include singular parts of \(Q\).

Discard any isolated interaction block (its row in \(E\) is zero); projection gives the same lower-bound task and the reference factor can be used unchanged for the upper bound. For the other blocks write
\(\rho_i=\|E_{i,*}\|_{\rm F}>0\), \(\rho_*=\max_i\rho_i\to0\), and \(\sum_i\rho_i^2=O(1)\). Fix \(0<\gamma<1/2\), and use the Cartesian cutoff
\[
                  \mathcal D=\{\|x_i\|\le T_i=\rho_i^{-\gamma}
                                                   \text{ for all }i\}.
\]
Uniform subgaussian tails imply \(R(\mathcal D^c)=o(1)\): each block's tail is \(o(\rho_i^2)\) uniformly as \(\rho_*\to0\), and the sum of the squared \(\rho_i\)'s is bounded. By the second-moment bound \(P(\mathcal D^c)=o(1)\) as well. It follows that \(Q(\mathcal D)\ge\delta-o(1)\). Conditional on \(\mathcal D\), \(Q'\) remains a product, and with \(h_i=h(R_i,Q_i')\) we have
\[
                            \sum_i h_i^2=O_\delta(1).                  \tag{4}
\]
Indeed the affinity between a marginal of \(Q\) and its normalized cutoff is the square root of the probability of that cutoff. Its aggregate deficit is at most \(-\log Q(\mathcal D)\); combine this with (3) using the Hellinger triangle inequality. The cutoff is used only in the comparison test below. No claim that it removes little \(Q\)-mass is needed.

## 4. Score comparison after the cutoff

Couple the marginals \(X_i\sim Q_i'\) and \(X_i^0\sim R_i\) maximally, independently across blocks, and put \(m_i=\mathbb E X_i\), \(Y_i=X_i-m_i\), \(D_i=Y_i-X_i^0\), with \(d_i'=\mathbb E\|D_i\|^2\). There are uniform constants (for fixed \(K,\delta,\gamma\) and block-size bound) with
\[
 d_i'\le C(h_i+h_i^2 T_i^2+\rho_i^2),\qquad
 m_i=u_i+w_i,\quad
 \|u_i\|\le C(h_i+\rho_i^2),\quad
 \|w_i\|\le h_i^2 T_i .                                               \tag{5}
\]
For completeness, under a common dominating measure the identity
\[
        q-r=(\sqrt q-\sqrt r)^2+2\sqrt r(\sqrt q-\sqrt r)
\]
gives the first-moment bound by Cauchy–Schwarz on the second term and by the cutoff on the first. Outside the cutoff the first term is just the decaying tail of \(R_i\). Likewise
\(\int \|x\|^2|dQ_i'-dR_i|\le C(h_i+h_i^2 T_i^2+\rho_i^2)\) by the fourth-moment bound on \(R_i\), and its tail moment is \(O(\rho_i^2)\). For a maximal coupling the expectation of the squared difference is at most twice this integral, by using its residual marginals on the mismatch event. Centering the difference does not increase the resulting bound. This proves (5), without a common density assumption.

The quadratic score of the centered blocks \(Y_i\) is close in \(L^2\) to that of the reference \(X_i^0\). For each off-diagonal pair, expand its difference using \(Y_i=X_i^0+D_i\). The three terms are \(D_i^{\mathsf T} E_{ij} X_j^0\), \((X_i^0)^{\mathsf T}E_{ij}D_j\), and \(D_i^{\mathsf T}E_{ij}D_j\). Terms from two distinct unordered pairs are uncorrelated because some independent centered block occurs in only one term. The total variance is bounded by
\[
                C\sum_{i\ne j}\|E_{ij}\|_{\rm F}^2
                                   (d_i'+d_j'+d_i'd_j')=o(1).          \tag{6}
\]
Here \(\sum_i\rho_i^2d_i'=o(1)\) by (4)–(5), Cauchy–Schwarz on the \(h_i\) term, and \(\rho_*^{2-2\gamma}\sum h_i^2=o(1)\). In the double-deficit term split off the bounded part \(C(h_i+\rho_i^2)\); any product with one such term is bounded by a constant times the single-deficit bound. The product of the two remaining \(h_i^2T_i^2\) terms is bounded using
\[
      \|E_{ij}\|_{\rm F}\le\min(\rho_i,\rho_j),\qquad
      T_i^2 T_j^2\min(\rho_i,\rho_j)^2\le\rho_*^{2-4\gamma},
\]
so its contribution is also \(o(1)\).

The omitted means do not change the score at leading order. From (5), \(\|u\|=O(1)\) for the full vector and
\[
 \|Em\|\le\|E\|_{\rm op}\|u\|+\sum_j\rho_j\|w_j\|=o(1),\qquad
 \|(Em)_i\|\le C\rho_i^{1-\gamma}.
\]
For the second bound, \(\min(\rho_i,\rho_j)\rho_j^{-\gamma}\le\rho_i^{1-\gamma}\) in both orderings of the two positive radii, and (4) applies. Hence
\(|m^{\mathsf T} E m|\le\|u\|\|Em\|+\sum_i\|w_i\|\,\|(Em)_i\|=o(1)\),
since \(1-2\gamma>0\). Also the centered linear term \(m^{\mathsf T}EY\) has variance bounded by
\[
 C\sum_i(1+d_i')\|(Em)_i\|^2=o(1):
\]
the bounded parts use \(\|Em\|^2=o(1)\), and the remaining terms are at most \(C\rho_*^{2-4\gamma}\sum_i h_i^2\). Together with (6), this proves \(S(X)-S(X^0)\to0\) in probability under the coupling.

Thus under \(Q'\) the score has the same \(N(0,v_0)\) limit as under \(R\). If \(v_0>0\), use the event \(\mathcal D\cap\{S>v_0/2\}\). Under \(P\) its probability tends to \(\Phi(\sqrt{v_0}/2)\); under \(Q\) its limsup is at most \(1-\Phi(\sqrt{v_0}/2)\), since the mass \(Q(\mathcal D)\le1\) only decreases the conditional tail. This gives the desired sharp lower bound for every sequence of product approximants, including those with unbounded tails. The case \(v_0=0\) has the trivial lower bound. By subsequence compactness for bounded \(v\), the result in (2) follows with no assumption that \(v\) itself converges.

## 5. Gaussian Hellinger optimum and the divergent window

Let \(P=N(0,G^{-1})\), where \(G=I+E>0\) has identity diagonal blocks. For any positive definite block-diagonal precision \(D\), the Gaussian affinity is
\[
 A_D= \frac{\det G^{1/4}\det D^{1/4}}{\det((G+D)/2)^{1/2}} .
\]
It has an interior maximum over such \(D\): if an eigenvalue in one block tends to zero or infinity, the variance of the corresponding one-dimensional projection of that Gaussian tends to infinity or zero; its affinity to the same projection under the fixed \(P\) tends to zero. Affinity cannot decrease on taking a marginal. Thus one may restrict a maximizing sequence to a compact set of positive definite block precisions. At the maximizer the block derivative gives \(2(G+D)^{-1}_{ii}=D_i^{-1}\).

This Gaussian product achieves the maximal affinity among **all** block products \(Q\). To see this directly, normalize the product of the two square-root Gaussian densities at \(P,Q_D\) to a centered Gaussian of covariance \(C=2(G+D)^{-1}\), whose block marginals by stationarity are the factors of \(Q_D\). The affine-integral ratio \(A(P,Q)/A_D\) is the expectation there of the product of the square roots of the marginal density ratios \(Q_{i,\mathrm{ac}}/(Q_D)_i\). By the [Gaussian Hölder inequality, Chen–Dafnis–Paouris Theorem 1(i)](https://arxiv.org/abs/1306.2410), this expectation is at most the product of their marginal \(L^2\) norms when \(C\preceq2\operatorname{diag}(C_{ii})\). This condition holds since \(C\preceq2D^{-1}\) and \(C_{ii}=D_i^{-1}\). The norms are at most one. This proves the optimized affinity formula without requiring the optimizing product class to have Gaussian marginals in advance; Gaussian extremizers also fit the general principles of [Lieb](https://collaborate.princeton.edu/en/publications/gaussian-kernels-have-only-gaussian-maximizers/).

The block Schur-complement identity at this optimizer is
\[
 D_i=I-E_{i,-i}(G_{-i,-i}+D_{-i})^{-1}E_{-i,i}.
\]
In particular \(\|D-I\|_{\rm op}=O(\|E\|_{\rm op}^2)\) and
\(\|D-I\|_{\rm F}=O(\|E\|_{\rm op}\|E\|_{\rm F})\), since the inverse in the formula is bounded by \((1-\|E\|_{\rm op})^{-1}\). Expanding the three log determinants in \(-\log A_D\), their linear terms cancel, and the quadratic term is \((\|E\|_{\rm F}^2+\|D-I\|_{\rm F}^2)/16\): the two matrices are orthogonal in Frobenius inner product because \(E\) is block-off-diagonal. The remainder is \(O(\|E\|_{\rm op}\|E\|_{\rm F}^2)\) by the operator-norm log expansion, even if the Frobenius norm diverges. Thus
\[
             -\log\sup_{Q\ {\rm product}}A(P,Q)
                         =(1+O(\|E\|_{\rm op}))\,\|E\|_{\rm F}^2/16.
\]
If the latter diverges, \(d_{\rm TV}(P,Q)\ge1-A(P,Q)\to1\) uniformly. Together with (2) on bounded subsequences this proves the Gaussian claim.

## 6. Forward noise examples and scope

* Independent integer Gaussians give a useful exact discrete instance. Take scalar block \(i\) to be the centered Gaussian mass proportional to \(e^{-x^2/2}\) on \(h_i\mathbb Z\), for known \(h_i>0\). Each is 1-subgaussian: completing the square in its moment generating function produces \(e^{t^2/2}\) times a shifted Gaussian mass divided by the centered mass, at most one by the nonnegative Fourier coefficients of the latter periodization. The tilted law in (1) is exactly the centered lattice Gaussian of precision \(I+E\) on this rectangular coefficient grid. Hence (2) holds at arbitrary meshes in the bounded Frobenius window, with the actual marginal variances in \(v\). If \(\max_i h_i\to0\), the variances converge uniformly to one by the scalar Riemann sums, and no condition such as \(\sum_i h_i^2\to0\) is needed.
* Fair signs give a fully prescribed Ising law with weak operator-norm interaction, and the exact same TV profile. The earlier primary literature on [mean-field approximation](https://proceedings.mlr.press/v75/jain18b/jain18b.pdf) uses a variational free-energy criterion, and [Ising testing](https://arxiv.org/abs/1612.03147) studies sample complexity with separation promises. The present theorem instead gives a fixed-law closest-product TV constant against arbitrary product marginals in the stated window. It does not claim estimation guarantees, low-temperature results, or growing block sizes.
* The accompanying finite checker checks exact off-diagonal coupling variance, equality of tilted quadratic variance, and the Gaussian diagonal Schur stationarity in small algebraic cases. The limiting proof is Section 2 and the cutoff/coupling argument; no number of finite test cases substitutes for it.
