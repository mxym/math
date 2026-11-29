# Sharp logarithmic stability for almost normed real two-dimensional tensors

This note gives a deterministic linear-query evaluator under a true uniform **near-norm** promise, rather than a promise of an exactly normed tensor with noisy coefficient measurements. The result is for real output dimension two; it is not a statement about dimension four, two logical qubits, or general BQP.

## 1. Theorem and coefficient procedure

For \(n\ge1\), identify \(\mathbb R^2\) with \(\mathbb C\) as real Euclidean spaces. Let \(F:(\mathbb R^2)^n\to\mathbb C\) be real multilinear, with
\[
      \big||F(v)|^2-1\big|\le\epsilon
      \quad\hbox{for every product of real unit input pairs},
      \qquad 0\le\epsilon\le1/4 .
\tag{1}
\]
Write \(F_\varnothing\) for its value with all pairs \(e_0=(1,0)\), and \(F_i\) when only site \(i\) uses \(e_1=(0,1)\). From just these \(n+1\) values one can choose signs \(\sigma_i=\pm1\) and a unit complex \(c\) so that, uniformly on all unit input pairs,
\[
       \left|F(v)-c\prod_i(a_i+\sigma_i\mathrm i b_i)\right|
           \le C\min\{1,\epsilon\log(n+1)\}
\tag{2}
\]
for an absolute constant \(C\). For exact norm preservation the error is zero. The logarithmic order in (2) is sharp, up to constants, as distance to the class of exactly normed tensors. In particular mere approximate normalization is enough for constant-accuracy readout at a sufficiently small \(O(1/\log(n+1))\) tolerance; an inverse-polynomial gap can use correspondingly more accurate normalization.

One can instead use the raw complex number \(F_\varnothing\) for \(c\) at only \(O(\epsilon)\) additional error, avoiding a square root. Orientation uses squared magnitude comparisons, so evaluation takes a linear number of constant-dimensional field operations. Explicit rational or fixed-degree algebraic coefficients and input pairs of polynomial bit length give polynomial bit cost. For rational approximations of the queried coefficients, any additive error \(\delta\le1/4\) at each query is small enough to recover the same orientations below; using the raw approximate empty coefficient adds at most \(\delta\) to the final error. A fixed **real** effect \(0\preceq E\preceq I\) on the two output coordinates changes its unit-vector quadratic readout by at most \(2d+d^2\) for vector error \(d\) (and an additional \(O(\epsilon)\) if normalizing the original near-unit output). We do not interpret a single complex scalar as having a nontrivial complex-linear one-dimensional quantum measurement.

## 2. Peel the winding monomial and control its residual phase

Write \(v_i=(\cos\theta_i,\sin\theta_i)\), \(z_i=e^{2\mathrm i\theta_i}\). Real multilinearity gives
\[
            F(v)=e^{-\mathrm i\sum_i\theta_i}P(z_1,\ldots,z_n)
\]
with a complex polynomial \(P\) of degree at most one in each variable. On the product circle (1) bounds its modulus. With other variables on that circle, write \(P=A+Bz_i\). The minimum circle modulus is \(\big||A|-|B|\big|\ge\sqrt{1-\epsilon}\). In particular the index of the larger coefficient cannot change as the other circle variables vary over a connected torus. At all other variables equal to one the two coefficients are
\[
                  A=(F_\varnothing+\mathrm i F_i)/2,\qquad
                  B=(F_\varnothing-\mathrm i F_i)/2 .
\]
Take \(\nu_i=0\) or \(1\) according as \(A\) or \(B\) dominates, and set \(\sigma_i=2\nu_i-1\). The magnitude gap is at least \(\sqrt{1-\epsilon}\); noise at most \(\delta\) in each local coefficient affects the magnitude difference by at most \(2\delta\), proving the stated sign stability.

Factor \(P(z)=z^\nu Q(w)\) with \(w_i=z_i\) if \(\nu_i=0\) and \(w_i=z_i^{-1}\) otherwise. The polynomial \(Q\) is again multi-affine, and every one-variable slice on the remaining unit circles has dominant constant term. Thus \(Q\) is zero-free on the closed polydisk. To verify this, extend one circle at a time to a disk. At each step the next variable's boundary values are already nonzero under the previous extensions, so its winding number, hence number of zeros in its disk, is constant as the previous variables move in their connected disks. When those previous variables are on the circle, dominant constant term gives winding zero. This proves the induction, including the boundary. In particular any normalized exactly normed \(F\) is a single exact phase monomial as will also follow from the next estimate.

For any fixed point \(w\) on the product circle, write \(q(\zeta)=Q(\zeta w_1,\ldots,\zeta w_n)\). It is a zero-free polynomial of degree at most \(n\) on the closed disk. The maximum modulus principle applied in each variable to \(Q\) and to \(1/Q\) implies that its modulus squared is in \([1-\epsilon,1+\epsilon]\) on the whole polydisk. An analytic logarithm \(h\) of \(q\) exists on a neighborhood of the unit disk. Put \(f(t)=\operatorname{Re}h(e^{\mathrm i t})=\log|q(e^{\mathrm i t})|\). Then \(\|f\|_\infty=O(\epsilon)\), and
\[
                       \|f'\|_\infty=O(n(n+1)\epsilon).
\]
Indeed \(|q(e^{it})|^2-1\) is a trigonometric polynomial of radius at most \(n\), each Fourier coefficient has modulus at most \(\epsilon\), and taking its derivative costs at most \(n(n+1)\epsilon\) before the logarithmic denominator bounded below by \(1-\epsilon\).

By the Schwarz integral formula the boundary imaginary part of \(h-h(0)\) is the periodic harmonic conjugate of \(f\). For completeness, take imaginary parts in the analytic kernel \((e^{it}+\zeta)/(e^{it}-\zeta)\) and approach the boundary after subtracting the constant \(f\) at the singular point. This gives the principal-value kernel \(\cot(t/2)\) against \(f(\theta-t)-f(\theta)\), divided by \(2\pi\), with a possible sign depending on orientation. For \(|t|\le1/(n+1)^2\) the difference is at most \(\|f'\|_\infty |t|\); its integral against the absolute kernel is \(O(\epsilon)\). On the rest use \(2\|f\|_\infty\) and the bound \(O(1/|t|)\) on the kernel to get \(O(\epsilon\log(n+1))\). The real part of \(h-h(0)\) is \(O(\epsilon)\). Exponentiating changes the bound by only an absolute constant: \(|e^s-1|\le e^{\max(0,\operatorname{Re}s)}|s|\) by integrating \(e^{ts}s\). Consequently
\[
          |Q(w)-Q(0)|=O(\epsilon\log(n+1))
\]
at every product-circle point, and hence \(|Q(w)-Q(1,\ldots,1)|\) has the same bound. That latter value is \(F_\varnothing\); replacing it by its unit normalization costs \(O(\epsilon)\). This proves (2), with the constant bound from the unit-modulus template if the logarithmic quantity is large.

A related exact obstruction for shared-angle polarization follows already from the winding step. If a symmetric multi-affine \(P\) is nonvanishing on the product circle, symmetry makes all \(\nu_i\) equal. Its diagonal polynomial \(p(z)=P(z,\ldots,z)\) therefore has winding either zero or \(n\). Indeed the residual \(Q(z^{\pm1},\ldots,z^{\pm1})\) is a loop of winding zero since \(Q\) is zero-free on the polydisk. If a degree-at-most-\(n\) diagonal polynomial \(p\) has no unit-circle zeros but a number strictly between zero and \(n\) inside the disk, its symmetric multi-affine polarization **must** vanish somewhere on the product circle. Even a tied monomial \(p(z)=z^j\) with \(0<j<n\) gives this obstruction. Thus a well-normalized tied circuit is not automatically well-normalized on independent copies.

## 3. Matching logarithmic examples by polarization

For large \(n\) let \(m=\lceil\sqrt n\rceil\), \(r=1-1/m\), \(R=1+1/(2m)\), and \(L=\lceil\log_2(n+1)\rceil\). Let \(\kappa=\min(\epsilon/64,1/(64L))\), for \(0<\epsilon\le1/4\). Use the principal logarithm on the right half-plane to define
\[
                   g(z)=\exp\!\left(\mathrm i\kappa
                     \log\frac{1+rz}{1-rz}\right).
\]
On \(|z|\le R\), indeed \(rR\le1-1/(2m)\), the fraction has positive real part and magnitude between \(1/(4m)\) and \(4m\). Its logarithm has modulus at most \(\log(4m)+2\). On \(|z|\le1\), \(|g|\) lies between \(e^{-2\kappa}\) and \(e^{2\kappa}\). Let \(p_n\) be the Taylor truncation of \(g\) at degree \(n\). Cauchy's bound applied to \(g-1\) on radius \(R\) gives
\[
 \|p_n-g\|_{|z|\le1}
   \le 4\kappa m(\log(4m)+2)R^{-n}
   \le\kappa/4
\tag{3}
\]
for sufficiently large \(n\): \(\|g-1\|_{|z|\le R}\le2\kappa(\log(4m)+2)\) by the choice of \(\kappa\), the geometric tail multiplier is \(R^{-n}/(R-1)\), and \(R^{-n}\le e^{-n/(3m)}\). Hence \(\big||p_n|^2-1\big|\le\epsilon\) throughout the disk, and also \(|p_n-1|<1/4\), by the upper bound on \(\kappa\). At \(z=\pm1\), \(g\) is \(e^{\pm\mathrm i\kappa\log(2m-1)}\); the two values differ by at least \(\kappa\log(2m-1)\), since the angles are small. Equation (3) implies that the two polynomial values differ by \(\Omega(\kappa\log(n+1))\).

Let \(P\) be the symmetric multi-affine polarization of \(p_n\), obtained by replacing each \(z^k\) by the elementary symmetric polynomial of degree \(k\) divided by \(\binom nk\). The Grace–Walsh–Szegő coincidence theorem on the convex closed unit disk shows that each value of \(P\) on the polydisk is some value of \(p_n\) in the disk. Thus \(P\) inherits the two uniform bounds above; the two diagonal endpoint values are unchanged. Set \(F(v)=e^{-\mathrm i\sum\theta_i}P(e^{2\mathrm i\theta_1},\ldots)\), which is real multilinear since each term becomes a product of \(a_i+\mathrm i b_i\) or \(a_i-\mathrm i b_i\). Every exactly normed template corresponds to a unit constant times a monomial \(z^\nu\). A nonconstant such monomial has value \(-1\) at some product-circle point and so cannot be uniformly closer than one to \(P\) (which is within \(1/4\) of \(1\)). A constant cannot uniformly approximate both endpoints to less than half their separation. Therefore the distance to exact normalization is
\[
                        \Omega\big(\min\{1,\epsilon\log(n+1)\}\big)
\]
for all sufficiently large \(n\) and \(0<\epsilon\le1/4\). This is a sharp stability order, not a lower bound on the number of queries to evaluate an arbitrary supplied polynomial.

The coincidence theorem is classical; for the precise convex circular region formulation see [Borcea–Brändén, The Lee–Yang and Pólya–Schur programs, I, Theorem 4.6](https://www.ams.org/journals/jams/2009-22-02/S0894-0347-08-00618-8/S0894-0347-08-00618-8.pdf). The logarithmic estimate above uses the displayed elementary kernel bound, not a higher-dimensional normed tensor factorization conjecture.

Run `python3 verify_factor_real_two_norm_stability.py` in ordinary mode for exact orientation/phase-polynomial checks, rational Taylor-polarization identities, and finite arithmetic consistency checks. The analytic proof controls the full continuous domain.
