# A polynomially evaluable KL profile for the specified fixed-odd-modulus ring forward law

The equal-width forward model at its Shannon window has relative entropy of order \(\sqrt n\) to the product law preserving the grid phase. A second term of order one comes from the **mass of the light part conditional on that phase**. We prove an absolute, not relative, approximation to the relative entropy for a typical fixed public design. The resulting expression is computable in deterministic bit-polynomial time, without evaluating a high-dimensional likelihood at any point.

## 1. Statement and scope

Fix an odd integer \(q\ge3\) and \(\ell\ge2\), let \(n\) grow through powers of two, and put \(R=(\mathbb Z/q)[X]/(X^n+1)\) and \(N=\ell n\). The known forward distribution \(F_{A,t}\) is that of
\[
        ((A_iS)_{i=1}^{\ell}/q)+E\pmod 1
\]
in the coefficient torus, with stipulated uniform common input \(S\in R\), independent uniform public rows \(A_i\in R\), and scalar iid noise \(f_t(x)=\sum_{m\in\mathbb Z}e^{-tm^2}e^{2\pi i mx}\) on every coordinate. The reference is \(G_t(y)=\prod_i f_{q^2t}(qy_i)\), not Haar. Write
\[
 D_A=D(F_{A,t}\|G_t),\quad M=q^{(\ell-1)n}.
\]
For a scalar error, let \(U=qE\bmod 1\) be its phase and \(J=\lfloor qE\rfloor\bmod q\) its digit with \(E\in[0,1)\). Write \(p(j\mid u)=f_t((u+j)/q)/(q f_{q^2t}(u))\), \(X=-\log p(J\mid U)\), and
\[
 H=\mathbb E X,\qquad v_c=\mathbb E\operatorname{Var}(X\mid U),
           \qquad v_p=\operatorname{Var}(\mathbb E[X\mid U]),\qquad
 T=\log M-\sum_{i=1}^N X_i,\qquad u_N=(\log M-NH)/\sqrt N .
\]
All expectations defining \(X_i\) use independent scalar errors, not samples from an unknown experiment. Let \(\Phi\) be the normal CDF, \(h(x)=x\log x\) with \(h(0)=0\), and \(G\sim N(0,1)\).
There is a compact neighborhood \(I\subset(0,\infty)\) of the Shannon threshold \(t_*\) defined by \(\ell H_q(t_*)=(\ell-1)\log q\), on which, uniformly for \(t\in I\),
\[
 \mathbb E_A |D_A-L_{n,t}|=O_{q,\ell,I}\left(\frac{(\log(n+1))^2}{\sqrt n}\right),
 \qquad
 L_{n,t}=\mathbb E T_+
       +\mathbb E_G h\!\left(\Phi\!\left(
                     \frac{\sqrt{v_p}G-u_N}{\sqrt{v_c}}\right)\right).
                                                                    \tag{1}
\]
At \(v_p=0\) interpret the second term literally with \(\sqrt{v_p}G=0\). No positivity assumption on \(v_p\) is needed. In the critical window \(u_N=O(1)\), the second term captures the absolute order-one correction after subtracting the **finite-\(N\)** stop-loss moment \(\mathbb E T_+\). It is not in general obtained by first averaging the conditional low mass and then applying \(h\). Equation (1) does not replace \(\mathbb E T_+\) by its normal leading term when claiming absolute \(o(1)\) precision.

For rational \(t\in I\) and \(0<\varepsilon<1\), \(L_{n,t}\) admits a deterministic additive-\(\varepsilon\) approximation in time polynomial in \(n\), the input bit length, and \(1/\varepsilon\) for fixed \(q,\ell,I\). Thus (1) gives a computable aggregate for the **equal-width random-row law** with a vanishing ensemble error, without a treewidth or mixed-width premise. It does not approximate the relative entropy uniformly for all public designs. It is an evaluation of a specified forward distribution; it does not yield likelihoods at individual points, classify observations, infer input labels, or give a solver or complexity claim for the search or decision problem.

## 2. Quotient model, equality of scores, and a rare-event bound

As in the earlier [TV result](ring-lwe-grid-forward-resolvability.md), \(A_1\) is a unit with probability \(1-e^{-\Omega_q(n)}\) for fixed odd \(q\). Given that event, \(b_i=A_i/A_1\) for \(i=2,\ldots,\ell\) are independent uniform ring elements. Conditioning on all phases \(\theta\), the error digits \(Z\in R^\ell\) have a known product law \(p_\theta\); the conditional reference is uniform. The forward output conditional on \(\theta\) is constant on each coset of the public image. Hence both density ratio and relative entropy descend exactly to the quotient \(H_bZ=(Z_i-b_iZ_1)_{i\ge2}\), whose reference is uniform on \(R^{\ell-1}\). In this section and the next, let \(Q\) be the joint reference on \((\theta,z)\) with the true phase marginal and independent uniform quotient \(z\). The density ratio is
\[
 L_b(\theta,z)=M\sum_{x:H_bx=z}p_\theta(x).                            \tag{2}
\]
For any set of source pairs \((\theta,x)\), its restricted pushforward has the same formula restricted to those pairs.

For each proper ideal \(I'\subsetneq R\), put
\[
  T_{I'}(\theta,x)=(\ell-1)\log |R/I'|+
                    \log p_\theta(Z\bmod I'=x\bmod I').
\]
Then \(T_0=T\) in distribution. We call a source pair \(\gamma\)-good if \(T_{I'}\le-\gamma\) for every nonzero proper ideal. Its failure probability is \(e^{-\Omega(n)}\) when \(\gamma=O(\log n)\), uniformly in a sufficiently small \(I\). Here are the precise ingredients from the earlier TV proof. Every ideal at fixed odd \(q\) is extended from a fixed dyadic base ring for all sufficiently large \(n\). Each projected digit law, with phases kept, becomes a direct product over \(n/n_0\) base blocks. (The odd-prime residue degrees scale by \(n/n_0\); lifting the fixed-level CRT powers gives all ideals and the direct sum by exponent classes.) For every nonzero proper ideal the conditional entropy divided by \(\log|R/I'|\) in one row is strictly larger than \(H_q(t)/\log q\) on every positive fixed compact heat interval. This follows from the triangular digit chain and strict scalar log-time entropy slope, with strictness for direct full-order pivots coming from an additional nonperiodic digit convolution. These are proved in §§2,4 of the linked fixed-modulus theorem. At \(t_*\) the expected \(T_{I'}\) is therefore at most \(-c n\). Finiteness of the base ideal family and continuity give one \(c>0\) on \(I\). Uniformly positive base conditional probabilities and the independent product decomposition give bounded single-block variables; Hoeffding and a union bound give the asserted exponentially small failure probability. The entire analysis applies to composite odd \(q\) through those same proper-ideal facts.

We use two ways to exploit the exact collision mechanism in this quotient. For fixed \((\theta,x,x')\) with \(v=x-x'\), the ideal \(I'=Rv_1\) gives
\[
  \Pr_b[H_bx=H_bx']=\mathbf 1_{\{v_i\in I'\ \forall i\}}\,|I'|^{-(\ell-1)}.
                                                                    \tag{3}
\]
The \(I'=0\) case can contribute only \(x'=x\). For a \(\gamma\)-good pair \((\theta,x)\) this implies the pointwise, in the pair, bound
\[
                 \mathbb E_b L_b(\theta,H_bx)\le e^T+1+K e^{-\gamma},
                                                                    \tag{4}
\]
where \(K\) is a constant bounding the number of proper ideals. Indeed, proper nonzero sectors can each be enlarged to all \(x'\equiv x\bmod I'\) and contribute at most \(e^{T_{I'}}\); the unit sector contributes at most 1. This is an averaged bound over the public design, not over source digits and not an independence claim for the different sectors. Similarly, if \(r_b\) is the density of the restricted output on good pairs with \(T<-\gamma\), and \(c(\theta)\) is their conditional source mass, (3) gives
\[
                 \mathbb E_b\int (r_b-c(\theta))^2\,dQ
                                      \le K e^{-\gamma}.            \tag{5}
\]
For (5), expand the conditional second moment. The full ideal sector contributes at most \(c(\theta)^2\). In each proper sector including 0, enlarge the pair set to identical projections. A projection atom retaining nonzero trimmed mass has original mass at most \(e^{-\gamma}|R/I'|^{-(\ell-1)}\); the sum of squared trimmed masses times \(|R/I'|^{\ell-1}\) is at most \(c(\theta)e^{-\gamma}\). Subtract \(c(\theta)^2\) exactly, using the conditional mass identity. Integrating the phase gives (5).

## 3. Locating the order-one entropy term

Take \(\gamma=8\log(n+1)\). Split (2) as \(L_b=r_b+s_b+m_b\), where \(r_b\) is as above, \(s_b\) corresponds to good \(T>\gamma\), and \(m_b\) is the remainder. The total mass of \(m_b\), independent of \(b\), is \(O((1+\gamma)/\sqrt n)+e^{-\Omega(n)}\). Indeed \(X\) has uniformly bounded moments on \(I\); \(\operatorname{Var} X\ge v_c>0\) uniformly, since some conditional digit table is nonuniform, continuously in phase. For the latter, the zero-phase table includes \(f_t(0)>f_t(1/q)\), by pairing each cosine with its positive Fourier coefficient and using the first term for strictness. Berry–Esseen bounds the probability of the middle strip by \(O((1+\gamma)/\sqrt n)\).

On a high good input the own term \(e^T\) is present, so \(\log L_b(\theta,H_bx)-T\ge0\). By (4) and \(\log(1+x)\le x\),
\[
  \mathbb E_b\int s_b\log L_b\,dQ
   - \mathbb E[T\,\mathbf 1_{\rm high,good}]\ \in\
                        [0,(1+K e^{-\gamma})e^{-\gamma}].
\]
The difference is nonnegative for each design, so the same bound holds for the mean absolute discrepancy. Replacing the truncated term by \(\mathbb ET_+\) costs at most \(\gamma\Pr(|T|\le\gamma)+O(n e^{-\Omega(n)})\).

For a good middle pair, the negative part of the log is at most \(\gamma\) from its own term. Jensen applied to \(\log(1+L_b)\) and (4) bounds the average positive part by \(\log(2+e^\gamma+K e^{-\gamma})\). The bad-ideal event contributes only \(O(n e^{-\Omega(n)})\) since \(\log L_b\le\log M\) and \(\log L_b\ge T\ge -C n\) at every drawn source pair. Therefore \(\mathbb E_b|\int m_b\log L_b\,dQ|=O((1+\gamma)^2/\sqrt n)\).

For the low part, the effect of the middle part on its log costs at most \(\int m_b\,dQ\), by \(\log(1+x)\le x\). Each fiber-phase support \(B_b\) of \(s_b\) has conditional \(Q\)-mass at most \(e^{-\gamma}\): at a fixed phase there are at most \(M e^{-\gamma}\) heavy source atoms, hence at most that many quotient images. The high part contamination of the low integral is bounded by
\[
        2\int_{B_b}\sqrt{r_b s_b}\,dQ
                       \le 2\left(\int_{B_b} r_b\,dQ\right)^{1/2},
\]
using \(\log(1+x)\le2\sqrt x\), the log split \(\log(1+a+b)\le\log(1+a)+\log(1+b)\), and high mass at most 1. By (5) and Cauchy–Schwarz,
\(\mathbb E_b\int_{B_b}r_b\le e^{-\gamma}+\sqrt K\,e^{-\gamma}\). Low contamination is nonnegative for each \(b\), so its expected absolute value is \(O(e^{-\gamma/2})\) plus the middle mass. Finally \(\int r_b\log r_b\) differs from \(\mathbb E h(c(\theta))\) in mean absolute error \(O(e^{-\gamma/4})\), using (5) and
\[
  |x\log x-y\log y|\le C|x-y|^{1/2}+C|x-y|^2\quad(x\ge0,\ 0\le y\le1).
\]
This follows by compact \(\tfrac12\)-Hölder continuity for \(x\le2\) and the quadratic bound for \(x>2\). Combining the three parts yields the first conclusion with the correction \(\mathbb E h(c(\theta))\), up to \(O((\log(n+1))^2/\sqrt n)\) in mean absolute deviation. The exponentially rare nonunit designs also cost at most \(O(n e^{-\Omega(n)})\), since before quotienting the conditional ratio is bounded by \(q^N\) and \(D_A\) is nonnegative.

## 4. The phase correction and its evaluation

Replacing \(c(\theta)\) by \(\Pr(T\le0\mid\theta)\) changes it in average absolute value by \(O((1+\gamma)/\sqrt n)\), from the strip bound and rare-ideal estimate. For probabilities, \(|h(x)-h(y)|\le C\omega(|x-y|)\) with the concave modulus \(\omega(d)=d(1+\log(1/d))\), so the change after applying \(h\) is \(O((\log(n+1))^2/\sqrt n)\).

Let \(\mu_i=\mathbb E[X_i\mid\theta_i]\), \(v_i=\operatorname{Var}(X_i\mid\theta_i)\). The sum of the independent bounded \(v_i\)'s is at least \(Nv_c/2\) outside a phase event of exponentially small probability, and \(v_c\) is bounded below on \(I\). Conditional Berry–Esseen on the good event gives
\[
     \Pr(T\le0\mid\theta) =
          \Phi((\sum_i\mu_i-\log M)/\sqrt{\sum_i v_i})+
                      O(N^{-1/2}).
\]
Inclusive thresholds cause the same bound by continuity of the normal comparison. Replacing the denominator by \(\sqrt{Nv_c}\) costs \(O(N^{-1/2})\) in averaged absolute value: the scale derivative of the Gaussian CDF is uniformly bounded on bounded-ratio scales, and \(\mathbb E|\sum_i v_i-Nv_c|=O(\sqrt N)\). The modulus \(\omega\) again bounds the effect after \(h\). To replace \(\sum_i(\mu_i-H)/\sqrt N\) by \(\sqrt{v_p}G\), apply a third-order Lindeberg Taylor replacement to
\[
                  x\longmapsto h(\Phi((x-u_N)/\sqrt{v_c})).
\]
Its third derivative is uniformly bounded, independently of \(u_N\): as the argument tends to \(-\infty\), the ratios of derivatives of \(\Phi\) to \(\Phi\) grow only polynomially by the Gaussian Mills bounds and are multiplied by a Gaussian-small factor; the other tail is immediate. The input summands have bounded third moments, as do their matched Gaussians. Thus the replacement costs \(O(N^{-1/2})\), including \(v_p=0\). This yields (1).

We detail the numerical claim to distinguish it from an asymptotic existence statement. On the fixed compact heat interval, \(p(j\mid u)\) is uniformly bounded below and \(p\), \(-\log p\), and the joint density of \((J,U)\) have uniformly bounded first derivatives in \(u\) on \([0,1]\). Approximate the distribution of a scalar \(X\) by a Riemann mesh \(O(\varepsilon/N^2)\) on \(u\), and round the finite set of costs to spacings \(O(\varepsilon/N)\). Moving a phase to its mesh node and rounding changes a realization cost by \(O(\varepsilon/N)\); an \(O(\varepsilon/N^2)\) per-coordinate mass error from quadrature and arithmetic changes a product distribution in TV by at most \(O(\varepsilon/N)\). Since \(T_+=O(N)\), the total expectation error is \(O(\varepsilon)\). Positive quadrature weights can be normalized after rational rounding; the \(N\)-fold integer-grid convolution of those weights has \(O(N^2/\varepsilon)\) possible cost states. Bounded-precision poly-bit scalar evaluations and exact rational convolution (or suitably rounded convolution) compute the first term; the precision for the threshold \(\log M\) is additive \(O(\varepsilon)\). The phase means and variances are one-dimensional scalar integrals with the same smoothness. Compute \(H\) to additive \(O(\varepsilon/\sqrt N)\) and \(v_p\) to \(O(\varepsilon^2)\) if near zero (clip a rounded variance at zero). A truncated normal integral with \(O(\sqrt{\log(1/\varepsilon)+1})\) radius and a polynomial mesh computes the second term. Its uniformly bounded derivatives and the lower bound on \(v_c\) ensure numerical stability. Reducing constants in the meshes delivers error at most \(\varepsilon\). All scalar wrapped densities here admit exponentially convergent Fourier series on the fixed heat interval. These steps take polynomial bits and time; there is no enumeration over the forward ring images or private inputs.

## 5. Comparison

The scale and average information-density upper bound are classical in channel resolvability; see [Hayashi](https://arxiv.org/abs/cs/0503088), [Parizi–Telatar–Merhav](https://arxiv.org/abs/1601.04276) for the exponential regime of random coding, and [Watanabe–Hayashi](https://arxiv.org/abs/1404.5507) for second-order TV. The earlier linked TV theorem and its fixed-odd-modulus ideal structure are inputs, not claims of novelty here. The increment is the absolute KL error and the conditional-phase-dependent order-one correction for the systematic ring ensemble, with deterministic numerical evaluation of the resulting aggregate. The calculation does not cover growing moduli, binary ramification, arbitrary fixed designs, or unknown-input computation.
