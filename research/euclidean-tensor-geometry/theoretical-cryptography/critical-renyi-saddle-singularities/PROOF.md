# Critical Rényi asymptotics and realizable saddle singularities for finite lattice laws

The strict Laplace-transform criterion says when a finite-order Rényi central limit theorem converges to zero. At equality, the divergence need not have one universal order. For a finite lattice law, we give the exact asymptotic saddle sum, also when the order moves on the logarithmic critical scale. Its powers and logarithms are governed by real analytic local minima. In one dimension algebraic probabilities rule out a singular noncentral minimum. With unrestricted real probabilities, arbitrary isolated nonnegative analytic germs can be realized at finitely many prescribed symmetric contacts of a finite lattice law.

## 1. Model and statements

Let \(X\) be a centered, finite-support random vector in \(\mathbb R^d\), \(d\ge1\), with all listed atom probabilities positive and covariance \(\Sigma>0\). Assume the additive group \(\Lambda=\sum_{a,b\in\operatorname{supp}X}\mathbb Z(a-b)\) is a full lattice. Fix an atom \(a_0\), and put \(T_n=X_1+\cdots+X_n\) for independent copies, with mass function \(p_n\). All observations are on the coset \(n a_0+\Lambda\). The matching quantized Gaussian \(q_n\) is the normalized mass function proportional there to
\[
             \exp[-Q(z)/n],\qquad Q(z)=\tfrac12 z^{\mathsf T}\Sigma^{-1}z .
\]
Rescaling by \(1/\sqrt n\) gives the identical Rényi divergence. The quantization here is by sampling the density at lattice points and normalizing, not by integrating it over cells. For \(\alpha>1\) use natural logarithms and write
\[
 {\cal R}_n(\alpha)=\sum_{z\in n a_0+\Lambda}p_n(z)^\alpha q_n(z)^{1-\alpha},
 \qquad D_\alpha(p_n\Vert q_n)=\frac{\log{\cal R}_n(\alpha)}{\alpha-1}.
\]
Define \(K(t)=\log\mathbb E e^{t^{\mathsf T} X}\), \(I=K^*\), and
\[
              J_\alpha=\alpha I-(\alpha-1)Q,\qquad W=Q-I.
\]
Let \(P\) be the convex hull of the atoms, with \(I=+\infty\) outside \(P\).

**Saddle theorem.** Fix \(\alpha_0>1\) and let \(j_*=\min_{x\in P}J_{\alpha_0}(x)\). The minimizers \(x_1,\ldots,x_M\) form a nonempty finite set in \(\operatorname{int}P\). For each minimizer, define \((\lambda_i,m_i)\) by the leading local Laplace term at that point:
\[
 \int_{B_i} e^{-n(J_{\alpha_0}(x)-j_*)}\,dx
        \sim b_i n^{-\lambda_i}(\log n)^{m_i-1},\qquad b_i>0.       \tag{1}
\]
Here \(B_i\) is any sufficiently small fixed closed ball centered at \(x_i\). This is the real log canonical threshold and its multiplicity, with the convention (1). Put \(t_i=\nabla I(x_i)\) and
\[
 C_i=(2\pi)^{-d/2}(\det\Sigma)^{(\alpha_0-1)/2}
                 \det(K''(t_i))^{-\alpha_0/2} b_i .
\]
For every fixed \(A_0<\infty\), uniformly for real \(|s_n|\le A_0\log n\) and \(\alpha_n=\alpha_0+s_n/n\),
\[
 {\cal R}_n(\alpha_n)=(1+o(1))e^{-n j_*}
       \sum_{i=1}^M C_i n^{d/2-\lambda_i}(\log n)^{m_i-1}
                          e^{s_n W(x_i)} .                      \tag{2}
\]
In particular a perturbation \(s_n=A\log n+B\log\log n+C\) tilts both powers in the saddle sum, with no cancellation. One obtains the divergence by dividing the logarithm in (2) by the actual \(\alpha_n-1\).

Let
\[
 \beta=\alpha/(\alpha-1),\quad
 A_\beta(t)=\tfrac{\beta}{2}t^{\mathsf T}\Sigma t-K(t),\quad
 \beta_*=\sup_{t\ne0}\frac{2K(t)}{t^{\mathsf T}\Sigma t}\ge1 .
\]
At fixed \(\alpha\), \(\min J_\alpha=\alpha\min A_\beta\), and the minimizing points correspond under \(x=\beta\Sigma t\). The local pair in (1) at \(x\) equals the local pair for \(A_\beta-\min A_\beta\) at the corresponding \(t\). If \(\beta_*=1\), all finite orders \(\alpha>1\) are subcritical. If \(\beta_*>1\), set \(\alpha_c=\beta_*/(\beta_*-1)\). Below \(\alpha_c\), the divergence tends to zero. Above \(\alpha_c\), it grows linearly, with rate \(-\min J_\alpha/(\alpha-1)>0\) and the lower-order terms prescribed by (2). At \(\alpha_c\), the origin contributes exactly \(1\) to the saddle sum, and there is at least one other saddle. If all the saddles are Morse the divergence tends to a finite positive constant; otherwise it grows on the scale \(\log n\), with an additional \(\log\log n\) term when the leading multiplicity exceeds one.

**Arithmetic rigidity and realization.** If \(d=1\) and all the atom probabilities are algebraic, every minimizing saddle is Morse at every fixed finite order \(\alpha>1\). In contrast, let \(a_1,\ldots,a_l\in\mathbb R^d\setminus\{0\}\), \(l\ge1\), be distinct up to sign, and let \(g_i\) be arbitrary real analytic germs at zero, each nonnegative in a neighborhood and with zero isolated at zero. For every prescribed scalar variance \(v<1\) sufficiently close to \(1\), there exists a centrally symmetric finite-support law on a rational grid, with covariance \(v\,\mathrm{Id}\), such that
\[
 \tfrac12|t|^2-K(t)\ge0,\qquad
 \{t:\tfrac12|t|^2-K(t)=0\}=\{0,\pm a_1,\ldots,\pm a_l\},
\]
and, for some \(c_i>0\),
\[
       \tfrac12|a_i+w|^2-K(a_i+w)=(c_i+o(1))\,g_i(w)\quad(w\to0).
                                                               \tag{3}
\]
At \(-a_i\) the form is reflected. These laws have \(\alpha_c=1/(1-v)\) and realize the pairs from those germs at their noncentral saddles. No bounds on support size or bit complexity are asserted.

## 2. The dual geometry

The full affine dimension of the atom set makes \(K''(t)\) positive definite for every \(t\): it is the covariance at tilt \(t\), which puts positive mass on every atom. In particular, for the mean-zero law the origin is interior to \(P\). For any \(x\in\operatorname{int}P\), \(\max_a t^{\mathsf T}(a-x)\ge c_x|t|\) with \(c_x>0\). Thus \(K(t)-t^{\mathsf T}x\) is coercive and strictly convex, with a unique minimizer \(t(x)\) at which \(K'(t(x))=x\). The inverse function theorem gives real analyticity of \(t(x)\) and \(I(x)\) there, with \(I''(x)=K''(t(x))^{-1}\). On all of \(P\), \(I\) is lower semicontinuous and finite: the Fenchel supremum defines the former, while \(K(t)\ge\max_a t^{\mathsf T}a+\log p_{\min}\) gives \(0\le I(x)\le-\log p_{\min}\). Each \(J_\alpha\) attains its minimum on compact \(P\).

The following direct minimization also handles points of \(\partial P\). Substitute \(t'=(\beta\Sigma)^{-1}x\) in the defining supremum for \(I\):
\[
                J_\alpha(x)/\alpha\ge A_\beta(t').
                                                               \tag{4}
\]
Because \(K\) has at most linear growth, \(A_\beta\) is coercive. At any minimizing \(t\), \(\nabla K(t)=\beta\Sigma t\) by stationarity, so \(x=\beta\Sigma t\) lies in the interior and equality holds in (4). Conversely equality at a minimizing \(x\) requires equality in the Fenchel supremum at \(t'\), hence \(x=\nabla K(t')\), and \(t'\) minimizes \(A_\beta\). This proves the bijection, the minimum identity and the interior localization. In turn \(\exp(-A_\beta(t))\) is a positive combination of common-covariance Gaussian kernels: completing the square in each term \(p_a\exp(t^{\mathsf T}a-\beta t^{\mathsf T}\Sigma t/2)\) gives center \((\beta\Sigma)^{-1}a\) and common precision \(\beta\Sigma\). After an invertible linear change and a constant normalization this is an isotropic finite Gaussian mixture. Wang's finite critical set theorem [W] applies. Only its finiteness conclusion for the minimizing set is used.

For later use the local shape also transfers. Write \(t_x=t(x)\). The difference in (4) is exactly the Bregman remainder
\[
     J_\alpha(x)/\alpha-A_\beta(t')
        =K(t')-K(t_x)-\nabla K(t_x)^{\mathsf T}(t'-t_x)
        \in[0,C|t'-t_x|^2]
\]
locally at each minimizing point. The positive definite Hessian of \(K\) on a small compact neighborhood implies \(|t'-t_x|\le C|\nabla K(t')-\nabla K(t_x)|=C|\nabla A_\beta(t')|\). For \(t'\) near the minimizer \(t_i\),
\[
        |\nabla A_\beta(t')|^2\le C(A_\beta(t')-\min A_\beta).
\]
Indeed choose a local gradient-Lipschitz constant \(L>0\); descending by \(\nabla A_\beta(t')/L\) stays in the neighborhood when \(t'\) is close enough to \(t_i\), and the usual quadratic Taylor upper bound for that step decreases the value by at least \(|\nabla A_\beta(t')|^2/(2L)\). Together these estimates give two-sided positive constant comparison of \(J_\alpha-j_*\) at \(x\) with \(A_\beta-\min A_\beta\) at the linear coordinate \(t'\). For nonnegative analytic germs with an isolated zero, such comparison and an invertible linear change preserve the pair in (1): squeeze their local Laplace integrals at constant multiples of \(n\). Existence of the leading term with positive rational \(\lambda\), positive integer \(m\), and positive coefficient follows from local analytic Laplace asymptotics [L, Theorem 2.10]; use a small closed ball and unit density in each germ. The highest logarithmic term at its first pole has a nonzero coefficient, and positivity of the integral makes the leading coefficient positive. Comparison asserts equality of the pair, not equality of leading coefficients.

At the origin \(K''(0)=\Sigma\). For any finite \(\alpha>1\), \(J_\alpha''(0)=\Sigma^{-1}\), while \(A_\beta''(0)=(\beta-1)\Sigma\), so the origin is Morse even if one is interested in a limit as \(\alpha\) grows. The continuous ratio defining \(\beta_*\) tends to \(1\) at zero (uniformly in direction) and to zero at infinity. If \(\beta_*>1\) it attains its supremum away from zero. If \(\beta>\beta_*\) the only point of equality \(A_\beta(t)=0\) is zero; if \(\beta<\beta_*\) its minimum is negative; if \(\beta=\beta_*>1\) it touches zero at both zero and nonzero points. This is the classical optimal-proxy criterion [AMN] for the cutoff, rather than a novelty claim.

A Morse minimizer has \(\lambda=d/2,m=1\) with \(b=(2\pi)^{d/2}/\sqrt{\det J_\alpha''(x)}\). At zero this gives \(C=1\). At any degenerate isolated minimum, let \(h>0\) be the nullity of the Hessian. By using the implicit minimum in the complementary \(d-h\) directions, make a local smooth change of coordinates \(y,z\) with \(y\in\mathbb R^{d-h}\) and \(z\in\mathbb R^h\) so the phase is bounded above by \(C(|y|^2+|z|^4)\). Explicitly, solve the \(y\)-gradient equation by \(y=\psi(z)\), whose derivative at zero vanishes in Hessian eigen-coordinates. Translate \(y\) by \(\psi(z)\). In these coordinates the \(y\)-gradient at \(y=0\) vanishes for each \(z\); the residual analytic function on \(y=0\) has zero quadratic jet and cannot have a nonzero cubic term because it is nonnegative. The upper bound follows by Taylor expansion. Its Laplace integral is bounded below by a positive constant times \(n^{-(d-h)/2-h/4}\), so \(\lambda\le d/2-h/4<d/2\) in (1). These facts and (2) prove the stated critical dichotomy.

## 3. Lattice saddle summation with a moving order

Let \(\Delta=\operatorname{covol}(\Lambda)\). The reference denominator has the form
\[
 q_n(z)=(1+o(1))\frac{\Delta}{(2\pi n)^{d/2}\sqrt{\det\Sigma}}
                      e^{-nQ(z/n)},                            \tag{5}
\]
with the single relative error independent of \(z\). The normalizing sum of the displayed masses tends to one by a Gaussian Riemann sum for the mesh \(\Lambda/\sqrt n\), uniformly in the translate modulo that mesh. This follows by using lattice cells of diameter \(O(n^{-1/2})\), compact uniform continuity, and an integrable Gaussian majorant outside a fixed ball.

For \(x=z/n\) in any compact subset of \(\operatorname{int}P\), exponential change of measure at \(t(x)\) gives the uniform estimate
\[
       p_n(z)=(1+o(1))\frac{\Delta}{(2\pi n)^{d/2}
                 \sqrt{\det K''(t(x))}}\ e^{-nI(x)} .             \tag{6}
\]
For completeness, under this tilt \(p_t(a)=p(a)e^{t^{\mathsf T}a-K(t)}\). All these probabilities are positive and \(t(x)\) ranges over a compact set. The modulus of the tilted characteristic function equals one only on the reciprocal lattice \(2\pi\Lambda^*\), since equality requires the phases of all atom differences to agree. Away from zero on a dual torus this gives a uniform modulus bound below one. At zero the characteristic function centered at the tilted mean has expansion \(1-\frac12 u^{\mathsf T}K''(t)u+O(|u|^3)\) uniformly, with a uniform positive covariance lower bound. Fourier inversion on the dual fundamental cell at the tilted mean \(z=nx\), using \(u/\sqrt n\) and dominated convergence in the small patch, gives the prefactor in (6). The relative estimate is uniform since that prefactor has a uniform positive normalized lower bound. In particular it applies at all coset points in the chosen compact subset, without replacing the actual lattice by its saturation.

Fix \(\alpha_0\) and sufficiently small disjoint balls \(B_i\) in the interior. Outside their union the lower semicontinuity of \(J_{\alpha_0}\) on compact \(P\) gives \(J_{\alpha_0}\ge j_*+\eta\), \(\eta>0\). The Chernoff point bound \(p_n(z)\le e^{-nI(z/n)}\) on all of \(P\), (5), and \(O(n^d)\) possible lattice sites in \(nP\) make this region exponentially negligible relative to \(e^{-nj_*}\) times any fixed power of \(n\). The perturbation factor \(\exp(s_nW(x))\) costs at most a fixed power of \(n\) since \(W\) is bounded on \(P\). On the balls, (5) and (6) give the summand to relative \(1+o(1)\) as
\[
 \frac{\Delta}{(2\pi n)^{d/2}}\,
 F_n(x)\,e^{-nJ_{\alpha_0}(x)+s_n W(x)},\qquad
 F_n(x)=\frac{(\det\Sigma)^{(\alpha_n-1)/2}}
                   {\det(K''(t(x)))^{\alpha_n/2}} .             \tag{7}
\]

Here the Riemann replacement must be relative even at a singular saddle. Put \(f_i=J_{\alpha_0}-j_*\) on \(B_i\). By the analytic Łojasiewicz inequality for an isolated real zero [Lo], \(f_i(x)\ge c_i'|x-x_i|^{\nu_i}\) near \(x_i\) for some finite \(\nu_i>0\), which we may increase to at least two. Restrict first to \(|x-x_i|\le\rho_n=n^{-\eta_i}\) with \(0<\eta_i<1/\nu_i\). The outer part of \(B_i\) now contributes, after removing \(e^{-nj_*}\), at most a fixed power of \(n\) times \(e^{-c n^{1-\eta_i\nu_i}}\) both for the sum with lattice normalization and for the continuous integral. Inside the shrinking ball the smooth amplitude in (7) is its value at \(x_i,\alpha_0\) times \(1+o(1)\), and \(e^{s_n W(x)}=e^{s_n W(x_i)}(1+o(1))\) because \(|s_n|\rho_n=o(1)\).

Use a translate of a bounded fundamental parallelepiped of \(\Lambda/n\) at each lattice point \(x\). On cells based in the shrinking ball, \(\nabla f_i=O(\rho_n)\) since \(\nabla f_i(x_i)=0\), so the exponential \(e^{-nf_i}\) varies across any such cell by a factor \(1+O(\rho_n)\). The union of the cells is between the balls with radii \(\rho_n\pm O(1/n)\); the discrepancy is exponentially negligible by the same isolated-zero lower bound, and the integral is at least a constant times \(n^{-d/2}\) by the quadratic upper bound at a smooth minimum. Thus the normalized lattice sum with factor \(\Delta/n^d\) is asymptotic to the continuous integral in (1). Inserting this in (7) cancels the covolume, gives \(n^{d/2}(2\pi)^{-d/2}\), and proves (2). All estimates are uniform over the specified logarithmic window because each saddle shrinkage is by a fixed positive power of \(n\).

## 4. The one-dimensional algebraic obstruction and a finite limit

Rescale and translate the underlying one-dimensional arithmetic support before centering, so that it is an integer support with algebraic mean \(\mu\). These operations preserve whether a saddle is degenerate. With the Laurent polynomial \(P_0(z)=\sum_j p_j z^j\),
\[
                  K(t)=\log P_0(e^t)-\mu t.
\]
The first three derivatives of \(K\) are rational functions of \(z=e^t\) with algebraic coefficients, by the derivative \(z\,d/dz\) and the centering term. The third is not identically zero: otherwise \(K\) would be quadratic with its strictly positive variance coefficient, inconsistent with its at most linear growth. The rational expressions have no pole at real \(t\), because \(P_0(e^t)>0\). If a minimizing \(t\ne0\) of \(A_\beta\) had \(A_\beta''(t)=0\), then \(A_\beta'''(t)=0\) also, since a nonzero cubic term cannot occur at a local minimum with vanishing first and second derivatives. Consequently \(K'''(t)=0\) implies \(z\) is algebraic. Stationarity and the second derivative equation give
\[
                     t=K'(t)/K''(t).
\]
Thus \(t\) is a nonzero algebraic number with algebraic exponential, contradicting the Lindemann theorem [Li]. At zero the Hessian is strictly positive for finite \(\alpha\) by §2. If the local pair is \((1/2,1)\) for \(A_\beta\), two-sided comparison and one-dimensional Taylor expansion give the same positive second derivative property for \(J_\alpha\). This proves the stated rigidity and does not assume \(\alpha\) algebraic or say that every real tilt is a Morse critical point.

A simple example with a positive critical limit is a centered Bernoulli law of parameter \(0<p<1/2\). The sharp proxy below is the Kearns–Saul one [KS]. Put
\[
 a=\log((1-p)/p),\qquad c=\frac{1-2p}{2a},\qquad v=p(1-p).
\]
Indeed \(K(t)=(1/2-p)t+\log\cosh((t-a)/2)-\log\cosh(a/2)\). The deficit \(ct^2/2-K(t)\), apart from a constant, is \(cu^2/2-\log\cosh(u/2)\) with \(u=t-a\). For \(u>0\), \(\tanh(u/2)/u\) strictly decreases from \(1/2\) to zero, as follows by differentiating or integrating its strictly decreasing derivative from zero. Its unique stationary minimum on that half line is \(u=a\), and similarly \(u=-a\) on the other. The deficit is zero exactly at \(t=0,2a\), and \(c>v\) by strict decrease of \(\tanh(u/2)/u\) with strictly negative derivative at \(a\). The noncentral saddle is an ordinary quadratic minimum, with tilt changing \(p\) to \(1-p\) and leaving \(K''(2a)=v\) equal to \(K''(0)\). Thus at \(\alpha_c=c/(c-v)\) both saddles have \(C_i=1\), giving
\[
              D_{\alpha_c}(p_n\Vert q_n)\longrightarrow
                              \frac{\log 2}{\alpha_c-1}.
\]
For fixed \(s\), at order \(\alpha_c+s/n\) the partition function tends to \(1+\exp(s(1-2p)^2/(2v\alpha_c))\), since the second mean is \(x=1-2p\) and \(W(x)=Q(x)/\alpha_c\) there. More generally at a noncentral critical saddle this equality for \(W\) always follows from \(J_{\alpha_c}=0\).

## 5. Realization of arbitrary isolated analytic saddle germs

We first realize the contacts as the Laplace transform of a strictly positive smooth density, then preserve all the required jets by an exact small correction of a finite rational-grid quadrature. The proof needs global upper control, not just approximation on compact tilt intervals.

**Construct the nonnegative analytic deficit.** By the isolated-zero inequality, for each \(i\) there are \(c>0,\nu_i\) with \(g_i(w)\ge c|w|^{\nu_i}\) near zero. Choose an integer \(N_i>\nu_i\); its Taylor polynomial \(T_i\) to degree \(N_i\) satisfies \(T_i/g_i\to1\) and is positive on a small punctured ball. Choose an even integer \(2M_i>N_i\) and add \(b|w|^{2M_i}\) with \(b>0\) sufficiently large. The resulting polynomial \(h_i\) is everywhere nonnegative and vanishes only at zero: inside the small ball the terms already have the correct signs, and outside it \(-T_i(w)/|w|^{2M_i}\) is bounded above. Locally \(h_i/g_i\to1\). The even polynomial
\[
             H(t)=|t|^2\prod_{i=1}^l h_i(t-a_i)h_i(-t-a_i)
\]
is nonnegative and has zeros only at \(0,\pm a_i\). At each \(a_i\), it is \(g_i(t-a_i)(h_i^*+o(1))\) with \(h_i^*>0\); at zero it is \(c_0|t|^2+O(|t|^4)\) with \(c_0>0\).

Fix \(0<\gamma<1/2\). At the real node \(u=0\) with multiplicity one and the distinct nodes \(r=|a_i|^2>0\) with even multiplicities \(e_r>\max_{|a_i|^2=r}\nu_i\), take the Hermite interpolation polynomial \(P_H(u)\) for \(e^{\gamma u}\). It has degree at most \(E-1\) for \(E=1+\sum_r e_r\). For \(u\ge0\) away from the nodes the usual divided-difference remainder has the sign of
\[
                u\prod_r (u-r)^{e_r}:
\]
its omitted factor is \(e^{\gamma \xi}\gamma^E/E!>0\) for a \(\xi\) between the nodes and \(u\). At the nodes equality is by interpolation. In particular \(1-e^{-\gamma u}P_H(u)\) is nonnegative for \(u\ge0\), with strictly positive linear coefficient at zero (the remainder factor stays bounded strictly away from zero as \(u\downarrow0\)). Define
\[
 U(t)=1-e^{-\gamma|t|^2}\big[P_H(|t|^2)-H(t)\big].
\]
It is even, nonnegative, equals zero exactly at the required points, and tends to \(1\) at infinity. At zero \(U(t)=c_*|t|^2+O(|t|^4)\) with \(c_*>0\). Near \(a_i\), the radial interpolation gap is \(O(|t-a_i|^{e_{|a_i|^2}})=o(g_i(t-a_i))\), giving \(U(a_i+w)/g_i(w)\to e^{-\gamma|a_i|^2}h_i^*>0\).

**Realize a smooth positive law.** Write \(R(t)=P_H(|t|^2)-H(t)\), and let \(\phi_\tau\) denote the centered Gaussian density of covariance \(\tau^2\mathrm{Id}\), with \(\tau^2=1-2\gamma\). The function
\[
       M(t)=e^{|t|^2/2}(1-\epsilon U(t))
\]
is the Laplace transform of the real density
\[
          f=(1-\epsilon)\phi_1+\epsilon R(-\partial_x)\phi_\tau .
\]
The identity follows by integration by parts for polynomial derivatives of a Gaussian. The second summand without \(\epsilon\) is a fixed polynomial in \(x\) times \(\phi_\tau\), and its absolute ratio to \(\phi_1\) is bounded uniformly in \(x\). Thus \(f>0\) everywhere for all sufficiently small positive \(\epsilon\). Its total integral is \(M(0)=1\) and it is even. Its covariance is \((1-2\epsilon c_*)\mathrm{Id}\) from the normalized Laplace transform at zero. This gives any prescribed \(v<1\) sufficiently near one. Fix \(\epsilon\) henceforth, and denote \(e^{-|t|^2/2}M(t)\) by \(G(t)=1-\epsilon U(t)\). The use of a Gaussian times a small prescribed modulation has continuous periodic precedents [BG]; the present deficit has a positive gap off finitely many contacts and will be preserved by a finite support approximation.

**Uniform quadrature and exact finite jet matching.** For \(\delta=1/b\) with positive integer \(b\to\infty\), initially put the positive symmetric weights \(\delta^d f(x)\) at the whole grid \(x\in\delta\mathbb Z^d\), without normalizing. The corresponding normalized-in-tilt transform (multiplying by \(e^{-|t|^2/2}\), not renormalizing the masses) equals \(G(t)+O(e^{-c/\delta^2})\) uniformly in all real \(t\), for a fixed \(c>0\). To see this, apply Poisson summation to \(x\mapsto e^{t^{\mathsf T}x-|t|^2/2}f(x)\). Completing the square turns its wide Gaussian part into \(\phi_1(x-t)\). Its narrow part is a fixed polynomial in \(x\) times \(e^{-\gamma|t|^2}\phi_\tau(x-\tau^2t)\). The Fourier transform in \(x\) of each term has absolute value bounded by a fixed polynomial in \(1+|\xi|\) times \(e^{-c'|\xi|^2}\), uniformly in all \(t\): for the narrow term the polynomial factors in \(t\) are bounded after multiplication by \(e^{-\gamma|t|^2}\), and translation phases have modulus one. The sum of this bound over nonzero reciprocal grid points is \(O(e^{-c/\delta^2})\). The same estimate for finitely many tilt derivatives on any fixed compact set follows by differentiating before applying Poisson summation, which adds only polynomial factors.

Now cut the grid to a finite centered cube, allowing its radius to increase as fast as needed with \(b\). Cutting removes positive terms in the transform for all real \(t\), so the same uniform **upper** estimate still holds globally. On a fixed compact set containing neighborhoods of all contacts, choose the truncation sufficiently far out that the absolute errors for a specified finite number of derivatives remain \(o(\delta^d)\). This is possible by absolutely convergent Gaussian series, uniformly on the compact set for each grid. The weights at any fixed integer nodes are then retained.

We enforce the following equalities against the smooth density: total mass, every covariance entry, and all raw Laplace derivatives \(\partial^\eta M(a_i)\) for \(|\eta|\le N\) at each \(a_i\), where \(N+1>\max_i\nu_i\). Mean zero, and matching derivatives at \(-a_i\), follow from symmetry. This is a finite linear correction on masses of fixed pairs \(x,-x\), \(x\in\mathbb Z^d\setminus\{0\}\). A fixed invertible choice of its columns exists. In fact the row functions on a pair are \(1\), the distinct monomials \(x_jx_k\) for \(j\le k\), and
\[
  \left.\partial^\eta_t\cosh(t^{\mathsf T}x)\right|_{t=a_i}
      =\tfrac12 x^\eta\big(e^{a_i^{\mathsf T}x}
                                  +(-1)^{|\eta|}e^{-a_i^{\mathsf T}x}\big).
\]
These functions are independent on the nonzero integer lattice. In any linear relation, group terms as polynomials in \(x\) times the distinct exponentials of frequencies \(0,\pm a_i\). Choose an integer direction with their dot products all different, which is possible since finitely many proper hyperplanes do not cover \(\mathbb Z^d\). Along \(x=x_0+kv\) for any integer \(x_0\) (using large integer \(k\)), division by the largest exponential forces its polynomial in \(k\) to converge to zero and hence to be zero. Peel the other frequencies the same way. Evaluate those polynomial identities at \(k=0\) and vary \(x_0\); each polynomial vanishes on the full integer lattice, hence identically. The different monomials of each frequency then have zero coefficients. A spanning set of evaluation columns can therefore be selected from fixed nonzero integer points; duplicated opposite points cannot enter an independent list.

The target errors and the corrections determined by the fixed inverse matrix are all \(o(\delta^d)\). Each selected pair initially has mass \(2\delta^d f(x)\), with \(f(x)>0\) fixed, so all corrected masses remain positive for small \(\delta\); leave all other masses unchanged. This produces a finite symmetric probability law with the exact intended covariance. Let \(G_\delta(t)\) be its Laplace transform multiplied by \(e^{-|t|^2/2}\), and put \(U_\delta(t)=1-G_\delta(t)\). A fixed point or pair contributes a bounded function of all real \(t\) after this multiplication, by completing the square; thus the small corrections preserve \(G_\delta\le G+o(1)\) uniformly on all of \(\mathbb R^d\). On the chosen compact neighborhoods, \(G_\delta\to G\) with all needed derivatives by the quadrature and correction estimates.

Outside small disjoint neighborhoods of the contacts there is a uniform \(G<1\) margin, since \(U\to1\) at infinity, so \(U_\delta>0\) there. Near zero the corrected mass, symmetry, and exact covariance give \(U_\delta(0)=0\), zero gradient and positive definite Hessian; compact \(C^2\) convergence makes the Hessian uniformly positive on a small fixed ball. Near \(a_i\) the derivatives through degree \(N\) of \(G_\delta-G\) vanish by the matching. Taylor's theorem and compact \(C^{N+1}\) convergence give
\[
   U_\delta(a_i+w)-\epsilon U(a_i+w)
             =o_{\delta\to0}(1)\,O(|w|^{N+1}).
\]
By the lower bound for \(g_i\) and \(N+1>\nu_i\), for sufficiently small \(\delta\) this error cannot upset strict positivity on the punctured neighborhood; the same holds at \(-a_i\). For fixed such \(\delta\) the error is \(o(g_i(w))\) as \(w\to0\), so replacing \(U_\delta\) by \(-\log(1-U_\delta)\) gives (3). This argument preserves both the exact equalities and the global non-contact inequalities. The resulting law uses rational grid locations, not necessarily rational masses.

**Consequences.** At the prescribed variance \(v\), \(\beta_*=1/v>1\) by the exhibited nonzero exact contacts, so the claimed value of \(\alpha_c\) follows. In one dimension the choices \(g_i(w)=w^{2k_i}\) give arbitrary prescribed finite even contact orders \(2k_i\) away from zero. The saddle exponent is \(\lambda_i=1/(2k_i)\), with \(m_i=1\). For \(k_i\ge2\), this can occur only with some nonalgebraic mass by §4.

There are also logarithmic multiplicities that cannot be read off from the Hessian alone. In \(d=2\), choose one pair of contacts and \(g(u,w)=(uw)^2+u^{2k}+w^{2k}\), \(k>2\). Its small sublevel area is of order \(\varepsilon^{1/2}\log(1/\varepsilon)\): the sublevel set is bounded above by the three coordinatewise bounds \(|u|,|w|\le\varepsilon^{1/(2k)}\), \(|uw|\le\sqrt\varepsilon\), and below by the same bounds with \(\varepsilon/3\). In the positive quadrant the area under these three bounds is
\[
   \sqrt\varepsilon\left(1+\log\left(\varepsilon^{1/k}/\sqrt\varepsilon\right)\right).
\]
This follows by integrating \(\min(\varepsilon^{1/(2k)},\sqrt{\varepsilon}/u)\), with split point \(\sqrt{\varepsilon}/\varepsilon^{1/(2k)}\). The other quadrants have equal area. Integrating the sublevel estimate against \(n e^{-n\varepsilon}\,d\varepsilon\) gives a Laplace integral of order \(n^{-1/2}\log n\), so the pair is \((1/2,2)\). The corresponding critical divergence for a finite lattice law is
\[
                  \frac{\tfrac12\log n+\log\log n+O(1)}
                                  {\alpha_c-1}.
\]
This is a finite-order divergence statement for a fixed law, not a Gaussian-mixture mode-counting claim, an infinite-order estimate, or an Edgeworth expansion on the strict subcritical side.
