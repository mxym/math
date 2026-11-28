# Sharp stability of covariance energy across entropy rectangles

A double equality for Shannon entropy and intrinsic log determinant forces a nonpositive defect of normalized conditional-covariance energy. We give the sharp quantitative form. The positive defect is at most a constant times the square root of a nonnegative indexed entropy–determinant gap. The constant depends on a minimum letter mass and not on the coordinates or covariance condition numbers. A single fixed integer alphabet realizes the square-root order.

## 1. Statement

Let \(p\) give every letter of a finite \(S\subset\mathbb Z^d\) mass at least \(\delta>0\). Flats are spans of subsets of \(S-S\). Fix flats \(V,W\) with genuine intersection \(F=V\cap W\) also a flat, and put \(J=V+W\). In a compatible splitting \(J=F\oplus V_0\oplus W_0\), label the \(J\)-class by \(C\) and write within-class coordinates \(Z,A,B\) on the three summands. Then the \(V,W,F\) class labels are respectively \((C,B),(C,A),(C,A,B)\). Assume rectangular support: conditional on each \(C\), the support of \((A,B)\) is the Cartesian product of its marginal supports. No independence is assumed.

Let \(h_p(L)=H(X\mid\pi_L X)\) for the \(L\)-class map \(\pi_L\). Write \(\Sigma_{p,L,c}\) for the covariance in one such class and \(\Sigma_p(L)\) for its average, both in coordinates of a basis of \(\Lambda_L=\langle (S-S)\cap L\rangle_{\mathbb Z}\). Set
\[
 \gamma_p(L)=\tfrac12\log\det\Sigma_p(L),\qquad
 D_p(L)=\sum_c p(c)\operatorname{tr}\big[(\Sigma_p(L)^{-1}\Sigma_{p,L,c})^2\big].
\]
At rank zero both are zero. Every positive-rank covariance average is nonsingular by the generating property and full support. Energy is unchanged by real invertible coordinate changes; the determinant in \(\gamma_p\) uses the prescribed lattice. Put \(\partial f=f(V)+f(W)-f(F)-f(J)\) and
\[
 I=I_p(A;B\mid C)=-\partial h_p,\qquad
 i=[\Lambda_V\cap\Lambda_W:\Lambda_F],\qquad
 \mathcal E=\partial\gamma_p-\log i+(1+\delta^{-3})I .
\]
Our claim is that \(\mathcal E\ge0\) and
\[
                (\partial D_p)_+\le K_\delta\sqrt{\mathcal E},
                \qquad K_\delta=O(\delta^{-5}).                      \tag{1}
\]
No exponent larger than \(1/2\) is possible, even when \(I=0,i=1\) on a single fixed support. The resulting \(O(1/\beta)\) approximate submodularity is sharp even on a limiting Shannon-critical lattice with a determinant-per-rank tie.

We use the pinned indexed square identity and Gaussian comparison. In its notation,
\[
 \partial\gamma_p-\log i=E_{\rm add}(p)+G_{\rm part}(p)-G_{\rm marg}(p),
 \qquad 0\le G_{\rm marg}(p)\le\delta^{-3}I .                        \tag{2}
\]
Here \(E_{\rm add}\ge0\) is half the log-determinant ratio of the additive-projection residual covariance to the fully conditioned residual covariance in \(Z\). The other nonnegative terms are Gaussian mutual informations computed from Gram covariances: \(G_{\rm marg}\) uses the two full sets of \(C\)-centred single-complement functions; \(G_{\rm part}\) uses the extra functions after conditioning on the \(Z\) and linear complement coordinates. In particular, \(\mathcal E\ge E_{\rm add}(p)+G_{\rm part}(p)+I\). Section 4 describes the precise quotient-metric interpretation used for \(G_{\rm part}\).

The ranks, number of classes and number of letters are all at most \(1/\delta\). In average-whitened coordinates a conditional covariance \(W_c\) on any flat satisfies \(W_c\preceq I/p(c)\) and \(\sum_c p(c)W_c=I\); thus \(D_p(L)\le r_L/\delta\). It is enough to study gaps near zero.

## 2. Reduction under conditional independence

First suppose \(A\perp B\mid C\), and write \(G=\partial\gamma-\log i\). Whiten the full residual covariance of \(\varepsilon=Z-\mathbb E[Z\mid C,A,B]\) to identity on \(F\), and whiten the respective average conditional covariances of \(A_0=A-\mathbb E[A\mid C]\), \(B_0=B-\mathbb E[B\mid C]\) to identities. Conditional ANOVA splits the \(C\)-centred conditional mean of \(Z\) as \(f_0(C,A)+g_0(C,B)+k(C,A,B)\), with \(k\) of mean zero given either \((C,A)\) or \((C,B)\). Apply a compatible shear to \(Z\), subtracting the globally linear projections of \(f_0,g_0\) on \(A_0,B_0\). The \(C\)-centred sheared variable equals \(f+g+k+\varepsilon\). These four parts are pairwise uncorrelated in average and are uncorrelated with the linear complement variables, by conditional independence, conditional centring, and the shear. This does not assert classwise orthogonality within the mean terms.

Set \(M=\mathbb E ff^{\mathsf T}\), \(N=\mathbb E gg^{\mathsf T}\), \(L=\mathbb E kk^{\mathsf T}\). The four averaged conditional covariance matrices have \(F\)-blocks \(I,I+M+L,I+N+L,I+M+N+L\) for \(F,V,W,J\), complement blocks identity and zero averaged cross blocks. For instance given \(C,B\) the \(g\) term is fixed, the law of \(f\) equals its law given \(C\), and \(k,\varepsilon\) have zero conditional means and zero averaged cross terms against the other retained variables. The pinned index formula converts compatible real-coordinate determinants to intrinsic ones, with precisely the \(\log i\) term. Consequently
\[
       2G=\log\det(I+M+L)+\log\det(I+N+L)-\log\det(I+M+N+L).         \tag{3}
\]

For positive semidefinite \(M,N\) let \(P=M(I+M)^{-1}\), \(Q=N(I+N)^{-1}\). Both are positive contractions with spectra below one. Direct multiplication gives
\[
                     (I+M)(I-PQ)(I+N)=I+M+N.                       \tag{4}
\]
Indeed the product subtracted from \((I+M)(I+N)\) is \(MN\). Thus the two-signal log-determinant gap is \(-\log\det(I-PQ)\ge\operatorname{tr}(PQ)\ge0\). Use \(\det(I-PQ)=\det(I-P^{1/2}QP^{1/2})\) and the scalar inequality on the latter symmetric spectrum. Factor \(I+L\) out of (3), conjugating the two signals by \((I+L)^{-1/2}\); the remaining gap is nonnegative by the same computation. Therefore \(\log\det(I+L)\le2G\), and \(\operatorname{tr}L\le e^{2G}-1=O(G)\) for small \(G\), using \(1+\sum\lambda\le\prod(1+\lambda)\) on the eigenvalues.

Subtract \(k\) from \(Z\) in a proxy retaining the same labels. This is only a covariance calculation; no claim is made that the modified coordinates yield the same geometrical lattice. Let \(D^0\) be its energy and \(G^0\) the real-coordinate gap (3) with \(L=0\). For each term in (3), the change in log determinant on removing \(L\) is between zero and \(\operatorname{tr} L\) because the matrix without \(L\) is at least identity. In particular \(0\le G^0=O(G)\).

Removing \(k\) changes each \(D\) by \(O(\delta^{-3}\sqrt{\operatorname{tr}L})\). To verify this, whiten the proxy average for that flat. Its conditional covariance is bounded above by \(\delta^{-1}I\). The added vector \(k\) is class-centred on all flats except \(F\), where it is class-constant and has no effect. Its average centred square is at most \(\operatorname{tr}L\) after the proxy whitening because the proxy \(F\)-block is at least identity. Its conditional covariance has norm at most \(\operatorname{tr}L/\delta\). Cauchy–Schwarz in arbitrary two unit-vector directions bounds the two conditional covariance cross terms by \(O(\delta^{-1}\sqrt{\operatorname{tr}L})\). The cross terms vanish in the **average**, so the inverse-average metric changes by at most \(\operatorname{tr}L\). For small \(\operatorname{tr}L\), the difference in trace of the square of inverse times covariance is then \(O(r\delta^{-2}\sqrt{\operatorname{tr}L})\) per class, by expanding the product and using rank \(r\le1/\delta\). Averaging proves the assertion. Thus it suffices to bound the proxy.

## 3. The additive covariance estimate

In the proxy omit \(k\) and use the notation
\[
 \epsilon=\|P^{1/2}Q^{1/2}\|_F=\sqrt{\operatorname{tr}PQ},
 \quad A_*=(I+M)^{-1},\quad B_*=(I+N)^{-1},\quad R_*=(I+M+N)^{-1}.
\]
By (4), \(\epsilon^2\le2G^0\). For \(\epsilon\le1/2\), the estimates, all in operator norm, are
\[
 R_*-(I-P-Q)=O(\epsilon),\quad
 (A_*-R_*)M^{1/2}=O(\epsilon),\quad
 M^{1/2}(A_*-R_*)M^{1/2}=O(\epsilon^2),                              \tag{5}
\]
and their counterparts interchanging \(A_*,M\) and \(B_*,N\). For the first, (4) gives \(R_*=B_*(I-PQ)^{-1}A_*\), and \(B_*A_*=I-P-Q+QP\). Since \(\|PQ\|\le\epsilon\), the estimate follows. For the others, the inverse update after adding \(N\) to \(I+M\) gives
\[
 A_*-R_*=A_*Q^{1/2}(I-Q^{1/2}P Q^{1/2})^{-1}Q^{1/2}A_*.
\]
This follows by conjugating \(I+N^{1/2}A_*N^{1/2}\) by \((I+N)^{-1/2}\) in the usual inverse-update expression. The middle inverse is bounded since \(\|Q^{1/2}P Q^{1/2}\|\le\epsilon^2\), and \(\|M^{1/2}A_*Q^{1/2}\|\le\epsilon\) from \(M^{1/2}A_*=A_*^{1/2}P^{1/2}\). No spectral lower bound on \(M,N\) has been used.

Let \(T=\operatorname{Cov}(\varepsilon\mid C,A,B)\), with \(\mathbb ET=I\) and \(\|T\|\le1/\delta\). The unnormalized conditional covariances on the four corners are \(T,\ T_{CB}+S_A(C),\ T_{CA}+S_B(C),\ T_C+S_A(C)+S_B(C)\), respectively, with \(T\) embedded only in \(F\) and subscripts indicating conditional expectation. The signals are the covariances of \((f,A_0)\) and \((g,B_0)\) given \(C\), embedded in the relevant complement and \(F\). These formulas follow from conditional independence and zero conditional mean of \(\varepsilon\). They allow different supports and singular conditional covariances. Factor \(S_A=E_A X_A E_A^{\mathsf T}\), where \(E_A\) is the embedding of \(\operatorname{diag}(M^{1/2},I_{V_0})\), and \(0\preceq X_A\preceq\delta^{-1}I\). This follows because the averaged signal is \(E_AE_A^{\mathsf T}\), and every class matrix is at most \(\delta^{-1}\) times that average. Choose the inverse only on its image, with zero elsewhere. The \(B\)-factor is analogous.

Expand the trace-of-square energy using the inverse-average metric on each corner, \(F\)-block \(I,A_*,B_*,R_*\), identity on the remaining present blocks. A pure signal term is \(\operatorname{tr}[(X_A E_A^{\mathsf T}H E_A)^2]\) for the metric \(H\). Its change between \(V,J\) is \(O(r\delta^{-2}\epsilon^2)\), by the last line of (5); the normalized metric factors are bounded since \(M^{1/2}A_*M^{1/2}=P\) and \(R_*\preceq A_*\). For a mixed noise–\(A\) term first average over \(B\) given \(C\), replacing \(T_{CB}\) by \(T_C\). Its factors are bounded \(T_C,X_A\) and two copies of the cross-metric factor \(H_F M^{1/2}\). These are bounded, since \(A_*M^{1/2}\) is, and change by \(O(\epsilon)\) between \(V,J\) by (5). The energy change is \(O(r\delta^{-2}\epsilon)\). The \(B\)-signals follow the same argument. The extra signal–signal cross term at \(J\) is nonnegative (trace of a product of two positive semidefinite normalized covariances); it enters the square defect with a minus sign.

For the noise terms let \(n_H(X)=\operatorname{tr}(HXHX)\) for real symmetric \(H,X\). In the ANOVA decomposition \(T=T_C+T_A+T_B+T_{AB}\), the terms are orthogonal even after fixed linear transformations on matrix values, by conditioning. The noise defect has contributions
\[
\begin{split}
 &\mathbb E[n_{A_*}(T_C)+n_{B_*}(T_C)-n_I(T_C)-n_{R_*}(T_C)]\\
 &+\mathbb E[n_{B_*}(T_A)-n_I(T_A)]
  +\mathbb E[n_{A_*}(T_B)-n_I(T_B)]-\mathbb E[n_I(T_{AB})].
\end{split}
\]
The last three are nonpositive by contraction. In the first replace \(R_*\) with \(H_0=I-P-Q\) at cost \(O(r\delta^{-2}\epsilon)\), using (5) and \(\|H_0\|\le1\). This does not require \(H_0\) to be positive semidefinite. The exact expansion is
\[
 n_I(X)-n_{A_*}(X)-n_{B_*}(X)+n_{H_0}(X)
       =2\operatorname{tr}(PXQX)=2\|P^{1/2}XQ^{1/2}\|_F^2\ge0 .
\]
Thus \(\partial D^0\le O(\delta^{-3}\epsilon)\). Combined with Section 2, this proves
\[
          (\partial D)_+\le O(\delta^{-3}\sqrt G)
                     \qquad (A\perp B\mid C).                      \tag{6}
\]
For \(G\) outside a small fixed numerical neighbourhood of zero use the trivial energy bound. If \(F=0\) all noise and overlapping signals are absent and the independent-square defect is zero by block direct sum.

## 4. General rectangular laws without a condition-number bound

Productize the \((C,A,B)\) marginal, retaining \(p(C)\), the two conditional marginals and \(p(Z\mid C,A,B)\); call the resulting law \(q\). Rectangularity gives exactly the same support with positive masses. The divergence \(D_{\rm KL}(p\Vert q)=I\). By Pinsker and \(p(x)\ge\delta\), the pointwise relative change is at most \(\xi=\delta^{-1}\sqrt{2I}\). Restrict to \(\mathcal E\le c\delta^2\) for a small numerical \(c\), so \(q\ge p/2\).

First, on each flat \(D\) changes by at most \(O(\delta^{-3}\xi)\). For any class, scalar direction \(u\), and either law, the weighted conditional variance is the infimum over \(t\) of the weighted sum of \((u^{\mathsf T}x-t)^2\) on that class. Consequently the weighted conditional covariance matrices, and their sum, change relatively in Loewner order by at most \(1\pm\xi\). Whiten the \(p\)-sum to identity, so every individual weighted matrix is at most identity; both their perturbations and the inverse-sum perturbation are \(O(\xi)\). In the energy formula with weighted class matrices, the summands have denominators \(p(c)\) or \(q(c)\). Each difference is at most \(O(r\xi/p(c))\). Rank and number of classes are at most \(1/\delta\), proving the bound.

For the additive projection term, the full conditional mean of \(Z\) is unchanged by productization, and its full residual covariance \(S_F\) is relatively Loewner-close. The covariance \(L_{\rm add}\) of projecting that conditional mean off the sum of the two additive-function spaces is also relatively Loewner-close, by taking a least-squares infimum over the same functions. The full residual has zero conditional mean and adds orthogonally to this additive residual. Thus
\[
 E_{\rm add}=\tfrac12\log\det(I+S_F^{-1/2}L_{\rm add}S_F^{-1/2}).
\]
The generalized eigenvalues for \(q\) are at most \((1+\xi)/(1-\xi)\) times those for \(p\) by the min-max characterization of generalized Rayleigh quotients. Since \(\log(1+cu)\le c\log(1+u)\) for \(c\ge1,u\ge0\), \(E_{\rm add}(q)\le O(E_{\rm add}(p))\).

For the Gaussian partial term, use the fixed real space of functions on the support, quotienting by the sum of the \(C\)-functions and the spans of the coordinate functions of \(Z,A,B\). In this quotient consider the images \(\mathcal U_A,\mathcal U_B\) of functions of \((C,A)\) and \((C,B)\), respectively. The scalar product for each law is its quotient inner product. Projecting first off the \(C\)-functions and then off the centred coordinate functions gives exactly the residual function Gram matrix of the Gaussian partial term in (2). In particular \(G_{\rm part}=-\frac12\sum_j\log(1-\rho_j^2)\), where \(\rho_j\) are canonical correlations of the two quotient subspaces. To see nonsingularity, a relation between their elements would give the difference of an \(A\)-function and a \(B\)-function equal to a coordinate linear combination modulo \(C\)-functions. A nonzero \(Z\) coefficient is excluded by nonsingularity of the fully conditioned \(F\) covariance \(S_F\). After subtracting the respective \(A,B\) linear terms, the rectangular support makes the common function constant within each \(C\); hence the common quotient vector is zero. For an empty quotient subspace the sum is zero. In orthonormal bases for the two subspaces, block elimination in the joint Gram matrix with identity diagonal blocks gives the claimed sum by its cross singular values.

Quotient squared norms are relatively within \(1\pm\xi\) by minimizing over the same representatives. Their inner products therefore differ by a self-adjoint bilinear form of operator norm at most \(\xi\) in the \(p\)-metric. This bounds \(\rho_{\max,q}\le(\rho_{\max,p}+\xi)/(1-\xi)\). Now \(\rho_{\max,p}^2\le2G_{\rm part}(p)\), so the small domain ensures \(\rho_{\max,q}\le1/2\), and the log determinant formula gives \(G_{\rm part}(q)\le O(\delta^{-1}[G_{\rm part}(p)+\xi^2])\) by the bound on number of correlations. Together with (2),
\[
       G_q=\partial\gamma_q-\log i
           =E_{\rm add}(q)+G_{\rm part}(q)\le O(\delta^{-3}\mathcal E),
\]
since \(I_q=0\) and the index is unchanged. Apply (6) with minimum mass at least \(\delta/2\), then add the energy perturbation; the two costs are \(O(\delta^{-9/2}\sqrt{\mathcal E})\) and \(O(\delta^{-4}\sqrt{\mathcal E})\). Outside the small domain use \((\partial D_p)_+\le2\delta^{-2}\), which is \(O(\delta^{-3}\sqrt{\mathcal E})\) there. This proves (1) with the claimed conservative constant. It uses rectangularity and a positive atom bound, not a lower bound on any covariance eigenvalue in the original coordinates.

## 5. Corrected score and a sharp fixed alphabet

For \(\beta\ge c_\delta=1+\delta^{-3}\) and any real \(\lambda\), let \(\mathcal F_\beta(L)=\beta[\lambda r_L+\gamma_p(L)-\beta h_p(L)]-D_p(L)/4\). Rank has zero square defect and \(\partial(\gamma_p-\beta h_p)=\log i+\mathcal E+(\beta-c_\delta)I\). Completing a square using (1) gives
\[
 \partial\mathcal F_\beta\ge
          \beta[\log i+(\beta-c_\delta)I]-K_\delta^2/(64\beta).      \tag{7}
\]
In particular this holds for the normalized third-order scores on a limiting full-support Shannon-critical lattice, whose alphabet squares have rectangular support and real intersections. It is independent of how rapidly varying full-support laws tend to the limiting type. Two flats with excesses \(u,v\) above the minimum then have meet and join each within \(u+v+O_\delta(1/\beta)\) of it, by writing the defect and lower-bounding the other flat by the minimum. This does not assert a polynomial-time method to find minimizers or an error estimate for the probabilistic fibre on this smaller scale.

For a sharp example **on the limiting critical lattice**, let \(C\) be a fair sign, with \(A,B\) independently uniform on \(\{-1,0,1\}\) and independent of \(C\). Let \(f(\pm1)=1,f(0)=-2\), set \(x=30,y=36\), and put \(\ell=13,\ g=1+x^2+y^2=\ell^3\), \(v=2/3\). For \(|\theta|<1/200\), prescribe \(w\in\{-1,0,1\}^3\) conditional on \((C,A,B)\) by the density
\[
      1+\theta f(B)(w_1-Cx w_3)/v
\]
relative to the uniform distribution. This is normalized by odd symmetry and is strictly positive with a uniform lower bound. Define
\[
     \eta=(w_1,w_2,w_3+C(xw_1+yw_2)),\qquad
     Z=2f(A)e_1+2f(B)e_2+\eta .
\]
Take the integer letter \((Z,A,B,C)\), observing \(C\) as the coarse class. Work within \(U=J\), the five directions \(Z,A,B\), and let \(F\) be the three \(Z\)-directions, \(V=F+\mathbb R e_A\), \(W=F+\mathbb R e_B\). The shear in \(\eta\) is unimodular, and differences from a fine class generate the whole \(\mathbb Z^3\) in \(F\). Therefore \(\Lambda_F=\mathbb Z^3\); the other three lattices are likewise full in their respective coordinate spaces by adding unit changes of \(A,B\) modulo the \(Z\)-lattice. In particular \(i=1\), and \(I=0\) for all \(\theta\).

At \(\theta=0\), all four specified flats maximize \(h_{p_0}(L)/r_L=\log3\) among positive-rank difference flats in \(U\). Indeed, any \(r\)-dimensional affine slice inside a fixed \(C\)-class has at most \(3^r\) letters: if its projection to \(A,B\) has rank \(s\), it has at most \(3^s\) possible projected labels by selecting independent coordinate axes. Each fixed-label \(Z\)-slice has dimension \(r-s\), and carries at most \(3^{r-s}\) letters because the \(Z\)-support is an invertible affine image of the ternary cube. The latter count follows by applying the inverse affine map and again selecting independent coordinate axes. The four named flats attain the entropy bound by uniformity of the \(3^{r_L}\) letters in each of their classes. Thus they are genuine leading-critical flats for the limiting law; we make no claim that all four remain such for nonzero \(\theta\).

The conditional mean \(\mathbb E\eta=\theta f(B)e_1\) follows by multiplying the linear density perturbation into the vector \(w\), whose unperturbed covariance is \(vI\), and applying the shear. The conditional raw second moment of \(\eta\) is unperturbed, because its quadratic entries are even and the density perturbation is odd. Thus the fully conditioned \(Z\) noise covariance is
\[
 \operatorname{diag}(v-\theta^2 f(B)^2,v,gv)
        +Cv[(xe_1+ye_2)e_3^{\mathsf T}+e_3(xe_1+ye_2)^{\mathsf T}].
\]
Its average is \(\Omega_\theta=\operatorname{diag}(v-2\theta^2,v,gv)\). The conditional mean of \(Z\) is the additive sum \(2f(A)e_1+f(B)(\theta e_1+2e_2)\), uncorrelated with the linear \(A,B\) variables. At \(\theta=0\) the intrinsic determinant itself is also tied per rank on the four flats. The determinant on \(F\) is \(g v^3=(\ell v)^3\); adding either signal and its complement multiplies the determinant by \((1+8/v)v=\ell v\). Adding both multiplies by \((\ell v)^2\), since at zero they occupy distinct coordinate directions. Thus \(\gamma_{p_0}(L)=r_L\log(\ell v)/2\) at all four flats.

Whiten the noise by \(\Omega_\theta\) and write \(s_\theta=(v-2\theta^2)^{-1/2}\). The \(F\)-signal matrices from (4) are \(M=8s_\theta^2 e_1e_1^{\mathsf T}\) and \(N=2u_\theta u_\theta^{\mathsf T}\) with \(u_\theta=\theta s_\theta e_1+(2/\sqrt v)e_2\). Then \(P=(12/13+O(\theta^2))e_1e_1^{\mathsf T}\) and \(Q=(2/13+O(\theta^2))u_\theta u_\theta^{\mathsf T}\). Both have rank one, \(\operatorname{tr}PQ=(36/169)\theta^2+O(\theta^4)\), and hence
\[
                  \mathcal E=-\tfrac12\log(1-\operatorname{tr}PQ)
                         =(18/169)\theta^2+O(\theta^4).             \tag{8}
\]

To compute the energy to first order, ignore the \(O(\theta^2)\) difference of each noise diagonal from its average; this does not change the averages and costs \(O(\theta^2)\) in energy. Each corner's class covariance then equals its average plus the signed fluctuation \(C[z_\theta e_3^{\mathsf T}+e_3z_\theta^{\mathsf T}]\), because the signals' covariances are independent of \(C\). Here
\[
                  z_\theta=\frac{v}{\sqrt{gv}}
                             (x s_\theta e_1+(y/\sqrt v)e_2).
\]
Its components on \(e_1,e_2\) at zero are \(x/\sqrt g,y/\sqrt g\). The term linear in the fair sign cancels. Since each inverse-average \(F\)-block \(H_F\) fixes \(e_3\), the fluctuation's squared normalized norm is \(2z_\theta^{\mathsf T}H_F z_\theta\). Expanding the inverse identity (4) gives \(R_*=I-P-Q+PQ+QP+O(\theta^2)\): \(PQ=O(|\theta|)\) and the terms \(PQP,QPQ\) are \(O(\theta^2)\) from the two rank-one directions. The \(12\) entry of \(PQ+QP\) is \((72/169)\theta+O(\theta^2)\) and its diagonal is \(O(\theta^2)\). It follows that
\[
 \partial D=2z_\theta^{\mathsf T}(A_*+B_*-I-R_*)z_\theta+O(\theta^2)
                       =-\frac{288xy}{169g}\theta+O(\theta^2).        \tag{9}
\]
For negative \(\theta\to0\), (8)–(9) give the sharp square-root order with one fixed integer support.

Moreover, put \(\theta=-2xy/(g\beta)\). Then on the same limiting critical square
\[
            \partial\mathcal F_\beta
                   =-\frac{72}{169}\left(\frac{xy}{g}\right)^2
                        \frac1\beta+O(\beta^{-2}).
\]
Thus the order \(1/\beta\) in (7) is sharp even there, and exact submodularity for varying types cannot be substituted. If desired these laws are actual empirical coupon-scale types: take integer \(\beta\to\infty\), choose \(n\) divisible by \(486g\beta\) satisfying
\[
 \log\log n=2\beta\log3-\log(2\pi{\rm e}\ell v\beta)+o(1/\beta),
\]
and set \(\tau=\beta\log n/n\). Such multiples exist since adjacent ones change \(\log\log n\) by \(o(1/\beta)\) at this size; the probabilities at the displayed rational \(\theta\) have denominators dividing \(486g\beta\). Then \(m_0=n/\beta\), \(R=\beta\log n\), the leading critical constant is \(2\log3\), and the second-order offsets on the four named flats tend to zero: their entropy changes from the uniform law by \(O(\theta^2)\) (the \(A,B\) marginals are preserved), while \(\gamma_{p_\theta}(L)-\gamma_{p_0}(L)=O(\theta^2)\) by the same averaged block determinants. This does not say all four flats are minimizers of the corrected score, nor give a probabilistic error estimate at order \(1/\beta\).
