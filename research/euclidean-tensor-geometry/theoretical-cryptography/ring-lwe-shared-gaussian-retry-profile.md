# Sharp Gaussian shared-offset retry bounds, including radius-only scores

This note quantifies the probability step in [Peikert–Regev–Stephens-Davidowitz (PRSD), §3, Corollary 3.2 and Proposition 3.3](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf). It concerns only a **specified Gaussian experiment and acceptance score**, not an algorithm to find offsets. At any fixed correlation, the best universal polynomial-repetition failure bound is itself only inverse-polynomial. If the score is known to depend on the radius alone, the entire sharp polynomial-scale answer is instead controlled by the **square** of the correlation. This is a structural improvement, but it still does not give negligible failure at a fixed nonzero correlation.

## 1. Finite extremum and repetition windows

Let \(X,Y\) be marginally standard Gaussian vectors, with cross-covariance \(C=\mathbb E[YX^\top]\), possibly rectangular. Given a measurable score \(0\le g\le1\) with \(\mathbb E g(Y)=\nu\), let \(U_g(X)=\mathbb E[g(Y)\mid X]\). Repeat independent conditional trials at the same latent \(X\), each positive with probability \(U_g(X)\). Thus the probability of no positive trial among \(k\) is \(\mathbb E(1-U_g(X))^k\), **not** \((1-\nu)^k\). Write \(\rho=\|C\|_{\rm op}\), \(s=\sqrt{1-\rho^2}\), \(\overline\Phi=1-\Phi\), and \(A=-\Phi^{-1}(\nu)\). For \(0<\rho<1\), define
\[
 Q_k(\rho,\nu)=
  \mathbb E\!\left[\big(1-\overline\Phi((A+\rho Z)/s)\big)^k\right],\qquad Z\sim N(0,1),
                                                                  \tag{1}
\]
where the \(k\)-th power is **inside** the expectation. The supremum of the failure probability over all such scores is exactly (1). In fact \(U_g(X)\) is bounded in convex order by \(\overline\Phi((A+\rho Z)/s)\), and a halfspace perpendicular to a top left singular direction of \(C\) attains it. At \(\rho=0\) the answer is \((1-\nu)^k\); at \(\rho=1\) the answer is \(1-\nu\) for \(k\ge1\).

Here are more precise statements for fixed \(0<\rho<1\). As \(k\to\infty\), use the exact normal-tail quantile \(B=-\Phi^{-1}(1/k)\) and set
\[
              x=\frac{sB-A}{\rho},\qquad
              d=\frac{s}{\rho B},\qquad
              c=\frac{B-sA}{\rho}.
\]
Writing \(S_k=1-Q_k\), the two critical windows are
\[
 Q_k=\overline\Phi(x)+o(1),\qquad
 \frac{S_k}{k\nu}=\overline\Phi(c)+o(1)
       \quad\text{if additionally }\nu\to0 .                      \tag{2}
\]
The first formula is additive, not a relative tail estimate. Two relative tail estimates are
\[
 \begin{array}{ll}
 Q_k\sim\Gamma(1+\beta)\overline\Phi(x),
         &x\to+\infty,\ xd\to\beta\in(0,\infty),\\[2mm]
 S_k\sim\Gamma(1-\beta)\Phi(x),
         &x\to-\infty,\ -xd\to\beta\in(0,1).
 \end{array}                                                       \tag{3}
\]
In particular, for \(\nu=n^{-a+o(1)}\), \(k=n^{b+o(1)}\), where \(a,b>0\), the open regimes are
\[
 \begin{array}{c|c}
 b<a s^2
    & S_k\sim k\nu\\
 a s^2<b<a/s^2
    & S_k=n^{-((\sqrt a-s\sqrt b)/\rho)^2+o(1)}\\
 b>a/s^2
    & Q_k=n^{-((s\sqrt b-\sqrt a)/\rho)^2+o(1)} .
 \end{array}                                                       \tag{4}
\]
At the breaks one should use the quantiles in (2), not replace them by their leading square roots when defining the window.

**Radius-only theorem.** Now let \(X,Y\in\mathbb R^n\) have \(C=\rho I_n\), \(0<\rho<1\) fixed. Restrict scores to \(g(y)=f(\|y\|^2)\), with arbitrary measurable \(f\) taking values in \([0,1]\). If \(0<\nu\le1/2\), \(\nu\ge n^{-a_+}\), and \(n^{b_-}\le k\le n^{b_+}\) for fixed positive constants \(a_+,b_-,b_+\), then
\[
 \begin{split}
 \sup_{\text{radius-only }g}\Pr(\text{no positive trial})
                     &=(1+o(1))\,Q_k(\rho^2,\nu),\\
 \inf_{\text{radius-only }g}\Pr(\text{at least one positive trial})
                     &=(1+o(1))\,\big(1-Q_k(\rho^2,\nu)\big).
 \end{split}                                                       \tag{5}
\]
These are separate relative statements, uniform over the indicated ranges. The lower-radius quantile test \(g(y)=\mathbf 1_{\{\|y\|^2\le q_{\nu,n}\}}\), where \(q_{\nu,n}\) is the \(\nu\)-quantile of \(\chi_n^2\), asymptotically attains both. Thus (2)–(4) transfer to this score class with \(\rho\) replaced by \(\rho^2\), including the small-success normalization in (2).

## 2. Convex order and the scalar asymptotic calculation

For isotropic correlation \(\rho\), the two-function Gaussian inequality of [Borell, Geometric Bounds on the Ornstein–Uhlenbeck Velocity Process](https://doi.org/10.1007/BF00532234) gives, at every fixed mean \(\mu\) of \(0\le f\le1\), that \(\mathbb E f(X)g(Y)\) is at most its value for parallel halfspaces of means \(\mu,\nu\). This also follows by applying PRSD Theorem 3.1 to \(f,1-g\) and subtracting from \(\mu\). Taking the supremum over \(f\) of fixed \(\mu\) gives the integrals of the largest \(\mu\)-fraction of \(U_g\). Their comparison and the common mean yield convex order. Equivalently, maximizing over all \(f\) after subtracting a multiple of \(\mathbb Ef\) gives the inequalities for \(\mathbb E(U_g-t)_+\). For the reciprocal, apply this to the bounded convex functions \(u\mapsto1/(u+\varepsilon)\) and let \(\varepsilon\downarrow0\) by monotone convergence.

For rectangular \(C\), factor the channel first as \(W=\rho X+sZ_1\), with \(W\) standard of the same dimension as \(X\), and then as \(Y=(C/\rho)W+[I-CC^\top/\rho^2]^{1/2}Z_2\). Independent standard Gaussian noises give the prescribed joint law of \(X,Y\). Replace \(g\) at the last step by its conditional average given \(W\), which remains a score in \([0,1]\) of mean \(\nu\). At a top left singular direction, the original channel has exactly one scalar correlation \(\rho\); its halfspace score attains the bound without a need to invert either channel. At norm one this halfspace becomes deterministic given \(X\), attaining the upper bound from \((1-u)^k\le1-u\).

To prove (2), let \(u(z)=\overline\Phi((A+\rho z)/s)\). It satisfies \(ku(x)=1\). The derivative of \(-\log\overline\Phi(t)\), the inverse Mills ratio, lies between \(t\) and \(t+1/t\) for \(t>0\). If \(\epsilon=B^{-1/2}\), then \(ku(x+\epsilon)\to0\) and \(ku(x-\epsilon)\to\infty\). Away from the interval \([x-\epsilon,x+\epsilon]\), the failure integrand tends uniformly to the corresponding indicator. The interval's Gaussian mass is at most \(2\epsilon/\sqrt{2\pi}\), even for moving \(x\).

For the second claim in (2), use exact size bias:
\[
 \frac{S_k}{k\nu}=
 \mathbb E\left[\left.
  \frac{1-(1-u(Z))^k}{ku(Z)}\ \right|\ V\le -A\right],
\]
where \((Z,V)\) is a standard Gaussian pair of correlation \(\rho\). The bounded ratio transitions in the opposite direction from large \(ku\) to small \(ku\): it tends to 1 for \(Z\ge x+\epsilon\) and to 0 for \(Z\le x-\epsilon\). Conditional on \(V\le -A\) one has \(V=-A+o_{\Pr}(1)\) by the normal tail ratio. Since \(Z\) has representation \(\rho V+sZ_0\) with \(Z_0\) independent standard normal, the conditional CDF of \((Z+\rho A)/s\) converges uniformly to \(\Phi\). Here \((x+\rho A)/s=c\), which proves the second window, even when \(c\) moves.

To prove (3), substitute \(Z=x+dz\). For each fixed \(z\), the Mills ratio gives
\[
 ku(x+dz)=\frac{\overline\Phi(B+z/B)}{\overline\Phi(B)}
       \longrightarrow e^{-z}.
\]
For \(x\to+\infty\), the density factor divided by \(\overline\Phi(x)\) tends to \(\beta e^{-\beta z}\). On \(z\ge0\) it is bounded by a fixed constant times \(e^{-\beta z/2}\). On \(-B^2/2\le z\le0\) one has \(ku(x+dz)\ge e^{-z/2}\), from integrating the lower hazard bound at \(t\ge B/2\); the failure integrand is at most \(\exp(-e^{-z/2})\). This dominates the possible exponential growth of the density factor there. On \(z<-B^2/2\) the failure is at most \(\exp(-e^{B^2/4})\); dividing the total probability by \(\overline\Phi(x)=\exp(-O(B^2))\) still makes this part vanish. Thus the limit is
\(\beta\int_{\mathbb R}e^{-\beta z-e^{-z}}\,dz=\Gamma(1+\beta)\).

For \(x\to-\infty\), divide the density by \(\Phi(x)\) to get \(\beta e^{\beta z}\). On \(z<0\) this is bounded by a fixed exponential integrable envelope and the success factor is at most 1. On \(z\ge0\), \(ku(x+dz)\le e^{-z}\), again by the lower hazard bound, so the success factor is bounded by that quantity; \(\beta<1\) gives the envelope on this side. The limiting integral is
\(\beta\int_{\mathbb R}e^{\beta z}(1-e^{-e^{-z}})\,dz=\Gamma(1-\beta)\),
by substitution \(v=e^{-z}\) and integration by parts. Finally \(A/\sqrt{2\log n}\to\sqrt a\), \(B/\sqrt{2\log n}\to\sqrt b\). In the middle regime \(-xd\to s(\sqrt a-s\sqrt b)/(\rho^2\sqrt b)\in(0,1)\); above the second break \(xd\) has positive limit. Below the first break \(c\to-\infty\), so (2) gives the relative prediction in (4).

## 3. Radius-only replacement at polynomial probabilities

An absolute-error CLT for two squared radii does not suffice here: \(k\) grows and the success or failure probability may be polynomially small. The necessary stronger comparison is a **relative joint density estimate** on a logarithmic moderate-deviation box. Let
\[
 L_n(X)=(\|X\|^2-n)/\sqrt{2n},\qquad Z_n(X)=\Phi^{-1}(F_n(L_n(X))),
\]
with \(F_n\) the exact CDF of \(L_n(X)\). Both transformed marginals \(Z_n(X),Z_n(Y)\) are exactly standard normal. Let \(p_n\) be their joint density and \(\phi_{\rho^2}\) the standard bivariate normal density of correlation \(\rho^2\). For any fixed \(D>0\),
\[
 \sup_{|z|,|w|\le D\sqrt{\log n}}
      \left|\frac{p_n(z,w)}{\phi_{\rho^2}(z,w)}-1\right|
       =O_{D,\rho}((\log n)^2/\sqrt n).                            \tag{6}
\]

Here is a proof with the tail and uniformities needed in (6). Before marginal transforms, the two variables are the normalized sum of \(n\) i.i.d. pairs \(V=((X_i^2-1)/\sqrt2,(Y_i^2-1)/\sqrt2)\). The log MGF is
\[
 K(\theta)=-(\theta_1+\theta_2)/\sqrt2
          -\tfrac12\log\det(I-\sqrt2\Sigma_\rho\operatorname{diag}\theta),
\]
where \(\Sigma_\rho\) is the original two-dimensional covariance. Its Hessian at 0 is \(\Sigma_{\rho^2}\), by \(\mathbb E[X_i^2Y_i^2]=1+2\rho^2\). For any \(z\in\mathbb R^2\) of norm \(O_D(\sqrt{\log n})\), choose the small real tilt \(\theta\) with \(\nabla K(\theta)=z/\sqrt n\); it exists by the inverse function theorem and has norm \(O_{D,\rho}(\sqrt{\log n/n})\). Under the tilt the underlying bivariate Gaussian has covariance \(\Sigma_\theta=(\Sigma_\rho^{-1}-\sqrt2\operatorname{diag}\theta)^{-1}\), bounded and uniformly positive definite. Writing \(H=K''(\theta)\), the centered, normalized tilted sum has density at zero
\((2\pi)^{-1}(\det H)^{-1/2}+O_\rho(n^{-1/2})\).
For clarity, Fourier inversion gives this estimate uniformly: the single-vector characteristic function in modulus is
\[
 \prod_{j=1}^2(1+2\lambda_j^2)^{-1/4},\qquad
 \lambda_j\text{ eigenvalues of }
       \Sigma_\theta^{1/2}\operatorname{diag}(\xi)\Sigma_\theta^{1/2}.
\]
The maximum \(|\lambda_j|\) is at least a fixed multiple of \(\|\xi\|\) by multiplying back by \(\Sigma_\theta^{-1/2}\). Thus the modulus is at most \((1+c_\rho\|\xi\|^2)^{-1/4}\). In the summed Fourier variable \(t=\sqrt n\,\xi\), the part \(\|t\|\ge\epsilon_0\sqrt n\) is exponentially small by integrating this bound to its \(n\)-th power, for fixed \(\epsilon_0>0\). Between \(n^{1/8}\) and \(\epsilon_0\sqrt n\), the usual quadratic small-frequency bound gives a vanishing Gaussian tail if \(\epsilon_0\) is small. Below \(n^{1/8}\), the uniform centered log-characteristic expansion has cubic error \(O(\|t\|^3/\sqrt n)\), integrable against a Gaussian envelope. This proves the stated \(O(n^{-1/2})\) estimate, including uniformity in the tilt.

Undo the tilt: the log factor is \(-n(\theta\cdot\nabla K(\theta)-K(\theta))=-\tfrac12 z^\top\Sigma_{\rho^2}^{-1}z+O(\|z\|^3/\sqrt n)\); the Hessian determinant factor differs from its value at 0 by \(1+O(\|z\|/\sqrt n)\). Hence the untransformed normalized joint density is relatively \(1+O((\log n)^{3/2}/\sqrt n)\) on the indicated boxes. The same one-dimensional argument applies to each marginal. The relevant upper or lower marginal tail also has that relative error on a fixed box: integrate the density there to a larger logarithmic box and bound the omitted far tail with the chi-square MGF Chernoff bound of arbitrarily large inverse-polynomial order by choosing the larger box sufficiently wide. The exact marginal quantiles therefore differ from the corresponding normal quantiles by \(O((\log n)^{3/2}/\sqrt n)\) there, using that the normal log-tail slope is bounded away from zero on its relevant half-line. The change of variables has one-dimensional Jacobian equal to normal density divided by the \(L_n\) density at the mapped point. Taking the quotient of the joint estimate by the two marginal estimates and evaluating the Gaussian density ratios at the slightly moved arguments costs a further factor \(O(\sqrt{\log n})\) in the error, proving (6).

Any radius-only score is, after this change of variables, an arbitrary \([0,1]\)-valued function of \(Z_n(Y)\). Conditional on \(X\), its probability depends only on \(Z_n(X)\), by rotational invariance. Fix a desired inverse-polynomial error exponent \(R_0\). Choose \(D\) large enough that the marginal Gaussian tail outside the box, multiplied by \(k\le n^{b_+}\), is \(O(n^{-R_0})\). Truncating the score outside the \(Y\) box affects the *average* failure and success by at most \(k\) times that marginal tail, because both response functions have Lipschitz constant \(k\) on \([0,1]\). Discard the \(X\) box tail at the same accuracy. On the remaining region the conditional positive probabilities \(u,v\) for the true and comparison kernels satisfy \((1-\epsilon_n)v\le u\le(1+\epsilon_n)v\) with \(\epsilon_n=O((\log n)^2/\sqrt n)\). The comparison uses the exact common normal \(X\) marginal, so no conditional normalization error was introduced.

For success the increasing concave function \(1-(1-v)^k\), which is zero at \(v=0\), changes by a factor \(1+O(\epsilon_n)\); if an upper rescaling exceeds 1, use \(1-(1-v)^k\ge v\). For failure, split at \(v=K_0\log n/k\) with \(K_0\) chosen large. Below it both \(u,v=o(1)\) and the ratio of failure integrands is \(\exp(O(k\epsilon_n v))=1+o(1)\). Above it both failure integrands are \(O(n^{-R_0})\). This gives simultaneous comparisons with relative \(1+o(1)\) and additive \(O(n^{-R_0})\), uniformly over all scores, even oscillatory ones. By exact normal marginals their untruncated means agree. Taking the extrema from §2 yields (5): the scalar optimal failure is bounded below by an inverse polynomial uniformly here (take \(Z\ge K_1\sqrt{\log n}\) with fixed \(K_1\) large in (1), using \(A\ge0\)); the scalar minimal success is at least \(\nu\). Hence the adjustable additive errors can be made negligible relative to both. Pull back the scalar optimizing halfspace to the lower-radius quantile ball to attain both limits.

## 4. Consequence for the PRSD probability step and exact scope

Consider the **unrestricted score assumption** \(\nu\ge n^{-a_+}\) of inverse-polynomial mean, under shared Gaussian offset and fresh conditionally independent trials. A *single fixed polynomial repetition budget* guarantees negligible no-positive probability for every such score if \(\rho_n=o(1)\). Indeed choose constants \(b>b'>a_+\) for \(k=\lceil n^b\rceil\); for the worst halfspace, when \(Z\le c_0\sqrt{\log n}/\rho_n\) with \(c_0\) a sufficiently small positive constant, the Mills bounds give \(u(Z)\ge n^{-b'+o(1)}\). Failure there is superpolynomially small. The complement has probability \(e^{-\Omega(\log n/\rho_n^2)}\), also negligible. Norm zero follows directly from independence. Conversely, if \(\rho_n\) is bounded below by a positive constant on a subsequence, any polynomial budget fails to yield this universal negligible bound. At a fixed smaller positive correlation the aligned halfspace with \(\nu=n^{-a}\) for any fixed \(0<a\le a_+\) gives inverse-polynomial failure, by (4) or its fixed-\(Z\)-tail lower bound. The scalar convex-order envelope is nondecreasing in correlation, by the Gaussian noise semigroup and Jensen, so the counterexample persists on that subsequence. This is only necessity for this black-box probability premise, not for unrelated reductions or for the actual set of scores of any oracle.

There is a different answer for the mean index of the first positive trial in the abstract process. Even though there is no observable stopping condition inherent in an arbitrary reduction, its mathematical mean is \(\mathbb E[U_g^{-1}]\). The same convex order shows that the worst mean is finite if \(\rho<1/\sqrt2\) and infinite if \(\rho\ge1/\sqrt2\) and \(0<\nu\le1/2\). For fixed \(\rho<1/\sqrt2\) as \(\nu\to0\), it is asymptotic to
\[
 \frac{\sqrt{2\pi}\,A(1-\rho^2)}{(1-2\rho^2)^{3/2}}\,
                     \exp\!\left(\frac{A^2}{2(1-2\rho^2)}\right).
\]
For the extremizing halfspace the integrand is
\(\phi(z)/\overline\Phi((A+\rho z)/s)\). Mills' bounds show the claimed integrability, including divergence from the linear or polynomial factor at the boundary. Below it, completing the square in \(-z^2/2+(A+\rho z)^2/(2s^2)\) gives center \(\rho A/(1-2\rho^2)\), variance \(s^2/(1-2\rho^2)\), and the indicated exponential factor. There the inverse Mills prefactor is asymptotic to \(\sqrt{2\pi}(A+\rho z)/s\); integrating it against that recentered Gaussian gives the displayed constant. The opposite tail with \(A+\rho z<0\) is bounded, and for the remaining translated Gaussian the uniform polynomial bound from the Mills inequalities permits dominated convergence after rescaling by \(A\). At \(\rho=0\) the formula reduces to the usual \(1/\nu\) normal-tail estimate. This is a mean **index**, not a Las Vegas runtime statement.

In PRSD, after normalizing \(D_1\) to standard Gaussian, the scalar contraction in Corollary 3.2 is exactly \(\rho=\delta\), not \(\delta^2\); the latter is the correlation of the corresponding scalar **squared** coordinates and of the limiting energies in (5). PRSD's sufficiency with \(\delta=o(1)\) is already in their paper. The unrestricted halfspace/convex-order fact is Borell; also see [Kindler–O'Donnell–Witmer, arXiv:1506.03167v3 §3](https://arxiv.org/abs/1506.03167). The one-dimensional integral is an equicorrelated normal quadrant probability. Scalar large-order quadrant asymptotics and domination of maxima have substantial prior art, notably [Rinott–Rotar (2001)](https://doi.org/10.1016/S0167-7152(00)00141-3), [Hashorva (2002), Proposition 2](https://www.sciencedirect.com/science/article/pii/S0167715202002870), and the zero-threshold gamma asymptotic of [Theisen–Klusowski–Mahoney (2021), Lemma 1](https://proceedings.mlr.press/v130/theisen21a.html). Equations (2)–(4) are a self-contained probability calibration here, not a priority claim about Gaussian extreme-value theory.

The finite two-radius distribution is the classical bivariate chi-square (Kibble gamma) family; see [On the Family of Multivariate Chi-Square Copulas](https://www.sciencedirect.com/science/article/pii/S0047259X16300513) for density formulas. The squared radial Ornstein–Uhlenbeck process as a Laguerre process is also standard; see [Orthogonal Polynomials and Diffusion Operators](https://www.numdam.org/item/AFST_2021_6_30_5_985_0.pdf), §1.1. We do not claim discovery of either identification or of the squared energy correlation.

The additional structural argument is the relative moderate-deviation transfer (5) for **arbitrary measurable radius-only scores**, with the exact polynomial-scale error control: a central-limit heuristic for the two radii alone would not imply it. Neither an ideal symmetry nor Galois invariance alone implies that the success function in PRSD is radius-only. We do not assume that property of any decision oracle, alter a reduction, provide an oracle or offset procedure, or remove the outer quantum step. The companion checks only declared abstract Gaussian laws.
