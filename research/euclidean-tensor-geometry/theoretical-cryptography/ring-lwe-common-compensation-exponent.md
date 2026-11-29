# Sharp cost of a common Gaussian compensation law in the spherical Ring-LWE comparison

This note isolates the covariance-compensation comparison in [Lyubashevsky–Peikert–Regev, Theorem 5.2 and Lemma 5.16](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf) and [Peikert–Regev–Stephens-Davidowitz, Lemma 7.2](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf). Their proofs use a common Gaussian draw to assign inverse-polynomial probability to events of inverse-polynomial probability under the ideal, error-dependent compensation law. We prove the exact worst-event exponent at the transition, even when the common proposal may be any probability law. A midpoint Gaussian is optimal to leading order. The fourth-root loss is unavoidable for this **universal event comparison**, not necessarily for the oracle reduction or for Ring-LWE itself.

## 1. The comparison and its exact exponent

Use independent Gaussian blocks, indexed by \(1\le j\le m\), of real dimensions \(r_j\ge1\). Write \(N=\sum_j r_j\), and assume as \(N\to\infty\)
\[
   r_{\max}\le C N/m,\qquad m/(\log N)^2\to\infty
\]
for a fixed \(C\). For \(u\in[0,1)\) and \(\theta\in[-1,1]^m\) let \(P_\theta\) have independent centered Gaussian blocks of covariance \((1+u\theta_j) I_{r_j}\). Allow arbitrary Borel proposals \(Q\), which may depend on the dimensions, \(u\), and \(a\), but not on \(\theta\). Fix \(a>0\). Define
\[
 B_N(a,u)=\sup_Q\,\inf_{\theta\in[-1,1]^m}\,
              \inf_{\substack{A\text{ Borel}\\P_\theta(A)\ge N^{-a}}} Q(A).
 \tag{1}
\]
All logarithms are natural. In the extended sense, if \(Nu^2/\log N\to\lambda\in[0,\infty]\), then
\[
                    \frac{-\log B_N(a,u)}{\log N}
              \longrightarrow a+\frac{\lambda}{4}+\sqrt{a\lambda}.
 \tag{2}
\]
The midpoint proposal \(Q=P_{\boldsymbol 0}\) attains the exponent when \(\lambda<\infty\). For \(0<\lambda<\infty\), even restricting \(\theta\) to the binary corner vectors gives the same answer. No independence, Gaussianity, or density of \(Q\) is needed in the converse.

To translate to the compensation widths, let the unknown canonical error have parameters \(v_j\in[0,\alpha]\), and let the spherical target have parameter \(\xi>\alpha>0\), using the convention \(D_\sigma(x)\propto e^{-\pi\|x\|^2/\sigma^2}\). The ideal compensation parameter at place \(j\) is \((\xi^2-v_j^2)^{1/2}\). Group the \(\ell\) samples by place. The real-block sizes \(r_j\) are \(\ell\) or \(2\ell\) depending on a real or complex place, in the orthonormal canonical metric, so \(N=n\ell\) for field degree \(n\). Normalizing by the squared-width midpoint gives \(u=\delta/(2-\delta)\), where \(\delta=\alpha^2/\xi^2\). In particular if \(N(\alpha/\xi)^4/\log N\to c<\infty\), the sharp exponent is
\[
                              a+\frac{c}{16}+\frac{\sqrt{ac}}{2}.        \tag{3}
\]
The proposal uses unwrapped squared width \(\xi^2-\alpha^2/2\) in every place. If \(N(\alpha/\xi)^4/\log N\to\infty\), no fixed proposal retains inverse-polynomial mass on every event in (1). For any polynomial sample cap \(\ell\) in \(n\), the block number hypothesis holds since there are at least \(n/2\) places. As usual, when a squared Gaussian width is divided by \(2\pi\) to obtain a variance, the same factor cancels in every normalized relative width. Formula (3) depends on this relative-width normalization.

For comparison, the **upper-endpoint Gaussian proposal** of the cited comparison (squared width \(\xi^2\), before wrapping) has exact worst-event exponent \(a+c/4+\sqrt{ac}\) when \(0<c<\infty\). Thus there is a constant improvement within that mathematical comparison, with no change to its width order.

## 2. Gaussian upper bound and moderate tails

Write \(w_j=u\theta_j\). Under \(P_\theta\), \(Z_j=\|x_j\|^2/(1+w_j)\) are independent \(\chi^2_{r_j}\). The log likelihood against the midpoint is
\[
    L_\theta=\tfrac12\sum_j (w_j Z_j-r_j\log(1+w_j)).
\]
Its mean is at most \(Nu^2/4+O(Nu^3)\), uniformly in \(\theta\). For \(s\) in any fixed compact real interval, the centered log moment is
\[
  \log {\mathbb E}_\theta e^{s(L_\theta-{\mathbb E}L_\theta)}
   =\sum_j \frac{r_j}{2}\,[-s w_j-\log(1-s w_j)]
   \le \frac{s^2}{4}Nu^2+O_s(Nu^3).                               \tag{4}
\]
These are Taylor expansions of the exact chi-square moment formula, valid for all sufficiently large \(N\) if \(\lambda\) is finite. If \(0<\lambda<\infty\), for every \(\eta>0\) a Chernoff bound in (4) gives
\[
 P_\theta\!\left(L_\theta>
       (\lambda/4+\sqrt{a\lambda}+\eta)\log N\right)=o(N^{-a})
\]
uniformly in \(\theta\). When \(\lambda=0\) the same claim holds with threshold \(\eta\log N\), taking a fixed sufficiently large \(s>0\) in (4). For an event of \(P_\theta\)-mass at least \(N^{-a}\), integrate \(dQ=e^{-L_\theta}dP_\theta\) on its part below this threshold. Letting \(\eta\) tend to zero gives the proposed lower bound on \(B_N\).

We will also use a direct moderate-tail observation. Suppose, uniformly in a family of indices, a centered sum \(T\) of independent weighted chi-squares has log moment \(K(s)\) with \(K(s)/\log N\to\lambda s^2/4\) and the first two derivatives converging to those of the right side on bounded real \(s\) intervals. For \(\lambda>0\) and fixed \(z>0\),
\[
                      \Pr(T\ge z\log N)=N^{-z^2/\lambda+o(1)}.
 \tag{5}
\]
The upper bound chooses \(s=2z/\lambda\). For the lower bound tilt by \(s=2(z+\varepsilon)/\lambda\), which puts mean \((z+\varepsilon+o(1))\log N\) and variance \(O(\log N)\) under the tilted law. Then \(T\) lies between \(z\log N\) and \((z+2\varepsilon)\log N\) with probability \(1-o(1)\). Undoing the tilt there and letting \(\varepsilon\downarrow0\) proves (5), with the same uniformity. The exact chi-square log moment in (4) and its derivatives establish these hypotheses whenever every multiplier tends to zero and the scaled leading quadratic term is as stated.

For the upper-endpoint proposal, scale that endpoint to variance one, so that the relative perturbations \(w_j\) lie in \([-\delta,0]\). The bound (4) and the argument just given replace \(\lambda\) by \(c\). For sharpness use all \(w_j=-\delta\), and take the upper tail of its likelihood against the endpoint, with threshold \((c/4+\sqrt{a'c})\log N\) for fixed \(0<a'<a\). Formula (5) gives mass \(N^{-a'+o(1)}\) under that narrow law. Its endpoint probability is at most \(N^{-a'-c/4-\sqrt{a'c}+o(1)}\) by likelihood comparison. Let \(a'\uparrow a\).

## 3. Converse for an arbitrary common law

Assume \(0<\lambda<\infty\). For the \(j\)-th block let \(p_{j,+},p_{j,-}\) be its two endpoint densities, and set \(h_j(x)=\frac12\log(p_{j,+}(x_j)/p_{j,-}(x_j))\). For a sign vector \(\tau\in\{-1,1\}^m\), set \(S_\tau=\sum_j\tau_j h_j\). The explicit formula is
\[
   h_j=-\frac{r_j}{4}\log\frac{1+u}{1-u}
                  + \frac{u}{2(1-u^2)}\|x_j\|^2 .
 \tag{6}
\]
Under \(P_\tau\) this can be written \(h_j=A_j(Z_j-r_j)+D_j\), with
\[
       A_j=\frac{u}{2(1-\tau_j u)},\qquad
       D_j=\tau_j r_j u^2/2+O(r_j u^3).
\]
Thus \({\mathbb E}_\tau S_\tau=(\lambda/2+o(1))\log N\). The centered log moment of \(S_\tau\) is the sum of \((r_j/2)[-2s\tau_j A_j-\log(1-2s\tau_j A_j)]\). Its leading term is \(s^2Nu^2/4\); the derivatives have the same Taylor control, uniformly in all signs. In particular for \(0<a'<a\), by (5),
\[
         P_\tau\{S_\tau\ge(\lambda/2+\sqrt{a'\lambda})\log N\}
                          =N^{-a'+o(1)}.                            \tag{7}
\]

It is essential to restrict those events to a set selected identically for all sign patterns before testing against an arbitrary \(Q\). Here is a uniform concentration bound giving that set. For any fixed \(\varepsilon>0\) and \(L>0\),
\[
     \sup_{\tau}P_\tau\!\left\{\sum_j h_j^2>
                   (\lambda/2+\varepsilon)\log N\right\}=O(N^{-L}).
 \tag{8}
\]
Indeed using (6) and \({\rm Var}(Z_j)=2r_j\),
\(\sum_j{\mathbb E}_\tau h_j^2=(\lambda/2+o(1))\log N\) because \(r_{\max}u^2=O(\log N/m)=o(1)\). By the usual chi-square Chernoff bound (e.g. [Laurent–Massart, Lemma 1](https://doi.org/10.1214/aos/1015957395)) and a union bound, for all the blocks \(|h_j|\le t_N\) except on an event of probability \(O(N^{-L-1})\), using
\[
 t_N=C_L\big(u\sqrt{r_{\max}\log N}+u\log N+r_{\max}u^2\big)=o(1).
\]
The last step uses the stated assumption on \(m\), \(N\ge m\), and \(Nu^2=O(\log N)\). To bound \(\sum h_j^2\) on this event, clip the summands to zero when their absolute \(h_j\) exceeds \(t_N\). The independent clipped squares are bounded by \(t_N^2\), their combined expectation is at most the unclipped sum, and their combined variance is at most \(O(t_N^2\log N)\). Bernstein's inequality at deviation \((\varepsilon/2)\log N\) gives probability \(\exp[-\Omega_\varepsilon(\log N/t_N^2)]\). This proves (8) uniformly.

Set \(G=\{\sum_j h_j^2\le(\lambda/2+\varepsilon)\log N\}\) and
\[
               A_\tau=G\cap
       \{S_\tau\ge(\lambda/2+\sqrt{a'\lambda})\log N\}.
\]
Equations (7)–(8) show every \(A_\tau\) meets the \(N^{-a}\) requirement for large \(N\). Now fix any **point** \(x\) and choose a uniform sign pattern independently of it. For \(x\in G\), \(\sum_j\tau_j h_j(x)\) is a Rademacher sum with log moment at most \(s^2\sum_j h_j(x)^2/2\), since \(\log\cosh y\le y^2/2\). For \(x\notin G\) the event cannot occur. Hence everywhere,
\[
  {\mathbb E}_{\tau}{\boldsymbol 1}_{A_\tau}(x)
     \le N^{-(\lambda/2+\sqrt{a'\lambda})^2/(\lambda+2\varepsilon)}.        \tag{9}
\]
Integrating against **any** \(Q\) supplies one admissible \(\tau,A_\tau\) of at most this \(Q\)-mass. Let \(\varepsilon\downarrow0\), \(a'\uparrow a\); the exponent in (9) becomes \(a+\lambda/4+\sqrt{a\lambda}\). This proves optimality, including against singular and dependent proposals. It did not require an approximation to the entire mixture density.

At \(\lambda=0\), take \(\theta=0\) and partition its atomless law into \(\lfloor N^a\rfloor\) equal-mass sets; some set has \(Q\)-mass at most \(1/\lfloor N^a\rfloor\). When the scaled width tends to infinity, restrict the parameter box to any smaller width \(u'=(\lambda'\log N/N)^{1/2}\) for fixed \(\lambda'>0\). The bound just proved applies to the same proposals on that subfamily for all sufficiently large \(N\). Taking \(\lambda'\) arbitrarily large proves the infinite limit.

## 4. Wrapping and the boundary of the result

For any deterministic Borel wrapping map to a standard Borel space, the midpoint upper bound on the exponent still holds, by pulling an event back to the unwrapped space. For \(0<\lambda<\infty\) the converse survives wrapping whenever there is a common Borel set \(V_N\) on which that map is injective, whose complement has \(P_\tau\)-mass \(O(N^{-L})\) uniformly in the corner parameters for every fixed \(L>0\). Apply (7) to \(A_\tau\cap V_N\) before wrapping. An injective Borel restriction has Borel image and inverse. For every point in its image, all the pulled-back membership tests use the same representative; (9) still holds pointwise. The zero-width exponent also survives on such a set by partitioning its nonatomic mass, and the infinite-width exponent survives if the same common-set premise holds over the full box (so it still holds on every restricted subfamily). This is an assertion about the wrapped **compensation** laws, not about label hypotheses or oracle advantage.

For example, for the \(\ell\)-fold torus \(H/\Lambda\) in the canonical real metric one may take the product of open balls of radius \(\lambda_1(\Lambda)/2\) as \(V_N\) whenever \(\xi\sqrt n/\lambda_1(\Lambda)\to0\). The largest Gaussian squared width of a row is \(\xi^2\); its squared Euclidean norm is bounded in distribution by \((\xi^2/(2\pi))\chi^2_n\). The norm tail at the specified radius is \(\exp(-\omega(n))\), and \(n\ge m\gg(\log N)^2\), so the union over \(\ell\le N\) preserves the needed bound. Here \(\Lambda\) may be the canonically embedded codifferent of a number field, as in the cited definitions. At the opposite extreme, if every candidate wrapped auxiliary row is within \(\epsilon\) in TV of Haar and \(\ell\epsilon=o(N^{-a})\), then the product Haar proposal retains \(N^{-a}(1-o(1))\) mass on all admissible events. Elliptical smoothing is one sufficient condition for that premise; see PRSD Definition 2.4 and Lemma 2.5. Thus the unwrapped converse does not extend indiscriminately across all Gaussian widths on a torus.

The prior results solve different logical directions. LPR Theorem 5.2 starts from their search error family and uses a bounded-sample spherical **decision oracle** under their cyclotomic and splitting hypotheses; Theorem 5.3's same-width statement instead assumes a spherical search problem to start. PRSD Theorem 6.2 gives a **quantum** worst-case to average-case decision reduction with their shared random elliptical error law; Lemma 7.2 is the auxiliary replacement by a stipulated bounded-sample spherical oracle. The exponents above are for all Borel events on the auxiliary variable, unlike the possibly narrower family of events characterized by a particular oracle. They neither reprove those reductions nor lower-bound their possible alternatives. In particular they yield no search or decision algorithm, no lower bound on their computational complexity, and no conclusion for a deployed parameter or implementation.

The companion script verifies the coefficient identities and finite sign-event bound on formal series and generated small real weights. It is not a large-deviation proof and does not use any ring samples.
