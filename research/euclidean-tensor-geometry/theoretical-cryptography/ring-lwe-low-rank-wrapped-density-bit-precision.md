# Bit-precision evaluation of a full wrapped Gaussian with low-rank widening

A given full-dimensional torus Gaussian need not factor after an archimedean width is increased at one place. Nevertheless, in the dyadic coefficient chart a **bounded-rank covariance increase** leaves a useful positive integral. We evaluate its log density to any requested bit precision without a numerical lower bound on the original spherical variance. The algorithm accounts for the exact torus wraps even at points tied between several closest lifts.

## 1. Forward model and statements

Given \(y\in\mathbb Q^N/\mathbb Z^N\), a positive rational variance \(w\), and a rational \(N\)-by-\(r\) matrix \(B\), let \(\rho_{w,B}(y)\) be the Haar density on \(\mathbb T^N\) of \(N(0,wI+BB^{\mathsf T})\) modulo \(\mathbb Z^N\). A given deterministic shift can be subtracted from \(y\). For fixed \(r\), \(\log\rho_{w,B}(y)\) can be approximated to absolute error \(2^{-P}\) in deterministic time polynomial in the binary input length, \(P\), and the **numerical** parameter
\[
                         1+\|B\|_{\rm F}/\sqrt w .                  \tag{1}
\]
No numerical \(1/w\) factor occurs, and there is no lower bound on the density at the declared point. The result allows the same low-rank increment to correlate coordinates of a prescribed joint vector; it does not assert any independence among them. The normalization and all errors below refer to the full \(N\)-dimensional density, not a rank-\(r\) projected marginal. Rank zero is just a product of scalar wrapped densities.

For the dyadic field \(K=\mathbb Q(\zeta_{2N})\), \(N\ge2\) a power of two, the basis \(\zeta_{2N}^j/N\) of its codifferent gives an orthogonal torus chart, with squared length \(1/N\) when both embeddings of each conjugate pair are counted. Increasing the common canonical variance only at one complex place adds a rank-two positive covariance in this chart. Thus the theorem applies to the stated full known torus response with a supplied signal, at a polynomial relative widening of the common spherical baseline, including a baseline exponentially small in its bit length. The shape of this covariance is the one-place structure used in [PRSD, Definition 6.4](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf); that definition is about a supplied ideal-lattice Gaussian stock, not only the continuous torus density evaluated here. There is a separate extreme-widening sufficient test on the dyadic torus in §6. No statement covers the entire intermediate range without a condition, or averages over a hidden or shared label. The calculation neither supplies the PRSD decision oracle nor cancels the actual ideal-stock or quantum requirements.

## 2. A positive fixed-dimensional integral and a relative cutoff

Let \(Z\sim N(0,I_r)\); define
\[
 f_w(x)=(2\pi w)^{-1/2}\sum_{\ell\in\mathbb Z}
                 e^{-(x-\ell)^2/(2w)},\quad
 x_i(z)=y_i-(Bz)_i .
\]
Conditioning on the given covariance representation gives the exact positive formula
\[
  \rho_{w,B}(y)=(2\pi)^{-r/2}\int_{\mathbb R^r}
             e^{-\|z\|^2/2}\prod_{i=1}^N f_w(x_i(z))\,dz .          \tag{2}
\]
It is an identity between known forward densities; the latent variable is not an input to find. If \(w\ge H=P+\lceil\log_2(8N+8)\rceil+20\), the scalar Fourier coefficients \(e^{-2\pi^2 wj^2}\) imply \(\sup|f_w-1|\le4e^{-2\pi^2 w}\). This bounds the product's log error from zero by \(8Ne^{-2\pi^2 w}\), and mixing over \(Z\) does not increase the bound. Return zero in this branch.

Otherwise \(w\le H\). If \(c_w=(2\pi w)^{-1/2}\), uniformly in \(x\),
\[
 c_w e^{-1/(8w)}\le f_w(x)\le c_w K_H,\qquad K_H=8(1+H).
\]
The lower bound keeps the nearest lift. For the upper bound reduce \(x\) to \([-1/2,1/2]\), keep its nearest term, and bound the rest by twice the decreasing Gaussian sum at distances \(j-1/2\), \(j\ge1\). An integral bound gives \(1+2\sum_{j\ge1}e^{-(j-1/2)^2/(2w)}\le3+\sqrt{2\pi w}\le K_H\). Keep the cube \(\mathcal Q=[-R,R]^r\), where \(R\ge1\) is a power of two with
\[
 R^2/2\ge N/(8w)+N\lceil\log_2 K_H\rceil+
                              P+20+\lceil\log_2(2r+2)\rceil,
\]
chosen as the least such power. Since \(\Pr[\|Z\|_\infty>R]\le2r e^{-R^2/2}\), the omitted mass is less than \(2^{-P-18}\) times the full density, *uniformly in its value*. Although \(R\) may be exponentially large, its bit length is polynomial. The number of half-integer walls \(x_i(z)\in\frac12+\mathbb Z\) crossing \(\mathcal Q\) is bounded by
\[
             \sum_i (2+2R\|B_{i,*}\|_1).
\]
Here \(R\sqrt w\) is polynomially bounded in \(N,P\) for fixed \(r\), because \(w\le H\). Thus the number of walls, unlike \(R\) itself, is polynomial in the data and (1).

## 3. Wrap cells and affine cost clipping

Partition \(\mathcal Q\) by these rational walls, reducing \(y_i\) first to a fixed representative in \([-1/2,1/2]\). In full-dimensional cells choose the constant nearest integers \(\nu_i\) and put \(t_i(z)=x_i(z)-\nu_i\), so \(|t_i(z)|\le1/2\) on each cell closure. For a constant affine coordinate on a wall choose either nearest integer. Other boundary sets have Lebesgue measure zero; no particular tie convention changes (2). On the cell,
\[
 \frac{f_w(x_i(z))}{c_w}
       = e^{-t_i(z)^2/(2w)}\sum_{\ell\in\mathbb Z} e^{-a_{i,\ell}(z)},
      \qquad a_{i,\ell}(z)=\frac{\ell^2-2\ell t_i(z)}{2w}\ge0 .   \tag{3}
\]
The zero term is one. For all \(|\ell|>K_0\), with \(K_0=8(P+N+H+20)\), \(\ell^2-|\ell|\ge\ell^2/2\) and \(\ell^2/(4w)\ge|\ell|\), so the omitted sum is at most \(4e^{-K_0}\). In particular the relative error after multiplying \(N\) factors is less than \(2^{-P-18}\); the denominator in each relative estimate is at least one.

Let \(m_0=2K_0+1\) and \(L=P+30+\lceil\log_2((N+1)m_0)\rceil\). On each first-stage cell, further split by the affine walls \(a_{i,\ell}=L\), \(|\ell|\le K_0\). Keep those terms with \(a_{i,\ell}\le L\) and drop the others. The effect is at most \(Nm_0e^{-L}<2^{-P-18}\) relative, again by the persistent unit term. Constant affine tests at equality can be retained. Thus the remaining integrand on a rational polytope \(\mathcal C\) is, up to the external constant in (2)–(3),
\[
 e^{-\Psi(z)} W(z),\qquad
 \Psi(z)=\|z\|^2/2+\sum_i t_i(z)^2/(2w),\qquad
 W(z)=\prod_i\sum_{\ell\in J_i}e^{-a_{i,\ell}(z)},                 \tag{4}
\]
where \(0\in J_i\), every retained cost belongs to \([0,L]\), and \(1\le W\le m_0^N\). Nothing is expanded into all joint lift combinations.

In fixed dimension the number and construction cost of both arrangements are polynomial in the number of hyperplanes and their bit lengths. For these bounds one may just insert each hyperplane, keep both half-space intersections when full-dimensional, and use vertex enumeration from subsets of at most \(r\) bounding equations to test bounded rational intersections. The usual hyperplane cell bound \(O_r((1+m)^r)\) for \(m\) hyperplanes follows by induction on the hyperplane insertion and the dimension of the induced arrangement on it. It also bounds the intermediate steps, including degenerate arrangements. All coefficient bit lengths and all vertex calculations are polynomial by fixed-dimensional linear algebra. Empty or lower-dimensional cells are omitted.

## 4. Rational truncation around a quadratic minimum on each cell

The function \(\Psi\) has positive-definite rational Hessian. Determine its minimum point \(z_*\) on \(\mathcal C\) and value \(\Psi_*\) by checking stationary points in the affine spaces of active subsets of size at most \(r\). For a constrained quadratic minimum the gradient is a combination of the active normals; a basis of their span suffices to obtain the affine space in which the constrained point is stationary. Solving the corresponding rational linear equations gives such candidates, and taking the least value among the feasible ones includes the true value. No hidden lattice point is part of this finite-dimensional convex computation. Write \(G(z)=\Psi(z)-\Psi_*\). On the cell \(0\le G\le U\), with for instance the integer \(U=2+\lceil rR^2+N/w\rceil\). There is a useful relative lower bound
\[
 J_{\mathcal C}:=\int_{\mathcal C}e^{-G(z)}W(z)\,dz
                    \ \ge\ e^{-1}U^{-r}\operatorname{vol}(\mathcal C). \tag{5}
\]
Indeed the set \(z_*+U^{-1}(\mathcal C-z_*)\) is contained in the cell, scales its volume by \(U^{-r}\), and has \(G\le1\) by convexity. This argument makes no numerical lower bound on the volume or on the uncentered mass.

Write the exact rational completion
\[
            G(z)=\ell_0(z)+\sum_{j=1}^r \lambda_j L_j(z-z_*)^2,
\]
where \(\ell_0(z)=\nabla\Psi(z_*)\cdot(z-z_*)\ge0\) on \(\mathcal C\), and the \(\lambda_j>0\) and linear forms \(L_j\) come from a rational \(LDL^{\mathsf T}\) factorization of the quadratic part. Choose rational \(p_j\) between \(\sqrt{\lambda_j}/2\) and \(\sqrt{\lambda_j}\) by rational comparisons. Set
\[
 \tau=P+40+r\lceil\log_2 U\rceil+N\lceil\log_2 m_0\rceil,\qquad
 h=\lceil\sqrt\tau\rceil.
\]
Keep the additional rational half spaces \(\ell_0(z)\le\tau\) and \(|p_j L_j(z-z_*)|\le h\). At any excluded point one nonnegative contribution to \(G\) exceeds \(\tau\). At retained points \(G\le(1+16r)\tau\), since \(\lambda_j/p_j^2\le4\) and \(h^2\le4\tau\). By (5), the deleted mass is at most \(e^{1-\tau}U^rm_0^N J_{\mathcal C}<2^{-P-30}J_{\mathcal C}\). This is why no numerical tessellation of an ellipsoidal level set is needed. The retained region is still a rational polytope, and the cost ranges there (including those in \(W\)) are polynomial numbers even when \(\Psi_*\) is not.

## 5. Exact integrals of bounded-range Taylor polynomials

On the retained polytope approximate \(e^{-x}\) uniformly over \(0\le x\le\max(L,(1+16r)\tau)\) with a rational Taylor polynomial. For requested uniform absolute error \(2^{-Q}\), degree \(O_r(L+\tau+Q)\) suffices: the alternating-exponential Taylor remainder on the nonnegative real interval has magnitude at most \(x^{D+1}/(D+1)!\). Apply the polynomial to \(G\) and to each kept affine cost \(a_{i,\ell}\) before forming the product in (4). By telescoping the product of \(N+1\) factors, the uniform error of the resulting integrand is at most \(2^{-Q}(N+1)(2m_0)^{N+1}\). Choosing
\[
 Q=P+40+r\lceil\log_2 U\rceil+(N+2)\lceil\log_2(2m_0)\rceil+
                                            \lceil\log_2(N+1)\rceil
\]
makes the error times the retained volume at most \(2^{-P-30}J_{\mathcal C}\), by (5). Thus the exact rational integral of the polynomial is positive, despite the polynomial not being required to be positive pointwise.

The total polynomial degree after multiplying is \(O((N+1)(L+\tau+Q))\), so its expanded number of coefficients is polynomial for fixed \(r\). Exact rational operations have polynomial bit length: a common denominator can be obtained by multiplying the input denominators for (4), \(G\), and the polynomial coefficients and raising to a polynomial degree; the numerator bit lengths obey the corresponding finite multinomial bounds. Triangulate the retained rational polytope, for example by enumerating its faces and taking their rational barycenters in a pulling subdivision. In fixed dimension all enumerations and the resulting simplices are polynomial in the number of constraints. On each simplex a rational affine substitution and the integral \(\prod_j b_j!/(r+\sum_j b_j)!\) of a monomial over the standard simplex give an exact rational integral multiplied by the absolute volume Jacobian. Polygon degeneracies can be omitted. There is no accuracy cost proportional to the inverse volume.

For each cell, keep \(-\Psi_*+\log J_{\mathcal C}\) in log form using the approximation just proved. Combine the polynomial number of positive integrals by log-sum-exp, dropping terms below the largest contribution by \(P+\lceil\log_2(\#\text{cells}+1)\rceil+30\) if helpful. This introduces only another exponentially small relative error. Account for \(-N\log(2\pi w)/2-r\log(2\pi)/2\) and use polynomially many guard bits for all logs. The preceding error budgets imply total error \(2^{-P}\). Large negative energies are never exponentiated without first subtracting their respective minima or maxima.

For the dyadic application, entries of the specified place projection or of \(B\) may be bit-computable real numbers, rather than rational. They can be rationalized with a polynomial precision guard under supplied binary magnitude and positive lower-variance bounds. Here are uniform estimates ensuring this is not an assumption of robust positioning relative to a wall. For positive \(w\) in a binary-bounded interval, \(|\partial_x\log f_w(x)|\) and \(|\partial_w\log f_w(x)|\) are at most \(2^{O(b)}\), if \(w\in[2^{-b},2^b]\). After removing the nearest term the denominator is at least one, and the relevant one- and two-moment numerators are bounded by sums of \( (|\ell|+1)^j e^{-(\ell^2-|\ell|)/(2w)}\), \(j=1,2\), times powers of \(1/w\). Compare the Gaussian tails with their integrals. On a common truncated cube, using the smaller variance and adequate extra guard for both tails, changing \(B,y,w\) by \(2^{-Q'}\) therefore changes the conditional log product by at most \(2^{-Q'}2^{\operatorname{poly}(\text{input bounds},\log R,\log N)}\). Cube tails have the uniform relative estimate of §2; integrate the pointwise ratio bound on the cube. The necessary precision is polynomial in the bit lengths and \(P\). A numeric upper bound on (1) can be increased by a factor of two. Exact wall sorts can then be done on the rational instance; no exact comparison between algebraic values and ties is needed.

## 6. One-place dyadic widening: a separate broad-branch certificate

For \(N\ge2\) dyadic, write the one-place covariance as \(w I+a^2 P_j\), where \(P_j\) is the rank-two orthogonal projector for a complex place in the normalized power chart, indexed by an odd exponent \(j\) of the primitive root. Choose \(b_w=\max(1,\lceil\log_2(2+1/w)\rceil)\) and a dyadic integer \(K\ge1\) with \(wK^2\ge P+30+Nb_w\). If
\[
       a^2\ \ge\ N\,N^{(N-2)/2}K^{N-2}
                \big[P+30+N\lceil\log_2(2K+1)\rceil\big],            \tag{6}
\]
then \(|\log\rho(y)|\le2^{-P}\) at every \(y\). The test uses integers of polynomial bit length in the supplied dimensions, \(P\) and variance bits, even for a width that is numerically enormous. It is not claimed necessary.

Indeed, the Fourier tail beyond \(\|u\|>K\) is bounded by \(e^{-wK^2}(1+w^{-1/2})^N\). This is obtained by using half the spherical quadratic to pay for the tail and summing the other half over all integer frequencies. For any \(0\ne u\in\mathbb Z^N\), let \(U_u(X)=\sum_i u_iX^i\). Its evaluation at any primitive \(2N\)-th root is a nonzero algebraic integer, and each conjugate is at most \(\sqrt N\|u\|\) in modulus. The norm product has absolute value at least one. Keeping the conjugate pair at place \(j\) gives
\[
       \|P_j u\|^2=(2/N)|U_u(\zeta_{2N}^j)|^2
                 \ge (2/N)(\sqrt N\|u\|)^{-(N-2)} .
\]
The equality is just the unit-normalized sine and cosine transform on the dyadic power chart. Under (6) the nonzero low frequencies, at most \((2K+1)^N\) in number, have total absolute Fourier mass smaller than \(2^{-P-20}\), using the factor \(e^{-2\pi^2a^2\|P_j u\|^2}\). Hence their density error plus the spherical tail is small enough for the log conclusion. No enumeration of these frequencies is performed. This covers a separate extreme-widening branch and does not fill the gap between (1) and (6).

## 7. Comparison and proof boundary

[Edelsbrunner–O'Rourke–Seidel](https://doi.org/10.1137/0215024) describe hyperplane arrangements, and [Baldoni et al.](https://arxiv.org/abs/0809.2083) study exact polynomial integration over simplices. Neither routine is the novelty here. The positive wrapped factorization and the affine and quadratic range reductions give a high-bit evaluation without processing a numerical mesh on scale \(w\) or summing over all lifts. The earlier [signed low-rank Gaussian cubature](signed-low-rank-gaussian-cubature.md) is a related forward partition result: in the covariance-update case its negative precision factors can scale as \(w^{-1/2}\) even at fixed relative widening, so its stated numerical parameters are not bounded here. It covers signed perturbations not treated by this positive-covariance method. The earlier [fixed-dimensional torus projection](ring-lwe-declared-projection-theta-evaluation.md) uses a bounded narrow dimension of the *observable*, not the fixed dimension of the extra Gaussian in (2); all \(N\) narrow coordinates may remain in the present result. The [finite-nonconvex sampling note](ring-lwe-finite-nonconvex-gaussian-stock.md) gives TV sampling under its distinct theta-curvature condition rather than this deterministic relative log-density guarantee.

Only given shifts, covariance and declared evaluation points appear throughout. The one-place test uses algebraic nonvanishing on this given torus, not recovery or distinguishing a cryptographic transcript. The accompanying verifier checks finite cube, arrangement, rational objective and integration identities and compares generated low-dimensional densities; it is not an all-dimensional partition implementation.
