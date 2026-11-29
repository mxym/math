# Matching leading widths for exact fractional-grid Gaussian comparison

Let \(m\ge2\) be fixed. At each center \(\theta\in m^{-1}\mathbb Z\), the given input law is \(g_t(x-\theta)\,dx\), where \(g_t(x)=t^{-1}e^{-\pi x^2/t^2}\). The target law on the fixed lattice \(\mathbb Z\) has mass proportional to \(e^{-\pi(j-\theta)^2/s^2}\). We require one Markov kernel mapping these specified input laws to their corresponding output laws, not a procedure for estimating which center was used.

Put \(R=\lfloor m/2\rfloor\) and
\[
 r_m=
   \begin{cases}
       R+1,&m=2R,\\[2mm]
       (R+1)^2/(R+3/4),&m=2R+1 .
   \end{cases}
\]
The [fractional-grid obstruction](https://github.com/mxym/math/blob/f2daf9f0d6d2007113ee3ea53148e0c0d991b13c/research/euclidean-tensor-geometry/theoretical-cryptography/fractional-grid-exact-gaussian-obstruction.md) gives a lower bound of this leading order on every fixed lattice; in the odd case it gives a positive lower additive offset. The previous upper result did not cover these grids.

**Theorem.** On the line there is a finite \(C_m>0\) such that for all sufficiently large \(t\), a kernel exists at every \(s^2\ge r_m t^2+C_m\). Thus the infimum feasible squared width is \(r_m t^2+O_m(1)\), with the sharp leading ratio as above. On a fixed rectangular lattice with coordinate steps \(h_i>0\), for the input center grid \(m^{-1}\Lambda\) and output lattice \(\Lambda\), the leading ratio is the same and the sufficient additive allowance is \(C_m\max_i h_i^2\). There is no assertion here of an optimal additive constant, efficiency, or matching sufficiency on general skew lattices.

The decisive fact is that the sample normalization makes **one lattice Fourier equation in each residue class redundant**. We correct only the higher representatives. For even \(m\) these can all be treated by Gaussian-null companions; in the odd case a single seam column needs an explicit Schur complement.

## 1. Sample constraints and the redundant equations

Write
\[
   P_s(y)=\sum_{j\in\mathbb Z}g_s(j-y)
           =\sum_{r\in\mathbb Z} e^{-\pi s^2r^2}e^{2\pi i r y},\qquad
   h_s(y)=P_s(y)^{-1}.
\]
The target mass at \(j\) is \(g_s(j-\theta)h_s(\theta)\). Let
\[
      D=s^2-t^2,\qquad A=s^2/D,\qquad
      \omega=t^2/A,\qquad M=mA,\qquad a=M/2 .
\]
All constructions use \(D>0\). We seek a bounded nonnegative even real function \(H\), and set \(p=g_{\sqrt D}H\). Completing squares, the constraints
\[
          (g_{\sqrt\omega}*H)(y/A)=h_s(y)\qquad(y\in m^{-1}\mathbb Z) \tag{1}
\]
ensure \((g_t*p)(y)=g_s(y)h_s(y)\) on that grid. If also \(\widehat p(j)=0\) for all nonzero integers and \(\widehat p(0)=1\), the continuous periodization \(\sum_j p(j-x)\) is identically one. Then \(p(j-x)\) are the Markov probabilities, giving the required laws at all centers (use evenness and period one of \(h_s\)).

For **any** bounded \(H\) satisfying (1), its \(p\) obeys
\[
      \sum_{j\equiv r\ ({\rm mod}\ m)}
                       e^{-\pi t^2j^2}\widehat p(j)
                  ={\bf1}_{r\equiv0\ ({\rm mod}\ m)}.                 \tag{2}
\]
To see this, periodize \(g_t*p\). At \(y\in m^{-1}\mathbb Z\) the sum over integer shifts is \(P_s(y)h_s(y)=1\). The periodization has Fourier coefficients \(e^{-\pi t^2j^2}\widehat p(j)\), with an absolutely convergent Fourier series. The normalized discrete Fourier coefficients at the \(m\) sample points give (2). These calculations are justified by bounded \(H\) and the resulting Gaussian tail of \(p\) and \(g_t*p\), even if \(p\) has not yet been made nonnegative. Consequently it suffices to cancel \(\widehat p(j)\) only for integers \(j\ge R+1\), and to keep \(p\) even. All nonzero negative high rows then vanish as well. Each residue class has one remaining representative in \([-R,R]\), except the even-grid class \(\{-R,R\}\), whose terms are equal by evenness. Equation (2) gives all missing equations including normalization at zero.

Let \(d_r\) denote the finite-grid Fourier coefficient of \(h_s\) on \(m^{-1}\mathbb Z/\mathbb Z\). It is real and even in the residue. For \(|r|\le R\),
\[
 |d_r|\le C_m e^{-\pi s^2|r|},\qquad d_0=1+O(e^{-\pi s^2}).             \tag{3}
\]
Indeed expand \(1/P_s\) by the geometric series in \(P_s-1\). For a nonzero Fourier tuple \((k_1,\ldots,k_j)\) contributing to residue \(r\), \(\sum k_i^2\ge|\sum k_i|\ge |r|\). Factoring out this exponential leaves an absolute sum uniformly bounded by evaluating the remaining convergent series at a fixed sufficiently large \(s\). The constant term estimate also follows from the uniform bound on \(P_s-1\).

Let \(e_r=1/2\) for \(r=\pm R\) in the even case and \(e_r=1\) otherwise. As a preliminary solution of (1), use
\[
 H_0(x)=\sum_{r=-R}^{R} e_r d_r e^{\pi\omega A^2r^2}e^{2\pi i Arx}.
                                                                    \tag{4}
\]
The duplicated boundary character in the even case is split equally. Gaussian convolution introduces precisely the inverse damping, so (1) holds. The \(r\ne0\) amplitude is bounded by \(C_m e^{-\pi A |r|(s^2-(|r|+1)t^2)}\). For its weighted Fourier samples \(b_i=\widehat{g_{\sqrt D}H_0}(i)\), also note
\[
           b_i=e^{\pi t^2 i^2}\sum_{r=-R}^R
                           e_r d_r e^{-\pi s^2(r-i)^2}.              \tag{5}
\]
This is completing the square in the Fourier expression for (4). We will modify (4) by an even Gaussian-null function, meaning that its \(g_{\sqrt\omega}\) convolution vanishes on \(M^{-1}\mathbb Z\), the sampled arguments in (1). For any \(\gamma-\beta\in M\mathbb Z\) with \(|\gamma|\ge|\beta|\), the bounded function
\[
   U_{\gamma,\beta}(x)=2\bigl(\cos(2\pi\gamma x)
            -e^{-\pi\omega(\gamma^2-\beta^2)}\cos(2\pi\beta x)\bigr)    \tag{6}
\]
is Gaussian-null and has sup norm at most four. This follows by the Gaussian Fourier multiplier and identical phases at the sample points.

## 2. Even grids

Work at \(s^2=(R+1)t^2+\Delta\) for a fixed sufficiently large \(\Delta>0\), and let \(k=R+1\). Then \(a=k-\Delta/D\) exactly. For every corrected row \(j\ge k\), choose \(\beta_j\equiv j\bmod M\) in the nearest interval \([-a,a]\) and column \(U_j=U_{j,\beta_j}\). The matrix of outputs \(W_{ij}=\widehat{g_{\sqrt D}U_j}(i)\), \(i,j\ge k\), is close to the identity in column-sum norm. The primary part has entries
\[
               e^{-\pi D(i-j)^2}+e^{-\pi D(i+j)^2},
\]
so its difference from the identity is \(O(e^{-\pi D})\) in that norm. The companion part in column \(j\) has column sum in absolute values at most a constant times \(e^{-\pi\omega(j^2-\beta_j^2)}\), because the sums of unit-spaced Gaussian evaluations are uniformly bounded for \(D\ge1\). Here
\[
     \omega(j^2-\beta_j^2)\ \ge\ \omega(k^2-a^2)\ \longrightarrow\ 2\Delta
\]
in the lower expression as \(t\to\infty\). Thus for a fixed sufficiently large \(\Delta\), \(W\) is invertible on \(\ell^1\) with uniformly bounded inverse.

By (3)–(4), \(H_0=1+O_m(e^{-c_m\Delta})+o(1)\) uniformly, with positive constants independent of the chosen fixed \(\Delta\). Indeed the \(r=\pm R\) amplitudes have exponent \(\pi A R\Delta\); all smaller nonconstant modes decay exponentially in \(t^2\). Their Gaussian transforms have uniformly bounded sums over lattice rows, and the transform of the constant \(d_0\) decays on the corrected rows. Thus \(\sum_{j\ge k}|b_j|\le O_m(e^{-c_m\Delta})+o(1)\). Solve \(Wz=-b\) on these rows and replace \(H_0\) by \(H_0+\sum_j z_j U_j\). The series converges absolutely and uniformly, is even, real and Gaussian-null as a perturbation, and has sup norm bounded by \(4\|z\|_1\). Choosing \(\Delta\) large enough makes the result positive for all large \(t\). All required Fourier equations now hold by (2).

## 3. Odd grids

Let \(k=R+1\), so \(m=2k-1\), and write \(r_*=r_m=k^2/(k-1/4)\). Work at \(s^2=r_*t^2+\Delta\) with fixed positive \(\Delta\). Then \(A\to A_*=k^2/(k-1/2)^2\) and
\[
       a\to a_*=\frac{k^2}{k-1/2}=k+b_*,
       \qquad b_*=\frac{k}{2k-1}\in(0,2/3].
\]
Only the corrected row \(k\) lies inside the seam \(a\) for all sufficiently large \(t\). For regular rows \(j\ge k+1\) use the same columns \(U_{j,\beta_j}\) with \(\beta_j\) nearest in \([-a,a]\). The regular block \(W_{\rm reg}\) of their coefficients is \(I+o(1)\) in column-sum norm; unlike in the even case their nearest possible squared-frequency gap \(j^2-a^2\) is bounded below by a positive constant here.

To correct the exceptional row, put \(b=a-k>0\), \(\gamma=a+1/D,\ \beta=-a+1/D\), and use \(U_*=U_{\gamma,\beta}\). At the row \(k\), its Fourier coefficient has the asymptotic
\[
 W_{**}=e^{-\pi D b^2-\pi/D}
                e^{-2\pi b}(1-e^{-2\pi})+o(e^{-\pi D b^2}).            \tag{7}
\]
Indeed the positive primary near \(a+1/D\) and positive reflected companion near \(a-1/D\) are the only asymptotically relevant terms. The first has multiplier \(e^{-2\pi b}\) after the common exponent, the second \(e^{-2\pi(\omega M/D-b)}\). Since \(\omega M/D=m(A-1)=2b+1\), their difference gives (7); the two negative terms have a fixed positive squared-distance gap. Into the regular rows, the special column has bounded \(\ell^1\) norm, by uniform summability of the Gaussian samples.

The block from regular columns to the exceptional row has operator norm \(\ell^1\to\mathbb R\) of order \(O(e^{-\pi D(b^2+\delta_m)})\) for some fixed \(\delta_m>0\). The primary contributions are \(O(e^{-\pi D})\). The companions are bounded by a constant times \(e^{-\pi\omega((k+1)^2-a^2)}\), and this exponent has the required margin: at the limits \(\omega/D\to (k-1/4)/k^2\), \(a_*=k+b_*\), we have
\[
 \frac{k-1/4}{k^2}\bigl((k+1)^2-a_*^2\bigr)
    =\frac{k-1/4}{k^2}(1-b_*)(2k+1+b_*)
    \ \ge\frac{7}{12}\ >\frac49\ \ge b_*^2.
\]
Here \(k\ge2,\ b_*\le2/3\). Continuity for large \(t\) supplies the gap. Hence the Schur complement of the regular block at row \(k\) is still a positive constant times \(e^{-\pi D b^2}(1+o(1))\): the regular inverse is bounded and the coupling back from its columns is exponentially smaller than (7).

It remains to bound the right side. Formula (5) at \(i=k\) and (3) give
\[
                |b_k|\le C_m e^{-\pi E},\qquad E=s^2 k-t^2 k^2,
\]
since \(\min_{|r|\le R} (|r|+(k-r)^2)=k\) (the minimizer is \(r=R=k-1\)). The exact gap is
\[
         E-D b^2=s^2\bigl(k^2-(m/2)^2 A\bigr)
                    =s^2(m/2)^2(A_*-A).
\]
For \(u=s^2/t^2=r_*+\Delta/t^2\),
\(A_*-A=(u-r_*)/((r_*-1)(u-1))\).
Thus the gap is at least a positive \(m\)-dependent constant times \(\Delta\) for all large \(t\). Also \(H_0=1+o(1)\) uniformly and the regular portion of \((b_i)\) is \(o(1)\) in \(\ell^1\), from (3)–(4) and \(r_*>R+1\). Solving first for the special coefficient via the Schur complement gives size at most \(C_m' e^{-c_m'\Delta}+o(1)\); the regular coefficients have \(\ell^1\) norm bounded by a constant times this size plus \(o(1)\). The constants multiplying these bounds can be chosen depending only on \(m\), for each fixed \(\Delta\) at sufficiently large \(t\). With sufficiently large \(\Delta\), the corrections to \(H_0\) by these columns are uniformly small, so \(H>0\). All corrected rows vanish and (2) gives the rest. This proves the claimed sufficiency on the line at a single fixed positive additive allowance.

## 4. All larger widths and rectangular lattices

Fix one successful allowance \(C_m=\Delta\) for each \(m\). For \(s^2\ge r_m t^2+C_m\), first add independent continuous Gaussian noise to change the input squared width to \(\widetilde t^2=(s^2-C_m)/r_m\ge t^2\). This preserves its center at every parameter, and the equality-width comparison just proved applies. Together with the prior obstruction this proves the leading width result and bounded additive gap.

For orthogonal coordinate steps \(h_i\), scale axis \(i\) by \(h_i^{-1}\); its squared widths are \(s^2/h_i^2,t^2/h_i^2\). Independent products of the coordinate kernels suffice because both families, including their target normalizations, factorize under these coordinates. Necessity of the leading ratio follows already by restricting centers to one axis and marginalizing the output there: the other input coordinates act only as independent auxiliary randomness. The lower additive bounds likewise rescale along each axis.

## Scope and replay

The necessary ratios are those of [the prior fractional-grid obstruction](fractional-grid-exact-gaussian-obstruction.md), including its different odd/even mechanisms for normalized target laws. This note contributes matching positive constructions for the line and rectangular lattices, with bounded (not optimized) additive allowance. The proof aims at exact statistical comparison of the stipulated Gaussian families only. This is not a comparison for arbitrary rounding maps, a claim about algorithmic complexity or an application to a real scheme.

Run `python3 verify_fractional_grid_gaussian_upper.py` for exact checks of the exponent identities, plus finite normalization and seam-coefficient checks. The finite calculations do not replace the \(\ell^1\) inversion and positivity proof.
