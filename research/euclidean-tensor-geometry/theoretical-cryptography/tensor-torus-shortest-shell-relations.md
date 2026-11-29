# Shortest-shell relations determine a wrapped Gaussian mixing profile

Let \(L\) be any fixed Euclidean lattice of positive rank, scaled so \(\lambda_1(L)=1\), and let \(L^\vee\) be its metric dual. Write its shortest shell as \(S=\{\pm v_1,\ldots,\pm v_m\}\) with one choice from each pair. Let
\[
 A=A_{p-1}=\mathbb Z^p\cap\mathbf1^\perp,\qquad
 A^\vee=P_p\mathbb Z^p,
 \qquad
 \Gamma_{\rm sub}=L^\vee\otimes A,\qquad
 \Gamma_{\rm quot}=L^\vee\otimes A^\vee ,
\]
all with the Euclidean tensor metrics and **unscaled** \(A,A^\vee\) factors. Let \(P_{p,s}\) be the probability law obtained by reducing a centered Euclidean Gaussian with density proportional to \(e^{-\pi\|x\|^2/s^2}\) modulo the indicated lattice, and \(U_p\) the corresponding Haar law.

Set \(q=e^{-\pi s^2}\) and let \(p q^2\to\tau\in[0,\infty]\). There is a normal likelihood limit on \(\Gamma_{\rm sub}\); its TV tends to
\[
                          2\Phi(\sqrt{m\tau/2})-1 .
\tag{1}
\]
On \(\Gamma_{\rm quot}\), the limit is
\[
 \mathbb E(1-F_H(G,\tau))_+,\qquad
 F_H(G,\tau)=e^{-m\tau}\int_H
       \exp\!\left(2\sqrt\tau\,\Re\sum_{j=1}^m G_j z_j\right)\,dz.
\tag{2}
\]
Here the \(G_j\) are independent circular standard complex normals (each real coordinate has variance \(1/2\)); \(H\) is the character-image torus
\[
 H=\big\{ (\exp(2\pi i\langle v_j,z\rangle))_{j=1}^m:
                          z\in (L_{\mathbb R})/L^\vee\big\}.
\tag{3}
\]
In (1) and (2) the endpoint values are 0 for \(\tau=0\) and 1 for \(\tau=\infty\). The finite-\(\tau\) limit in (2) is a full likelihood distribution under Haar, not just a Fourier-moment bound.

For comparison the classical theta/smoothing window is \(p q\to z\), not \(p q^2\). The two dual theta sums (including the constant term) converge to
\[
     \Theta_{\Gamma_{\rm sub}^{\vee}}(q)\longrightarrow e^{2mz},
 \qquad
     \Theta_{\Gamma_{\rm quot}^{\vee}}(q)\longrightarrow
                  \int_H\exp\!\left(2z\,\Re\sum_j u_j\right)\,du
     \quad (0\le z<\infty).
\tag{4}
\]
Both diverge for \(z=\infty\). More than the number of shortest vectors can matter: for the quotient, replacing \(H\) by a larger subtorus strictly improves the limiting TV at every \(0<\tau<\infty\). For a single primitive relation with all nonzero coefficients equal in modulus to 1, **lengthening the relation strictly improves it**, too. As a concrete consequence, two four-dimensional base lattices with the same successive minima and the same kissing number can have different limiting TV on the entire quotient window: \(A_2/\sqrt2\oplus\mathbb Z^2\) has strictly larger quotient TV than \(\sqrt{5/4}\,A_4^\vee\). Both have all minima 1 and ten shortest vectors.

All comparisons are for fully given standalone Gaussian distributions. There is no unknown signal or cryptographic instance.

## 1. Geometry and the two theta limits

Write \(G=(L_{\mathbb R})/L^\vee\). The torus of \(\Gamma_{\rm quot}\) is \(G^p/\operatorname{diag}(G)\): orthogonally projecting the product space onto its zero-sum subspace projects \( (L^\vee)^p\) onto \(L^\vee\otimes A^\vee\). Thus wrapped independent ambient Gaussians give the desired quotient law. The torus of \(\Gamma_{\rm sub}\) is instead the subgroup of \(G^p\) with sum zero, since any lift of a point with sum zero in \(G\) can be made to have actual sum zero by subtracting a vector of \(L^\vee\) in one coordinate. The dual characters of the quotient are \((x_i)\in L^p\) with actual sum zero. The dual characters of the subgroup are classes of \(L^p/\operatorname{diag}(L)\), with squared length
\(\sum_i\|x_i\|^2-p^{-1}\|\sum_i x_i\|^2\). These are respectively the tensor lattices \(L\otimes A\) and \(L\otimes A^\vee\).

For \(q\downarrow0\), the heat kernel of \(G\) relative to Haar is
\[
       f_q(y)=\sum_{x\in L}q^{\|x\|^2}\chi_x(y)
              =1+q h(y)+R_q(y),
       \qquad h=\sum_{x\in S}\chi_x.
\tag{5}
\]
Here \(\sum_{x\notin S\cup\{0\}}q^{\|x\|^2}=O_L(q^\beta)\) for a fixed \(\beta>1\), the squared next distinct length. This follows by taking out \(q^\beta\) and using convergence of a Gaussian sum at any fixed \(q_0<1\). The root-tensor theta of \(L\otimes A\) is \(\int_G f_q(y)^p\,dy\), the zero-sum coefficient of the product. If \(p q\to z<\infty\), (5) yields uniform convergence of the integrand to \(\exp(z h(y))\). The pushforward of Haar to \(H\) gives the quotient case of (4).

To get the other limit, take representatives \(x=(x_i)\in L^p\) of the projected tensor. When there is a value repeated at least \(p/2\) times, subtract a most frequent value (break ties deterministically by smallest coordinate index at which it occurs). Then \(x\) has support \(b\le p/2\), and Cauchy–Schwarz gives
\[
              \|P_p x\|^2\ge (1-b/p)\sum_i\|x_i\|^2 .
\]
The total from \(b\le p^{1/3}\) is bounded by the full product theta at \(q^{1-p^{-2/3}}\). When \(p q\to z\in(0,\infty)\), the latter tends to \(e^{2mz}\), by the one-site expansion. The contributions with \(p^{1/3}<b\le p/2\) are \(o(1)\): the bound at each \(b\) is at most \((C p^{b/p}/b)^b\), because \(\binom pb\le (ep/b)^b\) and the one-site nonzero sum at \(q^{1-b/p}\) is \(O(q^{1-b/p})\) uniformly. The base is \(O(p^{-1/12})\) up to \(p/4\), and \(O(p^{-1/2})\) thereafter in this range.

If no value occurs at least \(p/2\) times, subtract the entry \(x_j\) minimizing \(\sum_i\|x_i-x_j\|^2\), ties broken by the first index. This produces a representative with \(b>p/2\); by the all-pairs identity,
\(\|P_p x\|^2\ge\frac12\sum_i\|x_i\|^2\) in this representative. The total of these terms is at most \(2^p(C\sqrt q)^{p/2}=o(1)\); summing over all such representatives only enlarges the count. Conversely for every fixed \(b\), the tuples with \(b\) shortest nonzero entries and otherwise zeros have distinct projected classes for \(p>2b\). Their squared norms are \(b+O(b^2/p)\), and their total weight tends to \((2mz)^b/b!\). Taking successively more fixed supports gives the matching theta lower bound. The limits for \(z=0,\infty\) follow by monotone bracketing; in particular the zero-sum coefficient \(\int_Ge^{z h}\) diverges at infinity since \(h\) is positive in a neighborhood of zero.

With smoothing convention \(\Theta_{\Gamma^\vee}(e^{-\pi s^2})-1\le\epsilon\), for fixed \(\epsilon>0\) one has \(\pi\eta_\epsilon^2=\log p-\log z_\epsilon+o(1)\), where \(z_\epsilon>0\) solves the appropriate right side of (4) equal to \(1+\epsilon\). These functions increase strictly from 1 to infinity: the Taylor coefficients of \(\int_G e^{z h}\) are nonnegative integer counts divided by factorials, and its degree-two coefficient is positive. Monotonicity of the finite theta then yields the inverse asymptotic by bracketing.

## 2. Quotient likelihood and uniform local expansion

Lift Haar on the quotient to independent Haar \(Y_1,\ldots,Y_p\) on \(G\). The likelihood relative to Haar is
\[
                         \int_G\prod_i f_q(Y_i+z)\,dz .
\tag{6}
\]
This follows by averaging the density on the fibers of the quotient; the Gaussian in the quotient was obtained by projecting a product Gaussian.

Assume \(p q^2\to\tau<\infty\). Expanding the logarithms in (6) gives, uniformly in \(z\) in probability,
\[
 \sum_i\log f_q(Y_i+z)
 =q\sum_i h(Y_i+z)-\tfrac12 pq^2(2m)+o_{\mathbb P}(1).
\tag{7}
\]
For precision, the log remainder beyond the quadratic is \(O(p q^3)=o(1)\). The terms involving \(R_q\) in the quadratic difference give \(O(p q^{1+\beta})=o(1)\). Its linear contribution cannot simply be bounded by \(p\|R_q\|_\infty\): instead absolute Fourier summability and the centered character variances give
\[
    \mathbb E\sup_z\left|\sum_i R_q(Y_i+z)\right|
                   \le \sqrt p\,\sum_{x\notin S\cup\{0\}}q^{\|x\|^2}
                   =o(1).
\]
Finally \(p^{-1}\sum_i h(Y_i+z)^2\to\int_G h^2=2m\) uniformly in probability, by applying the law of large numbers to the finitely many Fourier terms of \(h^2\). The joint complex empirical Fourier vector \(p^{-1/2}\sum_i(\chi_{v_j}(Y_i))_j\) converges to the independent circular \(G_j\)'s; Haar orthogonality gives identity covariance and zero pseudocovariance, since there are no opposite pairs in the representative list. Thus (7) converges as a continuous process to a finite trigonometric Gaussian sum minus \(m\tau\). Integration of its exponential gives (2). TV uses \(\mathbb E_U(1-\text{likelihood})_+\), a bounded continuous function on the nonnegative half-line, so distributional convergence suffices.

The limiting likelihood has expectation 1 and second moment
\[
                   \mathbb E F_H^2=\int_H
                        \exp\!\left(2\tau\,\Re\sum_j z_j\right)dz
\tag{8}
\]
by Gaussian integration and Haar translation invariance. This agrees with (4) at \(p q^2\to\tau\) and Parseval. If \(\tau\to\infty\), \(F_H(G,\tau)\le e^{-m\tau+2\sqrt\tau\sum_j|G_j|}\to0\) almost surely. Larger \(s^2\) can always be obtained by adding independent Gaussian noise and cannot increase TV. Thus the finite limiting profiles imply the infinite endpoint by bracketing at every finite \(\tau\), even if along the original sequence \(q\) does not tend to zero.

## 3. Subgroup likelihood by an \(L^2\) match

On the sum-zero subgroup compare the genuine likelihood \(g_p\) with \(k_p=C_p^{-1}\prod_i f_q(Y_i)\), where \(C_p=\sum_{x\in L}q^{p\|x\|^2}\to1\). This is the Haar-normalized product on the subgroup; it is **not** defined by conditioning on a positive-probability event in the ambient product. Under subgroup Haar, \(Y_1,\ldots,Y_{p-1}\) are iid Haar and the last is their negative sum. The log product has the scalar version of (7), with the last coordinate contributing \(o(1)\) uniformly. Thus \(k_p\) converges in law to the lognormal \(\exp(\sqrt{2m\tau}\,Z-m\tau)\).

To transfer the conclusion to the genuine law, its squared \(L^2\) norm is \(\Theta_{L\otimes A^\vee}(q^2)\to e^{2m\tau}\) by (4). For \(k_p\), let \(a_x\) be the Fourier coefficients of \(f_q^2\), all nonnegative. Integrating \(\prod f_q^2\) on the subgroup gives \(\sum_x a_x^p\). Its \(a_0=1+2m q^2+O(q^{2\beta})\); the total of the nonzero \(a_x\)'s is \(O(q)\), hence their \(p\)-th-power total is \(o(1)\). The squared \(L^2\) norm of \(k_p\) has the same limit. The inner product has positive terms in Fourier coordinates. If a class is represented by \(b\) shortest entries and otherwise zeros, its coefficient for \(g_p\) is at least \(q^b\), and for \(k_p\) at least \(C_p^{-1}q^b\): retain just this representative in the periodized product coefficients of \(k_p\). The \(b\)-fixed distinct classes therefore contribute at least \(C_p^{-1}\binom pb(2m q^2)^b\), tending to \((2m\tau)^b/b!\). Summing over more fixed \(b\) gives the matching lower bound for the inner product. Hence \(\|g_p-k_p\|_2\to0\). The lognormal positive-part expectation is exactly (1). This also proves the zero endpoint, and the infinite endpoint again follows by monotonicity in the Gaussian width.

## 4. Strict comparisons of relation tori

Haar on \(H\) depends only on the integer relations of the unoriented shortest representatives, with signs absorbed in the circular Gaussians. Its annihilator consists precisely of integer \(a=(a_j)\) with \(\sum_j a_j v_j=0\). If \(H_1\subset H_2\subset(\mathbb S^1)^m\), Haar convolution gives
\[
 F_{H_2}(G,\tau)=\int_{H_2}F_{H_1}((G_j z_j)_j,\tau)\,dz .
\tag{9}
\]
By invariance of \(G\) and Jensen this is a convex-order contraction, and the corresponding TV in (2) cannot grow.

The contraction is strict for TV when the inclusion is proper and \(0<\tau<\infty\). Indeed at positive radii \(r_j=|G_j|\), the phase Fourier series of \(e^{m\tau}F_{H_1}\) has positive coefficient \(\prod_j I_{|a_j|}(2\sqrt\tau r_j)\) at every \(a\in H_1^\perp\), and zero at others; here \(I_n\) is the modified Bessel coefficient of \(e^{x\cos\theta}\). At positive real \(G\), some such character is nontrivial on \(H_2\) when the inclusion is proper. Its coefficient after restriction to \(H_2\) cannot cancel, since all terms at zero base phase have positive coefficients. Thus the moving \(H_2\)-phase has nonconstant likelihood. On an equal positive radial ray its maximum occurs at phase zero, grows continuously from \(e^{-m\tau}<1\) to infinity, and its minimum is strictly below the maximum at each positive radius. Divergence follows by integrating over a fixed neighborhood of the identity of \(H_1\), and strict increase of the phase-zero maximum follows from the positive Bessel series. At radii slightly past the first crossing of 1, there are neighborhoods of phases on both sides of 1. By continuity this persists for a positive-probability set of Gaussian inputs; Haar gives both phase neighborhoods positive measure. Jensen for \((1-x)_+\) is therefore strict on that set, proving the claimed strict order.

Suppose instead that the annihilator is generated by a single element with \(k\) nonzero entries all \(\pm1\). Orient the representatives so those entries are \(+1\), and relabel them first. At fixed radii, dependence on the Gaussian phases then reduces to their uniform sum \(\theta\in\mathbb S^1\), and (2) is
\[
  e^{-m\tau}\prod_{j=1}^m I_0(t_j)
        \sum_{n\in\mathbb Z}
              \left(\prod_{j\le k}\frac{I_{|n|}(t_j)}{I_0(t_j)}\right)
                 e^{in\theta},
            \qquad t_j=2\sqrt\tau\,|G_j| .
\tag{10}
\]
For \(\ell>k\) the new expression is a convolution in \(\theta\) of the previous one by the probability densities \(e^{t_j\cos\theta}/I_0(t_j)\), \(j=k+1,\ldots,\ell\), with respect to circle Haar. Their Fourier coefficients are exactly the extra factors in (10). Thus Jensen proves the same convex order **even though these two relation tori need not be nested**. It is strict for TV: for positive equal radii, the \(k\)-expression is phase-nonconstant, and its phase maximum at zero grows continuously from \(e^{-m\tau}\) to infinity. The same crossing argument gives a positive-probability set of radii at which values straddle 1. The convolution kernels are strictly positive at all phases, so conditional Jensen on that set is strict.

For \(A_2/\sqrt2\oplus\mathbb Z^2\), the three minimal directions of the first factor can be taken to sum to zero, and the other two are independent in their summands. There is one relation of length three. For \(\sqrt{5/4}\,A_4^\vee\), the minima are precisely the five normalized projected coordinate directions and their negatives, with their only primitive relation the sum of all five. To see completeness, a nonconstant integer tuple on five vertices has at least four unequal pairs, with equality only for one outlier against four equal entries; the variance sum is smallest when its difference is \(\pm1\). Each family spans rank four by its shortest vectors. Thus they share all ordinary successive minima, dimension, and shortest multiplicity, yet the quotient limits are strictly ordered by (10). The subgroup profile (1) agrees for them, illustrating the distinction.

## 5. Context and reproducibility

The repository's [single-circle prime conductor comparison](https://github.com/mxym/math/blob/8b07ee5d6d29575c8d1f27cb76d1c0d7f078f5d9/research/euclidean-tensor-geometry/theoretical-cryptography/prime-cyclotomic-wrapped-gaussian.md) is the \(L=\mathbb Z\) case, where \(F_H\) is one Bessel expression; the [bipartite cycle torus](https://github.com/mxym/math/blob/8b07ee5d6d29575c8d1f27cb76d1c0d7f078f5d9/research/euclidean-tensor-geometry/theoretical-cryptography/bipartite-cycle-torus.md) takes both factor sizes to infinity and has a different moment argument. Here \(L\) is any *fixed* lattice, and the strict comparisons between different relation profiles go beyond either prior model. The normalized phase coefficients in (10) are the classical von Mises Fourier coefficients; see [Pfaff–Kurz–Hanebeck, §III.A–C](https://publikationen.bibliothek.kit.edu/1000062047/78146488). The [exact integral filtration result](https://github.com/mxym/math/blob/47df07ad8c56063fea5377c1e8c33f6f4d775867/research/euclidean-tensor-geometry/theoretical-cryptography/unimodular-tensor-integral-filtration.md) concerns generated sublattices and successive minima, not heat-kernel equivalence; the strict example here shows why that preservation does not imply a universal statistical profile.

The companion small checker verifies the two shortest-shell geometries and early integer Fourier coefficients of the relation partition functions, in particular that their degree-three constant terms already differ. The limiting laws and strict TV inequality are proved analytically for every finite positive \(\tau\), not inferred from finite computations or from second moments.
