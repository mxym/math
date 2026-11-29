# Exact binary Gaussian comparison in the growing-separation window

Let \(P_{z,\tau}=N(z,\tau^2)\) and let \(D_{z,\sigma}\) be the law on \(\mathbb Z\) with masses proportional to \(\exp(-(j-z)^2/(2\sigma^2))\). Fix the supplied two-point set \(z\in\{0,m\}\), with a positive integer \(m\). The question is whether **one** Markov kernel, independent of the chosen state \(z\), maps both \(P_{z,\tau}\) to the corresponding \(D_{z,\sigma}\) exactly. Write \(\tau_*(\sigma,m)\) for the largest feasible positive \(\tau\). The kernel, when it exists, may depend on \(m,\sigma,\tau\).

**Theorem.** Put \(\nu=m/\sigma^2\) and
\[
 W(\nu)=\frac{8}{\nu^2}\log\!\frac{\sinh(\nu/4)}{\nu/4},
 \qquad W(0)=\frac1{12}.
\]
Then
\[
 \sup_{m\ge1}\frac{\big|\sigma^2-\tau_*(\sigma,m)^2-W(m/\sigma^2)\big|}
                          {\min\{1,\sigma^2/m\}}\longrightarrow 0
 \qquad(\sigma\to\infty).                                      \tag{1}
\]
In particular, \(m=o(\sigma^2)\) gives the gap \(1/12+o(1)\), \(m/\sigma^2\to\nu\in(0,\infty)\) gives the gap \(W(\nu)+o(1)\), and \(m/\sigma^2\to\infty\) gives the equivalent \(2\sigma^2/m\). Here \(\sigma^2\) is the discrete Gaussian's nominal variance parameter, not its exact second moment. That distinction is important if \(m\) is so large that the claimed gap is smaller than the exponentially small difference between the two.

The repository's [fixed-separation theorem](binary-gaussian-exact-width.md) already derives the first constant for fixed \(m\) and proves a stronger additional term there. It does not assert uniformity in growing \(m\). This note proves the crossover, including relative accuracy on the far side, by an all-threshold normal-quantile expansion. It does not identify an exact worst vertex at finite \(\sigma\), give an efficient realization of the Markov kernel, or assert that a single kernel works on larger sets of states.

## 1. Binary comparison and the exact endpoint

Write \(Q=1-\Phi\) and \(\phi=\Phi'\) for the standard normal tail and density. Set \(h=1/\sigma\),
\[
 q_{k,h}=D_{0,1/h}(\{j:j>k\}),\qquad z_{k,h}=Q^{-1}(q_{k,h}).
\]
Under the shifted output distribution the same event has probability \(q_{k-m,h}\). The likelihood ratio of the output experiment is strictly increasing in the integer \(j\). Its upper receiver-operating characteristic (power at fixed false-positive probability) is thus the polygon with vertices \((q_{k,h},q_{k-m,h})\) and endpoints \((0,0),(1,1)\): a randomized threshold test interpolates each edge. The input upper characteristic is the concave function
\[
 x\ \longmapsto\ Q(Q^{-1}(x)-m/\tau).
\]
It lies above the entire output polygon if and only if it lies above all vertices. This condition is precisely \(m/\tau\ge z_{k,h}-z_{k-m,h}\) for every \(k\). By the binary Blackwell theorem it is necessary and sufficient for the common kernel. One way to see sufficiency in this setting is to take the supremum of power minus \(b\) times size for every \(b\ge0\); this is \(\mathbb E[(L-b)_+]\) for the likelihood ratio \(L\) under the base law. The resulting stop-loss inequalities give convex order of the two likelihood ratios (both of mean one). Strassen's theorem couples the ratios so that the conditional expectation of the input ratio given the output ratio is the output ratio. The conditional law from the input to output ratio, followed by the inverse output likelihood-ratio map, realizes both output laws: the ratio conditional expectation is exactly the change of measure for the second law.

Consequently
\[
 \tau_*(\sigma,m)=\frac{m}{\sup_{k\in\mathbb Z}(z_{k,h}-z_{k-m,h})}.       \tag{2}
\]
The supremum in the denominator is positive and finite. Positivity holds at any vertex. For finiteness with fixed \(h\), the tail sum at \(k\to+\infty\) is the first Gaussian mass times \(1+o(1)\), so
\(-\log q_{k,h}=(k+1)^2h^2/2+O_h(1)\). The normal tail satisfies \(-\log Q(z)=z^2/2+O(\log z)\) as \(z\to+\infty\). Comparing these estimates first gives \(z_{k,h}\sim (k+1)h\) and then \(z_{k,h}-(k+1)h=o(1)\). As \(k\to-\infty\) use \(z_{-k-1,h}=-z_{k,h}\), from symmetry. Hence the gaps tend to \(mh\) at both ends for fixed \(h,m\). Endpoint feasibility in (2) follows from the non-strict comparison; it does not require a maximizing vertex.

## 2. A uniform normal-quantile calculation

Define
\[
 S_h=h\sum_{j\in\mathbb Z}\phi(jh),\qquad
 F_h(a)=\frac{h}{S_h}\sum_{j\ge0}\phi(a+(j+1/2)h),\qquad
 z_h(a)=Q^{-1}(F_h(a))\quad(a\ge0).
\]
The normalization and half-grid Poisson formulas give \(S_h=1+O(e^{-c/h^2})\) and \(z_h(0)=O(e^{-c/h^2})\) as \(h\downarrow0\), for a numerical \(c>0\). In fact \(h\sum_{j\in\mathbb Z}\phi((j+1/2)h)=1+O(e^{-c/h^2})\), and \(F_h(0)\) is half of this divided by \(S_h\). For \(k\ge0\), \(z_{k,h}=z_h((k+1/2)h)\). Use the reflection identity for negative \(k\).

Let
\[
 L(u)=\log\frac{\sinh(u/2)}{u/2},\qquad
 G(u)=\frac{uL'(u)-L(u)}{u^2}\quad (u>0),\qquad G(0)=1/24.
\]
We will prove both
\[
 \begin{split}
 \sup_{a\ge0}\big|h^{-2}(z_h'(a)-1)-G(ah)\big|&=o(1),\\
 \sup_{a\ge0}\big| h^{-1}(z_h(a)-a)-L(ah)/(ah)\big|&=o(1),       \tag{3}
 \end{split}
\]
where \(L(u)/u\) is extended by zero at \(u=0\). These are expansions of quantiles, not additive approximations of tiny tail probabilities.

**Bounded \(a\).** Midpoint Euler–Maclaurin gives, uniformly on compact intervals,
\[
 F_h(a)=Q(a)+h^2\phi'(a)/24+O(h^4),\qquad
 F_h'(a)=-\phi(a)+h^2\phi''(a)/24+O(h^4).
\]
Here the midpoint correction in the sum of a half-line profile \(f\) is \(+(h^2/24)f'(0)\); the error is bounded by a constant times \(h^4(|f'''(0)|+\|f^{(4)}\|_1)\). This is the shifted formula with \(B_2(1/2)=-1/12\). Taylor's formula for \(Q\) gives \(z_h(a)=a+ah^2/24+O(h^4)\); substitution into \(z_h'=-F_h'/\phi(z_h)\) gives \(1+h^2/24+O(h^4)\), proving both assertions on compact intervals.

**Unbounded \(a\).** Put \(u=ah\), \(B_h(a)=\log(Q(a)/F_h(a))\), and \(\lambda(a)=\phi(a)/Q(a)\) (the normal hazard rate). Differentiating and integrating the defining equation for \(z_h\) gives
\[
 \int_a^{z_h(a)}\lambda(t)\,dt=B_h(a),\qquad
 z_h'(a)=\frac{\lambda(a)+B_h'(a)}{\lambda(z_h(a))}.              \tag{4}
\]
Repeated integration by parts in \(Q(a)\) yields \(\lambda(a)=a+a^{-1}+O(a^{-3})\); its exact derivative \(\lambda'=\lambda(\lambda-a)\) therefore tends to one. Cancelling \(\phi(a)\) in the two normal tails, \(B_h(a)\) is the logarithm of the ratio of the integral of \(e^{-ay-y^2/2}\) on \(y\ge0\) to its midpoint mesh sum (including the factor \(h\)), plus \(\log S_h\). In particular \(B_h'(a)\) is the mesh mean of \(y\) minus the continuous mean under these respective weights.

We take \(a\to\infty\) and consider every possible limit of \(u\) in \([0,\infty]\).

* If \(u\to0\), rescale \(y=v/a\) and introduce \(f_0(v)=e^{-v-v^2/(2a^2)}\) and \(f_1(v)=v f_0(v)\). Write \(I_i\) for their integrals and \(J_i\) for their midpoint sums of mesh \(u\), including the mesh factor. Then \(I_0,I_1\to1\) and
  \[
  J_0=I_0-u^2/24+O(u^4),\qquad J_1=I_1+u^2/24+O(u^4).
  \]
  The remainder constants are uniform for \(a\ge1\): each derivative through order four is bounded by a fixed polynomial in \(v\) times \(e^{-v}\). Thus \(B_h(a)=u^2/24+o(u^2)\) and \(aB_h'(a)=J_1/J_0-I_1/I_0=u^2/12+o(u^2)\). The exponentially small \(\log S_h\) term is \(o(u^2)\) here since \(a\to\infty\). By (4), \(z_h-a\sim u^2/(24a)\) and \(\lambda(z_h)-\lambda(a)\sim z_h-a\). Indeed the positive \(B_h\) first gives \(0\le z_h-a=O(B_h/a)\) from \(\lambda(t)\ge t\) on \(t>0\), and \(\lambda(t)/a\to1\) uniformly on that interval; then use \(\lambda'\to1\). Dividing the derivative difference in (4) by \(h^2=u^2/a^2\) gives the limit \(1/24\). Also \((z_h-a)/h\sim u/24\to0\).
* If \(u\to v_0\in(0,\infty)\), the same integral-to-mesh comparison has \(I_0,I_1\to1\), \(J_0\to v_0/(2\sinh(v_0/2))\), and \(J_1/J_0\to(v_0/2)\coth(v_0/2)\), by dominated convergence in the geometric sums. Hence \(B_h(a)\to L(v_0)>0\) and \(aB_h'(a)\to v_0L'(v_0)\). Again \(z_h-a\sim B_h/a\) and \(\lambda(z_h)-\lambda(a)\sim z_h-a\). Equation (4) gives the derivative limit \(G(v_0)\) after subtracting one and dividing by \(h^2\), and the scaled shift tends to \(L(v_0)/v_0\).
* If \(u\to\infty\), the ratio of consecutive mesh weights is at most \(e^{-u}\), so the mesh sum is \(h e^{-u/2-h^2/8}(1+O(e^{-u}))\) and its mean is \(h/2+O(he^{-u})\). The continuous integral is \(a^{-1}(1+O(a^{-2}))\) and its mean is \(O(a^{-1})\), by scaling by \(a\). In particular \(B_h(a)=u/2-\log u+O(h^2+a^{-2}+e^{-u})+\log S_h\) and \(B_h'(a)=O(h+a^{-1})\). Equation (4) first gives \(z_h-a=O(h)\), since \(B_h>0\) ultimately, then \((z_h-a)/h\to1/2\), since \(\lambda(t)/a\to1\) on the integration interval. The derivative correction is \(O(h/a)=o(h^2)\). These are the claimed limits because \(L(u)/u\to1/2\) and \(G(u)\to0\).

These cases imply the two suprema in (3): any contradicting sequence \(h\downarrow0,a\ge0\) has a subsequence with bounded \(a\), or with \(a\to\infty\) and \(ah\) tending to an extended-real limit. Both comparisons have been proved in each case.

## 3. Taking all polygon vertices, including supercritical separation

The function \(G\) is extended evenly. It is positive and strictly decreasing for \(u>0\), because
\[
 G(u)=\int_0^1 s L''(su)\,ds,\qquad
 L''(u)=u^{-2}-\tfrac14\operatorname{csch}^2(u/2)>0
\]
and \(L''\) is strictly decreasing. To verify the latter, \(L'''(u)<0\) is equivalent, at \(x=u/2>0\), to \(\sinh^3x>x^3\cosh x\). Compare their power series using \(\sinh^3x=(\sinh(3x)-3\sinh x)/4\). At degree \(2j+1\), \(j\ge1\), the desired coefficient inequality is
\[
 3^{2j+1}-3\ \ge\ 4(2j+1)(2j)(2j-1).
\]
Equality holds for \(j=1,2\); thereafter the left grows by a ratio greater than \(9\), and the right by a ratio less than \(9\). This proves strictness and also makes clear that no numerical monotonicity test is needed. At zero one has \(L(u)=u^2/24+O(u^4)\). The function \(G\) is continuous on the whole line, bounded, and tends to zero at both ends.

To handle the discrete reflection at zero, first extend \(z_h(a)-z_h(0)\) oddly from \(a\ge0\) and call the extension \(Z_h\). At the grid \(a_k=(k+1/2)h\), the values of \(Z_h(a_k)\) and \(z_{k,h}\) differ by at most \(|z_h(0)|\). The uniform derivative statement in (3) gives
\[
 \frac{Z_h(a_k)-Z_h(a_{k-m})}{mh}
  =1+h^2\left(\frac1\nu\int_{ha_{k-m}}^{ha_k}G(u)\,du+o(1)\right)
\]
with a uniform error over \(k,m\). For the second statement in (3), let \(H(u)=L(u)/u\) on \(u>0\), extended oddly through zero. Then \(H'=G\) and \(H\) has limits \(\pm1/2\) at the two ends. The uniform shift statement gives the same integral formula, now with error \(o(1)/\nu\) in the parentheses, since the integral is \(H(ha_k)-H(ha_{k-m})\). The exponentially small grid seam discrepancy contributes at most \(O(e^{-c/h^2}/(mh^3))\) inside the parentheses. It is negligible both uniformly in \(m\ge1\) and after multiplication by \(\nu=mh^2\). Thus for the actual \(z_{k,h}\) the error is \(o(1)\min(1,1/\nu)\).

Among intervals of given length \(\nu\), the integral of the even decreasing function \(G\) is maximal on the centered interval: the derivative with respect to displacement from center is the right endpoint value minus the left endpoint value. The closest grid interval allowed above differs from the centered interval by a translation of size at most \(h^2/2\). Its normalized integral differs by \(o(1)\) uniformly in \(\nu\), by uniform continuity of \(G\), and by \(O(h^2)/\nu\) using the sup norm to bound the symmetric difference in intervals. Therefore
\[
 \frac{\sup_k(z_{k,h}-z_{k-m,h})}{mh}
 =1+h^2\left(M(\nu)+o(1)\min(1,1/\nu)\right),\qquad
 M(\nu)=\frac{2H(\nu/2)}{\nu}
       =\frac{4L(\nu/2)}{\nu^2}.                              \tag{5}
\]
All error factors tending to zero in (5) are independent of \(m\). Since \(M=O(\min(1,1/\nu))\), substituting into (2) and expanding the inverse square gives \(\sigma^2-\tau_*^2=2M(\nu)+o(1)\min(1,1/\nu)\). This is (1). The values at zero and infinity follow from the small-\(u\) expansion of \(L\) and \(L(u)/u\to1/2\). In particular the supercritical equivalent follows from the shift estimate as well as the derivative estimate; an absolute \(o(1)\) would not justify that equivalent.

## Sources, checks and scope

- [Blackwell, Equivalent Comparisons of Experiments](https://doi.org/10.1214/aoms/1177729032), [Strassen, The Existence of Probability Measures with Given Marginals](https://doi.org/10.1214/aoms/1177700153), and [Dong, Roth and Su, Gaussian Differential Privacy, arXiv v3, §2.3 and Theorem 2.10](https://arxiv.org/html/1905.02383v3) provide the binary comparison background. The elementary shifted summation formula used here is the Bernoulli-polynomial Euler–Maclaurin formula; see [DLMF §2.10](https://dlmf.nist.gov/2.10).
- [Awan and Ramasethu, Optimizing Noise for f-Differential Privacy via Anti-Concentration and Stochastic Dominance, JMLR 25(351), Examples 8 and 10](https://jmlr.org/papers/v25/23-1624.html) distinguish the rounded Gaussian and discrete Gaussian, show that at nominal unit scale the latter does not attain the equal-scale Gaussian benchmark for unit shift, and discuss a possible different calibration. The present result computes the sharp asymptotic admissible input variance for the exact discrete mass and allows unbounded \(m\). The ROC criterion itself is an application of known comparison theory, not a novelty claim.
- In the \(g_t(x)\propto e^{-\pi x^2/t^2}\) convention of the repository's fixed-pair theorem, the fixed-pair constant is \(2\pi/12=\pi/6\). See also the [all-lattice obstruction](exact-gaussian-four-thirds-obstruction.md) for the different requirement of a single kernel over every lattice center. The two-state result does not imply the all-state result and has no sampler, efficiency, security or deployment implication.
- Run the adjacent verifier with Python 3, NumPy, SciPy and mpmath. The series inequalities have an exact integer replay. Multiscale midpoint derivatives, the profile integral identity and a bounded collection of polygon vertices receive numerical checks; the infinite-domain expansion and the comparison over all vertices are proved above, not inferred from numerical tests.
