# The dyadic wrapped compensation exponent even with one sample

This is a continuation of the [dyadic wrapped compensation theorem](https://github.com/mxym/math/blob/16e3095ec2dd60ca365709e4a3b0f7bb68520ea8/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-wrapped-compensation-fisher.md), and uses its notation. It removes the many-sample hypothesis from the same result, not a change to the oracle modeled in [LPR Lemma 5.16](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf) or [PRSD Lemma 7.2](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf). The new argument controls a product of conditional lattice Gaussians inside a quadratic exponential; a Taylor expansion bounded only by the dimension does not suffice at one sample.

**Theorem.** In the model of that theorem, assume only \(\log(n\ell)=o(n)\), with \(\ell\ge1\) an arbitrary positive integer sequence, possibly fixed. The same sharp exponent
\[
 a+\lambda\psi/4+\sqrt{a\lambda\psi},\qquad
                 \lambda=\lim n\ell u^2/\log(n\ell)
\]
holds for any common proposal, and its single midpoint exponent and spherical grid mixture are also unchanged. Here \(\sigma\in(0,\infty)\) is fixed in coefficient coordinates, \(\psi,\gamma\) are the scalar information factors defined in the preceding theorem, and the statement is still only about preserving probabilities of all events of the compensation law. It is not a search/decision algorithm, an all-oracle limitation, or an implementation claim.

We prove the missing scale \(\ell\le(\log N)^5\), \(N=n\ell\). On it \(N=n(\log N)^{O(1)}\) and \(\log N\sim\log n\). The original theorem covers \(\ell>(\log N)^5\). The proof below works along either type of subsequence. It is enough to analyze \(0\le Nu^2/\log N=O(1)\); the infinite limit follows from restricting to smaller boxes as before. Degenerate zero perturbations are immediate; in the proofs take \(u>0\). Constants may depend on a fixed compact set of scalar widths \(\sigma>0\).

## 1. A quadratic-exponential estimate

The following estimate is used for (i) a real Gaussian conditioned on its scalar wrap, coordinate by coordinate, and (ii) the bounded scalar conditional-mean function of such a wrap, even after an extra bounded scalar weight. We spell out the probabilistic input to avoid replacing a signed matrix by one large row-sum norm.

Let \(X_i\) be independent real variables with bounded means and with uniformly bounded central moments of each fixed order under the changes of density proportional to \(\exp(t X_i-\delta X_i^2/2)\), for all real \(t\) and \(0\le\delta\le C_0u\), with \(C_0\) a fixed constant larger than the bound on \(\|H\|_{\rm op}/u\) plus one. The variables may vary with \(i,n\). Let \(H\) be real symmetric with \(\|H\|_{\rm op}=O(u)\), \(\boldsymbol\mu={\mathbb E}X\), and
\[
                         \|H\boldsymbol\mu\|_\infty=O(u\sqrt{\log N}).
\]
Then for each fixed \(L\), along the stated small-sample scale,
\[
 \log{\mathbb E}e^{X^{\mathsf T}HX/2}
    =\tfrac12 {\mathbb E}(X^{\mathsf T}HX)
       +\tfrac18{\rm Var}(X^{\mathsf T}HX)
       +O(n u^{5/2}+ n u^3(\log N)^2+N^{-L}).
 \tag{1}
\]
It is enough that the changes of densities in use exist and satisfy the stated central moment bounds. For a conditional Gaussian on a one-dimensional translated lattice, completing the square under these tilts changes the width within a compact positive interval and the center by a translation; comparison with a nearest lattice point bounds all its centered moments uniformly. For a uniformly bounded scalar variable these bounds are automatic.

**Positive-matrix case.** First let \(H=A\) with eigenvalues in \([c u,C u]\) for fixed \(0<c\le C\). Let \(V\) denote the diagonal matrix of coordinate variances, and \(\kappa_{3i},\kappa_{4i}\) the third and fourth cumulants. The elementary identity \(\mathbb E_G e^{G^{\mathsf T}x}=e^{x^{\mathsf T}Ax/2}\), with \(G\sim N(0,A)\), turns the integral into the product of scalar moment functions integrated against \(G\). Write the scalar log moments as \(\mu_i z+V_{ii}z^2/2+R_i(z)\), with
\[
 R_i(z)=\kappa_{3i}z^3/6+\kappa_{4i}z^4/24+O(|z|^5),
 \quad |R_i''(z)|=O(1),\quad |R_i'(z)|=O(z^2).
\]
These bounds follow from differentiating scalar tilted log moments; fourth and fifth central cumulants are bounded as well. After absorbing the linear and quadratic terms into the Gaussian, set
\[
 C=(A^{-1}-V)^{-1},\quad b=C\boldsymbol\mu,\quad
 G'\sim N(b,C),\quad R(z)=\sum_iR_i(z_i).
\]
Here \(C=A+O_{\rm op}(u^2)\), \(\|b\|=O(u\sqrt n)\) and \(\|b\|_\infty=O(u\sqrt{\log N})\), the last using \(u\sqrt n=O(\sqrt{\log N})\). The scalar normalizing logarithm of the absorbed Gaussian is
\[
 \frac12\boldsymbol\mu^{\mathsf T}A\boldsymbol\mu+\frac12\operatorname{tr}(AV)
  +\frac12\boldsymbol\mu^{\mathsf T}AVA\boldsymbol\mu
  +\frac14\operatorname{tr}((AV)^2)+O(nu^3).
 \tag{2}
\]
This follows by the inverse and log determinant series, applying the determinant series to the symmetric \(A^{1/2}VA^{1/2}\).

We justify replacing \(\log{\mathbb E}_{G'}e^R\) by \({\mathbb E}_{G'}R\) at the required accuracy. Under the exact \(R\)-tilt of \(G'\), the negative log density has Hessian at least \(c'/u\) times the identity, because \(|R_i''|\) is bounded. The [Bakry–Émery concentration criterion and its Herbst consequence](https://arxiv.org/abs/1807.09845) give coordinate variance \(O(u)\) and Gaussian tails about the mean with variance proxy \(O(u)\). If \(b_R\) is this tilted mean, integration by parts gives \(b_R=b+C\,{\mathbb E}_R \nabla R\). Using \(|R_i'(z)|\le C'|z|\), which also follows from the second derivative bound, yields
\[
 \|b_R-b\|\le O(u)\big(\|b_R\|+\sqrt{nu}\big)
     = O(u^2\sqrt n+\sqrt{n u^3})
     =O(\sqrt{u\log N}).
\]
The potential is strongly convex and coercive, so integration by parts is justified by its Gaussian tails, and the bound is obtained by first absorbing the \(O(u)\|b_R-b\|\) term.

Under both \(G'\) and the exact tilt, \(\max_i|G_i'|\le M=C_L\sqrt{u\log N}\) except with probability \(O(N^{-L})\), by the mean bounds and the coordinate tail estimates. Let \(\bar R\) apply \(R_i\) after clipping each coordinate to \([-M,M]\). It is Lipschitz with constant \(O(\sqrt n M^2)\), so Gaussian concentration for \(G'\) yields
\[
 0\le\log{\mathbb E}_{G'}e^{\bar R}-{\mathbb E}_{G'}\bar R
                       \le O(nu^3(\log N)^2).
\]
The same estimate for \(2\bar R\), Jensen's inequality for the denominator, and Cauchy–Schwarz show that the clipped tilt also gives probability \(O(N^{-L})\) to the complement after increasing \(C_L\). Indeed the exponential of the displayed error tends to one in the small-sample scale. The exact and clipped exponentials coincide on the good region, so their normalizing logarithms differ by \(O(N^{-L})\). Their ordinary Gaussian expectations of \(R\) and \(\bar R\) also differ by \(O(N^{-L})\), after increasing \(C_L\): use \(|R(z)|\le C'\|z\|^2\), the Gaussian fourth moment bound, and the clipped deterministic bound \(O(nM^2)\). Consequently \(\log{\mathbb E}e^R={\mathbb E}R+O(nu^3(\log N)^2+N^{-L})\).

In the expectation use the Gaussian third and fourth moments at mean \(b_i\), variance \(C_{ii}\). The terms of order up to \(u^2\) are
\[
          \tfrac12\sum_i\kappa_{3i}(A\boldsymbol\mu)_i A_{ii}
                    +\tfrac18\sum_i\kappa_{4i} A_{ii}^2.
 \tag{3}
\]
For example \(\sum_i|b_i|^3\le \|b\|_\infty\|b\|^2=O(nu^3\sqrt{\log N})\), and \(\sum_i b_i^2 C_{ii}=O(nu^3)\). The fifth-order remainder is \(O(nu^{5/2}+\|b\|_\infty^3\|b\|^2)\). Replacing \(b\) by \(A\boldsymbol\mu\) in the first retained term costs \(O(nu^3)\) by Cauchy–Schwarz in \(\ell^2\), and replacing \(C_{ii}\) by \(A_{ii}\) likewise. The quadratic variance identity for independent coordinates is
\[
 \operatorname{Var}(X^{\mathsf T}AX)=
 4\boldsymbol\mu^{\mathsf T}AVA\boldsymbol\mu+2\operatorname{tr}((AV)^2)
  +4\sum_i\kappa_{3i}(A\boldsymbol\mu)_i A_{ii}+\sum_i\kappa_{4i}A_{ii}^2.
 \tag{4}
\]
It follows by centering the coordinates and expanding, with off-diagonal pairs matching only themselves and the cubic central term matching a diagonal square. Adding (2)–(3) gives (1) in the positive case.

**Arbitrary sign of the matrix.** Put \(A=H+\delta I\), with \(\delta=C_1u\) larger than \(\|H\|_{\rm op}+c u\), and first absorb \(\exp(-\delta\sum_i X_i^2/2)\) into the independent coordinates. The new means, variances and first four cumulants differ by \(O(u)\) componentwise, and their fixed derivatives in the quadratic tilt are bounded, by scalar moments. Also their vector mean still satisfies \(\|A\boldsymbol\mu_{\rm new}\|_\infty=O(u\sqrt{\log N})\): the extra part from changing the mean is at most \(O(u^2\sqrt n)\) in \(\ell^2\), and the shift by \(\delta I\) costs \(O(u)\) in \(\ell^\infty\). Apply the preceding positive case to the new coordinates. For \(Q_A=X^{\mathsf T}AX\) and \(W=\sum_iX_i^2\), its fresh mean is \(\mathbb E Q_A-(\delta/2)\operatorname{Cov}(Q_A,W)+O(nu^3)\) and its variance is \(\operatorname{Var}Q_A+O(nu^3)\). For the first error use \(\mathbb E Q_A=\boldsymbol\mu^{\mathsf T}A\boldsymbol\mu+\operatorname{tr}(AV)\) and the bounded first two derivatives of the scalar means and variances in the tilt. For the second use (4), with operator and Euclidean norm bounds for the factors, and diagonal bounds for the remaining terms. The absorbed log normalizer is \(-\delta\,\mathbb E W/2+\delta^2\operatorname{Var}W/8+O(nu^3)\), by the scalar Taylor formula and independence. Together these are exactly the displayed mean and variance of \(Q_A-\delta W=X^{\mathsf T}HX\) to order two. This proves (1).

## 2. Log likelihood and joint scalar score moments

Use the one-row spherical base \(P_0\) of the original theorem and its score \(S_D\) for a bounded-operator-norm covariance direction \(D\). All good-event probabilities below are \(1-O(N^{-L})\) for arbitrarily large fixed \(L\), with constants allowed to depend on \(L\). The events may depend on the deterministic direction being studied, uniformly in their probability bounds.

Given the wrapped row \(y\), let \(X\) be the vector of its independent scalar Gaussian lifts in units of the base standard deviation. Then its perturbed likelihood is exactly
\[
 f_u(y)=\det(I+uD)^{-1/2}
               {\mathbb E}\!\left[e^{X^{\mathsf T}H X/2}\mid y\right],
          \qquad H=I-(I+uD)^{-1}.
\]
For a row under \(P_0\), the independent scalar means \(\mu_i(y)=\mathbb E[X_i\mid y_i]\) are bounded and centered, so \(\|H\boldsymbol\mu\|_\infty=O(u\sqrt{\log N})\) on a good event by the ordinary bounded-variable Hoeffding inequality, using the row \(\ell^2\) bound \(O(u)\). The scalar lift laws satisfy the hypotheses of (1). Expanding \(H=uD-u^2D^2+O_{\rm op}(u^3)\) and the determinant gives on this event
\[
 \log f_u =u S_D+\frac{u^2}{2} T_D+
                O(nu^{5/2}+nu^3(\log N)^2+N^{-L}),
 \quad
 T_D=\frac12\operatorname{tr}D^2-
        {\mathbb E}[X^{\mathsf T}D^2X\mid Y]
        +\frac14\operatorname{Var}(X^{\mathsf T}DX\mid Y).
 \tag{5}
\]
Changing \(H\) in the second-order variance term uses the quadratic identity (4), and costs \(O(nu^3)\). The exact expectation is \(\mathbb E_0 T_D=-I(D)\), by differentiating \(\int f_u=1\) at zero twice.

We need concentration of \(T_D\) around this expectation. The conditional scalar means and central cumulants in (4) are smooth periodic functions of the latent standard Gaussian at the spherical base, with bounded values and bounded derivatives, by the summation of one-dimensional Gaussian lifts on a compact phase interval. On the set \(\|D\boldsymbol\mu\|_\infty\le C_L\sqrt{\log N}\), which is good by Hoeffding, the formula (4) and the conditional mean formula show \(T_D\) is \(O(\sqrt{n\log N})\)-Lipschitz in the latent standard Gaussian vector. In detail, the quadratic term \(\boldsymbol\mu^{\mathsf T}D V D\boldsymbol\mu\) differs between two such points by a Lipschitz term of size \(O(\sqrt n)\) when changing the means, and \(O(\sqrt{n\log N})\) when changing \(V\): the norm of the vector of squares of \(D\boldsymbol\mu\) is at most \(\|D\boldsymbol\mu\|_\infty\|D\boldsymbol\mu\|_2\). The matrix with entries \(D_{ij}^2\) has bounded row sums and operator norm, so the variance trace term has Lipschitz bound \(O(\sqrt n)\). The mixed cubic, pure fourth, and mean terms obey the same or smaller bound by Cauchy–Schwarz and \(\|D\|_{\rm op}=O(1)\). These comparisons are between the two endpoints, so the good set need not be convex. Globally \(|T_D|=O(n)\), again from (4). Extend the function on the good set with its Lipschitz constant (McShane), truncating to that global bound. Its mean changes by \(O(nN^{-L})\), and Gaussian concentration at threshold \(C_L\sqrt n\,\log N\) proves
\[
                       T_D=-I(D)+O(\sqrt n\log N)
\]
on a good event. This deviation is \(o(n)\) in the small-sample scale.

We also need the spherical score moments. At the spherical base write \(m_i=\mathbb E[X_i\mid Y_i]\), \(v_i=\operatorname{Var}(X_i\mid Y_i)\). Then \(S_D=\tfrac12 (m^{\mathsf T}Dm+\sum_i D_{ii}v_i-\operatorname{tr}D)\). Each \(m_i\) is bounded and odd in the phase, while \(v_i\) is bounded and even. To exponentiate \(s u S_D\) for a fixed real \(s\), first integrate the scalar weights \(\exp(su D_{ii}v_i/2)\), thereby keeping the \(m_i\)'s independent and symmetric; then apply (1) to them with \(H=s uD\). Their means are zero, so its extra mean condition is automatic. Combining the scalar weight's mean and variance with (1) gives
\[
       \log{\mathbb E}_0 e^{s u S_D}
             =s^2u^2 I(D)/2+O_s(nu^{5/2}+nu^3(\log N)^2+N^{-L}).
 \tag{6}
\]
Explicitly, the derivative at zero of the fresh quadratic mean is the covariance with the scalar diagonal weight, by differentiating independent scalar tilts; the same argument used for the signed-matrix shift in (1) shows its remainder is \(O(nu^3)\). This recovers the variance of the **sum** of the quadratic and scalar terms, not just the sum of variances. By linearity of the scores, (6) also gives the joint log moments of finitely many \(uS_D\)'s via one bounded linear combination of the directions.

With \(\ell\) rows, the errors in (5)–(6), including \(u^2O(\sqrt n\log N)\) per row, sum to \(o(\log N)\) on this scale. For the good events use a union bound and take \(L\) arbitrarily large. Exceeding the good event can be discarded in any fixed order log moment under \(P_0\): the real Gaussian moment comparison from the earlier theorem's §3, or direct diagonalization and conditional Jensen, gives \(\int f_u^p\le \exp(O_p(nu^2))\) per row for all fixed real \(p\). For exponentials of the scores, conditional Jensen from the real centered quadratic gives the same bound. Hölder then makes the complementary batch contribution at most \(N^{-M}\) for any fixed \(M\), by taking a sufficiently small outer failure probability. Total positive exponential moments are bounded below by \(N^{-O(1)}\) (use the reciprocal moment bound and Cauchy–Schwarz, or Jensen for a centered score). Thus pointwise multiplicative errors \(\exp(o(\log N))\) on the good sets give \(o(\log N)\) errors of the logarithms. We obtain the two statements needed in the original proof:
\[
 \begin{split}
  \log{\mathbb E}_0 (f_u^{\otimes\ell})^p
      &=\ell\,p(p-1)u^2 I(D)/2+o(\log N),\\
  \log {\mathbb E}_{\tau}\exp\!\left(su\sum_{b=1}^{\ell}S_{D_\tau}(Y_b)\right)
      &=\ell\,[s u^2 I(D_\tau)+s^2u^2 I(D_\tau)/2]+o(\log N).
 \end{split}                                                            \tag{7}
\]
For the second, combine the likelihood of \(C_\tau\) from (5) with the log moment (6) of \(S_{C_\tau}+s S_{D_\tau}\): its Fisher variance expands using that \(C_\tau-D_\tau\) is scalar and Fisher orthogonal to \(D_\tau\). All error bounds are uniform for \(p,s\) in compact sets and bounded directions. A spherical grid change of base uses a width within \(1+O(u)\) of \(\sigma\), so these estimates apply there as well.

## 3. Uniform concentration of the vector of contrasts with few rows

Here \(B_j,D_j=B_j-I/m\) are the canonical contrast projectors of the previous theorem. In the spherical baseline let \(z\in\mathbb R^N\) concatenate all the scalar \(m_i\)'s across \(\ell\) rows. The componentwise map from standard latent Gaussians to \(z\) is globally Lipschitz with a fixed constant, by the scalar smooth periodic formula for \(m_i\). Put \(\Pi_j=I_\ell\otimes B_j\) on these row coordinates. The contrast vector \(F(z)\) has entries
\[
 \sum_{b=1}^\ell S_{D_j}(Y_b)=
                  \tfrac12(\|\Pi_j z\|^2-\|z\|^2/m).
\]
The identity holds because \(D_j\) has zero diagonal. Its exact second moment in squared norm is \(\ell\psi(m-1)\), using the earlier covariance matrix under \(P_0\) and independent rows.

Each function \(\|\Pi_j z\|\) is Lipschitz in the underlying Gaussian vector and has expectation at most \(\sqrt{2\ell\,\mathbb E m_1^2}\). A union bound and Gaussian concentration give \(\max_j\|\Pi_j z\|\le M=C_L(\sqrt\ell+\sqrt{\log N})\) on a good event. The set of \(z\) satisfying this is convex. On this set the norm \(\|F(z)\|\) is \(O(M)\)-Lipschitz: subtracting the coordinate mean is an orthogonal projection, and the difference of two squared block norms is at most \(2M\) times the norm of their block difference. Project Euclidean \(z\) onto this set to extend \(\|F(z)\|\) with the same bound. The mean changes by \(O(N^{1-L})\) after increasing \(C_L\), because \(z\) is coordinatewise bounded and both the original and extended norm are \(O(N)\) there. Gaussian concentration at deviation \(C_L M\sqrt{\log N}=o(\sqrt{n\ell})\) now proves
\[
                   \|u F(z)\|^2 \le (\lambda\psi/2+\epsilon)\log N
\]
except with probability \(O(N^{-L})\) for every fixed \(\epsilon>0,L>0\) at \(P_0\). The same tail order holds under every planted sign pattern by the batch likelihood \(L^2\) bound \(N^{O(1)}\) and Cauchy–Schwarz with a sufficiently large baseline \(L\). No independence of different canonical energy blocks and no multivariate normal approximation are used.

## 4. Finish and context

The estimates (7) and the last concentration inequality replace, respectively, the log moments and the vector norm concentration in §§4–5 of the earlier theorem. The rest of the argument is identical in its quantifiers: the spherical-width grid pays a subpolynomial factor, the planted-tail events use uniformly near-balanced signs, and their pointwise coverage bound against arbitrary proposals uses only the Rademacher log moment. In particular the inverse-polynomial event threshold is not replaced by a total-variation comparison on an \(o(1)\)-probability event. The single-midpoint lower bound still uses its all-equal or balanced sign vector. Together with the original large-sample regime this removes every lower restriction on \(\ell\).

The auxiliary Gaussian integral in Section 1 is the elementary Hubbard–Stratonovich identity; see [Bauerschmidt–Bodineau, equation (17)](https://arxiv.org/pdf/1712.03676). Their high-temperature proof also uses a Gaussian field and a spectral curvature bound, for a logarithmic Sobolev inequality on spin systems, not the likelihood expansion here. Strong-log-concavity concentration is used in its ordinary dimension-free form. The work here is the conditional-lattice quadratic expansion and the small-sample event comparison, not a new identity for wrapping or a new cryptographic reduction. The two dyadic wrapped manuscripts address the same exponent; the present one extends the former theorem and should not be counted as an unrelated result.

The companion checker verifies finite exact centered-moment and diagonal-tilt identities, and tests the wrapped local expansion numerically on a few generated low-dimensional densities. These checks do not replace the high-dimensional proof.
