# The optimal additive four-thirds Gaussian offset on a line and rectangular lattices

Let \(g_t(x)=t^{-1}e^{-\pi x^2/t^2}\) and let \(D_s\) on \(\mathbb Z\) have weights proportional to \(e^{-\pi j^2/s^2}\). An arbitrary Markov kernel must take the continuous observation \(\theta+g_t\) to exactly \(\theta+D_s\) for every \(\theta\in\mathbb Z\). The center is not an output to be estimated. Put
\[
        c_*=\frac{\log(2+\sqrt3)}{3\pi}.
\]

**Theorem.** For every fixed \(\delta>c_*\) and all sufficiently large \(t\), exact conversion exists whenever \(s^2\ge \frac43t^2+\delta\). Consequently
\[
   \lim_{t\to\infty}\left(
     \inf\{s^2:\text{exact conversion at input width }t\}
              -\frac43t^2\right)=c_* .                                \tag{1}
\]
For a fixed rectangular lattice with largest orthogonal step \(b\), the same limit is \(b^2c_*\). The theorem does not assert feasibility at \(s^2=\frac43t^2+c_*\) itself for finite widths, a value of the next-order term, or a sharp additive constant on nonorthogonal lattices.

The lower bound is the [Schwarz-strip obstruction at fixed commit 36cab748](https://github.com/mxym/math/blob/36cab748c4bfb758d8c6d63970e98b09bb1a1f41/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-schwarz-offset.md), which gives \(c_*/\lambda_1(\Lambda^*)^2\) on every fixed lattice. The new assertion is the matching upper bound on the line, and hence on rectangular products. The earlier [line construction](exact-gaussian-four-thirds.md) gives additive constant \(2\). Here the extremal analytic stripe mode is made into the **first coefficient of a positive Poisson kernel**, not used alone as a cosine perturbation. This permits the mode to approach coefficient amplitude 1 rather than \(1/2\). The additional harmonics admit exponentially small alias corrections. We finish by solving all remaining constraints exactly, not by neglecting exponentially small errors.

## 1. A finite near-extremizer with an exact boundary zero

Write \(a_* =2-\sqrt3=\tan(\pi/12)\). For every \(\epsilon>0\) there exists a finite exponential sum
\[
 f(z)=\sum_{\tau\in\mathcal T} a_\tau
                  \big(e^{2\pi i\tau z}-e^{-6\pi\tau}e^{-2\pi i\tau z}\big),
 \qquad \mathcal T\subset(0,\infty),\quad a_\tau\in\mathbb R              \tag{2}
\]
with \(f(0)=0\), \(\sup_{x\in\mathbb R}|f(x)|\le1\), and \(f(i)>a_*-\epsilon\). In particular the exact zero at \(0\) costs no limiting amplitude at \(i\).

To see this begin with \(f_*(z)=i\tanh(\pi(z-3i/2)/6)\) on the closed strip \(0\le{\rm Im}\,z\le3\). There the function is analytic up to its boundaries and has modulus at most 1, since \(|\tanh(a+ib)|\le1\) for \(|b|\le\pi/4\). It has the two symmetries
\[
 F(\bar z+3i)=-\overline{F(z)},\qquad F(-\bar z)=\overline{F(z)},
                                                                       \tag{3}
\]
and \(f_*(i)=a_*\); it need not vanish at \(0\). To insert that boundary zero set \(w(z)=\exp(\pi(z-3i/2)/3)\), so \({\rm Re}\,w(z)\ge0\) on the strip, and for \(\eta>0\) put
\[
  B_\eta(w)=\frac{(w-i)(w+i)}{(w-i+\eta)(w+i+\eta)}.
\]
Each of the two factors has modulus at most 1 in the closed right half plane, by comparing squared moduli after adding the positive real number \(\eta\); there are no poles there. The product \(B_\eta(w(z))B_\eta(1/w(z))\) is analytic in the strip, continuous on the boundaries, vanishes at \(z=0,3i\), and tends to 1 at \(i\) as \(\eta\downarrow0\). It has the positive (no minus sign) versions of both symmetries in (3), because \(w(\bar z+3i)=\overline{w(z)}\), \(w(-\bar z)=1/\overline{w(z)}\), and \(B_\eta\) has real coefficients. To make the function decay horizontally also multiply by
\[
             C_R(z)=\frac{\cos(3/(2R))}{\cosh((z-3i/2)/R)},\qquad R>2.
\]
On the strip, \(C_R\) is bounded by 1 since
\(|\cosh(u+iv)|^2=\sinh^2u+\cos^2v\).
It has the same positive symmetries, tends to 1 at \(i\) as \(R\to\infty\), and is \(O_R(e^{-|{\rm Re}\,z|/R})\). Thus the product \(F=f_* B_\eta(w)B_\eta(1/w)C_R\) has (3), modulus at most 1, exact boundary zero, horizontal decay, and \(F(i)\) as close to \(a_*\) as desired.

Now periodize \(F\) by a large integer period \(L\), i.e. form \(\sum_{j\in\mathbb Z}F(z+jL)\). Uniform exponential convergence on a fundamental strip shows its real-line supremum is at most \(1+O_R(e^{-L/(2R)})\); the values at \(0,i\) approach \(0,F(i)\). It preserves (3) by changing \(j\) to \(-j\) where needed. Its Fourier coefficients \(b_k\) on the bottom line are real by the horizontal symmetry. Translation to the top line multiplies \(b_k\) by \(e^{-6\pi k/L}\) by Cauchy's theorem on the period rectangle, while vertical reflection gives \(-b_{-k}\); thus \(b_0=0\) and \(b_{-k}=-e^{-6\pi k/L}b_k\) for \(k>0\). Contour translation is justified ending arbitrarily near either boundary, and then using continuity. The Fejér polynomial keeps these relations, and converges uniformly on each of the horizontal lines of heights 0 and 1, since each is a continuous periodic function there. It is therefore a sum of form (2) with the required approximate supremum and values. Subtracting its small value at zero times
\((e^{2\pi i z}-e^{-6\pi}e^{-2\pi i z})/(1-e^{-6\pi})\)
makes that zero exact, at arbitrarily small cost in norm and in the value at \(i\). A final scaling down to supremum at most 1 proves the claim.

## 2. A positive family vanishing on every Gaussian sample test

Fix \(\delta>c_*\) and put \(\alpha=3\delta\), working at \(s^2=\frac43t^2+\delta\). Write
\[
 D=s^2-t^2,\qquad A=s^2/D=4-\alpha/D,\qquad
 c=A/2,\qquad \omega=(1-1/A)D=t^2/A.
\]
Choose a finite \(f\) from (2) with \(f(i)>e^{-\pi\alpha}\), possible by \(\alpha>-\log(a_*)/\pi\), and take
\[
 r=e^{-\pi\alpha}/f(i)<1,\qquad F(z)=-r f(z).
\]
The name \(F\) now denotes this finite polynomial, not the auxiliary analytic function of §1. It satisfies \(F(0)=0,\ F(i)=-e^{-\pi\alpha}\), and \(|F(x)|\le r\) on the real line.

For a function \(h\), say it is null if \((g_{\sqrt\omega}*h)(j/A)=0\) for every \(j\in\mathbb Z\). Here the convolution is well defined for every bounded function used. A real cosine pair
\[
     \cos(2\pi\lambda x)
       -e^{-\pi\omega(\lambda^2-\mu^2)}\cos(2\pi\mu x),
       \qquad \mu\equiv\lambda\pmod{A\mathbb Z},                       \tag{4}
\]
is null because the phases agree and the two Gaussian multipliers match. We may equivalently use the positive frequency \(-\mu\) in the cosine.

For the first harmonic, let \(F_D\) be (2), scaled as in \(F\), with \(e^{-6\pi\tau}\) replaced by \(e^{-2\pi(A-1)\tau}\). It converges to \(F\) uniformly on the real line and on compact subsets of the complex plane, since its finitely many coefficients converge. Define
\[
                  H_{1,D}(x)=2\,{\rm Re}\big(e^{2\pi i c x}F_D(x/D)\big).
\]
Each term is a cosine pair with primary \(\lambda=c+\tau/D\), alias \(\mu=\lambda-A=-c+\tau/D\), and damping from (4), since
\(\omega[(c+\tau/D)^2-(c-\tau/D)^2]=2(A-1)\tau\).
Hence \(H_{1,D}\) is exactly null.

For a fixed integer \(m\ge2\), expand \(F(z)^m=\sum_{\xi} b_{m,\xi} e^{2\pi i\xi z}\); this has finite real coefficients. For each of its frequencies \(\xi\), take the primary \(\lambda=mc+\xi/D\) and choose an alias \(\mu=\lambda-jA\in[-c,c]\), with an arbitrary tie convention. Define \(H_{m,D}\) by applying (4) to these cosines with coefficients \(2b_{m,\xi}\). The added aliases have total supremum norm \(O_m(e^{-4\pi D})\) for all sufficiently large \(D\), since
\[
   \omega(\lambda^2-\mu^2)
      \ \ge\ \omega\{(mc+\xi/D)^2-c^2\}\ \ge\ 4D
\]
for every fixed frequency and \(m\ge2\) (the limiting ratio to \(D\) is at least \(9\)). Thus \(H_{m,D}\) is exactly null and uniformly approaches
\(2{\rm Re}(e^{2\pi i mcx}F(x/D)^m)\) in the sense of their difference on the real line.

The Poisson identity
\[
 1+2{\rm Re}\sum_{m\ge1} z^m=\frac{1-|z|^2}{|1-z|^2}
                         \ \ge\ \frac{1-r}{1+r}\quad(|z|\le r)
\]
now supplies positivity. Choose \(M\) fixed so its truncation error \(2r^{M+1}/(1-r)\) is less than one quarter of the displayed positive margin. With \(z=e^{2\pi i c x}F(x/D)\), the function
\[
                       H_D^0=1+\sum_{m=1}^M H_{m,D}                  \tag{5}
\]
is consequently bounded below by a fixed positive constant for all large \(D\). Its difference from 1 is exactly null. These properties are global on the physical line, not restricted to \(|x|\) in a typical Gaussian interval.

## 3. All periodization coefficients can be corrected exactly

Write \(\mathcal B_D(h,j)=\widehat{g_{\sqrt D}h}(j)\), with Fourier convention \(e^{-2\pi i jx}\). We apply this only to even real \(h\) so the values are real. The operator takes a cosine of frequency \(\lambda\) to the sequence
\[
       \tfrac12\{e^{-\pi D(j-\lambda)^2}
                   +e^{-\pi D(j+\lambda)^2}\}.
                                                                       \tag{6}
\]
For \(H_D^0\) in (5) we claim
\[
  e^{\pi D}\mathcal B_D(H_D^0,1)=o(1),\qquad
  \mathcal B_D(H_D^0,2)=o(1),\qquad
  \sum_{j\ge3}|\mathcal B_D(H_D^0,j)|=o(1).                           \tag{7}
\]

Indeed for a primary or companion in the first harmonic, write \(\lambda=c+\xi/D=2+(\xi-\alpha/2)/D\), with \(\xi\) one of the finitely many positive or negative frequencies of (2). At \(j=1\), the first term of (6), after scaling by \(e^{\pi D}\), converges to \(\frac12 e^{\pi\alpha} e^{-2\pi\xi}\); the second term vanishes. The value from the first harmonic is \(e^{\pi\alpha}F(i)=-1\) in the limit, canceling the constant term's contribution 1. At \(j=2\), the first harmonic contributes \(F(0)=0\) in the limit. At \(j\ge3\) its total tail vanishes exponentially by separation from the positive carrier near 2. Higher primaries in harmonic \(m\) are all \(2m+O(D^{-1})\), so the only coefficient of possibly nonvanishing scale is at \(j=2m\), and even this tends to \(\sum_\xi b_{m,\xi}=F(0)^m=0\). Their \(j=1\) contributions vanish even after scaling, as they are at distance at least \(3-O(D^{-1})\). All damped aliases contribute \(o(1)\) in these norms: their coefficients sum at most \(O(e^{-4\pi D})\) times a uniformly bounded shifted Gaussian sum. Such a sum is uniformly bounded for \(D\ge1\) by shifting to the nearest integer and comparison of the tails with the convergent \(D=1\) sum. This also justifies the \(\ell^1\) claims for the finite collection of primaries. This proves (7).

Use two finite special columns and an \(\ell^1\) high block of null cosine pairs. The first special column is \(H_{1,D}\). The second \(V_D\) is the same single cosine pair as in the first harmonic, multiplied by 2, for any fixed \(\tau_*>0\) and positive unit coefficient. For \(k\ge3\) let the high column be
\[
 U_{k,D}(x)=2\left(\cos(2\pi kx)-b_k\cos(2\pi(k-A)x)\right),\qquad
 b_k=\exp[-\pi t^2(2k-A)].
\]
This is of form (4) since \(\omega(k^2-(k-A)^2)=t^2(2k-A)\). All these high columns have uniformly bounded suprema (at most 4), and the two special columns also have bounded suprema since the coefficients are fixed and the damping is at most 1.

Form the Fourier operator on \(\mathbb R^2\oplus\ell^1(\{3,4,\ldots\})\) with these columns and rows the values \(\mathcal B_D(h,j)\) for \(j\ge1\), scaling the first row by \(e^{\pi D}\). In operator norm it tends to a block diagonal operator with high block \(I\). Its low block, in the stated column order, is
\[
 \begin{pmatrix}
 -1 & e^{\pi\alpha}(e^{-2\pi\tau_*}-e^{-4\pi\tau_*})\\
 0  & 1-e^{-6\pi\tau_*}
 \end{pmatrix}.                                                       \tag{8}
\]
The entries follow from (6) as for (7). For completeness, the low-to-high tails vanish as both special columns are supported at frequencies \(2+O(D^{-1})\) up to sign. For the high-to-low rows, the primary of any \(k\ge3\) has distance at least \(2\) from \(j=1\) and at least \(1\) from \(j=2\); reflected primary terms are still farther. Also \(b_k\le e^{-4\pi D}\) uniformly for \(k\ge3\) and \(D\) sufficiently large. These facts give vanishing row norms even after scaling the first row. The high-to-high primary contribution at \(j=k\) is 1, and the sums of all off-diagonal and reflected terms are \(O(e^{-\pi D})\) uniformly in \(k\). The companion column sum is at most \(C b_k\) uniformly by the shifted Gaussian bound. Thus the high block converges in \(\ell^1\) operator norm, as claimed.

The limit (8) is invertible, since \(\tau_*>0\). Inversion for large \(D\) is bounded by the Neumann argument about the fixed invertible limiting block operator. Consequently (7) can be canceled *exactly* by real coefficients of \(\mathbb R^2\oplus\ell^1\) norm \(o(1)\). The corresponding correction \(R_D\) is globally \(o(1)\) in sup norm and is exactly null by absolute uniform convergence. With \(H_D=H_D^0+R_D\), we now have \(H_D>0\), \(H_D-1\) null, and
\[
            \widehat{g_{\sqrt D}H_D}(j)=0\quad(j\ne0,\ j\in\mathbb Z),
                                                                       \tag{9}
\]
using even symmetry for the negative \(j\)'s. The shrinking error of the positive starting family was used only to control the norm of the exact correction.

## 4. Normalization and sharpness

Put \(p_0=g_{\sqrt D}H_D\), which is continuous, positive, bounded by a constant times the Gaussian, and integrable. Its periodization is continuous by uniform Gaussian convergence on a fundamental interval, and is constant by (9). Normalize \(p=p_0/\int p_0\), so \(\sum_{j\in\mathbb Z}p(j-x)=1\). Define the Markov probabilities \(K(j\mid x)=p(j-x)\). Completion of squares gives
\[
      g_t(j-y)g_{\sqrt D}(y)=g_s(j)\,g_{\sqrt\omega}(y-j/A).
\]
Nullity of \(H_D-1\) gives \((g_t*p_0)(j)=g_s(j)\) exactly at every integer. After normalization the output masses therefore have precisely the ratios of \(D_s\) and sum to one. Equivariance in the integer translations gives the required simultaneous identity for all centers.

For \(s^2\ge\frac43t^2+\delta\), applying the construction at \(\widetilde t^2=3(s^2-\delta)/4\ge t^2\) after adding independent continuous Gaussian noise of squared width \(\widetilde t^2-t^2\) treats all larger widths. We have proved the upper bound at every fixed \(\delta>c_*\) for large \(t\). The earlier Schwarz-strip lower bound applies to every feasible sequence, so it also lower bounds the liminf of the infimum in (1) by approximating that infimum by feasible values. This proves (1).

For a fixed rectangular lattice with steps \(b_j>0\), choose orthogonal coordinates. Scale coordinate \(j\) by \(b_j\) and use the scalar kernel independently. If the unscaled offset is greater than \(b^2c_*\), all scaled offsets exceed \(c_*\); the number of coordinates is fixed, so the necessary width thresholds are simultaneously met for large \(t\). For the lower bound \(\lambda_1(\Lambda^*)=1/b\) in the fixed-lattice obstruction. This proves the rectangular statement.

## Comparison and scope

- The necessary [strip bound](exact-gaussian-schwarz-offset.md) identified \(\tan(\pi/12)\) but did not give attainability in the Gaussian comparison. The present proof uses the same limiting extremizer but must also enforce exact periodization, every discrete-center Gaussian test, and positivity of a global kernel. Equations (5) and (8) separate these tasks without a loss in the asymptotic additive constant.
- [Peikert's randomized rounding](https://web.eecs.umich.edu/~cpeikert/pubs/pargauss.pdf) is an approximation with different hypotheses, and [Gama–Narayanan–LiuLin–Yue](https://opencryptology.org/2023/1288) use a different continuous input law and a supplied center. Neither is this exact comparison from a single observation of a Gaussian location family. We do not claim any efficient implementation, result for a finite location set or quotient, or cryptographic implication.
- The adjacent standard-library checker tests the strip reflection factors, null alias exponents, a finite near-extremizer construction, and the normalized operator limit in scalar examples. The analytic estimates above establish existence, not the finite numerical check.
