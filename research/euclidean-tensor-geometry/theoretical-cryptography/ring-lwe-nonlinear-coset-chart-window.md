# A full-dimensional obstruction to nonlinear coset product charts at the Ring-LWE Shannon window

A linear basis can be chosen to put the noiseless image in its own coordinates. One can also allow an arbitrary nonlinear relabeling of the remaining cosets. We show a genuinely different obstruction for this larger class: at the critical same-width noise scale, conditional noise fibres split into two types, nearly point masses and genuinely diffuse laws. Relabeling all points of a fibre, by **any** permutation, cannot remove this variation. The result is a statement about full-dimensional representations of a supplied noise law, not an inference or sample transformation algorithm.

## 1. Setup and statements

Fix an odd prime \(q\), \(1\le k<\ell\), and let dyadic \(n\to\infty\). Put \(R=\mathbb F_q[X]/(X^n+1)\), \(N=\ell n\), and let \(A\in R^{\ell\times k}\) have independent uniform public entries. Its given grid image is \(C=A R^k\subseteq\mathbb F_q^N\) in coefficient coordinates, with quotient \(Q=\mathbb F_q^N/C\). Let \(E\) have independent scalar wrapped heat coordinates \(f_t(y)=\sum_{j\in\mathbb Z}e^{-t j^2}e^{2\pi i j y}\), where \(t=t_n\to t_*>0\) stays in a compact positive interval. The stipulated uniform input \(S\in R^k\) is independent of \(E\). The fully specified forward law is \(Y=AS/q+E\pmod1\).

Write the scalar noise phase \(U=qE\bmod1\), digit \(J=\lfloor qE\rfloor\bmod q\), and conditional digit law \(p_u(j)=f_t((u+j)/q)/(qf_{q^2t}(u))\). For \(X=-\log p_U(J)\), set
\[
 H_t=\mathbb E X,\qquad v_c(t)=\mathbb E\operatorname{Var}(X\mid U),\quad
 v_p(t)=\operatorname{Var}(\mathbb E[X\mid U]), \quad V_t=v_c(t)+v_p(t).
\]
In the full vector notation write \(\phi\) for the phases, \(J\) for the entire digit vector, \(K_\phi\) for its conditional law, and
\[
 W=J+C,\quad \pi_\phi(w)=K_\phi(W=w),\quad
 m_\phi(w)=\max_{j\in w}\frac{K_\phi(j)}{\pi_\phi(w)},\qquad
 T=(\ell-k)n\log q+\log K_\phi(J).
\]
All maxima are mathematical descriptors of a given probability law. No procedure to locate the maximizing grid points is intended. Let
\[
              z_n=\frac{(\ell-k)n\log q-NH_t}{\sqrt{NV_t}}.
\]
Assume first \(z_n\to z\in\mathbb R\), and write \(\mathsf N\) for the standard normal CDF. Then
\[
           \mathbb E_{A,\phi,J}\big|m_\phi(J+C)-1_{\{T>0\}}\big|\longrightarrow0. \tag{1}
\]
In particular the distribution of the typical fibre maximum for a typical public design tends to the two-atom law with values \(1,0\) of probabilities \(\mathsf N(z),1-\mathsf N(z)\), respectively. The average maximum is not the whole conclusion: the mass of intermediate maxima tends to zero.

A **coset chart** at known \(A,\phi\) bijectively labels every point of a given coset by a coordinate from an alphabet of size \(|C|\), and every coset by a quotient label. Its choices may depend arbitrarily on \(A,\phi\), but the first labels are within-fibre permutations and the quotient label may depend only on the coset. This includes every chart equivariant under adding \(C\): in that case the within-fibre maps are translations in the chosen copy of \(C\), up to a fixed identification, but the quotient relabeling and the translations may be arbitrarily nonlinear. Let \(\mathcal D_{\rm ph}(A)\) be the infimum TV error for representing the charted **noise** by a product of the fibre label and the quotient label conditional on \(\phi\), keeping the joint phase/quotient marginal exactly the same. The fibre law of this product may depend on \(\phi\). Put \(v_c=v_c(t_*)>0\) and \(v_p=v_p(t_*)\ge0\). Uniformly over all such charts and products,
\[
 \mathcal D_{\rm ph}(A)\ \ge\
  \mathbb E_G \min\!\left\{\mathsf N\!\left(
        \frac{z\sqrt{v_c+v_p}-\sqrt{v_p}G}{\sqrt{v_c}}\right),
      1-\mathsf N\!\left(
        \frac{z\sqrt{v_c+v_p}-\sqrt{v_p}G}{\sqrt{v_c}}\right)\right\}
                         -o_{\Pr(A)}(1),                                    \tag{2}
\]
where \(G\sim N(0,1)\). The right side has a strictly positive limit for finite \(z\), including if \(v_p=0\). If the competing joint law may change the phase/quotient marginal, half of the lower bound still holds.

If a single common fibre law is required, independent of \(\phi\), and the quotient marginal is kept, the lower bound strengthens to \(\min(\mathsf N(z),1-\mathsf N(z))-o_{\Pr(A)}(1)\). This last lower bound is attained for \(z\ge0\), by an existence argument even within the equivariant class. More generally on the approaching small-noise side \(z_n\to+\infty\) with \((\ell-k)\log q-\ell H_t=o(1)\), such a product approximation of error \(o(1)\) **exists** in the equivariant class, without a linearity or computational guarantee. This clarifies why an exact linear factorization obstruction does not extend to every nonlinear representation and every noise window.

## 2. The two types of conditional fibres

Except with probability \(e^{-\Omega(n)}\) over \(A\), \(\dim_{\mathbb F_q} C=kn\). In fact the fixed odd prime has only a fixed number of CRT factors and each has degree \(\Theta_q(n)\); in a field of size \(q^f\), the expectation of nonzero vectors in the kernel of a uniform \(\ell\times k\) matrix is at most \(q^{-(\ell-k)f}\). A union over factors proves the assertion. Work on full-rank designs for the fibre identities, and discard the exponentially small exceptional event only afterwards.

Let \(F_A\) be the density of the full forward law and \(G_t(y)=\prod_i f_{q^2t}(q y_i)\) the phase-preserving grid reference. The common reference is not Haar. At the true draw, \(L=F_A(Y)/G_t(Y)\) is \(q^{(\ell-k)n}\pi_\phi(W)\): the uniform shift on \(C\) makes the forward digit distribution uniform inside each fibre, with its original quotient mass. Thus the true drawn noise atom has **within-fibre** weight
\[
                      a=\frac{K_\phi(J)}{\pi_\phi(W)}=e^T/L.                \tag{3}
\]
Always \(L\ge e^T\) since the contribution of the stipulated true term in the mixture has exactly that size.

We give the two tail estimates, using only a first moment over the public design. For an ideal \(I\le R\) write \(d_I=\dim R/I\) and \(K_{\phi,I}\) for the projected noise law modulo \(I^\ell\). Conditioning on the true label, phase and noise digit, a public image of a label difference generating ideal \(I\) is uniform on \(I^\ell\). There are at most \(|I|^k\) such differences, so
\[
       \mathbb E_A[L-e^T\mid S,\phi,J]
             \le 1+\sum_{0<I<R}
                 \exp[d_I(\ell-k)\log q]\,K_{\phi,I}(J+I^\ell).              \tag{4}
\]
This estimate is before any conditioning on the public rank. No independence of different label differences is used.

Every proper nonzero ideal in the sum has uniform strict conditional entropy slack over coefficient pivots. The proof is the [fixed-base and pivot argument](ring-lwe-critical-product-mixtures.md): the quotient is a product of a linear number of independent fixed-size base blocks; in each block a quotient-pivot product plus independent nonpivot translates gives strict entropy increase near phase zero, because the pivot product has a unique mode there and at least one nonpivot column is nonzero. Uniform positivity and the compact heat interval make the excess a positive constant per block, uniformly over the finitely many proper ideal types. Hoeffding on the block log probabilities then bounds each proper term in (4) by \(e^{-c n}\), except with probability \(e^{-c n}\) over \(\phi,J\). The same proof works when \((\ell-k)\log q-\ell H_t=o(1)\), since the full-rate gap in a proper direction then contributes only \(o(n)\).

Use \(h=n^{1/4}\). On \(T>h\) with all proper terms good, (4) and Markov imply \(L-e^T\le e^{T-h/2}\) apart from joint probability \(O(e^{-h/2})\); this follows by dividing the conditional bound by \(e^{T-h/2}\). Hence \(a\ge 1/(1+e^{-h/2})\) there, after removing the negligible rank-defect event. On \(T<-h\), the unconditional density identity gives
\[
            \Pr_{A,Y\sim F_A}\{\log L<-h/2\}\le e^{-h/2},
\]
since \(F_A=L G_t\). The draw \(Y\) produced by the stipulated shift plus the true noise has exactly this \(F_A\) law. By (3) its within-fibre atom is at most \(e^{-h/2}\) on the complement. The middle interval \(|T|\le h\) has probability \(o(1)\) by the triangular-array Berry–Esseen theorem for the bounded scalar surprisals with variance bounded below. Thus
\[
                   a-1_{\{T>0\}}\longrightarrow0
                         \quad\text{in joint probability and in mean}.     \tag{5}
\]
These estimates describe sizes of unknown atoms of a known forward conditional distribution; they do not compute those atoms from any response.

It remains to pass from size-biased sampling of \(a\) to the maximum. Given \(A,\phi,W\), the drawn \(J\) uses the conditional fibre probabilities. If \(m=m_\phi(W)\in[\epsilon,1-\epsilon]\), it samples a maximizing atom with probability at least \(\epsilon\), and that atom lies in the same intermediate interval. Thus the probability of intermediate \(m\) is at most \(\Pr(a\in[\epsilon,1-\epsilon])/\epsilon=o(1)\) for fixed \(0<\epsilon<1/2\). If \(m>1-\epsilon\), the probability of not sampling its largest atom is at most \(\epsilon\), and if \(m<\epsilon\), every atom is below \(\epsilon\). This shows \(\limsup\mathbb E|m-1_{\{T>0\}}|\le 2\epsilon\), and letting \(\epsilon\downarrow0\) proves (1). Because \(T\) is independent of the public design, the conditional mean of its indicator equals its unconditional mean. Markov on the averaged error in (1) proves the claimed typical-fixed-design statement.

## 3. Why even nonlinear charts cannot remove the variation

The chart's within-fibre permutation leaves \(m_\phi(w)\) unchanged. For any conditional product reference whose fibre marginal is \(\alpha_\phi\), its largest fibre atom is some \(b_\phi\in[0,1]\) independent of the quotient label. On any finite alphabet the difference of the two largest-atom probabilities is at most TV: for a singleton realizing one maximum, use the absolute probability difference and exchange the laws in the other direction. Therefore the joint TV with the same \((\phi,W)\) marginal is at least
\[
             \int \mathbb E_{W\mid A,\phi}|m_\phi(W)-b_\phi|\,dP(\phi).
\]
With \(p_\phi=\Pr(T>0\mid\phi)\), replacing \(m\) by the coupled indicator in (1) lowers this bound by at most the joint coupling error \(\epsilon_A=\mathbb E_{\phi,J}|m-1_{\{T>0\}}|\). The remaining bound is
\[
       \mathbb E_\phi[p_\phi(1-b_\phi)+(1-p_\phi)b_\phi]-\epsilon_A
                    \ \ge\ \mathbb E_\phi\min(p_\phi,1-p_\phi)-\epsilon_A.    \tag{6}
\]
Here \(p_\phi\) depends only on the scalar known noise law, not \(A\). Also \(\mathbb E_A\epsilon_A\to0\). If the competing product changes the \((\phi,W)\) marginal, first restore the original marginal while keeping its conditional fibre law; this costs the TV distance between the two marginals, at most the original approximation error. This gives the factor \(1/2\) claim. With a common \(b\) independent of phases, the bound in (6) instead reads \(\min(\Pr(T>0),1-\Pr(T>0))-\epsilon_A\).

We evaluate the phase-adaptive expression. For \(X_i=-\log p_{\phi_i}(J_i)\) let \(\mu_i(\phi_i)=\mathbb E[X_i\mid\phi_i]\) and \(v_i(\phi_i)=\operatorname{Var}(X_i\mid\phi_i)\). Conditional on phases the \(X_i\) are independent and bounded. For odd \(q\ge3\), each table at every phase remains nonuniform: the scalar heat has strictly decreasing radial density and at most two locations at the same radius. Thus \(v_i(\phi_i)\) has a uniform positive lower bound on the compact heat interval, since the table is positive. Conditional Berry–Esseen, with those actual variances, gives
\[
       p_\phi=\mathsf N\!\left(
       \frac{(\ell-k)n\log q-\sum_i\mu_i(\phi_i)}
                         {\sqrt{\sum_i v_i(\phi_i)}}\right)+O(N^{-1/2})       \tag{7}
\]
uniformly in the phases (a strict threshold instead of a closed one changes only the same error). The denominator divided by \(\sqrt N\) converges in probability to \(\sqrt{v_c}\) by uniform boundedness and the law of large numbers. If \(v_p>0\) the centered sum of conditional means divided by \(\sqrt N\) converges to \(N(0,v_p)\); if \(v_p=0\) it tends to zero in mean square by continuity of the scalar variance. Substitution gives the \(\mathsf N\)-variable in (2), and its minimum with the complement has a bounded continuous integrand, so its expected value converges. The error \(\epsilon_A=o_{\Pr(A)}(1)\) proves (2) simultaneously over charts and comparisons.

For the existential upper bound, pointwise on every finite fibre there is a most-probable point. There exists a chart taking one such point per fibre to the same distinguished fibre label, compatible with the translation action of \(C\) (every coset is a free transitive \(C\)-set). With point-mass fibre reference and the original \((\phi,W)\) marginal, its TV error is exactly \(1-\mathbb E_{\phi,W}m_\phi(W)\). This is a finite-choice existence statement; in the varying phases a measurable choice exists by a fixed finite order and continuous masses. By (1) the error tends to \(1-\mathsf N(z)\) for typical \(A\), matching the phase-independent lower bound at \(z\ge0\). Finally if \(z_n\to+\infty\) while the full-rate gap is \(o(1)\), the same proper-ideal estimate holds and \(\Pr(T>h)\to1\) by concentration. The high-\(T\) part of (5) suffices for \(\mathbb E_{\phi,W}m_\phi(W)\to1\) in probability. The existence claim has no bit-complexity guarantee and supplies no chart evaluation rule from observations.

## 4. Scope relative to complexity and the literature

Conditioning a noise distribution on a quotient fibre is classical for linear additive codes. See, for example, the conditional additive channel model in [Hayashi–Watanabe](https://doi.org/10.3390/e22040460). The same scalar second-order window already controls [known forward total variation](ring-lwe-grid-forward-resolvability.md), and the separate [scalar-input KL profile](ring-lwe-fixed-odd-kl-profile.md) uses the conditional phase mean and variance for an order-one correction. The contribution here is the **two-type law of fibre maxima** and its consequence for all nonlinear coset charts; it is not a new capacity statement or a worst-case-to-average-case reduction. In particular it is different from the [linear code/noise width tradeoff](ring-lwe-basis-independent-code-noise-width.md): (2) is about a rank-one split into the full fibre and the full quotient, not arbitrary cuts of arbitrary nonlinear tensor representations, while the small-noise existence statement shows that allowing nonlinearity can matter. Neither direction proves a polynomial-time algorithm, a lower bound on arbitrary algorithms, or a search or decision conclusion. The model uses a fixed odd prime, spherical same-width dyadic continuous noise and its exact phases, not rounding or a concrete parameter set.
