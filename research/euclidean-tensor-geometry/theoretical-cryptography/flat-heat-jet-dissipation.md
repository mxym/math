# Hermite-order dissipation for heat-jet information on flat quotients

Let \(M\) be a compact connected flat Riemannian manifold without boundary, realized as a free Euclidean quotient with covering \(\pi:\mathbb R^d\to M\). Choose an origin in the cover above the base point. For a standard real Gaussian \(Z\in\mathbb R^d\) let
\[
                             Y_t=\pi(\sqrt{2t}\,Z),\qquad t>0.
\]
Write \(p_t\) for its density with respect to Riemannian volume. For multi-indices \(\alpha\) use orthonormal probabilists' Hermite polynomials \(H_\alpha\) under the standard Gaussian law (their leading monomials are \(z^\alpha/\sqrt{\alpha!}\)). Define the normalized scores
\[
                S_{\alpha,t}(y)=\mathbb E[H_\alpha(Z)\mid Y_t=y],
                         \qquad |\alpha|\ge1 .
\]
For a positive order \(j\), project the vector of degree-\(j\) scores off the linear span in \(L^2(p_t)\) of all scores of degrees \(1,\ldots,j-1\), componentwise. Denote the residual vector by \(R_{j,t}\) and put
\[
                       F_j(t)=\mathbb E[R_{j,t}(Y_t)R_{j,t}(Y_t)^{\mathsf T}].
\]
This is the Schur complement of the lower-score Gram block. At \(j=1\) it is the usual normalized source-position Fisher information \(2tJ_t\); at \(j=2\) the underlying Gaussian jets give covariance scores up to fixed parameter-coordinate factors. Higher \(j\) are defined here as explicit conditional Hermite jets, not by an informal derivative of Fisher information.

For each \(h\) let \(B_{j,h}(t)\) be the matrix of pairings of \(R_{j,t}(Y_t)\) with the degree-\(h\) vector of the unobserved standard Gaussian Hermites. Let \(\kappa=2\) if reflection \(x\mapsto-x\) descends to \(M\) at the chosen origin (in particular on any flat torus); otherwise set \(\kappa=1\).

**Theorem.** For every \(j\ge1\) and \(t>0\), there are strict inequalities \(0\prec F_j(t)\prec I\). One has \(B_{j,h}=0\) for \(h<j\), \(B_{j,j}=F_j\), and in the reflection case also \(B_{j,h}=0\) for \(h\) of opposite parity to \(j\). In the clock \(u=\log t\),
\[
       -\frac{dF_j}{du}
            =\sum_{h>j}(h-j) B_{j,h}B_{j,h}^{\mathsf T}
            \ \succ\ \kappa(F_j-F_j^2).                               \tag{1}
\]
All matrices in (1) are in the fixed orthonormal degree-\(j\) parameter coordinates. In particular for \(0<t<T\),
\[
   F_j(T)\ \prec\
       \big[I+(T/t)^\kappa(F_j(t)^{-1}-I)\big]^{-1}.                    \tag{2}
\]
Moreover \(F_j(t)\to I\) as \(t\downarrow0\) and \(F_j(t)\to0\) as \(t\to\infty\).

Thus the short-scale/long-scale behavior is linked by a matrix inequality, with no product coordinates or restriction on the lattice. The new statement is the quantitative coefficient, the residual higher-order hierarchy and its exact dissipation identity. Qualitative monotonicity of the normalized location metric is known in greater generality; see the source comparison below.

## 1. Heat evolutions and positive Gram matrices

Write \(\phi_t(x)=(4\pi t)^{-d/2}e^{-|x|^2/(4t)}\). Let \(d_{\alpha,t}(y)\) be the signed density obtained by pushing to \(M\)
\[
           \frac{(-1)^{|\alpha|}}{\sqrt{\alpha!}}\,
                                 \partial^\alpha\phi_t(x)\,dx .
\]
The derivative identity for the Gaussian yields
\[
                        S_{\alpha,t}=(2t)^{|\alpha|/2}d_{\alpha,t}/p_t.   \tag{3}
\]
The cover is a local isometry, so the pushforwards of the Euclidean heat evolutions solve the heat equation on \(M\). This follows by testing against a smooth function on \(M\) and using \(\Delta(\varphi\circ\pi)=(\Delta_M\varphi)\circ\pi\) before integration by parts. Gaussian decay justifies this for the signed measures as well. For all \(t>0\), the solutions are smooth and \(p_t>0\). Alternatively their image sums and all needed derivatives converge normally on compact positive time intervals: the deck group contains a full-rank translation lattice of finite index by Bieberbach's theorem.

The finite list of \(d_{\alpha,t}\) of positive orders up to \(j\) is linearly independent. At time zero the signed solutions have initial distributions acting on \(\varphi\) by \(\partial^\alpha(\varphi\circ\pi)(0)/\sqrt{\alpha!}\). These are linearly independent by choosing local jets in a neighborhood where the cover is injective. A fixed nonzero combination at a positive time cannot vanish because the heat semigroup on distributions is injective, as can be seen by expansion in eigenfunctions of the compact Laplacian: all multipliers \(e^{-t\lambda}\) are nonzero. Therefore the Gram matrices of the corresponding scores are positive definite. This in particular proves both that \(F_j\succ0\) and that the projection coefficients are smooth in \(t>0\), by inversion of the lower-order Gram matrix.

For \(F_j\prec I\), before removing the lower scores, the degree-\(j\) Gram is at most \(I\) by conditional expectation contraction. The inequality is strict in every nonzero direction \(v\): at every fiber of the cover the Gaussian posterior is supported with positive masses on the lifts. Among the lifts is a translate of the full-rank translation lattice. A nonconstant polynomial cannot be constant on a translate of a full-rank lattice: change to its coordinates and apply the one-variable polynomial zero test in each coordinate, successively. The polynomial \(v^{\mathsf T}H_j(x/\sqrt{2t})\) has nonzero degree-\(j\) part, so its variance conditional on the fiber is strictly positive. Total variance proves strict loss. Removing lower scores can only decrease the Gram, hence \(F_j\prec I\) as asserted.

## 2. Exact differentiation after orthogonalizing the lower orders

For two signed heat densities \(d_a,d_b\), write \(g_a=d_a/p_t\), \(g_b=d_b/p_t\). Their quotients solve
\(\partial_t g_a=\Delta_M g_a+2\nabla\log p_t\cdot\nabla g_a\), and similarly for \(g_b\), by the product rule. Integration by parts on the compact manifold gives
\[
       \frac d{dt}\int_M p_t g_a g_b
                      =-2\int_M p_t\,\nabla g_a\cdot\nabla g_b.        \tag{4}
\]
For example the change in the density contributes \(\int p_t\Delta_M(g_a g_b)\), and the heat and transport derivatives of \(g_a,g_b\) cancel its terms linear in either gradient, leaving (4). There are no boundary terms. With the prefactors of (3), (4) becomes
\[
 t\frac d{dt}\mathbb E[S_{\alpha,t}S_{\beta,t}]
   =\frac{|\alpha|+|\beta|}{2}\mathbb E[S_{\alpha,t}S_{\beta,t}]
               -2t\,\mathbb E[
                         \nabla S_{\alpha,t}\cdot\nabla S_{\beta,t}].  \tag{5}
\]
Expectations are over \(Y_t\).

In a fixed degree-\(j\) direction \(v\), write \(\mathcal R=v^{\mathsf T}R_{j,t}\), the minimizing residual in
\[
 v^{\mathsf T}F_j(t)v
    = \min_{(c_\alpha):\,1\le|\alpha|<j}
       \mathbb E\left[\sum_{|\beta|=j}v_\beta S_{\beta,t}
                   -\sum_{1\le|\alpha|<j} c_\alpha S_{\alpha,t}\right]^2 .
\]
When differentiating the right side at its minimizing coefficients, the derivative of those coefficients contributes zero by orthogonality. Apply (5) with the coefficients held fixed. The degree-prefactor terms sum to \(j\mathbb E\mathcal R^2\): each lower-degree score is orthogonal to \(\mathcal R\), while the degree-\(j\) combination has inner product \(\mathbb E\mathcal R^2\) with it. Thus
\[
                  -v^{\mathsf T}\dot F_jv
                    =2t\mathbb E|\nabla\mathcal R|^2
                                        -j\mathbb E\mathcal R^2,      \tag{6}
\]
where the dot is the \(\log t\) derivative. It is the residual, not the unprojected higher-order coordinate, that obeys (6).

## 3. Hermite decomposition on the lift

Pull \(\mathcal R\) back to \(\mathcal R(\pi(\sqrt{2t}\,z))\) on \(\mathbb R^d\). Its Gaussian Dirichlet energy is exactly \(2t\mathbb E|\nabla\mathcal R|^2\) because the cover is a local isometry. Its squared Gaussian \(L^2\) norm is \(\mathbb E\mathcal R^2\). The standard Hermite decomposition expresses this energy as the sum of squared chaos norms with weights equal to the chaos degrees; it follows by Gaussian integration by parts for the operator \(-\Delta+z\cdot\nabla\), whose degree-\(h\) eigenspace is the \(h\)-th Hermite chaos. The smooth periodic lift has bounded gradient at any fixed \(t\), so the expansion lies in the Gaussian Dirichlet domain.

The coefficient of the residual against \(H_\alpha(Z)\) is the coefficient against \(S_{\alpha,t}(Y_t)\) by the conditional expectation definition. Thus it is zero for lower positive orders; mean zero gives the degree-zero case. In degree \(j\) the coefficient of \(\mathcal R\) against \(S_{\beta,t}\) equals its coefficient against the corresponding residual \(R_{\beta,t}\), yielding the vector \(F_jv\). In the reflection case \(p_t\) is invariant and the scores have parity \((-1)^{|\alpha|}\), as follows from the Gaussian pushforward. The projection onto the lower-score space preserves parity. Hence the lifted residual has parity \((-1)^j\) and cannot have chaos degree \(j+1\).

Substitute into (6) and use polarization; this gives the equality in (1). Parseval gives \(\sum_{h>j}B_{j,h}B_{j,h}^{\mathsf T}=F_j-F_j^2\). Only \(h\ge j+\kappa\) can appear in this sum. If the resulting inequality were equality in a nonzero direction, its lifted residual would contain only degrees \(j\) and \(j+\kappa\); it would be a polynomial. As a continuous bounded periodic function on the full translation lattice, it can be a polynomial only if constant (an almost-everywhere Gaussian polynomial identity holds everywhere by continuity). Its mean is zero and its nonzero direction has positive energy \(v^{\mathsf T}F_jv\), a contradiction. This proves strictness in (1).

For the integration, differentiate the inverse and apply congruence by \(F_j^{-1}\). One obtains
\(\frac{d}{du}(F_j^{-1}-I)\succ\kappa(F_j^{-1}-I)\). Therefore \(t^{-\kappa}(F_j^{-1}-I)\) is strictly increasing in positive-definite order. Inversion reverses this order, giving (2); no commutation of matrices at distinct times is assumed.

The limits at both ends can also be checked directly. At small \(t\), choose a fixed positive-radius Euclidean ball at the origin on which the cover is injective. On its image estimate \(H_\alpha(Z)\) using the selected small lift, and use zero off the image. The squared error is bounded by a polynomial in \(1/t\) times \(e^{-c/t}\): it is zero when the original sample is in the ball, and both the Gaussian polynomial on its complement and the guessed small-lift polynomial have this tail bound. Conditional expectation has at most this error. Hence the full finite normalized score Gram converges to the corresponding identity, and the Schur complement tends to \(I\). At large \(t\), \(p_t\) tends to the positive constant density, and each signed heat density of positive order has zero mass and decays exponentially in smooth norms by the compact spectral gap. Polynomial factors in (3) do not affect convergence to zero, and the residual Gram is bounded above by the raw Gram.

## 4. A consequence for entropy on every flat torus

For \(M=\mathbb R^d/\Lambda\), \(S_{e_i,t}=-\sqrt{2t}\,\partial_i\log p_t\), since moving the source translates the density. The heat-flow differentiation of \(H(t)=-\int p_t\log p_t\) gives
\[
 \frac{d H}{d\log t}=\tfrac12\operatorname{tr}F_1(t),
 \qquad
 -\frac{d^2 H}{d(\log t)^2}>\operatorname{tr}(F_1(t)-F_1(t)^2)>0.         \tag{7}
\]
Changing from Riemannian volume to normalized Haar only adds a constant. In particular the entropy of a centered wrapped Gaussian is strictly concave in log time for every full-rank lattice, with the quantitative curvature bound (7), not only for orthogonal products. The same covers a fixed anisotropic covariance shape multiplied by \(t\), by whitening and changing the lattice. The entropy identification in (7) uses translation invariance and is not asserted for all the non-torus quotients above.

Reflection of the origin is a genuine condition on a general flat quotient; it need not descend. For example, for the Klein bottle group generated by \((x,y)\mapsto(x+1,y)\) and \((x,y)\mapsto(-x,y+1)\), reflecting through \((a,0)\) conjugates the glide to \((x,y)\mapsto(-x+4a,y-1)\), which is in the group if and only if \(4a\) is an integer. The general theorem still applies with \(\kappa=1\); it does not assert that this coefficient is optimal.

## Sources and limitations

- [Chow–Koirala, *The Fisher Metric of the Ricci Flow Heat Kernel*, arXiv:2608.14478v1, Proposition 2.7](https://arxiv.org/pdf/2608.14478) establishes monotonicity of the normalized **first-order** Fisher metric in a more general Ricci-flow setting, via the heat-kernel Poincaré inequality. Its flat-torus consequence includes qualitative log-time entropy concavity together with de Bruijn's identity. Their Proposition 2.10 and Remark 2.11 give a different matrix square/logistic heat identity for the first-order metric. We do not claim the qualitative first-order observation or logistic terminology as new. The negative quantitative bound with parity gain, the fixed-clock inverse estimate and the residual Hermite hierarchy in (1) are the assertions here.
- [Cho–Jang, *Statistical Uniformization of Surfaces by Heat-Kernel Fisher Information*, §16](https://arxiv.org/html/2610.37520v1#S16) uses the same location normalization and the posterior winding deficit and studies variations of the underlying metric at fixed time. The repository's [circle heat-entropy note](logtime-wrapped-gaussian-ideal-bottleneck.md) obtains the qualitative circle result directly from a theta representation. Here neither a circle theta formula nor a lattice basis reduction is needed.
- The Gaussian chaos calculation uses the classical Ornstein–Uhlenbeck Hermite spectrum; the geometric lift uses the usual full-rank translation subgroup of a compact flat quotient. The inequality concerns heat-jet Gram matrices of the given geometric model, not arbitrary initial distributions, an arbitrary evolving covariance shape, nonflat geometry, or a deployed system.

The adjacent numerical checker compares Gram, spatial derivative and finite time-derivative formulas on circles, a two-dimensional skew torus and two origin choices on a flat Klein bottle. It is a finite sanity check; the identities and bounds for all orders are analytic.
