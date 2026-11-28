# Diagonally damped theta integrals and forward Gaussian mass

The scalar damping in a log-concave theta integral can be replaced by different dampings in the different lattice coordinates. The resulting matrix condition is exact for log-concavity of this integral for all phases. It permits arbitrary anisotropy in the rational input, and it gives a relative approximation scheme for every point of a wholly specified rectangular-residue Gaussian law.

## 1. Statement

For \(s>0\) define the univariate theta and a curvature constant by
\[
 \theta_s(u)=\sum_{k\in\mathbb Z}e^{-sk^2}e^{iku},\qquad
 C(s)=2\sum_{\ell\ge1}\frac{e^{-(2\ell-1)s}}{(1-e^{-(2\ell-1)s})^2}.
\]
Let \(B\) be a given positive-definite matrix, let \(D=\operatorname{diag}(s_1,\ldots,s_n)\) with \(s_i\ge1\), and suppose \(B-D\succeq0\). Put \(H=\operatorname{diag}(C(s_i))\) and
\[
              K=2H^{1/2}(B-D)H^{1/2}. \tag{1}
\]
For \(A^\mathsf TA=2(B-D)\), including the case of a singular residual, write \(a_i\) for the columns of \(A\), and let \(G\) be a standard Gaussian in the row dimension of \(A\). One may always take that dimension to be \(n\).

**Theorem.**
1. Uniformly in every phase \(b\in\mathbb R^n\),
   \[
       \sum_{k\in\mathbb Z^n} e^{-k^\mathsf T B k+i b\cdot k}
        =\mathbb E\prod_i\theta_{s_i}(b_i+a_i^\mathsf T G). \tag{2}
   \]
   The integrand including the standard Gaussian density is log-concave for every \(b\) if and only if \(K\preceq I\). More precisely, its optimal common bound on the log-Hessian is \((\lambda_{\max}(K)-1)I\), as a scalar bound. The bound is attained along some direction at \(t=0,b=(\pi,\ldots,\pi)\).
2. If \(K\preceq I\), the positive expression in (2) has a fully polynomial randomized relative approximation scheme, given rational \(B,D\) and rational \(b/(2\pi)\). The same conclusion holds if \(B,D\) are \(\pi\) times given rational matrices. The running time is polynomial in the binary input length and \(1/\epsilon\) for relative accuracy \(\epsilon\), with success probability at least \(3/4\). The diagonal certificate is supplied; no assertion is made about finding one. In particular no lower bound on a promised strict log-concavity gap is needed, and large anisotropy affects the time through its bit length, not its magnitude.
3. Let \(Q\) be a given rational positive-definite precision, \(M=\operatorname{diag}(m_i)\) with given positive integers \(m_i\), and let \(Y\) have the declared mass proportional to \(e^{-\pi y^\mathsf TQy}\) on \(\mathbb Z^n\). Suppose the certificate in (1) holds for \(B=\pi(MQM)^{-1}\) and \(D=\pi\) times a given rational diagonal. Then every supplied point of \(Y\bmod M\mathbb Z^n\) has a fully polynomial randomized relative approximation scheme, with the same certificate for all points. This is a forward probability estimate for given data, not inference of an unknown input or analysis of a cryptographic scheme.

## 2. The exact joint curvature certificate

Jacobi's triple product gives
\[
 \theta_s(u)=\prod_{\ell\ge1}(1-e^{-2\ell s})\,|1+r_\ell e^{iu}|^2,
 \qquad r_\ell=e^{-(2\ell-1)s}.
\]
The product is strictly positive at each real \(u\). Its differentiated logarithm converges normally on the real line for each \(s>0\). For the nonconstant factor, the second derivative is
\[
    \frac{d^2}{du^2}\log|1+r e^{iu}|^2
         =2\operatorname{Re}\frac{-r e^{iu}}{(1+r e^{iu})^2}.
\]
Consequently its absolute value is at most \(2r/(1-r)^2\), and equality with the positive sign holds at \(u=\pi\). Therefore
\[
             |(\log\theta_s)''(u)|\le C(s),
             \qquad (\log\theta_s)''(\pi)=C(s). \tag{3}
\]
Let \(L_b(t)=\sum_i\log\theta_{s_i}(b_i+a_i^\mathsf Tt)\). The Hessian of \(L_b(t)\) lies between \(-AHA^\mathsf T\) and \(AHA^\mathsf T\) in positive-semidefinite order. At \(t=0,b_i=\pi\) its value is exactly \(AHA^\mathsf T\). Subtracting the identity for the Gaussian log-density proves the claims. The largest eigenvalues of \(AHA^\mathsf T\) and \(H^{1/2}A^\mathsf T A H^{1/2}=K\) coincide, also if the residual is singular. Necessity is for *all* phases of this representation; it is not a lower bound for evaluating theta outside (1), nor a necessity claim for one arbitrary fixed phase.

For (2), expand the product inside the Gaussian expectation. Absolute convergence follows by domination by \(\prod_i\sum_k e^{-s_i k^2}<\infty\). The Gaussian characteristic function contributes \(e^{-\|Ak\|^2/2}\). This is the original scalar integral mechanism of Barvinok [1, Theorem 3.1], here with coordinatewise dampings and the simultaneous equality condition.

For later use there are convenient universal bounds for \(s\ge1\):
\[
 |\log\theta_s(u)|\le3,\qquad
 |(\log\theta_s)'(u)|\le C(s),\qquad
 C(s)\le6e^{-s}. \tag{4}
\]
Indeed \(|\log(1-r e^{\pm iu})|\le r/(1-r)\) at the level of absolute real parts, and the same bound works for \(1+r e^{iu}\); sum the geometric \(r_\ell\), including the constant factors. The first derivative of the logarithm of each pair has magnitude at most \(2r/(1-r)\). Finally
\[
 C(s)\le \frac{2e^{-s}}{(1-e^{-s})^2(1-e^{-2s})}\le6e^{-s}
\]
at \(s\ge1\), since \(e^{-1}<3/8\) and \(3(1-3/8)^2(1-9/64)>1\). In particular, under \(K\preceq I\), put \(J_0=A H^{1/2}\). Its operator norm is at most one, and
\[
 |L_b|\le3n,\quad
 \|\nabla L_b\|
   \le\|J_0\|\bigg(\sum_i\big|(\log\theta_{s_i})'(b_i+a_i^\mathsf Tt)\big|^2/C(s_i)\bigg)^{1/2}
   \le2\sqrt n,\quad
 \|\nabla^2 L_b\|\le1. \tag{5}
\]
The gradient bound does not depend on the largest entry of \(B\).

## 3. Relative approximation, even at the log-concavity boundary

Here is one proof of the numerical complexity, to separate input bit length from the spectral width. Write \(L=L_b\), and consider the probability density proportional to \(e^{-\|t\|^2/2+L(t)}\), denoted \(P\). Integration of the divergence of \(t\) against this density yields
\[
     \mathbb E_P\|t\|^2=\dim(t)+\mathbb E_P\, t\cdot\nabla L(t)
       \le n+2\sqrt n\,(\mathbb E_P\|t\|^2)^{1/2}.
\]
The Gaussian tail times the uniformly bounded perturbation permits this integration by parts. The moment is at most \(6n\). Thus the integral with an extra factor \(e^{-\zeta\|t\|^2/2}\) changes by relative error at most \(3\zeta n\), since its ratio to the original is the expectation of that factor under \(P\). For instance \(\zeta=\epsilon/(100(n+1))\) is sufficient. This repairs the case where the original Hessian only has a non-strict bound.

Use the line of potentials
\[
 V_j(t)=\frac{1+\zeta}{2}\|t\|^2-\frac jJ L(t),
 \quad j=0,\ldots,J,\quad J=\lceil 3n+1\rceil .
\]
The Hessian of every \(V_j\) is between \(\zeta I\) and \(3 I\). For \(Z_j=(2\pi)^{-\dim(t)/2}\int e^{-V_j(t)}dt\), the known \(Z_0=(1+\zeta)^{-\dim(t)/2}\) and the identity
\[
               Z_{j+1}/Z_j=\mathbb E_{\pi_j} e^{L(t)/J}, \tag{6}
\]
where \(\pi_j\) is the law proportional to \(e^{-V_j(t)}\), reduce the calculation to \(J\) expectations. The observable has values in \([e^{-1},e]\) and is Lipschitz with absolute constant by (5). Thus a law within Wasserstein-2 error \(O(\epsilon/J)\) of \(\pi_j\) suffices to estimate each ratio with \(O(\epsilon/J)\) bias. Bounded independent samples, Hoeffding's inequality, and a union bound estimate all ratios to relative error \(O(\epsilon/J)\) simultaneously. Choosing the constants sufficiently small and multiplying proves the relative error claim for the integral.

For completeness, the needed polynomial bound on this Wasserstein error can be seen directly by a standard Langevin coupling [2]. Let \(V=V_j\), let \(t\in\mathbb R^m\) with \(m\le n\), and use step \(h\le 1/3\) in the iteration \(t\leftarrow t-h\nabla V(t)+\sqrt{2h}\,\xi\) with a standard Gaussian \(\xi\). The mean update is \((1-\zeta h)\)-Lipschitz by integrating its Hessian along a line. Couple one iteration to a step of the stationary diffusion \(dY=-\nabla V(Y)\,dt+\sqrt2\,dW\) using the same Brownian increment. The stationary identity \(\mathbb E\|\nabla V(Y)\|^2=\mathbb E\,\Delta V(Y)\le3n\) holds by integration by parts. Thus
\[
 \|Y_u-Y_0\|_{L^2}\le u\sqrt{3n}+\sqrt{2nu},\qquad
 \left\|\int_0^h(\nabla V(Y_u)-\nabla V(Y_0))\,du\right\|_{L^2}
       \le C_0\sqrt n\,h^{3/2}.
\]
The coupled error after \(T\) steps from zero is bounded by
\[
       (1-\zeta h)^T\,C_1\sqrt n
                 + C_0\sqrt{nh}/\zeta. \tag{7}
\]
The initial moment bound uses the same calculation as for \(P\), now with \(1+\zeta\) in the quadratic coefficient and \(j/J\le1\). For any target error \(\delta>0\), take \(h\) of order \(\min(1,\zeta^2\delta^2/n)\) with a small constant, and \(T=O((\zeta h)^{-1}\log(2+\sqrt n/\delta))\). This suffices, with polynomially many steps. The update can be implemented with absolute precision error \(O(\delta\zeta h)\) at every step: such errors add geometrically to \(O(\delta)\) in (7), also if the random-number errors have that bound in \(L^2\).

To see explicitly that these operations are polynomial in bits, do the following.
- If \(B-D\) is rational or \(\pi\) times rational, compute an exact rational \(\mathsf L\mathsf D\mathsf L^\mathsf T\) decomposition of its rational part, with permutation if needed. Positive pivots and deletion of zero rows suffice for a PSD residual. Ratios of minors bound the exact intermediate bit lengths polynomially. Approximate its square-root scaling and the matrix \(A\) to the required absolute precision. The logarithm of the largest entry magnitude is polynomial in input length.
- Evaluate \(\theta_{s_i}\) and its derivative by the Fourier series, using \(s_i\ge1\). Truncation after a polynomial number of terms in the requested bit precision has a uniform certified tail, because terms and derivative terms are bounded by \(e^{-k^2}\) and \(|k|e^{-k^2}\). A term with exponent below the requested error can be discarded before computing the exponential. The lower bound \(e^{-3}\) permits taking the logarithm and logarithmic derivative. For a large phase, reduce the argument in sufficiently precise arithmetic. The additional precision to control multiplying by \(A\) and doing phase reduction is polynomial in the bit lengths of its entries and the iterate. The gradient and value oracles of (5) and (6) are therefore evaluated within the required absolute errors.
- Approximate independent one-dimensional standard Gaussians in \(L^2\) by a bounded rounded grid. For tolerance \(\tau\) inverse polynomial in the algorithm parameters, truncate at \(O(\sqrt{\log(2/\tau)})\), fold the tail to an endpoint, and round to mesh \(O(\tau)\). The grid has polynomial cardinality; its cell probabilities can be integrated to inverse-polynomial precision by elementary bounded-interval quadrature, then rounded to dyadic probabilities. Choosing total variation error \(O(\tau^2/\log(2/\tau))\) in this bounded law preserves \(O(\tau)\) Wasserstein error. Tensor these scalar approximations with tolerance divided by \(\sqrt n\). The resulting numerical errors fall under (7). Iterates remain polynomially bounded in Euclidean norm under capped noises: use the contraction factor \(1-\zeta h\) and the bounded drift at zero in (5), and sum a geometric series. Storing them on a dyadic grid and rounding adds only the specified per-step error.

Thus the number of operations and their bit requirements are polynomial, without paying a polynomial in \(\|B\|\) itself. All intermediate products of the estimated ratios have polynomial bit length, since there are polynomially many factors with bounded magnitudes. This completes statement 2.

## 4. One certificate gives all rectangular residue masses

For \(A_0\succ0\) and \(c\in\mathbb R^n\), Poisson summation gives
\[
 \sum_{u\in\mathbb Z^n}e^{-\pi(u-c)^\mathsf T A_0(u-c)}
 =(\det A_0)^{-1/2}\sum_{k\in\mathbb Z^n}
       e^{-\pi k^\mathsf T A_0^{-1} k+ 2\pi i\, c\cdot k}. \tag{8}
\]
A possible choice of the opposite Fourier sign makes no difference by \(k\mapsto-k\). In the numerator for a specified residue \(x\bmod M\mathbb Z^n\), take \(A_0=MQM,c=-M^{-1}x\). The denominator takes \(A_0=Q,c=0\). Let \(B_*=\pi(MQM)^{-1}\) with its given diagonal certificate \(D_*\). In the denominator \(B_0=M B_* M\), choose \(D_0=M D_* M\). This keeps the residual PSD. For \(s\ge1\) and real \(r\ge1\), the summands of \(r C(rs)\) are nonincreasing in \(r\): \(r e^{-a r}\) is nonincreasing for \(a\ge1\), and \((1-e^{-a r})^{-2}\) is also nonincreasing. Hence
\[
                      m_i^2 C(m_i^2 s_i)\le C(s_i).
\]
Writing \(H_0\) for the new curvature diagonal, the diagonal matrix \(T=H_0^{1/2}M H_*^{-1/2}\) has entries at most one, and the new matrix in (1) equals \(T K_* T\preceq I\). Thus both theta factors in (8) have the FPRAS, using the same original data. Their determinant constants divide to the exact known factor \((\det M)^{-1}\). This proves statement 3, including very small positive probabilities.

## 5. Genuine range beyond a uniform damping

If \(D\preceq B\preceq2D\) and \(\min_i s_i\ge6\), then
\[
                K\preceq 2 D H\preceq
                        (72e^{-6})I \prec \tfrac12 I .
\]
This gives an elementary family of certificates. For instance take half of the diagonal entries \(s_i=2\pi\) and half \(s_i=4^n\pi\), with any rational-times-\(\pi\) \(B\) in that sandwich, including dense residuals. At least one small-coordinate Rayleigh quotient is at most \(4\pi\), while a large one is at least \(4^n\pi\). The scalar spectral bound of [1, equation (2.1)] cannot hold as \(n\) grows: its scalar parameter must be at most the bounded smallest eigenvalue, giving only a bounded permitted largest eigenvalue. This obstruction persists under every unimodular change of integer coordinates. The shortest nonzero vector has quadratic value at most \(4\pi\), so the smallest eigenvalue of any integer-basis Gram matrix is at most \(4\pi\); meanwhile the determinant is unchanged and forces the largest eigenvalue to be at least \((\det D)^{1/n}\), which grows exponentially. The unshifted dual sum itself is at least \(1+2\sum_i e^{-B_{ii}}\) from the axial terms, which exceeds \(1+c n\) for a constant \(c>0\) along this family. So this example is not in a regime where dropping all nonzero dual terms uniformly approximates the partition function. Its anisotropy does not disappear by real rescaling in the lattice sum, since such a rescaling changes the grid whose terms are summed.

[1] Barvinok, [Computing the Theta Series](https://www.theoryofcomputing.org/articles/v022a009/), *Theory of Computing* 22 (2026), pp. 1–30, Eq. (2.1), Eq. (2.3), and Theorems 3.1–3.2. The integral representation and the use of a log-concave integral for theta approximation are due to this work. The claims here concern diagonal rather than scalar damping, its simultaneous-phase exact curvature condition, bit-uniformity and the declared rectangular quotient.
[2] Dalalyan and Karagulyan, [User-friendly guarantees for the Langevin Monte Carlo with inaccurate gradient](https://arxiv.org/abs/1710.00095), for the general Wasserstein coupling framework. The elementary bound above specializes that method so the input precision dependence is explicit. No novel general sampler is claimed.

No statement is made about an unknown lattice point, finding a favorable basis or certificate, a general-group quotient, a concrete cryptographic system, or arbitrary Ring-LWE.

**Replay:** `verify-diagonal-theta-curvature.py` tests the one-dimensional curvature calculation, diagonal-sandwich transfer and finite Gaussian integration identities on bounded synthetic inputs. It is not an implementation of the approximation scheme.
