# Fractional center grids strengthen exact Gaussian conversion obstructions

Fix a Euclidean lattice \(\Lambda\), and require a single Markov kernel to convert one observation of \(\theta+g_t\) to the **normalized** discrete Gaussian on \(\Lambda\) centered at \(\theta\), for every \(\theta\in\Lambda/m\). Here \(\Lambda/m=m^{-1}\Lambda\), \(m\) is a positive integer, and the output lattice does not move with the center. For \(m=1\) the normalization is constant in the allowed centers. For \(m>1\), its dependence on the center changes the necessary width by an order-one factor; simply applying an alias argument to a finer mesh while treating the normalization as constant does not give the correct obstruction.

Use \(g_t(x)=t^{-d}\exp(-\pi\|x\|^2/t^2)\) and let \(\lambda=\lambda_1(\Lambda^*)\). The following concern fixed \(m,\Lambda\) and any sequence of feasible kernels as \(t\to\infty\).

* **Even grids:** if \(m=2R\ge2\), then \(\liminf (s^2-(R+1)t^2)\ge0\).
* **Odd grids:** if \(m=2R+1\ge3\), put
  \[
   A_*=\frac{(R+1)^2}{(R+1/2)^2},\qquad
   r_*=\frac{A_*}{A_*-1}=\frac{(R+1)^2}{R+3/4}.
  \]
  There is an explicit positive offset:
  \[
   \liminf(s^2-r_*t^2)\ \ge\
   \frac{\log(1/L_R)}{\pi\lambda^2 (R+1)^2(A_*-1)}>0 ,
   \quad
   L_R=\frac1{2\pi}\int_{\mathbb R}
          \frac{du}{\sqrt{(b_*^2+u^2)(c_*^2+u^2)}} ,
   \quad c_*=\frac{R+1}{2R+1},\ b_*=1+c_* .
  \tag{1}
  \]
  In particular for thirds the necessary leading ratio is \(16/7\), and the exact line is eventually infeasible. This is stronger than the lower bound \(R+1\) obtained directly from the sampled normalization.
* **Dense center sets:** for any dense set of centers in \(\mathbb R^d\), no such kernel exists for any pair of positive finite widths \(t,s\), even without an equivariance requirement.

These are necessary conditions, not sufficiency at the finite-grid thresholds. The integer-center case is addressed in the [four-thirds endpoint theorem](exact-gaussian-four-thirds-endpoint.md). The model concerns exact abstract comparison of experiments, not given-center sampling, recovery algorithms, or a cryptographic scheme.

## 1. The normalization and its Fourier coefficients

Put \(\Gamma=\Lambda^*\) and \(V=\det\Lambda\). Define
\[
 P_s(y)=V\sum_{u\in\Lambda}g_s(u-y)
          =\sum_{\gamma\in\Gamma}e^{-\pi s^2\|\gamma\|^2}e^{2\pi i\gamma\cdot y},
 \qquad h_s(y)=1/P_s(y)
\tag{2}
\]
on the real space. Poisson summation gives the equality, and \(P_s\) is positive on the real space. The desired probability at \(u\in\Lambda\) is \(Vg_s(u-\theta)h_s(\theta)\).

Translation averaging over \(\Lambda\), exactly as for integer centers, yields a nonnegative density \(p\) with periodization \(1/V\) and \(\widehat p(\gamma)=0\) at nonzero \(\gamma\in\Gamma\), such that
\[
                     (g_t*p)(y)=g_s(y)h_s(y)
                                      \qquad (y\in\Lambda/m).
\tag{3}
\]
Indeed equivariance makes the kernel equal to \(Vp(u-x)\) at \(u\), and \(h_s\) is even and \(\Lambda\)-periodic. The entire equivariance reduction is valid because translating by \(\Lambda\) preserves the allowed center set and the requested laws. Restricting to integer centers invokes the previous leading \(4/3-O_\Lambda(t^{-2})\) necessary ratio, so \(D=s^2-t^2>0\) for large \(t\). Let
\[
 A=s^2/D>1,\qquad \omega=(1-1/A)D,\qquad H=p/g_{\sqrt D}\ge0.
\]
Completion of squares in (3) gives
\[
                 \int H(x)g_{\sqrt\omega}(x-y/A)\,dx=h_s(y)
                                              \qquad (y\in\Lambda/m).
\tag{4}
\]
In particular the tested masses on the sample grid tend uniformly to 1 as \(t\to\infty\).

For \(\bar r\in \Gamma/m\Gamma\), let \(d_{\bar r}\) be the Fourier coefficient of \(h_s\) sampled on the finite group \((\Lambda/m)/\Lambda\); it is defined with the usual uniformly normalized averaging. Write \(\varepsilon=e^{-\pi s^2\lambda^2}\) and
\(\mu(\bar r)=\min_{\gamma\equiv r\bmod m\Gamma}\|\gamma\|/\lambda\). Then
\[
 |d_{\bar r}|\le C_{\Lambda,m}\varepsilon^{\mu(\bar r)},\qquad
 d_{\overline{Rv}}=(-1)^R\kappa_m\varepsilon^R+
                       O_{\Lambda,m}(\varepsilon^{R+\delta}),
\tag{5}
\]
where \(v\) is a fixed shortest dual vector, \(R=\lfloor m/2\rfloor\ge1\), \(\kappa_m=2\) for even \(m\) and 1 for odd \(m\), and \(\delta>0\).

Here is a direct proof. Since \(P_s-1\) has absolutely summable Fourier coefficients with small sum, expand \(h_s=\sum_{j\ge0}(-1)^j(P_s-1)^j\) on the finite group. Any term with nonzero frequencies \(w_1,\ldots,w_j\) has exponent \(\sum_i\|w_i\|^2/\lambda^2\), at least \(\sum_i\|w_i\|/\lambda\), hence at least \(\mu(\bar r)\) if their sum belongs to \(\bar r\). The absolute sum after factoring out that power is bounded by evaluating the remaining coefficient series at a fixed sufficiently small positive \(\varepsilon_0\). For \(\bar r=\overline{Rv}\), the shortest representative is \(Rv\), with the additional equally short \(-Rv\) exactly when \(m\) is even. For if \(w\ne0\), \(\|Rv+mw\|\ge m\|w\|-R\lambda\ge(m-R)\lambda\); equality at \(R\lambda\) requires \(m=2R\) and \(w=-v\). Equality in all the exponent inequalities now forces the sum of exactly \(R\) copies of \(v\) or of \(-v\), respectively. All other terms have a positive exponent gap since only finitely many terms have bounded exponent. This proves (5). The same finite-group normalization yields the exact convolution identity
\[
 \sum_{\gamma\in\Gamma}d_{\bar\gamma}
       e^{-\pi s^2\|\gamma-k\|^2}
           ={\bf1}_{\bar k=0}\qquad(k\in\Gamma).
\tag{6}
\]
It is the Fourier coefficient of the identity \(P_s h_s=1\) on \((\Lambda/m)/\Lambda\).

## 2. A necessary ratio from the normalized samples alone

We first ignore the periodization of \(p\) and use only the positivity of \(H\) and its sample constraints (4). Average the measure \(H(x)\,dx\) over large boxes of shifts by \(\Lambda/A\). Its masses on translated cubes of side \(\sqrt\omega\) are uniformly bounded by a constant times their volume: use the Gaussian at a nearest sample point in (4), where \(h_s\) is bounded. Thus one can take a vague subsequential limit that is positive and \(\Lambda/A\)-periodic, and still has (4). The sample tests pass to the limit by their Gaussian tails and the uniform local mass bound. The averaging preserves the right-hand sides because the shifts before scaling belong to \(\Lambda\), a period of \(h_s\).

Let \(c_\gamma\) be the Fourier coefficients of this periodic positive measure relative to volume, with frequencies \(A\gamma\). Then \(|c_\gamma|\le c_0\). Gaussian smoothing has absolutely convergent Fourier series, so (4) gives
\[
             d_{\bar r}=\sum_{\gamma\equiv r\bmod m\Gamma}
                        c_\gamma e^{-\pi\omega A^2\|\gamma\|^2}.
\tag{7}
\]
Here \(c_0=1+o(1)\), since \(d_0=1+o(1)\) and the sum of the nonzero aliases in its class is \(o(c_0)\). For this observation, \(\omega A^2=At^2\ge t^2\), so all fixed nonzero Gaussian frequency weights vanish. By the shortest-representative calculation for \(Rv\), the absolute right side of (7) at \(\bar r=\overline{Rv}\) is at most
\((1+o(1))\kappa_m e^{-\pi\omega A^2R^2\lambda^2}\). Compare to (5); the multiplicity factors cancel, giving
\[
           s^2R-\omega A^2R^2\ge -o(1).
\]
The left side is \(AR(s^2-(R+1)t^2)\), proving the even-grid conclusion. For odd grids it already bounds \(A\le1+1/R+o(1)\) and will serve as localization. This use of (7) alone would not give the sharper odd-grid result.

## 3. The odd grid: the first omitted image of the normalization

Assume \(m=2R+1\ge3\). We need only study \(A\) in a fixed small neighborhood below \(A_*\), up to the coarse upper endpoint \(1+1/R+o(1)\). Outside this range on the lower side the desired necessary width bound already holds with a fixed ratio margin. Throughout this range \(D\to\infty\) and \(m(A-1)>1\) uniformly, since \(m(A_*-1)=2(R+3/4)/(R+1/2)>2\). Use frequency coordinates whose first axis is \(v/\lambda\), and put
\[
   M=mA,\qquad a=M\lambda/2,\qquad b=a-R\lambda,\qquad
                c=a-(R+1)\lambda>0 .
\]
The functions to be compared are \(f(x)=g_{\sqrt D}(x)\cos(2\pi Rv\cdot x)\) and a Gaussian alias approximant \(q\) built below. In particular \(\int H f=0\) since \(Rv\ne0\) is dual and \(p\) has zero Fourier coefficients there.

Use the base cell \(M\mathcal V_\Gamma\), with closest face midpoints \(\pm a(v/\lambda)\) for the frequencies \(\pm Rv\). The same shortest-vector argument as in the [four-thirds endpoint proof, §3](exact-gaussian-four-thirds-endpoint.md) makes these the unique closest exterior points, at distance \(b\). Use its even cutoff construction: one away from small strips along the boundary, also one near these two midpoints, and glued only at these two face patches. Impose in addition that \(\chi(A r)=1\) at every interior base-grid point \(r\in\Gamma\cap\operatorname{int}(m\mathcal V_\Gamma)\), and zero at every boundary base-grid point. The first is possible by decreasing the strip thickness, since the interior grid set is finite. The second is possible by decreasing the bump radii: the midpoint \(mv/2\) is not in \(\Gamma\) for odd \(m\), because \(v\) is shortest and not divisible by 2. All choices can be made uniformly as \(A\) ranges over the stated compact interval.

On the base cell let \(P=\chi e^{\pi\omega\|\xi\|^2}\widehat f\), extend it periodically by \(M\Gamma\), and set \(\widehat q=e^{-\pi\omega\|\xi\|^2}P\). This is continuous at the active seam, since both \(e^{\pi\omega\|\xi\|^2}\widehat f\) and the cutoff have matching values there under translation by \(Mv\). Its Fourier coefficients on the torus are absolutely summable by the same normal/tangential integration-by-parts argument as in that endpoint proof: two normal derivatives at the smooth planar seam give finite measures, and any number of tangential derivatives are allowed. Thus \(q\) is an absolutely summable linear combination of Gaussians centered at \(\ell\in\Lambda/(mA)\), all locations in (4). Expanding the sampled right side \(h_s(A\ell)\) in its finite Fourier series in (4) gives exactly
\[
             \int H q=\sum_{\bar r\in\Gamma/m\Gamma}d_{\bar r}P(A r).
\tag{8}
\]
With the sign convention giving \(P(-Ar)\) the formula is the same because \(P\) is even.

For \(r\in\Gamma\cap\operatorname{int}(m\mathcal V_\Gamma)\), the completed-square identity in frequency is
\[
 e^{\pi\omega A^2\|r\|^2}e^{-\pi D\|Ar-Rv\|^2}
       = e^{\pi t^2R^2\lambda^2}e^{-\pi s^2\|r-Rv\|^2}.
\]
Cosets with boundary-only representatives give zero in (8). The two signs in the cosine combine to the same sum by reflection. By (6), the full uncut sum is zero at \(k=Rv\), so (8) is minus
\[
 e^{\pi t^2R^2\lambda^2}
   \sum_{r\notin\operatorname{int}(m\mathcal V_\Gamma)}
                       d_{\bar r}e^{-\pi s^2\|r-Rv\|^2}.
\tag{9}
\]
This omitted part is asymptotically dominated by \(r=(R+1)v\). To verify uniqueness, for an omitted \(r\) choose a nonzero \(w\) with \(mw\) a nearest multiple-lattice point to \(r\); such a point exists even on the boundary. Put \(u=\|r-Rv\|/\lambda\), which is at least one since \(Rv\) is strictly interior. By triangle inequalities,
\[
 \mu(\bar r)=\|r-mw\|/\lambda\ \ge\ m-\|r\|/\lambda\ \ge\ R+1-u .
\]
Thus \(u^2+\mu(\bar r)\ge R+1\), with equality forcing \(u=1\) and equality in the last triangle comparison. It then forces \(r=(R+1)v\), where indeed \(\mu=R\) and \(u=1\). There is a gap \(\delta'>0\) for all other \(r\): only finitely many can have cost bounded by a fixed constant, and the Gaussian factor gives a summable tail for all \(r\). Using (5) for its coefficient, since \(\overline{(R+1)v}=\overline{-Rv}\), we obtain
\[
       \big|\textstyle\int H(f-q)\big|
          =(1+o(1))e^{-\pi\lambda^2[s^2(R+1)-t^2R^2]} .
\tag{10}
\]

## 4. The seam capacity, and the strict positive odd-grid offset

The physical residual \(f-q\) has dominant Fourier patches at the two face midpoints. Here are the estimates for this particular setting. On the positive patch write \(\xi=a(v/\lambda)+(z/D)(v/\lambda)+y/\sqrt D\). The error is zero on the base side where \(z<0\). On \(z\ge0\), after dividing by \(e^{-\pi D b^2}\), the principal difference is
\[
 \tfrac12 e^{-\pi z^2/D-\pi\|y\|^2}
                          (e^{-2\pi b z}-e^{-2\pi c z}).
\tag{11}
\]
Indeed the nearest image's extra multiplier is \(e^{-2\pi m(A-1)\lambda z}\), and \(m(A-1)\lambda-b=c\). The reflected center terms have a fixed gap in this patch, whose physical radius can be taken as small as necessary. The other tiles also have a uniform gap. To see this, for a target \(k=Rv\) or \(-Rv\), the exponent of a \(Mw\)-alias at base point \(z_0\) is
\(\|z_0-k\|^2+(1-1/A)(\|z_0+Mw\|^2-\|z_0\|^2)\).
Put \(\ell=\|w\|\), \(d=k\cdot w/\ell\), and let \(q_1=z_0\cdot w/\ell\). Minimize the normal part
\[
       (q_1-d)^2+(A-1)(2m\ell q_1+m^2 A\ell^2)
                    \quad(q_1\ge -mA\ell/2).
\]
If the minimum is at the boundary, its value is at least
\((mA\ell/2+d)^2\ge b^2\), with equality only at the indicated opposite \(v\)-alias and the face midpoint after restoring the perpendicular square. If the minimum is in the interior, its value is \(m(A-1)\ell(m\ell+2d)>(m(A-1)\ell)^2>b^2\). The last strict inequality uses \(b/\lambda=(m(A-1)+1)/2\) and \(m(A-1)>1\). These bounds grow quadratically for large \(\ell\); on finitely many other tiles continuity gives the needed gap away from the closest patches.

For clarity, the analytic estimates in the [four-thirds endpoint proof, §§2–4](exact-gaussian-four-thirds-endpoint.md) apply here as follows. The Fourier residual localized to its positive patch, rescaled as in (11), is continuous across \(z=0\) because the bracket there vanishes. Its mixed distributional derivatives of order two or zero in each variable are finite measures with uniformly bounded variation, by the positive normal rates \(b,c\) and the Gaussian transverse factor. The only derivative jumps are at the two normal seams, away from other face edges. Outside the patches the strict exponential gap just proved absorbs all polynomial derivative costs, including surface measures from seam derivative jumps and the powers of \(D\) in rescaling. The prior pointwise product envelope on the inverse transform therefore holds, and the off-patch residual has vanishing envelope coefficient. Positivity and the bounded samples in (4) then give
\[
                   \big|\textstyle\int H(f-q)\big|\le
                               C e^{-\pi D b^2}.
\tag{12}
\]
To recover the sharp envelope constant along a sequence \(A\to A_*\), the same scaled-measure proof as there applies. In detail the sample centers are now \(\Lambda/(mA)\), still a bounded-mesh physical grid. The left Riemann sum in that proof has weights \(h_s(y)\) converging uniformly to one instead of exactly one. With physical scales \(D,\sqrt D\) it therefore yields the same Lebesgue vague limit, because the limiting transverse Gaussian has a positive Fourier multiplier (its squared width is now \(1-1/A_*\)). The uniform unit-cube mass bound and product envelope are unchanged.

The difference of the two exponents in (10) and (12), before multiplying by \(\pi\), is
\[
 \lambda^2[s^2(R+1)-t^2R^2]-D b^2
       =\lambda^2 DA\big((R+1)^2-A(R+1/2)^2\big).
\tag{13}
\]
Thus (10)–(12) give \(A\le A_*+O(D^{-1})\), and \(s^2\ge r_*t^2-O_\Lambda(1)\). To improve the sign, any candidate with bounded offset \(s^2-r_*t^2\) then has \(A\to A_*\). The normalized inverse transform on the positive leading patch tends to
\[
 \frac{1}{4\pi}
   \left(\frac{1}{\lambda b_*-i x_1}
                     -\frac{1}{\lambda c_*-i x_1}\right)
                          e^{-\pi\|x_\perp\|^2}
\]
by (11), since \(a/\lambda=A_*(R+1/2)\) at the limit. Its absolute envelope integral, with the factor two for the reflected patch, is exactly \(L_R\) of (1) after rescaling the first coordinate by \(\lambda\). We have \(L_R<1/(2c_*)<1\) by replacing the factor \(\sqrt{b_*^2+u^2}\) by the smaller \(\sqrt{c_*^2+u^2}\) in the denominator. Thus (12) improves to \((L_R+o(1))e^{-\pi D b^2}\) along that bounded-offset sequence. Equation (13) equals
\(\lambda^2 A(R+1/2)^2(A_*-1)(s^2-r_*t^2)\), whose coefficient tends to \(\lambda^2(R+1)^2(A_*-1)\). Combining with (10) and taking logarithms proves (1). This uses the true finite-group normalization in (9), not a constant Gaussian target on the finer mesh.

## 5. Dense centers are impossible at finite widths

For a dense parameter set one does not need equivariance. The probability that a kernel outputs \(0\), as a function of the continuous center \(z\), is the Gaussian convolution of a bounded measurable function, and extends to an entire function on \(\mathbb C^d\). Indeed on every compact in \(z\), the complex Gaussian as a function of its real integration variable has a dominating Gaussian envelope, and so do all derivatives. The prescribed value is \(Vg_s(z)/P_s(z)\) on the real set of centers. By continuity, multiplying by \(P_s\) gives the entire identity with \(Vg_s\) on all of \(\mathbb R^d\), hence on \(\mathbb C^d\) by iterating the single-variable identity theorem.

But \(P_s\) has a complex zero. Choose \(u\in\Lambda\), \(w\in\Gamma\) with \(w\cdot u\) odd and let \(z=u/2+i s^2 w/2\). In its absolutely convergent theta series (2), pair \(\gamma\) with \(-\gamma-w\). The real damping \(\|\gamma\|^2+\gamma\cdot w\) is preserved and the phase \((-1)^{\gamma\cdot u}\) changes sign. Thus \(P_s(z)=0\), whereas \(g_s(z)\ne0\). This contradicts the entire identity. It is an exact obstruction even when the real normalization is numerically very close to one.

The theta identities are standard (see [NIST DLMF, Chapter 20](https://dlmf.nist.gov/20)); the comparison here uses the target law evaluated at an unknown center, not the usual problem of sampling with the center supplied. The finite checker verifies the modular normalization expansion, the unique omitted-image inequalities on synthetic lattices, and the rational slope factors.
