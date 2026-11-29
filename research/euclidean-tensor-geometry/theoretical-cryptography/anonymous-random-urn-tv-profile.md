# Exact observation-size profiles for anonymous sampling from random finite urns

A uniformly sampled list of colors from a random population is exchangeable after the locations are discarded. The comparison with independent sampling from the **same one-draw marginal** is subtler than a comparison with the mixture of replacement samples: the randomness of the population composition and the finite-population correction can cancel to first order. This note gives an exact sublinear likelihood expansion and a proportional-size total variation profile. As an application it gives opposite answers for two purely mathematical ways of observing prescribed sparse finite-group sum counts, according to whether the output sites are retained or forgotten.

## 1. Random urn theorem

Fix \(k\ge2\). Let \(N_n=(N_{n,1},\ldots,N_{n,k})\) be any random nonnegative integer color counts with \(\sum_j N_{n,j}=n\). Put \(P_n=N_n/n\) and \(p_n=\mathbb E P_n\). Suppose \(p_n\to p\) in the interior of the \(k\)-simplex. Write \(\pi\) for projection onto the first \(d=k-1\) coordinates and
\[
 U_n=\sqrt n\,\pi(P_n-p_n),\qquad
 \bar\Sigma_n=\operatorname{diag}(p_n)-p_n p_n^{\mathsf T},\qquad
 \bar\Gamma_n=n\,\operatorname{Cov}(P_n).
\]
Assume \(U_n\Rightarrow U\) and that \(\|U_n\|^2\) is uniformly integrable. Thus \(U\) is centered, \(\Gamma=\operatorname{Cov}(U)=\lim_n\pi\bar\Gamma_n\pi^{\mathsf T}\), and \(\Sigma=\pi(\operatorname{diag}(p)-pp^{\mathsf T})\pi^{\mathsf T}\) is positive definite.

Let \(\mathsf P_{n,m}\) denote the law of an ordered uniformly sampled list of \(m\) colors **without replacement**, with the chosen ball identities not included. The comparison law \(\mathsf M_{n,m}=p_n^{\otimes m}\) matches the exact one-draw marginal. All total variation distances in this note are one half of the \(L^1\) distance.

**1. Sublinear likelihood.** For any \(1\le m=m_n=o(n)\), in \(L^1(\mathsf M_{n,m})\)
\[
 \frac{d\mathsf P_{n,m}}{d\mathsf M_{n,m}}(Y)-1
   =\frac1{2n}\sum_{r\ne s\le m}
    \frac{(\bar\Gamma_n-\bar\Sigma_n)_{Y_r,Y_s}}
                   {p_{n,Y_r}p_{n,Y_s}} + o(m/n).
\tag{1}
\]
For fixed \(m\), this gives the exact \(n\,d_{\rm TV}\) limit as one quarter the expected absolute value of the limiting ordered-pair sum. All variables in that expectation are independent with law \(p\). If \(m\to\infty\) instead, then
\[
   \frac n m\,d_{\rm TV}(\mathsf P_{n,m},\mathsf M_{n,m})
        \longrightarrow
         \frac14\,\mathbb E\big|Z^{\mathsf T} B Z-\operatorname{tr}B\big|,
 \qquad
 B=\Sigma^{-1/2}(\Gamma-\Sigma)\Sigma^{-1/2},\quad
 Z\sim N(0,I_d).
\tag{2}
\]
It is legitimate for this constant to vanish. A bound \(O(m/n)\) alone needs only \(n\,\mathbb E\|P_n-p_n\|^2=O(1)\).

**2. Proportional sample.** If \(m/n\to\theta\in(0,1)\), then
\[
 d_{\rm TV}(\mathsf P_{n,m},\mathsf M_{n,m})
   \longrightarrow
 d_{\rm TV}\left(\mathcal L(\sqrt\theta\,U+G_\theta),\ N(0,\Sigma)\right),
 \qquad G_\theta\sim N(0,(1-\theta)\Sigma)
\tag{3}
\]
with \(G_\theta\) independent of \(U\). In particular if \(U\) is normal, the first law in (3) has covariance \((1-\theta)\Sigma+\theta\Gamma\). These conclusions compare unconditional laws. No local limit law for the population histogram is needed, even if that histogram has an arithmetic span larger than one. No claim about \(\theta=1\) is made.

## 2. Replacement comparison to first order

For a *fixed* composition \(v=N/n\), denote the without-replacement law by \(\mathsf H_{n,m,v}\), and the product law by \(\mathsf M_{m,v}=v^{\otimes m}\). Counts of the first \(i\) draws are denoted \(H_j(i)\). The conditional next-color probabilities without replacement are \((nv_j-H_j(i))/(n-i)\). For \(v_j>0\), the variance of \(H_j(i)\) is \(i(n-i)v_j(1-v_j)/(n-1)\). By the entropy chain rule and \(D(q\|v)\le\sum_j(q_j-v_j)^2/v_j\),
\[
 D(\mathsf H_{n,m,v}\|\mathsf M_{m,v})
 \le \sum_{i=0}^{m-1}\frac{i}{(n-1)(n-i)}(\#\{j:v_j>0\}-1).
\tag{4}
\]
Only present colors are used, so this gives \(O_k(m/n)\) in total variation uniformly in *all* compositions when \(m\le n/2\).

Suppose now that \(v\) lies in a fixed compact subset of the open simplex and \(\gamma=m/n\to0\). For a sequence with color counts \(h_j\), write
\[
  C_v(h)=\sum_j\frac{h_j(h_j-1)}{v_j}-m(m-1),\quad
  y_j=(h_j-mv_j)/\sqrt m .
\]
We show, uniformly in such compositions,
\[
 \frac{d\mathsf H_{n,m,v}}{d\mathsf M_{m,v}}
           =1-\frac{1}{2n} C_v(h)+O_{L^1(\mathsf M_{m,v})}(\gamma^2).
\tag{5}
\]
For large \(n\) all \(h_j\le m<N_j\), so the log likelihood is
\(\sum_j\sum_{i=0}^{h_j-1} f(i/N_j)-\sum_{i=0}^{m-1}f(i/n)\) with \(f(x)=\log(1-x)\). Let \(J(x)=\int_0^x f(s)\,ds\). The composite trapezoid formula gives
\[
  \sum_{i=0}^{h-1} f(i/N)
      =N J(h/N)-\tfrac12 f(h/N)+O(h/N^2)
\]
uniformly while \(0\le h/N\le1/2\); the remainder follows from bounded \(f''\) on that interval. Set \(a_j=(h_j-mv_j)/(nv_j)=\sqrt m\,y_j/(nv_j)\). The \(J\) terms have constant and linear cancellation by \(\sum N_j=n,\ \sum N_j a_j=0\). Their remaining leading term is
\(\frac12 f'(\gamma)\,\gamma\sum_j y_j^2/v_j\), with remainder \(O(\gamma^2\sum_j |y_j|^3/\sqrt m)\). The end terms give
\(-\frac{d}{2} f(\gamma)-\frac12 f'(\gamma)\sum_j a_j+O(\sum_j a_j^2)\). Substituting \(f(\gamma)=-\gamma+O(\gamma^2)\) and \(f'(\gamma)=-1+O(\gamma)\) yields precisely \(-C_v(h)/(2n)\), since
\[
           C_v(h)=m\left(\sum_j y_j^2/v_j-d\right)
                               -\sqrt m\sum_j y_j/v_j.
\tag{6}
\]
The resulting log error is \(O(\gamma^2(1+\|y\|^3))\), including the trapezoid term \(O(m/n^2)\). Every fixed-order moment of \(y\) under \(\mathsf M_{m,v}\) is uniformly bounded, by independence and bounded centered summands. Hence the log approximation holds in \(L^2\) at the indicated scale. Also the \(J\) difference is always nonpositive by concavity of \(J\), and the boundary terms are \(O(\gamma)\) for *every* sequence. Consequently the log likelihood is at most \(O(\gamma)\) pointwise. Using \(|e^x-1-x|\le x^2 e^{\max(x,0)}/2\), its exponential has the same \(O(\gamma^2)\) remainder in \(L^1\). This proves (5).

To average (5), restrict first to compositions in a fixed compact interior neighborhood of \(p\). The others have probability \(o(1)\), and their contribution to \(\mathsf H_{n,m,P_n}-\mathsf M_{m,P_n}\) is \(o(\gamma)\) by (4). On the compact region the leading term in (5), as a signed measure divided by \(\gamma\), is \(-\tfrac12\mathsf M_{m,v} C_v/m\). We can replace this by its \(v=p_n\) version in \(L^1\) after averaging. Indeed \(\sqrt m\,\|P_n-p_n\|\to0\) in probability. Whenever \(\sqrt m\|v-p_n\|\le1\), the law \(\mathsf M_{m,v}\) is at Hellinger distance \(O(\sqrt m\|v-p_n\|)\) from \(\mathsf M_{n,m}\) (use the same elementary entropy bound for products). Formula (6) shows \(C_v/m\) and \(C_{p_n}/m\) differ by \(o(1)\) in \(L^1(\mathsf M_{m,v})\) if \(\sqrt m\|v-p_n\|\to0\): the centered count variables differ by the deterministic vector \(\sqrt m(v-p_n)\), the denominators stay in a compact interval, and the centered second moments stay bounded. On that event, \(C_{p_n}/m\) has bounded second moment under both product laws, so Cauchy–Schwarz applied to the difference of their square-root densities proves the weighted measure replacement. On the remaining event the total \(L^1\) norms of the two weighted measures are individually bounded on the compact region, by (6) under their own laws, and the event has probability \(o(1)\). Thus
\[
   \mathbb E\mathsf H_{n,m,P_n}
    = \mathbb E\mathsf M_{m,P_n}
         -\frac1{2n}\mathsf M_{n,m}\,C_{p_n}
         +o_{L^1}(m/n).
\tag{7}
\]

## 3. Composition randomness and cancellation

Fix the population probability vector \(v=p_n+\Delta\), and differentiate the product law along \(p_t=p_n+t\Delta\). In the following derivatives the subscript \(t\) is a real variable on \([0,1]\). For \(t<1\), in the interior, write \(R_i=\Delta_{Y_i}/p_{t,Y_i}\) under \(p_t^{\otimes m}\). The second and third derivatives divided by that product density are the ordered sums of \(R_iR_j\) and \(R_iR_jR_\ell\) over distinct indices. Because the variables are independent with zero means, the \(L^2\) norm of the order-\(j\) sum is
\[
                \sqrt{j!\,(m)_j}\,
                 \left(\sum_c\Delta_c^2/p_{t,c}\right)^{j/2}.
\tag{8}
\]
Only pairs of tuples with the same underlying index set survive in the squared sum. A zero sum for \(m<j\) is understood. In particular the second derivative has total \(L^1\) norm at most \(2m\sum_c\Delta_c^2/p_{t,c}\). Since \(p_t\ge(1-t)p_n\) coordinatewise, the second-order Taylor remainder after the linear term is bounded by \(2m\sum_c\Delta_c^2/p_{n,c}\) in \(L^1\), even up to a boundary \(v\). This alone, after the linear mean cancels, gives the \(O(m/n)\) claim in conjunction with (4).

For the exact expansion, the second derivative at \(t=0\) may itself be used with \(o(\gamma)\) averaged \(L^1\) error. On \(\sqrt n\|\Delta\|\le M\) all \(p_t\) stay close to \(p\); by the cubic bound (8) the Taylor error is \(O_M(\gamma^{3/2})\). On the complement, the preceding global second-order bound plus the bound for the subtracted quadratic term is at most \(C m\|\Delta\|^2\). Uniform integrability of \(n\|\Delta\|^2\), equivalent to that for the projected vectors, allows \(M\to\infty\) after \(n\to\infty\). Taking the expectation of the quadratic coefficient and using \(\mathbb E\Delta=0\) gives
\[
 \mathbb E\,\mathsf M_{m,P_n}-\mathsf M_{n,m}
    =\frac1{2n}\mathsf M_{n,m}
        \sum_{r\ne s}\frac{\bar\Gamma_{n,Y_r,Y_s}}
                           {p_{n,Y_r}p_{n,Y_s}}
               +o_{L^1}(m/n).
\]
The identity \(C_{p_n}=\sum_{r\ne s}\bar\Sigma_{n,Y_r,Y_s}/(p_{n,Y_r}p_{n,Y_s})\) follows by counting equal-color pairs. Substituting in (7) proves (1).

For (2), let \(H\) be the count vector under \(\mathsf M_{n,m}\) and \(Z_n=(H-mp_n)/\sqrt m\) in all \(k\) coordinates. For any \(k\times k\) symmetric matrix \(L\) with zero row sums, the ordered-pair score divided by \(m\) equals
\[
 \sum_{a,b}\frac{L_{ab} Z_{n,a} Z_{n,b}}{p_{n,a}p_{n,b}}
                     -\sum_a \frac{L_{aa} H_a}{m p_{n,a}^2}.
\tag{9}
\]
Row sums zero cancel the deterministic and linear parts when expanding the first quadratic in the counts; the last term removes the same-index contributions. For \(L=\bar\Gamma_n-\bar\Sigma_n\), the multinomial central limit theorem and bounded fourth moments give convergence of the expected absolute value in (9). In first-\(d\) coordinates, the transition matrix \(T(x)=(x,-\sum_i x_i)\) satisfies \(T^{\mathsf T}\operatorname{diag}(1/p)T=\Sigma^{-1}\). Thus at the limit the quadratic in (9) becomes \(Z^{\mathsf T} B Z\) and the subtracted trace becomes \(\operatorname{tr}B\). The factor \(1/4\) in (2) comes from the factor \(1/2\) in (1) and the total variation convention.

## 4. A proportional sample and Gaussian smoothing

Both laws of the ordered color lists are uniform given their counts. Thus their total variation distance equals that between the count laws. Adding independent uniform jitter on \([-1/2,1/2)^d\) to the first \(d\) counts preserves this distance exactly, by disjoint cells and the inverse rounding map.

For \(m/n\) in a compact subset of \((0,1)\) and \(v\) in a compact subset of the open simplex, the conditional jittered count centered at \(m\pi v\) and divided by \(\sqrt m\) is \(o(1)\) in TV from \(N(0,(1-m/n)\Sigma(v))\), uniformly. Here \(\Sigma(v)=\pi(\operatorname{diag}v-vv^{\mathsf T})\pi^{\mathsf T}\). For completeness, use the count probability \(\prod_j\binom{nv_j}{h_j}/\binom nm\). With \(y_j=(h_j-mv_j)/\sqrt m\) in a fixed bounded region, Stirling's expansion of \(\log\binom{N}{tN}\) is entropy \(N[-t\log t-(1-t)\log(1-t)]\) minus \(\tfrac12\log(2\pi N t(1-t))\), with \(O(N^{-1})\) error here. Expanding about \(t=m/n\), the linear terms cancel, giving uniformly in the bounded \(y\)-region the probability
\[
 m^{-d/2}(2\pi(1-m/n))^{-d/2}
        \bigl(\prod_jv_j\bigr)^{-1/2}
        \exp\!\left(-\frac{\sum_j y_j^2/v_j}{2(1-m/n)}\right)(1+o(1)).
\]
Chebyshev's inequality using the hypergeometric variances discards the complement of that region uniformly as its radius tends to infinity. This gives the stated TV result for the jittered law, whose density is constant in each scaled cell. The same Stirling argument for multinomial counts gives the reference \(N(0,\Sigma)\) approximation.

Under the random composition \(P_n\) the conditional covariance of the approximate Gaussian can be replaced by the deterministic \((1-\theta)\Sigma\) with \(o(1)\) average TV error, because \(P_n\to p\) in probability and the Gaussian law is continuous in a positive definite covariance. Relative to the common centering \(m\pi p_n\), the remaining translation is \(\sqrt{m/n}\,U_n\). If \(q\) is the fixed Gaussian density, its mixtures have densities \(\mathbb E q(x-\sqrt{m/n}\,U_n)\), converging pointwise to \(\mathbb E q(x-\sqrt\theta\,U)\) by weak convergence and continuity. All densities integrate to one, so the convergence is in \(L^1\) by Scheffé's lemma. This proves (3).

## 5. Anonymous sparse finite-group sums

Let \(G_n\) be a finite abelian group of order \(n\). Independently sample uniform subsets \(A,B\) of respective fixed sizes \(w,t\), where \(w/\sqrt n\to a>0,\ t/\sqrt n\to b>0\), and let \(\lambda=ab\). For each \(x\in G_n\) let \(C_x=|\{(a_0,b_0)\in A\times B:a_0+b_0=x\}|\). Fix a function \(g:\mathbb N\to\{1,\ldots,k\}\) taking every color. The population colors are \(g(C_x)\), one at each site. The anonymous sample uses uniformly sampled distinct sites and includes only the ordered colors.

The exact \(p_n\) is the coloring of \(\operatorname{Hypergeom}(n,w,t)\) and tends to the coloring of \(\operatorname{Pois}(\lambda)\), so all limiting color probabilities are positive. Suppose \((|G_n[2]|-1)/n\to\beta\). The [fixed-cardinality covariance result](https://github.com/mxym/math/blob/6b257661fd929d340eeaacdd1e3f2e1ca932c829/research/euclidean-tensor-geometry/theoretical-cryptography/fixed-size-sum-covariance.md) and [population central limit theorem](https://github.com/mxym/math/blob/1d643bdc1e13efb4b24d753e6c68e3ae50254738/research/euclidean-tensor-geometry/theoretical-cryptography/sparse-fixed-size-sum-central-limit.md) apply to the finite list \(f_j=1_{g=j}\) with the whole output block. They give \(U_n\Rightarrow N(0,\Gamma)\) and convergence of its covariance to that of the limit, which ensures uniform integrability of its squared norm. For \(P\sim\operatorname{Pois}(\lambda)\) write \(a_\ell\) for the first \(d\) entries of the vector \((\mathbb E[\Delta^\ell f_j(P)])_j\), for \(\ell=1,2\) and forward differences \(\Delta\). The covariance increment is exactly
\[
                    \Gamma-\Sigma
                      =-\lambda a_1 a_1^{\mathsf T}
                        +\tfrac{\beta\lambda^2}2 a_2 a_2^{\mathsf T}.
\tag{10}
\]
Thus the exact constants in (2)–(3) depend on at most two normal directions after whitening. If an input group has no asymptotically substantial two-torsion, \(\beta=0\) and the correction has rank at most one. For parity coloring \(p_{\rm odd}=(1-e^{-2\lambda})/2\), the scalar variance ratio in (3) is
\[
     1+\theta\,\frac{(-\lambda+2\beta\lambda^2)e^{-4\lambda}}
                         {p_{\rm odd}(1-p_{\rm odd})}.
\]
The two terms can cancel. For any positive ratio \(r\ne1\), the scalar normal TV is \(2|\Phi(c/\sqrt r)-\Phi(c)|\) where \(c^2=r\log r/(r-1)\); for \(r=1\) it is zero.

For comparison, if the sites of a prescribed ordered list of \(m\) distinct sites are retained, the joint color law conditional on that list is supported on at most \(\binom nw\binom nt\) lists, since the two sampled input subsets determine all colors. Any one list has reference probability at most \((\max_j p_{n,j})^m\), so the exact TV lower bound is
\[
   1-\binom nw\binom nt(\max_j p_{n,j})^m .
\]
This tends to 1 uniformly in the listed sites for \(m/(\sqrt n\log n)\to\infty\). If the sites themselves were independently chosen uniformly and then retained, averaging the conditional distances gives the same conclusion. In the whole range \(\sqrt n\log n\ll m\ll n\), the anonymous TV instead tends to zero. This is a comparison of specified forward probability laws, not a computational test, decoder, rare-event bound, or conclusion about any particular application.

## Prior context and checks

[Diaconis–Freedman](https://doi.org/10.1214/aop/1176994663) give finite-exchangeability approximations to **mixtures** of product laws; see also [Johnson–Gavalakis–Kontoyiannis](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/relative-entropy-bounds-for-sampling-with-and-without-replacement/F482BC7F5A13776CAD70FC53B9214347) for entropy bounds and their relation to Stam's bound. The elementary order estimate (4) belongs to that framework. [Künsch](https://stat.ethz.ch/~kuensch/papers/hypergeom.pdf) compares the binary deterministic-urn laws, and [Ouimet](https://arxiv.org/abs/2107.11565) gives multivariate local and jittered comparisons with normal experiments in a different sampling regime. The new comparison here is to the **fixed matching marginal** for a fluctuating urn: (1) combines two signed corrections before taking absolute values, and (3) preserves and smooths the population limit. Equation (10) and the population CLT are previous results, used as inputs to the observation-size calculation rather than claimed anew.

The companion checker evaluates small exact synthetic urn laws, the ordered-pair coefficient and a nonnormal proportional-sample example; the floating portions are consistency checks, not evidence used in the proof.
