# An infinitely divisible many-copy cutoff for one shared random map

**Scope.** This compares two supplied forward laws. A public random map is applied to independent blocks. It is a statistical theorem, not an inversion or protocol result. Only an exactly bounded collision probability is assumed about the random map.

Fix a nonuniform distribution \(p\) on a finite support \(\mathcal X\), with one-site information \(V=-\log p(X)\), \(X\sim p\), of positive variance. The convention is natural logarithms. A block has \(m\) iid sites and probability \(p_m(x)=\prod_{i=1}^m p(x_i)\). Independently draw one random function \(A_m:\mathcal X^m\to[M_m]\) such that for distinct words
\[
             \Pr(A_m(x)=A_m(x'))\le 1/M_m.
\]
Uniform linear maps over a fixed finite field are an example. Apply this same map to \(B_m\) independent blocks. Given \(A_m\), compare the output product law to \(B_m\) independent uniform outputs; call its TV distance \(D_{A_m}\).

Write \(L_m=\log M_m\), \(\psi(u)=\log\mathbb E e^{uV}\). Choose a level for which \(\theta_m>0\) solves \(\psi'(-\theta_m)=L_m/m\), and assume
\[
 \theta_m\to\theta\in(0,1),\quad
 I_m=-\theta_m L_m/m-\psi(-\theta_m),\quad
 \sigma_m^2=\psi''(-\theta_m),\quad
       \frac{B_m e^{-mI_m}}{\sigma_m\sqrt{2\pi m}}\to\beta\in(0,\infty).
                                                                    \tag{1}
\]
In particular \(B_m\) is exponential in \(m\). If \(V\) is supported on a maximal arithmetic progression \(a+h\mathbb Z\), assume along the considered sequence that \(ma-L_m\) modulo \(h\) converges to a phase \(\varphi\) on the circle \(\mathbb R/h\mathbb Z\).

**Theorem.** Define a measure \(\nu\) on \((0,\infty)\), in the nonlattice and lattice cases respectively, by
\[
 \nu(dw)=\beta w^{-2-\theta}\,dw,\qquad
 \nu=\sum_{u\in\varphi+h\mathbb Z}\beta h\, e^{(1+\theta)u}\,\delta_{e^{-u}}.
\]
For a Poisson random measure \(N\) with intensity \(\nu\), set
\[
 Z=\lim_{\epsilon\downarrow0}
         \left(\int_{[\epsilon,\infty)}\log(1+w)\,N(dw)
                       -\int_{[\epsilon,\infty)} w\,\nu(dw)\right).
                                                                    \tag{2}
\]
The limit exists in probability, and \(\mathbb E e^Z=1\). For the public map and a full uniform benchmark batch, the conditional law of the batch likelihood ratio converges weakly to \(e^Z\) **in mean over the map**, in the sense of bounded Lipschitz tests. In particular
\[
               D_{A_m}\ \longrightarrow\ 1-\mathbb E\min(1,e^Z)
               \quad\hbox{in \(L^1\) over \(A_m\)}.                  \tag{3}
\]
The limit is strictly between zero and one. The lattice phase is retained in the limit. No such formula is asserted at or beyond \(\theta=1\).

This is a different regime from the [subexponential many-copy cutoff](shared-seed-module-many-copy-cutoff.md). Here a uniform output itself has an order-\(1/B_m\) probability of finding a heavy output bin. The test must keep the sizes of these marks and multiply the likelihoods across all outputs. It cannot classify a batch just by whether a heavy input occurred.

## 1. The conditional likelihood and its rare marks

For a word \(x\), define \(w_x=M_m p_m(x)\), its contribution to the likelihood ratio of a bin. Denote \(U=S_m-L_m\), where \(S_m=\sum_i V_i\); then \(w_X=e^{-U}\) under the input distribution. For fixed \(\epsilon>0\), call a word heavy if \(w_x\ge\epsilon\) and put
\[
        \nu_{m,\epsilon}
          =\frac{B_m}{M_m}\sum_{x:\,w_x\ge\epsilon}\delta_{w_x},
      \qquad p_{m,\epsilon}=\Pr_p(w_X\ge\epsilon).
\]
We will show
\[
 \nu_{m,\epsilon}\ \Rightarrow\
          \nu|_{[\epsilon,\infty)},\quad
 B_m p_{m,\epsilon}\to \int_{[\epsilon,\infty)}w\,\nu(dw),\quad
 \limsup_m B_m M_m\sum_{x:\,w_x<\epsilon}p_m(x)^2
                                    \le C\epsilon^{1-\theta},       \tag{4}
\]
whenever \(\epsilon\) is not a limit atom. These formulas follow from a simple tilted local limit, proved in §2.

For the moment assume (4). Let \(H_{A_m}\) and \(T_{A_m}\) be the output subdistributions from the heavy and light words, and let \(Q_m\) be the uniform output. Compare the true output distribution to the repaired distribution \(H_{A_m}+(1-p_{m,\epsilon})Q_m\). Its uniform component has mass \(1-p_{m,\epsilon}\to1\), so the chi-square divergence from the true single-output law to the repaired one has expectation over the map at most
\[
  (1-p_{m,\epsilon})^{-1}\,M_m\sum_{x:\,w_x<\epsilon}p_m(x)^2 .
\]
Indeed the denominator in each bin is at least \((1-p_{m,\epsilon})/M_m\). The numerator is the squared difference \(T_{A_m}-(1-p_{m,\epsilon})Q_m\). Centering this light subprobability and expanding squared bin masses, all off-diagonal pairs have collision probability at most \(1/M_m\), while diagonal pairs give the displayed bound. By Hellinger tensorization and Jensen in the map, the total variation cost on the entire \(B_m\)-batch has limsup at most \(C'\epsilon^{(1-\theta)/2}\). Both experiments use independent outputs *conditional* on the same map; no independent-map assumption is made.

To study the repaired batch likelihood under uniform outputs, first ignore bins containing two or more distinct heavy words. The probability that any of \(B_m\) uniform outputs hits such a bin is at most \(B_m/M_m\) times the number of heavy pairs colliding in the map. Its expectation in the map is bounded by
\[
       \frac{B_m}{M_m^2}\binom{\#\{x:w_x\ge\epsilon\}}2
                         =O_\epsilon(B_m^{-1}),
\]
since \(\nu_{m,\epsilon}\) has bounded total mass. Next, in each heavy bin keep at most one label \(x\). The distribution of the retained marks under a uniform output differs by TV at most the number of discarded labels divided by \(M_m\) from the idealized one-draw mark law
\[
    (1-\nu_{m,\epsilon}((0,\infty))/B_m)\delta_0
                           + \nu_{m,\epsilon}/B_m .
\]
A discarded-label count is bounded by the same colliding-pair count, so the expected batch mismatch cost is again \(O_\epsilon(B_m^{-1})\). These two couplings are valid even if the total number of collisions across all bins is large: the cost depends on the bins sampled by the benchmark, not on avoiding every collision in the map.

For independent draws \(W_b\) from the idealized law, the repaired batch log likelihood is therefore, in that coupled sense,
\[
        B_m\log(1-p_{m,\epsilon})
              +\sum_{b=1}^{B_m}\log(1+W_b/(1-p_{m,\epsilon})).
\]
Its limiting law is the expression in parentheses in (2) at this fixed cutoff. Indeed the drift tends to minus the second integral by (4); the independent mark law is an infinitesimal finite measure at rate \(1/B_m\), so its characteristic function raised to power \(B_m\) gives the Poisson characteristic function. More explicitly, for real \(t\) use
\[
 B_m^{-1}\int
     \big(e^{it\log(1+w/(1-p_{m,\epsilon}))}-1\big)\,\nu_{m,\epsilon}(dw)
\]
as the one-draw characteristic correction. The bracket is bounded; replacing its denominator by 1 costs \(o(1)\) after multiplication by \(B_m\), uniformly in \(w\), since the log difference is at most \(-\log(1-p_{m,\epsilon})\). Then use (4) and exponentiation. In particular bounded continuous tests of the repaired likelihood ratio converge in mean over the map, because outside a set of benchmark batches of mean probability \(o(1)\) the products can be coupled to that deterministic idealized law.

## 2. The tilted local calculation, including the lattice phase

Under the tilt \(p^{(\theta_m)}(x)=p(x)e^{-\theta_m V(x)-\psi(-\theta_m)}\), \(U=S_m-L_m\) is centered and has variance \(m\sigma_m^2\). If \(V\) is nonlattice, the locally finite measures
\[
              \sigma_m\sqrt{2\pi m}\,{\cal L}_{\theta_m}(U)
\]
converge against continuous compact tests to Lebesgue measure. In the lattice case they converge to \(h\sum_{u\in\varphi+h\mathbb Z}\delta_u\). We give details because the tilt varies and the local scale here is of constant width, not a vanishing-tilt central approximation.

For the nonlattice case, test first against a Schwartz function with compactly supported Fourier transform. On its frequency interval, the characteristic function of centered tilted \(V\) has absolute value bounded by a constant below 1 uniformly away from zero for all large \(m\), because the limiting tilt has the same support, and equality of modulus would require all phases on that support to agree. On a shrinking neighborhood of zero, Taylor expansion, with uniformly bounded remainder since the variable is bounded, gives the normal integral and the factor \(1/(\sigma_m\sqrt{2\pi m})\). One may use a small fixed neighborhood with a Gaussian majorant \(e^{-cm t^2}\) to justify dominated convergence there. Berry–Esseen also gives a uniform bound \(C/\sqrt m\) on the tilted probability of any unit interval, including intervals far from zero. Fourier-cut a smooth compactly supported test on successively larger frequency intervals; the approximations converge in Schwartz seminorms, so the uniform interval bound allows removal of the cutoff. Then approximate continuous compact tests by smooth ones with common compact support. In the lattice case use ordinary inversion on \([-\pi/h,\pi/h]\), separating the same neighborhood of zero; maximality of the span excludes any other modulus-one point there. Each allowed atom at bounded \(U\) has tilted probability \((h+o(1))/(\sigma_m\sqrt{2\pi m})\), uniformly on bounded intervals. The claimed moving support follows from \(U\in ma-L_m+h\mathbb Z\). These arguments give the indicated local statements directly.

The original law has density factor \(e^{-mI_m+\theta_m U}\) relative to the tilted law. The mark count of a set of words divided by \(M_m\) equals its expectation under the original source weighted by \(1/w_X=e^U\). This gives the vague limit for the full mark measure in \(u\)-coordinates \(\beta e^{(1+\theta)u}\,du\) or \(\beta h\sum_u e^{(1+\theta)u}\delta_u\); under \(w=e^{-u}\) it is exactly \(\nu\). On \([\epsilon,\infty)\), tails \(w\to\infty\) correspond to \(U\to-\infty\), where the tilted uniform-interval bound sums a geometric series, uniformly because \(\theta_m\) stays in a compact subset of \((0,1)\). This yields convergence of the finite measure in (4) and also convergence of its first moment there: in \(u\)-coordinates for the first moment the exponent is \(\theta_m u\), still positive. Excluding a limit atom at the cutoff justifies the truncation both times.

The light second moment is
\[
 B_m M_m\sum_{x:\,w_x<\epsilon}p_m(x)^2
   = B_m e^{-m I_m}
             \mathbb E_{\theta_m}[e^{-(1-\theta_m)U}
                                          1_{\{U>-\log\epsilon\}}].
\]
The tilted interval bound makes the right side at most \(C\epsilon^{1-\theta_m}\) for all large \(m\), by summing intervals to the right. Taking \(m\to\infty\) proves the last bound of (4). Note that \(M_m/B_m\) itself grows exponentially under (1): \(L_m/m-I_m\) tends to the strictly positive entropy of the tilted one-site law. The proof did not require \(B_m^2/M_m\to0\), nor an injective map on all heavy inputs.

## 3. Removing the cutoff and retaining the full distance

For either intensity, \(\int_0^1 w^2\nu(dw)<\infty\) and \(\int_1^\infty w\nu(dw)<\infty\). The first ensures the compensated small-jump log sum in (2) is Cauchy in \(L^2\) (use \(\log(1+w)\le w\)); the deterministic compensation gap \(\log(1+w)-w\) is integrable at zero. Large jumps have finite count almost surely and finite compensation. This constructs a real finite \(Z\). Moreover for a fixed \(1<t<1+\theta\), the cutoff variables \(Z_\epsilon\) satisfy
\[
      \mathbb E e^{tZ_\epsilon}
        =\exp\!\left(\int_{[\epsilon,\infty)}
                  ((1+w)^t-1-tw)\nu(dw)\right)\le C_t.
\]
The bracket is \(O_t(w^2)\) near zero and integrable at infinity at this \(t\), for both intensities. In particular \(e^{Z_\epsilon}\) is uniformly integrable; inserting \(t=1\) gives expectation exactly 1, hence \(\mathbb E e^Z=1\). The random variable is nonconstant because the Poisson log sum has variance \(\int(\log(1+w))^2\nu(dw)>0\) (finite also at infinity).

Under the uniform benchmark, the mean absolute likelihood difference between the true batch and the repaired one is twice their TV. Thus the estimate after (4) controls convergence of bounded Lipschitz tests of the **true** likelihood ratio, not just its truncated version. First let \(m\) grow for fixed \(\epsilon\), then let \(\epsilon\downarrow0\) avoiding atoms. The Poisson limit converges by (2), and the first estimate tends to zero since \(\theta<1\). This proves the asserted quenched convergence in mean. With the bounded Lipschitz test \(l\mapsto\min(1,l)\) on nonnegative reals, the exact TV identity \(d_{\rm TV}=1-\mathbb E_Q\min(1,L)\) gives (3). A real finite nonconstant \(Z\) with \(\mathbb E e^Z=1\) gives a distance strictly between zero and one. The joint average with the seed included shares its seed marginal and therefore has the same limit. No deterministic-seed infimum is asserted.

One can also see the approach to the earlier subexponential profile at the level of the limiting law, not as a uniform two-parameter result. In the nonlattice family let \(\beta=\lambda\theta\) and then \(\theta\downarrow0\) for fixed \(\lambda>0\). The compensated fluctuations of jumps below 1 and their deterministic gap vanish, bounded by \(O(\beta/(1-\theta))\) for their variance and gap. The count of jumps above 1 tends to zero in probability, but their deterministic compensation is \(-\beta/\theta=-\lambda\). Thus \(Z\to-\lambda\) in probability while the TV profile tends to \(1-e^{-\lambda}\). This is consistent with the Gumbel shape when \(\lambda=e^{-z}\); the fixed positive-\(\theta\) result instead retains the entire jump-size distribution. It does not interchange the \(m\) and \(\theta\) limits.

## Prior work and replay

- [Chung–Mitzenmacher–Vadhan](https://theoryofcomputing.org/articles/v009a030/) gives shared-map block-source bounds; [Hayashi](https://arxiv.org/abs/1010.1358) studies universal hashing error exponents. The local tilted asymptotic is classical in the line of [Chaganty–Sethuraman](https://digitalcommons.odu.edu/mathstat_fac_pubs/79/); a direct local proof for this fixed finite support is included. The marginal large-deviation exponent alone does not determine (2)–(3).
- The [one-output binary primal window](binary-hash-primal-windows.md) gives a compensated Poisson law for rescaled single-bin fluctuations in a different threshold, near the shell with order-one number of words per bin. Here individual **order-one likelihood jumps in a uniform output** occur with probability of order \(1/B_m\) and their log contributions govern a full product of likelihoods; the word collision estimate requires only 2-universality, not the single-bin moment independence argument.
- The earlier [subexponential many-copy theorem](shared-seed-module-many-copy-cutoff.md) allows general finite modules and classical side information, but at a vanishing tilt, where the uniform hits of heavy labels vanish. The present theorem instead assumes a fixed positive tilt and finite iid one-site information without side information. Neither implies a guarantee for exponentially many copies outside the stated window or for a specific scheme.
- The adjacent standard-library checker tests lattice mark normalization, exact finite shared-map light repair and collision bounds, and finite cutoff Poisson moment identities; it is not a numerical proof of the limiting theorem.
