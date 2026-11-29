# Divisor chains for ring forward regularity with a given nonuniform product prior

Changing the stipulated common coefficient prior can change which ring quotient controls forward regularity. Nonetheless, at fixed odd modulus, one needs only scalar divisors, not an enumeration of ring ideals. At a nonnegative boundary the active divisors must be nested. Multiple nested constraints can really coexist, and their information fluctuations have nonsingular joint covariance.

## 1. Model and computable profile

Fix an odd \(q\ge3\), a positive integer \(\ell\), and dyadic \(n\to\infty\). Let \(R=(\mathbb Z/q)[X]/(X^n+1)\), choose independent uniform public \(A_i\in R\), and use the fully specified forward law
\[
               (A_iS/q)_{i=1}^{\ell}+E \pmod{\mathbb Z^{\ell n}},
\]
where each coefficient of \(S\) is iid from a given full-support law \(\nu\) on \(\mathbb Z/q\), and scalar coefficients of \(E\) are iid from \(f_t(y)=\sum_{k\in\mathbb Z}e^{-tk^2}e^{2\pi i k y}\). The prescribed input law is independent of the public design. The reference \(G_t\) has independent scalar density \(f_{q^2t}(qy)\) and keeps the same grid phases. Here we evaluate a law for fixed public coefficients, not an observation with an unknown prior or an unknown reference.

Write \(U=qE\bmod1\), \(J=\lfloor qE\rfloor\bmod q\) for one error, and for each divisor \(d>1\) of \(q\) define
\[
 \begin{split}
 K_d&=H_\nu(S_1\bmod d),\\
 H_d&=H(J\bmod d\mid U),\\
 \Delta_d&=K_d+\ell H_d-\ell\log d .
 \end{split}
\]
Let \(\Sigma=\Sigma_{\nu,t}\) be the covariance matrix of the vector indexed by these divisors,
\[
       X_d=-\log \nu_d(S_1\bmod d)
                   -\sum_{i=1}^{\ell}\log p_{t,d}(J_i\bmod d\mid U_i),   \tag{1}
\]
where \(S_1\sim\nu\), the \((J_i,U_i)\) are independent scalar noise pairs and independent of \(S_1\), and \(\nu_d,p_{t,d}\) are the indicated scalar projected probabilities. Let \(Z\sim N(0,\Sigma)\). Then, uniformly on a fixed compact heat interval \(t\in I\subset(0,\infty)\) and with \(\nu(j)\ge\kappa>0\),
\[
 \mathbb E_A\left|
  \operatorname{TV}(F_{A,\nu,t},G_t)-
       \Pr\{\exists d>1,\ d\mid q:\ Z_d<-\sqrt n\,\Delta_d\}
            \right|=O_{q,\ell,I,\kappa}\left(\frac{\log(n+1)}{\sqrt n}\right). \tag{2}
\]
The covariance is positive definite, including when the source prior itself is uniform. The right side's profile can be evaluated to additive error \(\varepsilon\) deterministically in time polynomial in \(n\), the bit lengths of rational \((t,\nu)\), and \(1/\varepsilon\) for fixed \(q,\ell,I,\kappa\). In particular it is not necessary to certify any exact entropy equality. At fixed \((t,\nu)\), if some scalar \(\Delta_d<0\) then TV tends to one for every design; if all are strictly positive then TV tends to zero in mean. At any nonnegative boundary (\(\Delta_d\ge0\) for all \(d\)), the set of divisors with \(\Delta_d=0\) is totally ordered by divisibility. Already \(q=p^2\), \(p\) odd prime, permits two distinct active divisors for full-support \(\nu\), so a single marginal dispersion is not a general substitute for (2).

This is a classical forward statistical calculation. The power-of-two canonical spherical geometry identifies the coefficient spherical Gaussian up to scaling, but the coefficient prior is specified here, not derived from a cryptographic hardness theorem. LPR's [Toolkit](https://sites.cc.gatech.edu/fac/cpeikert/pubs/toolkit.pdf), Lemma 2.24, motivates nonuniform priors through normal form, in which the secret is drawn from the discretized error law. Our theorem is not a new normal-form reduction, does not assert that an arbitrary given prior meets such a reduction's conditions, and says nothing about search, computational decision, parameters of an implementation, or recovery.

## 2. Information spectrum and exact exclusion of non-scalar bottlenecks

Condition on all observed phases \(u\). The output digits are \(A S+J\in R^\ell\), the reference chooses uniform digits, and the source is the pair \((S,J)\) with independent product coordinates conditional on \(u\). For a proper ideal \(I'\subsetneq R\), let \(Q_{I'}=|R/I'|\) and \(P_{I'}\) be the conditional source law of the entire projected pair \((S,J)\bmod I'\). Define
\[
 B_\pm=\Pr\{\exists I'\subsetneq R:
             -\log P_{I'}((S,J)\bmod I'\mid u)
                          <\ell\log Q_{I'}\pm\gamma\}.
\]
With \(K\) equal to the number of proper ideals, one has
\[
     B_- -K e^{-\gamma}\le \operatorname{TV}(F_{A,\nu,t},G_t)
          \quad\hbox{for every }A,\qquad
 \mathbb E_A\operatorname{TV}(F_{A,\nu,t},G_t)
                   \le B_+ +\tfrac12\sqrt{K e^{-\gamma}} .          \tag{3}
\]
For the lower bound, at any phase and ideal there are at most \(Q_{I'}^\ell e^{-\gamma}\) source projection atoms above \(Q_{I'}^{-\ell}e^\gamma\). Their projected outputs under the given map number at most as many. The union of inverse images of these output sets has reference probability at most \(K e^{-\gamma}\), and actual probability at least the union of the heavy source events. No independence among ideal events is used.

For the upper bound, fix the phases and keep the source subprobability after discarding the \(B_+\) events. If two source pairs differ by \((v,w_1,\ldots,w_\ell)\), then \(A_i v\) is independently uniform on \(I'=Rv\) for each \(i\), so their output collision probability is \(|I'|^{-\ell}\) if all \(w_i\in I'\), and zero otherwise. With full output-size multiplier \(q^{\ell n}\), the unit sector contributes at most the square of the retained mass. In each proper sector enlarge the pair set to all pairs equal on joint source projection; their normalized contribution is at most the retained mass times \(e^{-\gamma}\), since every nonzero retained projection atom is bounded by its original cutoff. Subtract the mass square and take Cauchy–Schwarz for the mean half-\(L^1\) error. Adding discarded mass and integrating phases proves (3). This is a systematic variant of the repository's [classical finite-module spectrum](module-information-spectrum.md) and its [uniform-input dyadic specialization](ring-lwe-grid-forward-resolvability.md); the new matter is which projections can be active for an arbitrary specified product prior.

As proved in the fixed-odd dyadic specialization, every large-dimensional ideal is extended from an ideal of a fixed dyadic base ring \(R_0=(\mathbb Z/q)[X]/(X^{n_0}+1)\). The number is bounded; in the ordered coefficient blocks indexed by exponents modulo \(n/n_0\), each projection is a direct sum of identical base projections of independent sources. In one base quotient \(G=R_0/I'_0\), use \(v_j=X^j\bmod I'_0\), \(G_j=\langle v_1,\ldots,v_j\rangle\) (enumerating all power-basis columns in order), and \(d_j=|G_j/G_{j-1}|\). Then \(d_j\mid q\), \(\prod_jd_j=|G|\). For any independent coefficient inputs, the entropy of their image is at least the sum of the entropies of the corresponding coefficients modulo \(d_j\), conditional also on their individual phases if present. Indeed the reverse chain rule given all later coordinates contributes at least the entropy of a coefficient modulo \(d_j\), which is exactly determined by the quotient after the preceding generated subgroup is removed.

For the wrapped-Gaussian digit law the inequality is **strict unless this quotient has scalar coordinate kernel**. To see this, at phase zero each scalar Fourier coefficient is real and strictly positive by its congruence sum of positive heat weights. At almost every phase all these finitely many coefficients are nonzero, by real analyticity. Hence the sum \(W_{j-1}\) of the first \(j-1\) independent noise columns, at fixed such phases, has no nonzero translation period on \(G_{j-1}\): for each character its Fourier coefficient is the product of nonzero scalar coefficients. If \(d_j v_j\ne0\), the values \(0,d_j\) of the \(j\)-th digit have the same residue modulo \(d_j\) and both have positive conditional mass. But the laws of the quotient sum given those values differ by the nontrivial translation \(d_jv_j\); conditional information beyond the residue is then strictly positive. Thus equality would force \(d_jv_j=0\) at every step. In that case \(v_j\) has order \(d_j\), and the successive cyclic subgroups form a direct sum because each cyclic summand maps injectively into the new group quotient. The kernel is coordinatewise \(d_j(\mathbb Z/q)\). Invariance of the ideal under the signed cyclic action of multiplication by \(X\) forces all \(d_j\) equal, hence the ideal is \(dR_0\). Conversely the coordinate ideal \(dR_0\) gives equality exactly. This argument includes \(d_j=1\); a zero pivot with a nonzero column creates a strict increment.

Consequently the combined source projection entropy minus \(\ell\log |G|\) is bounded below by \(\sum_j\Delta_{d_j}\) (set \(\Delta_1=0\)), **strictly** for each nonscalar ideal. On the compact heat interval the strict base noise gap is uniform by continuity and finiteness of the base family; the source-prior part only uses the non-strict chain bound. Thus at nonnegative scalar margins all nonscalar ideals have a uniform positive linear gap. The same is true whenever every scalar margin is at least a sufficiently small fixed negative margin. The base projected information variables are bounded uniformly on the stated compact sets since all projected atoms have positive probabilities bounded away from zero.

## 3. The chain, covariance, and approximation proof

For the bits of the scalar structure, write
\[
 p_{t,d}(j\mid u)=\frac{f_{(q/d)^2t}((u+j)/d)}
                           {d f_{q^2t}(u)},                      \tag{4}
\]
by summing congruent digits, or by observing that \((q/d)E\bmod1\) has the upper density in the numerator. For divisors \(d,e\), let \(g=\gcd(d,e)\), \(l=\operatorname{lcm}(d,e)\). The two residues determine the residue modulo \(l\), and their common residue modulo \(g\) is deterministic from both. The entropy defect \(H_d+H_e-H_g-H_l\) equals their conditional mutual information given the phase and the common residue. The same identity holds for \(K_d\) without phase. The log sizes cancel because \(de=gl\).

For incomparable \(d,e\), the noise conditional mutual information is strictly positive. Let \(a=d/g\), \(b=e/g\), both \(>1\) and relatively prime. At a fixed common residue \(r\), the \(ab\) states modulo \(l\) have relative weights proportional to \(f_{(q/l)^2t}(x+s/(ab))\) for \(x=(u+r)/l\), \(s\bmod ab\). Independence of the two projected states would force the multiplicative rectangle at shifts \(1/a\) and \(1/b\) in that table: the first shift changes only the coordinate modulo \(a\), the second only the coordinate modulo \(b\). If mutual information were zero, the rectangle would hold for almost every \(u\) and every \(r\), hence analytically for all \(x\). Taking logs would give
\[
       (\tau_{1/a}-1)(\tau_{1/b}-1)\log f_{(q/l)^2t}=0
\]
identically, which is impossible. The first Fourier coefficient of \(\log f_s\) is nonzero for every \(s>0\) by the Jacobi product (explicitly \(e^{-s}/(1-e^{-2s})\) in the complex Fourier convention), and its multiplier \((e^{2\pi i/a}-1)(e^{2\pi i/b}-1)\) is nonzero. Thus \(\Delta_d+\Delta_e-\Delta_g-\Delta_l>0\) for incomparable \(d,e\); two zeros are impossible if all margins are nonnegative.

The covariance in (1) is strictly positive definite already from one noise row. Under \(Y=E\) with positive density on the circle, the \(d\)-coordinate noise surprisal is, from (4),
\[
  \log d+\log f_{q^2t}(qY)-\log f_{(q/d)^2t}((q/d)Y).
\]
Any linear combination of these which is constant almost surely is identically constant by continuity. Among its nonzero coefficients select the largest \(d\). The Fourier frequency \(q/d\) occurs only in that term, and its first coefficient is nonzero. This contradiction proves nonsingularity; the compact interval gives a uniform positive smallest eigenvalue. Adding the independent prior covariance preserves the bound.

Now take \(\gamma=4\log(n+1)\) in (3); the fixed number of ideals and complement sizes allow the one-shot errors to be smaller than the desired rate. If every scalar margin is at least the negative slack from §2, Hoeffding on the fixed base blocks bounds the contribution of nonscalar ideals by \(e^{-\Omega(n)}\). The scalar joint scores sum \(n\) iid copies of (1), and the complement of the union is an orthant, a convex set. [Bentkus's multivariate Lyapunov bound](https://doi.org/10.1137/S0040585X97981123) applies with fixed dimension, uniform covariance inverse and bounded third moments. The shifts \(\pm\gamma/\sqrt n\) in each boundary change the Gaussian probability by \(O(\gamma/\sqrt n)\) via the union of strips and bounded Gaussian marginal densities. If some scalar margin is more negative than the slack, the same individual margin yields \(B_-\ge1-e^{-\Omega(n)}\), and the Gaussian union probability is \(1-e^{-\Omega(n)}\). In either case the lower bound is pointwise in \(A\), the upper bound in mean. Their joint squeeze implies (2) in mean absolute error, not just convergence of the mean. The strict-sign consequences follow from the same one-shot argument.

For bit complexity at fixed \(q\), the scalar means and covariance take one-dimensional integration over each phase (and finite sums over digits) with uniformly bounded first derivatives on the compact sets. Fourier truncation for the smooth densities and ordinary scalar arithmetic suffice to any required inverse-polynomial precision; no exponentially small probability divisors occur there. Choose precision \(O(\varepsilon/\sqrt n)\) for the mean margins and \(O(\varepsilon)\) for the covariance, with sufficiently small fixed factors; the uniformly bounded inverse and square-root Lipschitz norm of the covariance control perturbation. To estimate the fixed-dimensional Gaussian probability, express it as a linear image of independent standard normals, truncate them to a box of radius \(O(\sqrt{\log(1/\varepsilon)+1})\), and use a grid with spacing a sufficiently small inverse polynomial in \(1/\varepsilon\) and the box radius. Rounding the independent normals or the linear map moves each boundary by at most a controlled small amount inside the box, and the union of moved-boundary strips costs \(O(\varepsilon)\) by bounded marginal densities. Scalar cell masses can be computed to make their total error \(O(\varepsilon)\). The pointwise entropy comparisons are not used to test whether any margin is exactly zero.

## 4. Two genuinely active nested divisors

For \(q=p^2\), fix a sufficiently large finite \(t\). The two numbers \(C_d=\log d-H_d\), \(d=p,q\), obey \(0<C_p<C_q\): from (4), \(C_d=h_{\rm diff}(f_{q^2t})-h_{\rm diff}(f_{(q/d)^2t})\), and heat strictly increases differential entropy. Also both tend to zero as \(t\to\infty\). Choose independent full-support \(p\)-ary digits \(V,W\) with entropies \(\ell C_p\) and \(\ell(C_q-C_p)\), respectively, each between zero and \(\log p\). Such distributions exist by continuity along the mixture of a point mass and a uniform digit. The supplied prior \(S_1=V+pW\bmod p^2\) gives \(\Delta_p=\Delta_q=0\), the only proper scalar comparisons aside from the trivial divisor. The positive definite two-dimensional covariance implies that the limiting union probability at this boundary is strictly greater than each one-coordinate probability \(1/2\); neither active constraint may be dropped.

For the uniform input prior, whenever there is an active divisor, the normalized noise ordering in the earlier fixed-modulus theorem makes the full divisor the unique active one. The new findings here are the scalar-divisor reduction and the strict comparable-chain restriction for general supplied product priors, and the fact that the chain can be genuinely multivariate. References: [classical output resolvability](https://arxiv.org/abs/cs/0503088), [second-order resolvability](https://arxiv.org/abs/1404.5507), and the linked finite-module and dyadic forward notes above. No scope beyond fixed odd modulus, classical phases, the specified iid prior and wrapped Gaussian errors is claimed.
