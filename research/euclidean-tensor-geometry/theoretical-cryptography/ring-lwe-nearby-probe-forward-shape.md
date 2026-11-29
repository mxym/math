# Local product Fourier law and a two-term forward density at nearby probes

At the pointwise window of a supplied random ring forward law, the maximal density correction has finite size. We identify its shape at Gaussian nearby probes for a typical **fixed** public design. The reference-plus-one-bump formula is therefore not just an average over public designs. The proof first identifies the finite-coordinate marginals of the positive surviving Fourier spectrum, by perturbing finitely many weights while preserving positivity of their inverse transform.

## 1. Model and results

Fix an odd prime \(q\), integers \(1\le k<\ell\), \(n\) dyadic, \(R=\mathbb F_q[X]/(X^n+1)\), and \(N=\ell n\). The public matrix \(A\in R^{\ell\times k}\) has independent uniform entries. Conditional on \(A\), the specified law is that of \(AS/q+E\bmod1\) for the known uniform input law \(S\in R^k\) and independent scalar wrapped heat coefficients of density \(f_t(y)=\sum_{j\in\mathbb Z}e^{-t j^2}e^{2\pi i j y}\). Write \(F_{A,t}\) for its density, and
\[
 G_t(y)=\prod_i g_t(y_i),\quad g_t(y_i)=f_{q^2t}(q y_i),\quad
 B_t(y)=q^{-kn}\prod_i f_t(y_i),\quad
 U_n=\frac{B_t(0)}{G_t(0)}=q^{-kn}\left(\frac{\Theta(t)}{\Theta(q^2t)}\right)^N
\]
with \(\Theta(t)=f_t(0)\). The scalar product \(B_t\) is just the already-specified origin component of the mathematical mixture, not a component found from a supplied response. Assume \(t=t_n\to t_*>0\) and \(U_n\to u\in(0,\infty)\). Equivalently the comparison is in a finite pointwise-error window; \(\Theta(t)/\Theta(q^2t)\) is continuous with limits \(q\) and \(1\), so there are such times, including a fixed time with \(U_n=1\).

For any prescribed \(\tau\ge0\), let \(Y^{\rm pr}\) be an independent synthetic probe whose lifted coordinates are independent \(N(0,\tau/(2\pi^2 n))\), then reduce modulo one. This is **not** a draw of \(F_{A,t}\) or \(G_t\). Define
\[
 m_{\rm all}(t)=\frac{\sum_{j\in\mathbb Z}j^2e^{-t j^2}}{\Theta(t)},\qquad
 m_q(t)=\frac{\sum_{j\in q\mathbb Z}j^2e^{-t j^2}}{\Theta(q^2t)}.
\]
Then in joint probability over \(A,Y^{\rm pr}\),
\[
 \frac{F_{A,t}(Y^{\rm pr})}{G_t(Y^{\rm pr})}
      =1+\frac{B_t(Y^{\rm pr})}{G_t(Y^{\rm pr})}+o(1)
      \ \longrightarrow\
      1+u\,e^{-\ell\tau[m_{\rm all}(t_*)-m_q(t_*)]}.                          \tag{1}
\]
Equivalently, for any fixed error threshold the conditional failure probability over probes tends to zero in probability over \(A\). The same formula holds around any **declared** center in the supplied image \(\operatorname{im}A/q\), with all three functions in (1) applied to the displacement or, for \(F_{A,t}\) and \(G_t\), by translation invariance. Thus the sum of two explicit scalar products evaluates the density to relative \(o(1)\) at these probes for typical given designs, even though the product alone has a nonzero relative correction there. For rational heat and rational arguments each predictor product is directly evaluable to additional numerical precision in polynomial bit time. Rounding a probe to \(O(\log n)\) bits per coordinate with spacing \(O(n^{-2})\) changes all log densities by \(O(1/n)\): each scalar log derivative is uniformly bounded, and for the mixture each coordinate log derivative is a convex combination of the termwise derivatives. The analytic \(o(1)\) is a joint-probe guarantee, not a uniform bound on a ball or an arbitrarily accurate density oracle.

## 2. A finite-coordinate equilibrium of the surviving spectrum

Put
\[
 \beta_t(r)=\frac{\sum_{j\equiv r\bmod q}e^{-t j^2}}{\Theta(q^2t)},\qquad
 Z_t=\sum_{r\in\mathbb F_q}\beta_t(r)=\Theta(t)/\Theta(q^2t),\qquad
 \nu_t(r)=\beta_t(r)/Z_t .
\]
The inverse finite Fourier transform of \(\beta_t\) is the positive table \(f_t(a/q)/(q\Theta(q^2t))\). The nonzero Fourier coefficients have \(0<\beta_t(r)<1\) for \(r\ne0\) (strict triangle inequality with the full-support table), and \(\beta_t(0)=1\). All the positivity, inverse-table and nontrivial upper bounds are uniform on compact positive heat intervals. Let \(D_A\) be the annihilator weight of the [product-envelope note](ring-lwe-product-query-envelopes.md), for these identical \(\beta_t\) tables:
\[
 D_A=\sum_{\substack{r\in\mathbb F_q^N\setminus\{0\}\\A^*r=0}}\prod_i\beta_t(r_i).
\]
The probability law of \(r\) proportional to these weights is denoted \(\bar\mu_A\). It exists for every \(A\), because \(\ell>k\) forces a nonzero kernel. Let \(J\) be any set of at most \(s\) scalar positions for a fixed \(s\). Then
\[
        \sup_{J:\,|J|\le s}\ 
        \mathbb E_A\operatorname{TV}\big((\bar\mu_A)_J,
                                         \nu_t^{\otimes |J|}\big)=o(1).     \tag{2}
\]
The supremum here is outside the expectation; we do not assert a simultaneous TV bound after choosing the positions from \(A\).

Here is a perturbation proof, including why a finite local coupling of weights does not invalidate the earlier tilt. Let \(h\) be any real function of these positions with \(|h|\le1\). Symmetrize it under global sign, since \(\bar\mu_A\) and \(\nu_t^{\otimes N}\) are sign-invariant. Change the block of weights on \(J\) from \(\prod_{i\in J}\beta_t(r_i)\) to
\[
   w_J(r_J)=\left(\prod_{i\in J}\beta_t(r_i)\right)
                  \frac{1+\delta h(r_J)}{1+\delta h(0)}                      \tag{3}
\]
for a sufficiently small fixed \(\delta>0\). This is a strictly positive even table with \(w_J(0)=1\). Its inverse Fourier table changes by \(O_s(\delta)\) in sup norm from that of the original product, which is uniformly bounded below. Hence the inverse is still a probability table with a uniformly positive floor. It follows also that the weights are at most one. Raising all block weights and the residual scalar weights to a common power \(\theta\) sufficiently close to one preserves this inverse positivity, by uniform positivity and continuity for the finite alphabet. This includes an arbitrary choice of positions and of \(h\).

Write \(D^\sharp_{A,\theta}\) for the surviving weight sum with the resulting positive weights raised to \(\theta\), and \(U^\sharp_\theta=q^{-kn}\) times their total sum over the full alphabet. The following three ingredients of the earlier tilt continue to hold.

1. The exact ideal first moment still has cost \(|I|^{-k}\) at each tuple generating ideal \(I\). The modified weights differ by at most a constant factor from the original, even after this tilt. Thus the proper-ideal expected weight is \(O(e^{-c n}\max(1,U^\sharp_\theta))\), by the strict soft base-block bound of the envelope note. Comparing the full uniform cost \(q^{-kn}\) against the exact first moment gives
   \[
           -q^{-kn}\le\mathbb E D^\sharp_{A,\theta}-U^\sharp_\theta
                     \le O(e^{-cn}\max(1,U^\sharp_\theta)).
   \]
2. Inverting the positive probability tables on the one modified block and the untouched scalar positions gives a nonnegative real-grid expectation. Its known origin contribution alone gives \(1+D^\sharp_{A,\theta}\ge U^\sharp_\theta\) for every design, exactly as in the scalar-product case.
3. Under the law proportional to the full-alphabet tilted weights, the negative log of the original weights is a sum of independent bounded energies, one from the modified block and the rest scalar. Its mean is at least \(c n\), because all but a fixed number of coordinates retain the original complete nondegenerate spectrum. Its variance is \(O(n)\). The proper-ideal contribution to the expected weight of any energy tail is bounded as in item 1.

For completeness these properties yield \(D^\sharp_{A,1}-U^\sharp_1=o(1)\) in \(L^1(A)\), uniformly in \(J,h\). Take \(\theta=1-C_1\log n/n\); the mean energy bound gives \(U^\sharp_\theta\ge n^2\) when \(C_1\) is large, since \(U^\sharp_1\) is bounded above and below by constants. Truncate the tilted weights at energy \(s_\theta+C_2\sqrt{n\log n}\), where \(s_\theta\) is their full-alphabet mean energy. Hoeffding makes the full-alphabet tilted tail \(O(n^{-3})\) for large \(C_2\). The remaining weights in the original sum are each at least \(e^{-(1-\theta)(s_\theta+C_2\sqrt{n\log n})}\) times the tilted weight. Taylor's formula for the log partition function with variance \(O(n)\) makes \(e^{-(1-\theta)(s_\theta+C_2\sqrt{n\log n})}U^\sharp_\theta=(1-o(1))U^\sharp_1\). The deterministic lower bound of item 2 and the expected tail bound control the mean lower deficiency; item 1 then controls the mean absolute error. This proves the assertion without independence of different annihilator tuples. The same assertion without modification also follows from the envelope theorem.

At \(\theta=1\) the exact identities from (3) are
\[
 \begin{split}
 (1+\delta h(0))D^\sharp_{A,1}-D_A&=\delta D_A\,\mathbb E_{\bar\mu_A}h,\\
 (1+\delta h(0))U^\sharp_1-U_n&=\delta U_n\,\mathbb E_{\nu_t^{\otimes N}}h .
 \end{split}
\]
Since \(D_A-U_n\to0\) in \(L^1(A)\) and \(U_n\) is bounded below, these identities give convergence of the locally tested marginals in mean uniformly for the indicated \(h,J\), by restricting first to \(D_A\ge u/2\). Applying this to all single-atom tests on at most \(q^s\) entries proves (2). The local positivity argument applies to any fixed-size coupled perturbation, not just products of one-coordinate tests.

## 3. Angular concentration for a fixed public design

The ordinary Fourier coefficients of \(F_{A,t}-G_t\) are \(e^{-t\|v\|^2}\) on the integer vectors \(v\) with \(0\ne v\bmod q\in\ker A^*\), and zero elsewhere. Dividing their normalized positive sum at zero by \(G_t(0)=\Theta(q^2t)^N\) gives exactly \(D_A\). Let \(\mu_A\) be the probability law on the surviving **integer** frequencies with weights proportional to \(e^{-t\|v\|^2}\). Its residue law is \(\bar\mu_A\), and conditional on the residues its integer coordinates are independent scalar weights \(e^{-t v_i^2}\) restricted to their given residue classes. Their conditional means \(a_t(r)\) are bounded odd functions of \(r\) (the denominator at each residue is uniformly positive), and their conditional second moments are bounded. In particular \(\mathbb E_{\nu_t}a_t=0\) and, for distinct \(i,j\),
\[
       \mathbb E_{\mu_A}v_i v_j
                        =\mathbb E_{\bar\mu_A}a_t(r_i)a_t(r_j).
\]
Equation (2) for two coordinates bounds the mean absolute value of each such cross moment by \(o(1)\), uniformly in \(i,j\), and their uniform boundedness then bounds the means of their squares by \(o(1)\). Diagonal second moments are bounded as well. For independent \(v,w\sim\mu_A\) conditional on \(A\), it follows that
\[
       \mathbb E_A\mathbb E_{\mu_A\otimes\mu_A}
                         (v\cdot w)^2/n^2
       =\frac1{n^2}\sum_{i,j}\mathbb E_A(\mathbb E_{\mu_A}v_i v_j)^2
                           \longrightarrow0 .                               \tag{4}
\]

For the Gaussian probe, the conditional mean of \(e^{2\pi i v\cdot Y^{\rm pr}}\) is \(e^{-\tau\|v\|^2/n}\). Its complex covariance with the corresponding character at \(w\), using conjugation on the second factor, is
\[
 e^{-\tau\|v-w\|^2/n}-e^{-\tau(\|v\|^2+\|w\|^2)/n}.
\]
Both exponents are nonpositive, so the absolute value is bounded by \(2\tau|v\cdot w|/n\) by the unit Lipschitz constant of the real exponential on \((-\infty,0]\). After averaging over \(\mu_A\otimes\mu_A\), (4) shows that the conditional variance over probes of the normalized character average tends to zero, in mean over \(A\). Finally \(D_A\to u\) in probability, so multiplying the character average by \(D_A\) preserves convergence to its conditional mean in joint probability (restrict to \(D_A\) bounded). We have proved
\[
 \frac{F_{A,t}(Y^{\rm pr})-G_t(Y^{\rm pr})}{G_t(0)}
     =\mathbb E_{\rm pr}\frac{F_{A,t}(Y^{\rm pr})-G_t(Y^{\rm pr})}{G_t(0)}
                           +o_{\Pr(A,Y^{\rm pr})}(1).
                                                                             \tag{5}
\]
No concentration of a supremum over all angular directions is inferred here.

## 4. The mean and the actual two-term shape

Put \(t'=t+\tau/n\). Gaussian convolution of the Fourier coefficients averages the numerator difference in (5) to \(F_{A,t'}(0)-G_{t'}(0)\). Its ratio to \(G_t(0)\) therefore has limit
\[
   \frac{G_{t'}(0)}{G_t(0)}D_A(t')
     \ \longrightarrow\ 
        e^{-\ell\tau m_q(t_*)}
          u\,e^{-\ell\tau[m_{\rm all}(t_*)-m_q(t_*)]}
      = u\,e^{-\ell\tau m_{\rm all}(t_*)}                                   \tag{6}
\]
in probability over \(A\). In fact the same soft-envelope theorem at \(t'\) gives \(D_A(t')-U_n(t')=o(1)\); the two scalar derivatives of \(\log\Theta(t)\) and \(\log\Theta(q^2t)\) are respectively \(-m_{\rm all}(t)\) and \(-m_q(t)\), proving the two factors.

For the reference and origin product themselves, near zero uniformly in compact positive time,
\[
 \log f_t(y)-\log f_t(0)=-2\pi^2 m_{\rm all}(t)y^2+O(y^4),\qquad
 \log g_t(y)-\log g_t(0)=-2\pi^2 m_q(t)y^2+O(y^4).
\]
On independent lifted probes, \(\sum_i(Y_i^{\rm pr})^2\to\ell\tau/(2\pi^2)\), and \(\sum_i(Y_i^{\rm pr})^4=O_{\Pr}(n^{-1})\). These statements also show that the local scalar expansions apply simultaneously with probability tending to one. Thus
\[
  G_t(Y^{\rm pr})/G_t(0)\to e^{-\ell\tau m_q(t_*)},\qquad
  B_t(Y^{\rm pr})/G_t(0)\to u\,e^{-\ell\tau m_{\rm all}(t_*)}.
\]
Combining with (5)–(6) and the nonzero limit of the denominator proves (1). At a declared image translation, the law of the displacement and every Fourier phase of the density difference are unchanged; \(G_t\) is periodic by the entire grid. This establishes precisely the stated translation scope. The Gaussian series for the two explicit predictors converge exponentially in precision on the compact time interval.

The [fixed-row pointwise window](ring-lwe-grid-pointwise-window.md) computes the origin extremum and the [growing-prime design-average shape](ring-lwe-growing-prime-design-average-shape.md) computes two terms after averaging over a design. Neither gives (5), requiring a distribution of nearby probes for a typical fixed design. The distinction is the local equilibrium of the surviving Fourier weights under finite coupled perturbations and the angular variance argument. The standard Fourier smoothing viewpoint is as in [Debris-Alazard–Ducas–Resch–Tillich](https://arxiv.org/abs/2205.10552). We do not claim a uniform two-term approximation at arbitrary supplied points or a procedure to locate the declared center, and there is no inference result or concrete parameter set.
