# No accidental wrapped-Gaussian factorizations at algebraic nome

The [torsion-incidence theorem](ring-lwe-torsion-factorization.md) tests factorization or equality of normalized, supplied wrapped-Gaussian weights **for all common heat scales**. This companion closes the single-scale problem when the base nome \(b=e^{-t}\) is algebraic, e.g. given as a rational number in \((0,1)\). It also strengthens the exceptional-scale statement to a finite exceptional set. The distinction is real: an explicit two-block example acquires independence at a transcendental nome without factoring as a heat family.

## 1. Statement

Keep the same finite additive blocks, rational phases and rational positive heat ratios as in the torsion-incidence theorem. For each fixed \(x\), let \(R_x(t)\) be a ratio in either of its tests: a pairwise conditional log-interaction comparison (before taking logs), or the normalized comparison of two lists. More generally the numerator and denominator can each be a product of scalar wrapped Gaussians \(f_{\lambda t}(z)\), with rational \(z\) and identical multiplicities of their rational ratios \(\lambda\).

* At every \(t>0\) with algebraic \(e^{-t}\), \(R_x(t)=1\) if and only if \(R_x\equiv1\) over all \(t>0\). In fact a nonconstant \(R_x\) has transcendental value at every such scale.
* If \(R_x\not\equiv1\), the positive scales where it equals one form a finite set, and for a common denominator \(D\) of the heat ratios their values of \(j(i t/(\pi D))\) are algebraic. The same conclusions hold for the exceptional scales where the factorization graph differs from its all-scale graph.

Consequently the exact bit-polynomial root-incidence algorithm also computes the true graph and normalized-law equality at any single algebraic nome, without evaluating the theta constants or operating in a modular-function field. If \(b\) is given in binary rational form, the recognized bounded bag-state forward summation is also bit-polynomial at that scale. The condition is on the **nome**, not on the heat itself. In particular, by Hermite–Lindemann an algebraic heat \(t>0\) has a transcendental nome. All inputs specify a known forward law, with no inverse inference or cryptanalytic claim.

## 2. From torsion shifts to algebraic modular functions

Set \(\tau=i t/(\pi D)\) on the positive imaginary axis and \(a=D\lambda\in\mathbb Z_{>0}\). With \(Q=e^{2\pi i\tau}\), put
\[
 \Theta_z(\tau)=\sum_{m\in\mathbb Z}e^{\pi i\tau m^2+2\pi i m z},
 \qquad f_{\lambda t}(z)=\Theta_z(a\tau).
\]
For rational \(z\) write \(s=z+1/2\). The product of the two phase terms in [Jacobi's formula](https://dlmf.nist.gov/20.5.E9) shows
\[
       \Theta_z(\tau)=-e^{\pi i s/2}\,\eta(\tau)\,
                                  g_{(1/2,s)}(\tau),             \tag{1}
\]
where \(\eta(\tau)=Q^{1/24}\prod_{m\ge1}(1-Q^m)\) and \(g_{(r,s)}\) is the usual Siegel function. Indeed its factor \(Q^{B_2(r)/2}\) is \(Q^{-1/24}\) at \(r=1/2\), its phase is \(-e^{-\pi i s/2}\), and its factors at the half-integer powers are \(1+e(\pm z)Q^{m-1/2}\). Its characteristic is not integral even when \(s=0\).

For a common even denominator \(L\) of all these characteristics, \(g_{(1/2,s)}^{12L}\) is a meromorphic modular function of level \(L\), without zeros or poles in the upper half-plane. We use the classical Kubert–Lang theorem in the formulation of [Koo–Shin–Yoon, Prop. 2.1(i),(iii)](https://arxiv.org/pdf/1608.06708), or [Koo–Shin, p. 1](https://arxiv.org/pdf/1202.3213) for the arithmetic Fourier field. Substitution \(\tau\mapsto a\tau\) changes the level by at most replacing \(L\) with a multiple of \(aL\): conjugating a matrix in \(\Gamma(aL)\) by \(\operatorname{diag}(a,1)\) gives a matrix in \(\Gamma(L)\). Meromorphicity at cusps is preserved. To verify this, for a rational cusp \(c\) choose matrices taking infinity to \(c\) and \(a c\); the intervening rational upper-triangular map after this substitution is \(\tau\mapsto u\tau+v\) with positive rational \(u\) and rational \(v\), so a Laurent expansion in a cusp parameter remains a meromorphic Puiseux expansion, with the width enlarged as needed. The expansion at infinity has algebraic coefficients, also directly from (1).

The matching heat counts cancel each \(\eta(a\tau)\). Thus the ratio \(R_x\), as a function of \(\tau\), after raising to \(12L\) is a modular function of finite level, holomorphic and nonzero in the upper half-plane, whose Fourier coefficients at infinity are algebraic. The constants \(e^{\pi i s/2}\) in (1) are roots of unity and cause no problem. No claim is made that the level or polynomial relations have small numerical degree.

A nonconstant modular function with algebraic Fourier coefficients is algebraic over \(\overline{\mathbb Q}(j)\), and any finite algebraic value it assumes lies above an algebraic value of \(j\); see [Bhowmik–Pathak, Theorem 1.6](https://www.cmi.ac.in/~siddhi/TranscModFn.pdf). In this application one can also see the assertion as follows. Finite level gives an algebraic relation over \(\mathbb C(j)\) by the finite compact modular curve cover. Clearing denominators and using Fourier expansion at infinity gives a homogeneous linear system for the coefficients of a relation of those finite degrees. Its entries are algebraic and it has a nonzero complex solution, so it has a nonzero algebraic solution: the row span stabilizes after finitely many rows and has the same rank over the two fields. Thus the function is algebraic over \(\overline{\mathbb Q}(j)\). For a nonzero function \(F\) algebraic over this field the minimal polynomial has nonzero constant term; clearing denominators yields a polynomial relation whose constant term is a nonzero polynomial in \(j\). At any zero of \(F\) that polynomial in \(j\) must vanish. Apply this to \(F=R_x^{12L}-\alpha^{12L}\) for a proposed algebraic value \(\alpha\).

The ratio \(R_x\) tends to one as \(t\to\infty\), so it cannot be a constant other than one. A nonconstant ratio has nonconstant \(12L\)-th power. At algebraic \(b=e^{-t}\), the full modular nome \(Q=b^{2/D}\) is algebraic, and [Nesterenko's Corollary 2](https://doi.org/10.1070/SM1996v187n09ABEH000158) implies that \(j(\tau)\) is transcendental, the complex Mahler–Manin conclusion. Hence \(R_x\) cannot take an algebraic value at that point. This proves the promised exact reduction to the all-scale test without a floating-point comparison.

For finiteness, if the ratio is nonconstant, use the same nonzero constant-term polynomial for \(F=R_x^{12L}-1\). It yields finitely many possible values of \(j\). Each can occur for at most two points of the positive imaginary axis: \(j\) separates modular orbits, a point \(iy\) with \(y\ge1\) has no distinct equivalent point \(iy'\) with \(y'\ge1\) (use \(\operatorname{Im}(\gamma i y)=y/(c^2y^2+d^2)\)), and \(iy'\) with \(y'<1\) can be inverted. For each nontrivial edge of the all-scale graph choose a single witnessing \(x\) with nonconstant ratio; disappearance of that edge is possible only among the finitely many scales belonging to this witness. Thus the graph has at most finitely many exceptional scales, without claiming a bit-polynomial enumeration of them. A nonidentical normalized equality comparison is handled with the same choice of a witness.

For numerical forward summation at rational \(b\), compute \(t=-\log b\) with guard bits first. Its magnitude has binary bounds from the bit length of \(b\), and \(t\ge1-b>0\). For \(s\le1\), the periodized real formula bounds \(|\partial_s\log f_s(z)|\le C(1+s^{-2})\): divide by the term at a nearest lift and bound the resulting second moment uniformly. For \(s\ge1\), the Fourier derivative and the density lower bound give a uniform bound. The scales \(s=\lambda_i t\) therefore lose only polynomially many guard bits on their logarithms, uniformly in \(z\). The positive bag summation then works as before. This numerical step is separate from the exact graph test.

## 3. An actual exceptional scale

Take \(G=(\mathbb Z/2)^2\), let \(\chi(x)=(x_1+x_2)/2\bmod1\), and use
\[
   W_t(x)=f_t(1/5+\chi(x))\,f_{2t}(1/2+\chi(x)).
\]
There are only two values according to the parity of \(x_1+x_2\). The log of their ratio is
\[
   H(t)=\log\frac{f_t(1/5)}{f_t(7/10)}
                       +\log\frac{f_{2t}(1/2)}{f_{2t}(0)}.      \tag{2}
\]
At small \(t\), the real Gaussian nearest-lift asymptotic shows
\[
     H(t)=\frac{\pi^2}{t}(1/20-1/8)+O(1)<0.
\]
At large \(t\), the first Fourier harmonic yields \(H(t)=4\cos(2\pi/5)e^{-t}+O(e^{-2t})>0\). Hence \(H(t_*)=0\) at some scale, making the weight constant, although the all-scale graph has its single edge. The nome of every such scale must be transcendental by the proved theorem. For a finite rational bracket, the companion checker verifies opposite signs at \(b=1/2\) and \(b=1/4\) using rational bounds on the elementary Fourier terms. This is a supplied forward example and not a claim of a new transcendence theorem.

Run the standard-library `verify_ring_lwe_algebraic_nome.py` for the exact rational sign bracket and the block phase table. This checks the explicit example; it does not purport to numerically verify the cited transcendence theorem.
