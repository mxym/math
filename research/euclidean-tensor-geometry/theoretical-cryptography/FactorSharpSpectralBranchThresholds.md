# Sharp ordered spectral-threshold branches in the high-variance regime

Let \(\rho\) be a product input on bounded-dimensional sites. Fix the maximum locality \(k\), a number \(r\) of measurements, a fixed target error \(0<\epsilon<1/4\), and a bound \(W_0\) on the optional intermediate unitary source action. For the \(j\)-th measurement let \(H_j\) be any supplied \(k\)-local Hermitian observable, with mean \(\mu_j\), strictly positive product-state variance \(f_j^2\), and full site incidence \(\lambda_j\) as in [the fixed-locality Gaussian law](FactorFixedLocalityGaussianLaw.md). Set \(A_j=(H_j-\mu_j I)/f_j\). The prescribed successful outcome has sharp projector \(P_j=\mathbf 1_{A_j\le x_j}\), where \(x_j\) is an arbitrary moving threshold supplied as part of the input.

**Theorem.** There is a positive \(\delta_0=\delta_0(d,k,r,\epsilon,W_0)\) such that under the promises
\[
             \max_j\lambda_j/f_j\le\delta_0
\tag{1}
\]
and the unitary action bounds stated below, the unnormalized probability of the specified ordered Lüders branch can be estimated to additive \(\epsilon\) in deterministic polynomial bit time. The \(A_j\)'s need not commute and there need be no spectral gaps at their thresholds. The result is uniform even if their Gaussian covariance is singular.

Between measurements one may optionally apply any polynomially described ordered list of unitaries \(e^{it B}\) with centered \(k\)-local Hermitian \(B\) (an uncentered scalar is irrelevant to the probability). The sum of \(|t|\sqrt{\operatorname{Var}_\rho B}\) over these unitaries must be at most \(W_0\), and the sum of \(|t|\lambda_B\) at most \(\delta_0\). No separate bound on the number of unitary factors is needed. With no such unitaries the desired probability on a pure product is \(\|P_r\cdots P_1u\|^2\). A mixed product is treated by local purification. The dependence of \(\delta_0\) on \(r,\epsilon,W_0\) is not asserted efficient, and the result does not concern normalization by rare branch probabilities. It is a restricted deterministic algorithm, not a resolution of P versus BQP.

The key point is that only unitary Fourier words have to be shown to shift a marginal Gaussian regularly. It is not necessary to presume anti-concentration in an arbitrary postselected state, whose dependence on previous sharp projections could be severe.

## 1. A shifted normal estimate for each unitary Fourier history

Work first on a pure product \(u\). Let \(A\) be one of the normalized observables in (1), and let \(V\) be any product of unitary factors from an allowed history: its factors may include \(e^{itA_i}\) with bounded aggregate absolute times, and optional physical unitary factors. Let \(W\) bound the total source action of \(V\) and \(C_0\delta\) its total incidence action, where \(W,C_0\) are fixed and \(\lambda_A\le\delta\) with \(\delta\le1\). This includes all the histories prepared below. The characteristic function of the spectral measurement of \(A\) on \(Vu\) is
\[
                         \chi(t)=\langle u,V^\dagger e^{itA}V u\rangle .
\tag{2}
\]
Apply [the ordered Gaussian fluctuation theorem](FactorOrderedGaussianFluctuations.md) to this word. In its complex quadratic form, the \(V^\dagger V\) contributions at \(t=0\) cancel, and the real part as a function of \(t\) is exactly \(t^2\), since the two source-vector sums from \(V^\dagger,V\) cancel. If \(V=\prod_a e^{it_a B_a}\), the cross terms with the inserted \(A\) give the Gaussian
\[
          \chi_{\rm g}(t)=\exp(-t^2/2+i t m_V),\qquad
             m_V=2\sum_a t_a\,\operatorname{Im}
                                     \langle B_a u,A u\rangle,\quad
                              |m_V|\le2W .
\tag{3}
\]
Indeed the term from the earlier inverse factor is
\(2(-t_a)t\langle B_a u,A u\rangle\), and the term from the later factor is its reversed-order covariance with \(+t_a\). The constant form for the inverse word cancels by successively removing matching adjacent inverse pairs, since their cross terms with every remaining letter cancel. This fixes the phase convention even for repeated or dependent observables.

For any fixed \(K>0\), the actions in (2) are bounded by \(2W+K\) and \((2C_0+K)\delta\) for \(|t|\le K\). Hence the ordered theorem gives
\[
                 \sup_{|t|\le K}|\chi(t)-\chi_{\rm g}(t)|
                                      \le C_{W,C_0,K}\delta.
\tag{4}
\]
For integrability at zero one also has
\[
          |\chi(t)-\chi_{\rm g}(t)|\le C_{W,C_0}|t|.
\tag{5}
\]
In fact \(|\chi(t)-1|\le |t|\|A Vu\|\) by the spectral theorem. The bounded-band sector norms in [the single-observable proof](FactorFixedLocalityGaussianLaw.md) give
\(\|A\xi\|\le C[\|(M+1)^{1/2}\xi\|+\delta\|(M+1)\xi\|]\).
The ordered theorem's excitation moment estimate on \(Vu\) bounds this by a constant depending on \(W,C_0\). The Gaussian has first absolute moment uniformly bounded by (3). This proves (5).

By Esseen smoothing, (4)–(5) bound the Kolmogorov error in (2) from \(N(m_V,1)\) by
\[
              \frac{C}{K}
                   +C_{W,C_0,K}\delta\bigl(1+\log(1/\delta)\bigr)
\tag{6}
\]
for sufficiently small \(\delta>0\). This can be made smaller than any prescribed constant by first picking \(K\) and then \(\delta\). It is uniform over all such histories and all threshold locations, not a statement about a limiting covariance matrix for a fixed list. In particular any closed interval of width \(2w\) has probability at most \(2w/\sqrt{2\pi}+2d_{\rm K}\); left limits in the CDF justify this also at atoms of the finite-system law. Outside \([-B,B]\) the probability is at most the corresponding shifted Gaussian tail plus \(2d_{\rm K}\).

## 2. Smooth each threshold with a global contraction

For a prospective measurement \(j\), choose constants \(B_j,w_j>0\) and define a scalar function in \([0,1]\) which equals the sharp step outside the \(w_j\)-strip about \(x_j\) on \([-B_j,B_j]\), with a linear ramp in the strip. Extend it linearly through the remaining pieces of the period interval \([-2B_j,2B_j]\) to the common endpoint value \(1/2\). This is continuous periodic and uniformly Lipschitz in the angular coordinate, bounded by \(C(1+B_j/w_j)\), including when the threshold is far outside the interval. The extension matters only on the tail, but periodicity makes a stable finite Fourier approximation simple.

Take its degree-\(N_j\) Fejér mean \(q_j(x)\), a real trigonometric polynomial of periods \(4B_j\). The kernel is nonnegative and normalized, so
\[
       0\le q_j(x)\le1\ \text{on all real }x,\qquad
       q_j(x)=\sum_{a=-N_j}^{N_j}c_{j,a}
                                  \exp(i a\pi x/(2B_j)),\quad |c_{j,a}|\le1.
\tag{7}
\]
Choose \(N_j\) for any desired uniform error from the ramp function. For an explicit bound, split the Fejér convolution at angular distance \(N_j^{-1/2}\). The local error is bounded by this distance times the angular Lipschitz constant, and the remaining kernel mass is \(O(N_j^{-1/2})\) using its elementary \(O(1/(N_j\theta^2))\) tail. This yields a uniform constructive degree bound independent of the threshold position. All these scalar polynomials remain **operator contractions**, not only contractions on the central spectral interval.

Here is a noncircular choice of parameters. Suppose all earlier \(q_i\), \(i<j\), have already been chosen, with
\[
       M_{j-1}=\prod_{i<j}(2N_i+1),\qquad
       W_{j-1}=W_0+\sum_{i<j} N_i\pi/(2B_i).
\]
Expand the earlier smoothed operators and the given intermediate unitary factors to the right of step \(j\). Each resulting unitary word has source action at most \(W_{j-1}\), and its incidence action is bounded by
\(\delta_0(1+\sum_{i<j}N_i\pi/(2B_i))\). The absolute coefficient sum is at most \(M_{j-1}\). Put
\(\eta_j=\epsilon/(8r M_{j-1})\). Choose \(B_j\) greater than \(2W_{j-1}\) so that the Gaussian tail beyond it is at most \(\eta_j^2/16\) for every \(|m_V|\le2W_{j-1}\), for instance by the variance-one Chebyshev bound with enough slack. Choose \(w_j\) so small that the Gaussian strip mass is at most \(\eta_j^2/16\), and \(N_j\) large enough that the Fejér uniform error is at most \(\eta_j/4\). Use (6), after all constants have been chosen, to make the needed CDF error at most \(\eta_j^2/32\) for these earlier histories. The bad strip and outer tail probabilities on each \(Vu\) are then small enough that spectral calculus gives
\[
                         \|(P_j-q_j(A_j))Vu\|\le\eta_j .
\tag{8}
\]
To see the norm bound, on the complement of both bad sets the scalar discrepancy is at most \(\eta_j/4\); everywhere it is at most one by (7). The construction of \(q_j\) thus depends on earlier degrees and a uniform \(W_0\), but not on an unknown distribution of a measured state. Pick a final \(\delta_0>0\) satisfying all finitely many requirements (6).

## 3. Evaluate the smoothed branch using the full ordered covariance

Write \(Q_j=q_j(A_j)\). In the comparison between the exact branch vector and its smoothed analogue, telescope the changes one at a time with exact projectors and exact unitaries on the **left** and the earlier smoothed operations to the **right**. This places each difference \(P_j-Q_j\) on a linear combination of the unitary histories just analyzed. The left factors have norm at most one and (8), together with the earlier coefficient sum, bounds that contribution by \(M_{j-1}\eta_j\). The full vector difference is at most \(\epsilon/8\); both full vectors have norm at most one. The squared probability difference is consequently at most \(\epsilon/4\). This argument never asserts that the distribution in a normalized branch of the previous sharp projectors is Gaussian.

If the smoothed branch product is \(B_{\rm sm}\), its squared norm is \(\langle u,B_{\rm sm}^\dagger B_{\rm sm}u\rangle\). By (7) this expands into signed-time unitary words. There are at most \(\prod_j(2N_j+1)^2\) summands, with the same bound on the absolute coefficient sum. This depends only on the fixed \(d,k,r,\epsilon,W_0\), not on the system size or the input threshold positions. Every word has total source time bounded by \(2W_0+2\sum_j N_j\pi/(2B_j)\), and total incidence action bounded by \(\delta_0\) times a fixed constant. Apply the ordered Gaussian fluctuation theorem to each word, keeping its **complex ordered covariance**. By decreasing \(\delta_0\) further, the total additive replacement error is at most a fixed fraction of \(\epsilon\). This gives the estimator, without having to choose a canonical representation for a possibly singular Gaussian covariance.

The coefficients in (7) are integrals of a fixed-size piecewise linear periodic function and can be calculated explicitly to polynomial bit precision. Normalized thresholds and covariances use the positive square roots of actual variances. With polynomial-bit rational local data these variances and means are exact product contractions over support unions of size at most \(2k\); logarithms of nonzero variance scales are polynomially bounded by the bit descriptions. Standard algebraic local data with polynomial relative precision bounds can likewise be supplied. Evaluation of the ramp coefficients is stable against small threshold rounding because the ramp is Lipschitz in its threshold with a fixed constant. The model may use rational time descriptions with standard polynomial-bit phase computations for the Fourier factors. Covariances for a polynomial list of intermediate unitaries remain computable in polynomial time, and the number of Fourier expansions depends only on the fixed parameters. Allocate the remaining error budget to numerical coefficient and exponent evaluation, and take the real part clamped to \([0,1]\). Purification of each mixed input site preserves all the probabilities, moments and incidence promises with a bounded local dimension increase.

Quantum central limit theorems for noncommuting observables are well established, e.g. [Jakšić–Pautrat–Pillet](https://web.ma.utexas.edu/mp_arc/c/09/09-187.pdf) in an IID framework. The preceding [ordered fluctuation estimate](FactorOrderedGaussianFluctuations.md) itself concerns smooth unitary factors. The further point here is a finite accuracy algorithm for **sharp sequential effects on arbitrary dense fixed-locality lists**, using estimates on unitary histories and threshold smoothing without requiring gaps or a theorem on arbitrary conditional states. It claims no equivalence between a sequence of quantum measurements and a joint classical measurement of the marginal Gaussians.

The companion tests check the sign-sensitive displaced covariance, the ordered contraction telescoping identity, and the scalar Fejér construction using exact finite fixtures.
