# Relative Gaussian cubature with a signed low-rank interaction

An indefinite correction to a diagonal precision admits a simultaneous Fourier–Laplace integral. The two signs produce two different kinds of aliasing. The Laplace aliases are bounded **relative to the desired integral itself**, even though the integrand can be complex; the Fourier aliases can be controlled using positive tails under a tilted product. This yields a deterministic high-precision approximation for a normalized signed partition function without upper or lower numerical bounds on the individual diagonal precisions.

All data describe a supplied forward weight. No estimation from observations, unknown lattice point, arithmetic search, or cryptographic parameter inference is involved.

## 1. Result and parameters

Let \(D=\operatorname{diag}(d_1,\ldots,d_n)\) with every \(d_i>0\). Let \(X_i\) be independent with probabilities on the integers proportional to \(e^{-\pi d_i(x-c_i)^2}\), and put \(W_i=X_i-c_i\). The ranks \(r_+,r_-\) are fixed. Give matrices \(U_+\in\mathbb R^{r_+\times n}\), \(U_-\in\mathbb R^{r_-\times n}\), shift vectors \(b_\pm\), and a numerical stability certificate \(0<a\le1\) such that
\[
 S=I-U_-D^{-1}U_-^{\mathsf T}\succeq a I .                     \tag{1}
\]
For the basic input format \(D,c,U_\pm,b_\pm,a\) are rational. At the end we also allow bounded-degree real algebraic coefficients and show that every supplied positive-definite diagonal-plus-signed-low-rank precision can be put into this format.

Set \(Y_\pm=U_\pm W-b_\pm\) and consider
\[
 I=\mathbb E e^{-\pi\|Y_+\|^2+\pi\|Y_-\|^2}.                  \tag{2}
\]
The following parameters suffice, with \(u_{\pm i}\) denoting a column of the corresponding matrix:
\[
 V_+=\sum_i \|u_{+i}\|^2(1+d_i^{-1}),\qquad
 L_\pm=\sum_i\|u_{\pm i}\|_1,\qquad B_\pm=L_\pm+2\|b_\pm\|_1,\qquad
 C=U_+D^{-1}U_-^{\mathsf T}.
\tag{3}
\]
All empty-block quantities mean zero. For rational \(0<\epsilon<1/2\), a rational relative-\(\epsilon\) approximation to \(I\) is computable deterministically in time polynomial in the total input bit length, \(\log(1/\epsilon)\), and the **numerical** parameters \(1/a,V_+,B_+,B_-\). In particular there are no numerical bounds on the individual \(d_i\). With
\[
 P=1+\log(1/\epsilon)+V_++B_+^2+B_-^2/a+\log(1/a),\qquad
 J=1+V_++\|C\|_{\mathrm F}^2/a ,
\]
one can use at most
\[
                 O_{r_+,r_-}\!\left(J^{(r_++r_-)/2}P^{r_++r_-}
                                                  a^{-r_-/2}\right)
\tag{4}
\]
nodes, since \(\|C\|_{\mathrm F}^2\le V_+\) by (1). Larger rational upper bounds can be used in the algorithm. The number of coordinates \(n\) affects the cost of a node, not the bound in (4) beyond these aggregate parameters.

In particular let \(Q=D+V M V^{\mathsf T}\succ0\) with \(V\) a supplied \(n\times r\) rational matrix of fixed rank and \(M\) a supplied symmetric rational \(r\times r\) matrix, allowed indefinite. The ratio of the shifted theta normalizer for \(Q\) to that for \(D\), with both precision matrices in the \(e^{-\pi(\cdot)}\) convention, is (2) with \(b_\pm=0\) and a signed orthogonal factorization constructed in §6. Its \(a\) measures the gap of \(D^{-1/2} Q D^{-1/2}\) above zero (possibly rounded downward). Thus (1) is no restriction on which positive-definite signed-low-rank forms arise after choosing the factorization; for a prescribed nonorthogonal decomposition and separate \(b_\pm\) it remains a sufficient hypothesis.

## 2. One-site mean and continuous tilt

For \(d>0\) let \(\theta_d(c)=\sum_{x\in\mathbb Z}e^{-\pi d(x-c)^2}\). The function \(c\mapsto\mathbb E_{d,c}X\) is nondecreasing, since its derivative equals \(2\pi d\operatorname{Var}_{d,c}(X)\). At every integer or half-integer \(c\) it equals \(c\) by reflection. Comparing to consecutive such endpoints proves \(|\mathbb E_{d,c}(X-c)|\le1/2\) for all \(d,c\). In particular
\[
      |\partial_c\log\theta_d(c)|\le\pi d,\qquad
      |\log(\theta_d(c+w)/\theta_d(c))|\le\pi d |w| .           \tag{5}
\]
This bound is uniform even for a very narrow Gaussian centered near an integer tie.

We also use the uniform centered subgaussian bound with scale \(\sigma^2=1+d^{-1}\) for a one-site variable. Here are brief details. For \(d\le1\), count at least \(d^{-1/2}\) integer sites within distance \(d^{-1/2}\) to lower bound \(\theta_d(c)\); a comparison with the Gaussian integral bounds the sum with exponent weakened by any fixed fraction. For \(d\ge1\), divide by the weight of a closest site and use \(x_0^2\le1/4\) for its squared centered distance, so at distance \(t\ge1\) the ratio costs an exponent at least \(3\pi d t^2/4\). These show \(\mathbb E e^{\kappa (X-c)^2/\sigma^2}\le C_0\) with absolute constants. Subtract an independent copy to symmetrize, expand the resulting even exponential series, use \((2k)!\ge(k!)^2\), and apply Jensen to center. This gives \(\mathbb E e^{z(X-\mathbb E X)}\le e^{C_1\sigma^2 z^2}\) for real \(z\), as in [the positive-penalty cubature](https://github.com/mxym/math/blob/7dc6ad128464aad302b6b80d8be91d01a091abee/research/euclidean-tensor-geometry/theoretical-cryptography/low-rank-gaussian-alias-cubature.md), §2.

Introduce negative-only mass \(I_-=\mathbb E e^{\pi\|Y_-\|^2}\). The real Gaussian moment identity and a one-site completion of squares give
\[
 I_-=\int_{\mathbb R^{r_-}}f_-(v)\,dv,\qquad
 f_-(v)= e^{-\pi v^{\mathsf T}Sv-2\pi v\cdot b_-}
      \prod_i\frac{\theta_{d_i}(c_i+\alpha_i(v))}{\theta_{d_i}(c_i)},
 \quad \alpha_i(v)=\frac{v\cdot u_{-i}}{d_i}.
\tag{6}
\]
Initially this identity is Tonelli, with possible value infinity. Now (5) shows
\[
 0<f_-(v)\le e^{-\pi a\|v\|^2+\pi B_-\|v\|}
      \le e^{\pi B_-^2/(2a)}e^{-\pi a\|v\|^2/2},\qquad
 1\le I_-\le (2/a)^{r_-/2}e^{\pi B_-^2/(2a)}.                 \tag{7}
\]
If \(r_-=0\) the integral is over one point and \(I_-=1\).

The probability on \(W\) with density \(e^{\pi\|Y_-\|^2}/I_-\) relative to the original law has a convenient joint description: first draw \(v\) with density \(f_-(v)/I_-\), then independently draw the coordinates at centers \(c_i+\alpha_i(v)\). Conditional on \(v\), the mean of \(Y_+\) is \(Cv-b_++\mu_v\), where \(\|\mu_v\|\le L_+/2\) by (5); its fluctuations are subgaussian on each coordinate with combined variance proxy \(O(V_+)\). Also \(v\) has Gaussian tail by (7). Union bounds on these two parts give constants depending only on the fixed ranks such that, under the negative-only tilted probability,
\[
 \Pr_-\{\|Y_+\|\ge B_++u\}
   \le C_r e^{C_r(1+B_-^2/a+\log(1/a))}
                          e^{-c_r u^2/J},\quad u>0.            \tag{8}
\]
Indeed the event forces either the centered conditional fluctuation to exceed \(u/2\), or \(\|C v\|\ge u/2\). The first is bounded by exponential moments/coordinate union from §2; for the second, integrate (7) beyond \(u/(2\|C\|_{\mathrm F})\), using \(I_-\ge1\). If the corresponding variance or \(C\) is zero, omit its tail term. The bound \(\|C\|_{\mathrm F}\le\|U_+ D^{-1/2}\|_{\mathrm F}\) follows from \(\|U_-D^{-1/2}\|_{\mathrm{op}}\le1\).

Finally Jensen and the original product moment bounds give the lower certificate
\[
 I\ge \mathbb E e^{-\pi\|Y_+\|^2}
        \ge \exp[-C_r(V_++B_+^2)].                            \tag{9}
\]
This lower bound and (7) also show that the output itself has a dyadic relative approximation with polynomial bit length in the stated parameters.

## 3. Mixed Fourier–Laplace aliases

Use the normalization \(\widehat F(k,l)=\int F(t,v)e^{-2\pi i(k\cdot t+l\cdot v)}\,dt\,dv\), and put
\[
 F(t,v)=e^{-\pi(\|t\|^2+\|v\|^2)}
                  \mathbb E e^{2\pi i t\cdot Y_+ +2\pi v\cdot Y_-}.
\tag{10}
\]
Since \(|F(t,v)|\le e^{-\pi\|t\|^2} f_-(v)\), Fubini is justified by (7), even when computing the complex Fourier transform. In fact \(F\) is Schwartz for every fixed input: differentiation introduces finite-degree polynomials in \(Y_\pm,t,v\), and under the conditional one-site completion in (6) all fixed-degree moments of \(Y_\pm\) grow at most polynomially in \(\|v\|\). The Gaussian bounds in (7), (10) then imply rapid decay of every derivative. Completing each Gaussian integral gives the exact identity
\[
 \widehat F(k,l)=e^{-\pi\|l\|^2}
     \mathbb E\left[e^{\pi\|Y_-\|^2-2\pi i l\cdot Y_-}
                    e^{-\pi\|Y_+-k\|^2}\right].
\tag{11}
\]
In particular \(\int F=I\).

If \(k=0\), (11) implies the direct **relative** bound \(|\widehat F(0,l)|\le I e^{-\pi\|l\|^2}\), regardless of the phase. If \(k\ne0\) and \(\|k\|\ge4B_+\), split on \(\|Y_+\|\ge\|k\|/2\) under the negative-only tilted law. By (7)–(8), we obtain
\[
  |\widehat F(k,l)|
       \le e^{-\pi\|l\|^2}\,
          C_r e^{C_r(1+B_-^2/a+\log(1/a))}
                  e^{-c_r\|k\|^2/J} .                         \tag{12}
\]
The assumption \(\|k\|\ge4B_+\) ensures the threshold in (8) is at least \(B_++\|k\|/4\); on its complement \(e^{-\pi\|Y_+-k\|^2}\le e^{-\pi\|k\|^2/4}\).

Let \(r=r_++r_-\), choose an integer mesh reciprocal \(H\ge1\), and put
\[
      I_H=H^{-r}\sum_{i\in\mathbb Z^{r_+},j\in\mathbb Z^{r_-}}
                                     F(i/H,j/H).
\]
Poisson summation gives \(I_H=\sum_{k,l}\widehat F(Hk,Hl)\). The aliases with \(k=0,l\ne0\) have total absolute mass at most \(C_r I e^{-c_rH^2}\). Those with \(k\ne0\), including all \(l\), have total absolute mass at most \(C_r e^{C_r(1+B_-^2/a+\log(1/a))-c'_rH^2/J}\) when \(H\ge4B_+\) and \(H^2/J\ge1\), by the Gaussian series in (12). By (9), an integer \(H\) of size \(C_r\sqrt{JP}\) makes the combined error at most \(\epsilon I/4\). In the absence of Fourier directions the \(k\ne0\) term is entirely omitted.

## 4. Truncation in real space

Keep only \(\|i/H\|_\infty\le R_+\) and \(\|j/H\|_\infty\le R_-\), with integer cutoffs proportional to \(\sqrt P\), \(\sqrt{P/a}\), respectively. Equations (7), (10) bound the absolute discarded sum by
\[
 C_r a^{-r_-/2}e^{C_r B_-^2/a}
       \left(e^{-c_rR_+^2}+e^{-c_r aR_-^2}\right).
\tag{13}
\]
For example split the Cartesian tail into the coordinates that exceed the cutoff, keep half of the corresponding quadratic exponent for the displayed decay, and sum the remaining Gaussian over the mesh. The one-dimensional sum divided by \(H\) is at most \(1+\sqrt{\pi/s}\) for exponent \(s x^2\), by a decreasing integral comparison; this also covers \(a\ll1\). Choosing sufficiently large fixed constants in the cutoffs and using (9) bounds (13) by \(\epsilon I/4\). The number of nodes \((1+2HR_+)^{r_+}(1+2HR_-)^{r_-}\) gives (4).

## 5. Numerical precision without individually small Gaussian exponents

At each included node, after completing real squares,
\[
 F(t,v)= e^{-\pi\|t\|^2}\,f_-(v)\,
 e^{2\pi i\,t\cdot(Cv-b_+)}
 \prod_i \phi_{d_i,c_i+\alpha_i(v)}(t\cdot u_{+i}),             \tag{14}
\]
where \(\phi_{d,c}(s)=\mathbb E_{d,c} e^{2\pi i s(X-c)}\).
This expression combines the possibly large real quadratic terms into the exact exponent \(-v^{\mathsf T} S v\) before numerical exponentiation. The phase can be reduced modulo one. For each \(\phi\) use direct summation after removing the closest-site weight for \(d\ge1\), or the twisted Poisson sum
\[
 \sum_{x\in\mathbb Z} e^{-\pi d(x-c)^2}e^{2\pi i s(x-c)}
   =d^{-1/2}\sum_{j\in\mathbb Z}e^{-\pi(j-s)^2/d}e^{-2\pi i jc}
\]
for \(d\le1\); both require \(O(\sqrt{p+1})\) terms for absolute error \(2^{-p}\), as in the positive companion §4. For the theta ratios in \(f_-\), do not form two exponentially small terms and divide: at \(d\ge1\) let \(r(c)=\operatorname{dist}(c,\mathbb Z)\le1/2\), factor its closest-site weight out of each sum, and form the exponential prefactor with exponent \(-\pi d[r(c+\alpha)^2-r(c)^2]\) **as one difference**. The exponent magnitude is at most \(\pi d|\alpha|\) because \(r\) is 1-Lipschitz and \(r(c+\alpha)+r(c)\le1\). The remaining sums have denominators at least one and uniform Gaussian tails. At \(d\le1\) the Poisson expressions cancel \(d^{-1/2}\) and the denominator is bounded below by \(1-2\sum_{j\ge1}e^{-\pi j^2}>0.9\).

The absolute logarithm of every theta ratio is bounded by \(\pi|\alpha|d\), and the **sum** of these bounds is at most \(\pi L_-\|v\|\). Hence even when multiplying factors in (14) the intermediate absolute precision required has only polynomial bit length in the stated parameters. More explicitly, evaluate ratios to common relative error \(2^{-p}\) and characteristic factors to absolute error \(2^{-p}\), using guard bits for all the exponent factors and the final summation. One can take \(p\) a sufficiently large fixed multiple of \(P+\log(n+1)+\log(\#\mathrm{nodes}+1)\): (7), (9) and \(\|v\|\le C_r\sqrt{P/a}\) imply all necessary scale bounds \(e^{O_r(P)}\) and \(I\ge e^{-O_r(P)}\); standard telescoping bounds control product errors by \(O_r(n\,2^{-p})\) times these scales. If an individual exponent is very negative it can be treated as zero for absolute precision; the relative theta ratio is evaluated from its **bounded** prefactor and positive normalized sums. Evaluate the finitely many elementary functions at polynomial bit cost. The accumulated numerical error can be made at most \(\epsilon I/2\). Taking real parts and combining §§3–4 proves the claimed approximation.

## 6. The signed orthogonal coordinate chart

For rational \(Q=D+V M V^{\mathsf T}\succ0\), eliminate any redundant columns of \(V\) by rational linear algebra, absorbing the change into symmetric \(M\), and let \(G=V^{\mathsf T}D^{-1}V\). It is positive definite in the remaining fixed dimension. The real eigenvalues \(\lambda_j\) of \(M G\) have a \(G\)-orthonormal eigenbasis \(z_j\): \(MG\) is self-adjoint for the positive metric \(G\). The nonzero eigenvalues also equal those of \(D^{-1/2}V M V^{\mathsf T}D^{-1/2}\) on the corresponding subspace. Exactly,
\[
       V M V^{\mathsf T}
          =\sum_j \lambda_j (V z_j)(V z_j)^{\mathsf T}.
\]
Use a row \(\sqrt{|\lambda_j|}(Vz_j)^{\mathsf T}\) in \(U_+\) or \(U_-\) according to its sign, ignoring zeros. Then \(U_-D^{-1}U_-^{\mathsf T}\) is diagonal with entries \(|\lambda_j|\) for the negative eigenvalues, and \(C=0\). Positivity of \(Q\) ensures \(\lambda_j>-1\). In particular (1) holds for any positive rational lower bound \(a\le\min(1,\min_j(1+\lambda_j))\).

This fixed-dimensional chart may use real algebraic entries. The proof and approximation are unchanged when the given numbers lie in a supplied real algebraic number field of bounded degree. The characteristic roots of \(MG\) have bounded-degree splitting field because the rank is fixed; solve linear systems in that field to choose eigenspaces, then \(G\)-orthonormalize them and take the finitely many required square roots. These operations keep the field degree bounded in terms of the rank only and the encoding bit sizes polynomial. In a primitive-element representation arithmetic is rational matrix arithmetic in bounded dimension; isolating intervals and sign tests cost polynomial bit time, as in [Univariate real root isolation in an extension field and applications](https://www.sciencedirect.com/science/article/pii/S0747717117301256). Binary search with such sign tests gives the exact closest-integer and phase-reduction operations, also in polynomial bit time. A lower rational bound \(a\) within a fixed factor of the positive gap can be chosen by certified approximation in the fixed degree; the runtime dependence on its numerical reciprocal remains as stated. This is not an unrestricted bit-polynomial algorithm for arbitrarily close singularity.

## Prior scope

- The Fourier and Laplace Gaussian integral identities are classical Hubbard–Stratonovich transforms. [Barvinok, Computing the Theta Series, Theorem 3.1 and Eq. (4.4)](https://www.theoryofcomputing.org/articles/v022a009/) treats a closely related Fourier factorization and randomized spectral-regime approximations. [Barvinok, Computing Gaussian and exponential integrals in \(\mathbb R^n\), §3](https://arxiv.org/abs/2606.23556) also uses this general transform with analytic interpolation. The change here is not the Gaussian transform itself, but the phase-relative Laplace bound in (11) together with the tilted positive Fourier alias bound, a deterministic fixed-rank numerical certificate. Use of Poisson summation for trapezoidal aliasing on the real line is standard; compare [Trefethen–Weideman, §5](https://people.maths.ox.ac.uk/trefethen/publication/PDF/2014_149.pdf).
- The earlier [low-rank shifted theta frontier](https://github.com/mxym/math/blob/153d8c289ae9d8b52c67a9bcbae3e8d17b1429c2/research/euclidean-tensor-geometry/theoretical-cryptography/low-rank-shifted-theta-frontier.md) treats indefinite corrections with a mesh dynamic program under entry and spectral bounds, with polynomial dependence on \(1/\epsilon\). The current theorem allows arbitrary individual \(d_i\), with its negative-gap and aggregate coupling promises, and polynomial dependence on \(\log(1/\epsilon)\). It subsumes the positive-only mechanism at the cost of a coarser center bound \(B_+\); the more refined centered positive rate remains the earlier statement.
- Only evaluation of a normalized positive forward partition weight is claimed. Algorithmic dependence on the fixed ranks and numerical scales is essential; the older rank-one obstruction without scale control still applies. The argument produces no unknown lattice vector or cryptographic algorithm.

An accompanying finite replay checks the mixed-alias identity and one-coordinate factorization at high precision, and the spectral chart algebra with exact rational projections. Such examples are not a proof of the asymptotic or bit-complexity claims.
