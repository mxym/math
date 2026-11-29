# The moving-order forward-norm window between TV and order two

In the given wrapped ring forward law with uniform input, the scalar product reference can be close in total variation while its squared relative density error still has a nonzero limit. We interpolate the **actual errors**, rather than using an inequality between norms: there is an explicit Gaussian crossover when the excess Rényi order is of size \(n^{-1/2}\), and a different one-atom profile at larger excess orders up to order two. All scalar inputs to the profiles can be computed in bit-polynomial time. The conclusions do not address any inverse problem or an unknown input.

## 1. Model and statements

Fix an odd prime \(q\), \(1\le k<\ell\), and let \(n\) be dyadic. Set \(R=\mathbb F_q[X]/(X^n+1)\), \(N=\ell n\), and \(b=k\log q\). Given a public \(A\in R^{\ell\times k}\) of independent uniform entries, let \(P_A\) be the **specified** forward law of \(Y=AS/q+E\bmod1\), with the stipulated independent uniform label \(S\in R^k\) and coordinate-product scalar heat noise \(f_t(y)=\sum_{h\in\mathbb Z}e^{-th^2}e^{2\pi i h y}\). The common time \(t=t_n\) stays in a fixed positive compact interval. Let \(G\) have density \(\prod_i f_{q^2t}(q y_i)\); it preserves the actual phases and is not Haar. Put \(L_A=dP_A/dG\).

For a scalar error digit \(J=\lfloor qE\rfloor\bmod q\) and phase \(U=qE\bmod1\), use
\[
 p_u(j)=\frac{f_t((u+j)/q)}{qf_{q^2t}(u)},\quad
 X=\log(qp_U(J)),\quad K_t(\alpha)=\log\mathbb E_{U,J}e^{\alpha X}.
\]
The real scalar \(X\) is bounded uniformly on the heat compact interval, and its variance is bounded below. Let
\[
 \mu_n=N K_t'(0)-bn,\quad s_n=\sqrt{N K_t''(0)},\quad
 z_n=\mu_n/s_n,\quad T=\sum_{i=1}^N X_i-bn,\quad
 U_\alpha=\mathbb E e^{\alpha T}=e^{N K_t(\alpha)-\alpha bn}.
\]
The two design-specific quantities are
\[
 M_\alpha(A)=\int L_A^{1+\alpha}\,dG,\qquad
 F_\alpha(A)=\int |L_A-1|^{1+\alpha}\,dG .                                    \tag{1}
\]
They are, respectively, the moment giving order-\((1+\alpha)\) Rényi divergence and the powered relative \(L^{1+\alpha}(G)\) error of using the one product \(G\).

**Local crossover.** Suppose \(z_n\to z\in\mathbb R\) and \(\alpha_n s_n\to\tau\in[0,\infty)\), with \(0\le\alpha_n\le1\). With \(\mathsf N,\varphi\) the standard normal CDF and density, put
\[
                     V(z,\tau)=e^{\tau z+\tau^2/2}\mathsf N(z+\tau).
\]
Then, in \(L^1(A)\),
\[
       M_{\alpha_n}(A)\longrightarrow \mathsf N(-z)+V(z,\tau),\qquad
       F_{\alpha_n}(A)\longrightarrow \mathsf N(z)+V(z,\tau).                \tag{2}
\]
At \(\tau=0\) the error is \(2\mathsf N(z)\), as at TV, and the moment tends to \(1\). If \(\alpha_n>0\), the Rényi divergence divided by \(s_n\) converges in probability to \(\tau^{-1}\log[\mathsf N(-z)+V(z,\tau)]\) for \(\tau>0\), and to \(\varphi(z)+z\mathsf N(z)\) when \(\tau=0\). The continuous extension at \(\tau=0\) follows below without dividing an uncontrolled \(o(1)\) by \(\tau\).

**Separated excess-order regime.** Suppose instead that \(0<\alpha_n\le1\), \(\alpha_n\sqrt n\to\infty\), and \(|\log U_{\alpha_n}|=O(1)\). Then, in \(L^1(A)\),
\[
       M_{\alpha_n}(A)-1-U_{\alpha_n}\longrightarrow0,\qquad
       F_{\alpha_n}(A)-U_{\alpha_n}\longrightarrow0.                         \tag{3}
\]
In this regime \(\mathbb E_A\operatorname{TV}(P_A,G)\to0\). At fixed excess order, the center in (3) is the single-digit rate \(K_t(\alpha)/\alpha\), not its Shannon derivative at zero. The cutoff in (2) retains a truncated normal term; replacing it by the untruncated moment \(U_\alpha\) would give the wrong answer in general.

The formulas concern the metric-dependent accuracy of one explicit product approximation to the fully supplied law, not the rank or runtime of arbitrary approximators. The phases, digit law and dimensions entering the tolerance criterion are part of the known model.

## 2. Uniform power gap of each proper ideal

At a phase vector \(\phi\), let \(K_\phi\) denote the conditional error digit law. For ideal \(I\), let \(K_{\phi,I}\) be its image modulo \(I^\ell\), \(d_I=\dim_{\mathbb F_q}R/I\), and define at the true noise draw
\[
             R_I=\exp[d_I(\ell\log q-b)]K_{\phi,I}(J+I^\ell).
\]
Here \(R_0=e^T\), and \(R_R=1\). For \(0<I<R\) there are uniform constants \(c,C>0\) such that
\[
        \mathbb E R_I^\alpha\le e^{-c\alpha n}
                        U_\alpha^{d_I/n}\qquad (0\le\alpha\le1).             \tag{4}
\]
To see this, use the [fixed-base ideal decomposition](ring-lwe-critical-product-mixtures.md): for fixed odd prime \(q\), each quotient is the additive direct sum over exponent classes modulo \(n/n_0\) of copies of a fixed small quotient \(R_{n_0}/I_0\). Consider its one-row base digit projection of dimension \(d=d_I/(n/n_0)>0\). For fixed phases choose \(d\) coordinate pivots. Their conditional law is a full product pushed through a linear isomorphism. The remaining digits act by independent translations. Convexity of \(x^{1+\alpha}\) for \(\alpha>0\) shows that this convolution cannot increase its power sum. It strictly decreases it on an open positive-measure set of pivot phases near zero. There the pivot law has unique mode zero (the scalar heat series gives \(f_t(0)>f_t(j/q)\) for \(j\ne0\)); a nonpivot coordinate with nonzero image, which exists as monomials are units, translates it along a nontrivial set with positive conditional mass.

Average the power sums over phases, and take the difference of their logarithms (projected table minus the product of \(d\) scalar tables). This difference is strictly negative for every \(0<\alpha\le1\). At zero it equals zero and its derivative is minus the conditional Shannon entropy excess, strictly negative by the same argument using strict concavity of entropy. Both log power sums and their first two derivatives are uniformly bounded since the base probability tables have a positive floor. Compactness over heat and the finite quotient list gives a bound \(-c_0\alpha\) for this log difference uniformly to zero. The independent copies and independent rows multiply their power sums. Therefore
\[
 \mathbb E K_{\phi,I}(J+I^\ell)^\alpha
       \le e^{-c\alpha n}
             \left(\mathbb E_{U,J} p_U(J)^\alpha\right)^{\ell d_I},
\]
which is exactly (4) after normalization. When no proper nonzero ideal exists the corresponding sums below are empty.

## 3. A single finite comparison, with all proper-ideal errors controlled

At the generated \(Y=AS/q+E\), one term in the given uniform mixture is precisely the stipulated generating label; call its likelihood contribution \(e^T\). This term is used as a mathematical identity for the joint forward draw and is not identified from the response. All other likelihood contributions are nonnegative. Conditional on the given source label, noise digit and phase, for any other label difference \(v\in R^k\), \(Av\) is uniform in \(I(v)^\ell\), where \(I(v)\) is generated by the \(k\) entries of \(v\). There are at most \(|I|^k\) such differences generating \(I\). Hence
\[
            \mathbb E_A[L_A(Y)-e^T\mid S,J,\phi]
                            \le 1+\sum_{0<I<R}R_I .                          \tag{5}
\]
This is just the uniform row map to an ideal; no joint independence across different \(v\) is needed. For \(0<\alpha\le1\), use subadditivity of \(x^\alpha\) and Jensen over \(A\) on the remaining term. Since \(\int L_A^{1+\alpha}dG=\mathbb E_{P_A} L_A^\alpha\), (4) gives
\[
  \mathbb E_A M_\alpha
         \le 1+U_\alpha+C e^{-c\alpha n}\max(1,U_\alpha) .                    \tag{6}
\]
Notice that (6) is uniform in the moving order and never assumes that the true likelihood is bounded by its unconditional mean.

We also need a log-likelihood approximation at the Shannon fluctuation scale. If \(|z_n|\) stays bounded, the conditional Shannon entropy gap used in §2, the base block decomposition, and concentration of bounded block surprisals imply \(R_I\le e^{-c n}\) for all proper nonzero \(I\), apart from probability \(e^{-\Omega(n)}\) over the given noise. The mean exponent in that calculation is \(d_I(\ell K_t'(0)-b)\) minus the block entropy gap, and the first term is only \(O(\sqrt n)\). Apply Markov to (5) at threshold \(e^\gamma\) times \(e^T+2\), with \(\gamma=n^{1/4}\). At the true draw, \(\log L_A\ge T\) pointwise. At negative log values the universal bound \(P_A\{\log L_A<-\gamma\}\le e^{-\gamma}\) follows by integrating \(L_A\) against \(G\) on that set. Combining the three estimates,
\[
                  \log L_A(Y)=T_+ +o_{\Pr(A,P_A)}(s_n).                     \tag{7}
\]
In fact the difference is at most \(\gamma+O(1)\) except on a vanishing joint event. This is a statement under the **given output law**; it is not a uniform pointwise estimate under arbitrary query points.

## 4. Local limits

Under the true noise \(T/s_n\Rightarrow W\sim N(z,1)\), by the triangular-array bounded-summand CLT; all its fixed exponential moments remain bounded by a Taylor expansion of \(K_t\). The variance bound is uniform because the scalar digit masses are not all equal near phase zero and the tabulated conditional support is complete. By (6) at \(2\alpha_n\), \(\sup_n\mathbb E_A\mathbb E_{P_A} L_A^{2\alpha_n}<\infty\) for sufficiently large \(n\). Indeed \(2\alpha_n\le1\) and \(\log U_{2\alpha_n}=O(1)\) when \(\alpha_n s_n=O(1)\) and \(z_n=O(1)\). This guarantees uniform integrability. Using (7) and the same bound on \(e^{2\alpha_n T_+}\) gives
\[
          \mathbb E_{A,P_A}|L_A^{\alpha_n}-e^{\alpha_n T_+}|\longrightarrow0.
\]
The latter expectation over \(T\) is design-independent. Averaging conditionally over each design proves \(L^1(A)\) convergence of the first part of (2), since the Gaussian integral of \(e^{\tau W_+}\) is \(\mathsf N(-z)+V(z,\tau)\).

For the error in (1), split into \((L_A-1)_+\) and \((1-L_A)_+\). The negative part differs from its first power by \(O(\alpha_n)\) uniformly after integration, since \(\sup_{0\le u\le1}|u^{1+\alpha}-u|\le C\alpha\). Its first power is exactly the TV distance, which converges in \(L^1(A)\) to \(\mathsf N(z)\) by the [Shannon window](ring-lwe-critical-product-mixtures.md). For the positive part, under \(P_A\) write the integrand as
\[
                      L_A^{\alpha_n}(1-1/L_A)_+^{1+\alpha_n}.
\]
The second factor differs from \(1_{\{T>0\}}\) by \(o(1)\) in \(L^1(A,P_A)\). On \(T>\gamma=n^{1/4}\), this follows from \(L_A\ge e^T\) and bounded order. On \(T\le\gamma\), its expectation tends to zero: the expectation of \((1-1/L_A)_+\) over the full law is the TV distance, while its expectation already on \(T>\gamma\) tends to \(\mathsf N(z)\) by the same pointwise bound and the CLT. The region \(0<T\le\gamma\) has vanishing probability. The factors are bounded by one, so Cauchy–Schwarz and the uniform squared-moment bound allow replacement even after multiplication by \(L_A^{\alpha_n}\). It follows that the expectation of the positive part, conditional on each \(A\), converges in \(L^1(A)\) to \(\mathbb E[e^{\tau W}1_{\{W>0\}}]=V(z,\tau)\). This proves the second part of (2).

For \(\tau>0\), substitute (2) into \(s_n^{-1}D_{1+\alpha_n}(P_A\|G)=(\alpha_n s_n)^{-1}\log M_{\alpha_n}(A)\). At \(\tau=0\), use (6) also at \(4/s_n\), and \(P_A\{\log L_A<-h\}\le e^{-h}\), to bound the expected exponential moments of both signs of \(Z_A=\log L_A/s_n\) over the joint true draw. Then (7) gives \(\mathbb E_{P_A}Z_A\to\mathbb EW_+\) in \(L^1(A)\). Taylor's formula at \(a_n=\alpha_n s_n\to0\) gives
\[
      \mathbb E_A |M_{\alpha_n}(A)-1-a_n\mathbb E_{P_A} Z_A|=O(a_n^2).
\]
For \(a_n>0\), the log can be expanded in probability because the quotient \((M_{\alpha_n}-1)/a_n\) is tight. This proves the continuous limit \(\mathbb EW_+=\varphi(z)+z\mathsf N(z)\), rather than dividing the unquantified error in (2).

## 5. Larger excess orders up to two

On the compact heat and order interval, \(c\le K_t''(\alpha)\le C\); the variance after an exponential tilt is strictly positive by the same nonconstancy, and all variables are bounded. Thus the log-MGF secant \(K_t(\alpha)/\alpha\) is at least \(c\alpha/2\) above \(K_t'(0)\) and at least \(c\alpha/2\) below \(K_t'(\alpha)\). The assumptions of (3) place \(N K_t(\alpha)/\alpha-bn\) within \(O(1/\alpha)\) of zero, which is \(o(\alpha n)\). Consequently under the ordinary true noise \(\mathbb E T\le-c'\alpha n\), and under its \(\alpha\)-tilt, \(\mathbb E_{\rm tilt}T\ge c'\alpha n\), for all sufficiently large \(n\). In either case the scalar Hoeffding error at half this margin is at most \(e^{-c''\alpha^2 n}\). Take \(\gamma=c'\alpha n/2\). Then
\[
 \Pr(T>-\gamma)\longrightarrow0,\qquad
 \mathbb E[e^{\alpha T};T>\gamma]=(1-o(1))U_\alpha .
\]
The total variation bound of the [critical-product note, Eqs. (5)–(6)](ring-lwe-critical-product-mixtures.md), used with this \(\gamma\), gives \(\mathbb E_A\operatorname{TV}\to0\): the ordinary full-ideal rejection probability just estimated vanishes, the proper-ideal gap still makes their rejected mass exponentially small since the full Shannon mean is below threshold, and the retained collision error is \(O(e^{-\gamma/2})\).

The pointwise inequality \(L_A\ge e^T\) under the true draw now provides almost the full \(U_\alpha\) as a lower bound for both errors in (3), for **every** \(A\). For the powered absolute error, on \(T>\gamma\) use \((L_A-1)_+^{1+\alpha}/L_A\ge (1-e^{-\gamma})^{1+\alpha}e^{\alpha T}\) and integrate under the true output law. For \(M_\alpha-1\), use the nonnegative convex tangent remainder \(g(x)=x^{1+\alpha}-1-(1+\alpha)(x-1)\), which integrates to \(M_\alpha-1\) against \(G\). On \(T>\gamma\), its integrand under \(P_A\) is \(g(L_A)/L_A\ge [1-(1+\alpha)e^{-\alpha\gamma}]e^{\alpha T}\). Both lower bounds are \((1-o(1))U_\alpha\) because \(\alpha\gamma\to\infty\). The upper mean bound for \(M_\alpha-1\) is (6), whose remainder goes to zero. On \(x\ge1\), \(|x-1|^{1+\alpha}\le x^{1+\alpha}-1\); on \(0\le x<1\) the reverse gap is at most \((2+\alpha)(1-x)\). Therefore \(F_\alpha\le M_\alpha-1+3\operatorname{TV}(P_A,G)\). Together these one-sided estimates prove the \(L^1(A)\) assertions in (3).

## 6. Numerical profiles and precedents

The scalar phase integrands for the log-MGF and its first two derivatives are finite sums, periodic after permutation of the \(q\) digits, of products of \(f_t((u+j)/q)\) with powers and logarithms of the positive heat ratio in §1. On any fixed compact heat interval they extend analytically to a uniform strip around the real phase circle: both heat factors stay in the right half-plane on a sufficiently narrow strip. Their Fourier coefficients hence decay uniformly exponentially. The periodic trapezoid rule gives \(H\), \(V\) and the scalar log-MGF to \(P\) bits in polynomial time in \(P\) and the rational input bit lengths, as in the [critical product profile's numerical calculation](ring-lwe-critical-product-mixtures.md). Use an additional \(O(\log(n+2))\) bits to absorb multiplication by \(N\) or scaling of \(z_n\). In the stated bounded windows the Gaussian expression and the bounded exponential \(U_\alpha\) are likewise deterministically evaluable to additional precision in polynomial bit time. This evaluates the limiting predictors, not exact realization-specific errors past their proved asymptotic accuracy.

Rényi resolvability up to order two and its rate criteria are established, in particular in [Yu–Tan](https://arxiv.org/abs/1707.00810) and [Yu](https://arxiv.org/abs/2402.07660); [Pathegama–Barg](https://arxiv.org/abs/2308.11009) treat code smoothing. The earlier [fixed-odd Shannon/KL profile](ring-lwe-fixed-odd-kl-profile.md) for one input includes a finer order-one KL correction, and the [order-two signed spectrum](ring-lwe-signed-schmidt-spectrum.md) uses a different problem with a rank constraint. The additions here are the exact moving-order crossover (2) for these supplied ring mixtures, a uniform endpoint-to-order-two moment comparison using the proper quotient power gap, and the corresponding actual powered error in addition to the Rényi moment. There is no new general resolvability capacity claim, no actual parameter set, and no algorithm for search or cryptographic decision.
