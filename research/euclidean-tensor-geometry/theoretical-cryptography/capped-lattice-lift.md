# Sharp capped mass and transverse obstructions for uniformly wrapped log-concave lifts

Strong log-concavity limits how much mass a real density can place below the uniform density after wrapping. We solve that capped problem exactly on the circle, including the maximizer at every curvature above the uniform-lift threshold. We then use a section at the mode of one marginal to give a **two-short-vector obstruction** in every dimension, and an exact criterion for equality in the shortest-dual-vector bound.

All the distributions below are specified probability or subprobability densities and their forward wrapped laws. No hidden parameter, cryptosystem, or computational hardness assumption enters the results.

## 1. The capped one-dimensional problem

A nonnegative density \(f\) has curvature at least \(\beta>0\) if \(x\mapsto f(x)e^{\beta x^2/2}\) is log-concave, allowing zeros. Impose the cap
\[
                     P_f(t):=\sum_{k\in\mathbb Z} f(t+k)\le 1
                     \quad\text{for a.e. }t .
\]
The integral of \(f\) is thereby at most one, but it need not be one. Write \(\beta_0=8\log 2\) and define
\[
 C(\beta)=\int_0^1\min\{1,S_\beta(t)\}\,dt,\qquad
 S_\beta(t)=e^{-\beta t^2/2}+e^{-\beta(1-t)^2/2}.                    \tag{1}
\]
**Exact mass theorem.** The largest possible mass is \(C(\beta)\). It equals 1 for \(\beta\le\beta_0\). For \(\beta>\beta_0\), there is a unique \(b_\beta\in(1/2,1)\) with \(S_\beta(b_\beta)=1\), and the maximizer is unique up to translation and null sets:
\[
 f_\beta(x)=
 \begin{cases}
 e^{-\beta x^2/2},& |x|\le b_\beta,\\
 1-e^{-\beta(1-|x|)^2/2},& b_\beta<|x|\le1,\\
 0,& |x|>1.
 \end{cases}                                                       \tag{2}
\]
At \(\beta_0\) the same formula with \(b_{\beta_0}=1/2\) is the earlier uniform-lift extremizer; at lower curvature a uniform lift already attains mass 1. As \(\beta\downarrow\beta_0\) from above,
\[
              1-C(\beta)\ \sim\
       \frac{(\beta-\beta_0)^{3/2}}
            {6\sqrt{\beta_0(\beta_0-4)}}.                            \tag{3}
\]

**Upper bound.** First take a continuous nonzero \(f\). Curvature gives a Gaussian tail bound, so its periodization is continuous and the cap holds everywhere. Translate its mode to 0. The convex function \(-\log f(x)-\beta x^2/2\) has a minimum there, hence \(f(x)e^{\beta x^2/2}\) is nonincreasing away from 0 along either ray. For \(0<t<1\), put \(A=e^{-\beta t^2/2}\), \(B=e^{-\beta(1-t)^2/2}\). Compare the positive half of the translate fiber to the nonnegative integers, and its negative half to the nonpositive integers:
\[
 \begin{split}
 P_f(t)
  &=\sum_{j\ge0}\{f(j+t)+f(-j-(1-t))\}\\
  &\le A\sum_{j\ge0}f(j)+B\sum_{j\ge0}f(-j)\\
  &\le \max(A,B)P_f(0)+\min(A,B)f(0)\le A+B.                       \tag{4}
 \end{split}
\]
The displacement exponent for e.g. \(j+t\) has the additional nonnegative term \(\beta jt\), which was dropped. Combining (4) with the cap and integrating proves the bound. For an arbitrary density, smooth by a centered Gaussian of variance \(\sigma^2\). The cap persists because the wrapped density is convolved with a probability measure on the circle, and the mass is unchanged. Completing the square and applying Prékopa gives curvature \(\beta/(1+\beta\sigma^2)\) for the smoothed density. The right side of (1) is continuous in \(\beta\), giving the same bound as \(\sigma\to0\).

**Attainment.** With \(t=1/2+u\),
\[
 S_\beta(t)=2e^{-\beta/8}e^{-\beta u^2/2}\cosh(\beta u/2).
\]
For \(\beta\ge\beta_0>4\), the derivative of its log in \(0<u<1/2\) has the sign of \(\tanh(\beta u/2)-2u\). Strict concavity of this difference, its positive derivative at 0, and negative value at \(1/2\) show exactly one positive turning point, a maximum. Since \(S_\beta(1)>1\), the crossing assertions follow; when \(\beta=\beta_0\) the only equality is at \(1/2\). The cap integral is 1 for all \(\beta\le\beta_0\) by monotonicity in \(\beta\). For \(\beta\ge\beta_0\), the two terms of the periodization of (2) sum to \(S_\beta(t)\) on the central deficit interval \(1-b_\beta<t<b_\beta\), and to 1 outside that interval.

To verify curvature in (2), let \(y=1-|x|\) on the outer pieces and \(u=\beta y^2/2\). At the seam \(e^{-u}\ge 1/2\) by \(S_\beta(b_\beta)=1\) and \(b_\beta\ge1/2\); farther out \(u\) only decreases. The second derivative of \(-\log(1-e^{-u})\) there is
\[
           \beta\,\frac{1+(2u-1)e^u}{(e^u-1)^2}\ \ge\ \beta ,
\]
because \(e^u\le1+2u\) for \(0\le u\le\log2\). At the positive seam the derivative of the log residual \(f_\beta(x)e^{\beta x^2/2}\) from the right has the sign of \(-S_\beta'(b_\beta)\le0\): its residual is \(1+(1-S_\beta(x))/e^{-\beta x^2/2}\). The central log residual is constant. This gives global log-concavity by symmetry and the convex support. For \(\beta<\beta_0\) the extremizer at \(\beta_0\) is admissible and has mass 1.

**Uniqueness for \(\beta>\beta_0\).** In the continuous case equality forces saturation of (4) on the open deficit interval. Hence \(P_f(0)=f(0)=1\), each integer outside 0 has density zero, and the convex support is inside \([-1,1]\). Saturation in (4) now gives \(f(t)=e^{-\beta t^2/2}\) and \(f(t-1)=e^{-\beta(t-1)^2/2}\) throughout the deficit interval. Ray monotonicity fills the central plateau of the residual. The exact periodization 1 on its complement fills the tails.

For completeness this uniqueness also holds for arbitrary admissible densities. For a mass-maximizer, Gaussian smoothing gives continuous capped densities of curvature \(\beta_j\to\beta\), with mass \(C(\beta)\). Translate their modes to zero and write \(f_j\) for those translates. The nonnegative deficits \(\min(1,S_{\beta_j})-P_{f_j}\) have integrals tending to zero. On any compact interval in the interior deficit window, both positive coefficients of the two losses \(1-P_{f_j}(0)\) and \(1-f_j(0)\) in (4) are bounded below, so both losses tend to zero. The integer-fiber mass outside 0 tends to zero. For each compact test interval strictly between \(1/2\) and \(b_\beta\), choose one point from it where the deficit and its reflection tend to zero, using the vanishing integral. The two half-fiber comparisons and the vanishing off-zero integer mass then force both ray residuals at that point to approach 1. Ray monotonicity gives convergence to the Gaussian uniformly on compact subsets of \((-b_\beta,b_\beta)\). The densities have a common Gaussian envelope; outside \([-1,1]\) their mass tends to zero by ray comparison with \(f_j(\pm1)\to0\). For \(b_\beta<t<1\), \(P_{f_j}(t)\to1\) in \(L^1\) and the term at \(t-1\) is in the central plateau. All terms except at \(t,t-1\) contribute \(o(1)\) in \(L^1\), as just proved, determining the positive outer piece in \(L^1\); reflection does the negative piece. Thus \(f_j\to f_\beta\) in \(L^1\). The original convolutions converge in \(L^1\) to \(f\); their mode locations stay bounded, since otherwise the translated limiting compact mass would escape to infinity. A convergent subsequence of locations shows \(f\) is a translate of (2).

For (3), put \(\epsilon=\beta-\beta_0>0\) and \(u=t-1/2\). In a fixed neighborhood of 0,
\[
 1-S_\beta(t)=\epsilon/8-\beta_0(\beta_0-4)u^2/8
                       +O(\epsilon^2+\epsilon u^2+u^4).
\]
Together with the unique crossing and monotonicity in the rising part, this gives \(b_\beta-1/2\sim\sqrt{\epsilon/[\beta_0(\beta_0-4)]}\), for example by bracketing the zero with two fixed multiples of the displayed scale. Integrating the positive deficit over the resulting symmetric interval gives (3).

## 2. A sectional obstruction for any full lattice

For a full Euclidean lattice \(L\), let \(K(L)\) be the supremum of the curvature of a probability density with exactly Haar-uniform residue modulo \(L\). The supremum is unchanged if the density must be smooth and positive: Gaussian convolution preserves uniform wrapping and reduces curvature by the arbitrarily small factor just used. For nonzero primitive \(v\in L^*\), set
\[
      s=\|v\|,\qquad V=v^\perp,\qquad L_0=L\cap V .
\]
The dual of \(L_0\) is taken inside \(V\). For any nonzero \(w\in L_0^*\) it is necessary that
\[
                  e^{\alpha/(8s^2)}-1
                          \ \le\ C\big(\alpha/\|w\|^2\big)             \tag{5}
\]
for every achievable curvature \(\alpha\), and hence at \(K(L)\). Also
\[
 \min\{\beta_0s^2,K(L_0)\}\le K(L)\le\beta_0s^2,\qquad
 K(L)=\beta_0s^2\quad\Longleftrightarrow\quad K(L_0)\ge\beta_0s^2 .
                                                                         \tag{6}
\]
In dimension one the transverse condition is vacuous, with \(K(\{0\})=+\infty\).

To prove the obstruction, suffice to take a smooth positive lift \(f\) and pass to the supremum. Use coordinates \(t=\langle v,x\rangle,\ y\in V,\ x=tv/s^2+y\), with joint density \(p(t,y)=f(tv/s^2+y)/s\). Primitivity gives \(\ell=v/s^2+a\in L\) for some \(a\in V\) and \(L=L_0+\mathbb Z\ell\), hence \(\det L=\det L_0/s\). Uniformity gives the normalized identity
\[
         \sum_{k\in\mathbb Z}\sum_{\lambda\in L_0}
                  p(t+k,y+k a+\lambda)=\frac1{\det L_0}.               \tag{7}
\]
For each \(t\), the transverse slice \(p(t,\cdot)\) is therefore a subprobability with wrapped measure at most Haar on \(V/L_0\). Its mass is the marginal \(m(t)\) of \(\langle v,X\rangle\), which has curvature at least \(\alpha/s^2\) by Prékopa and scaling and is uniform modulo 1. Taking the origin of (4) to be its mode \(t_0\), the half-fiber calculation gives
\[
           1=P_m(t_0+1/2)\le e^{-\alpha/(8s^2)}(1+m(t_0)),
           \qquad m(t_0)\ge e^{\alpha/(8s^2)}-1.                        \tag{8}
\]
In particular \(m(t_0)\le1\) gives the right-hand bound of (6).

The slice \(p(t_0,\cdot)\) retains curvature \(\alpha\) in the transverse variable. Project by the real linear functional \(y\mapsto\langle w,y\rangle\). After wrapping, this is the pushforward by a surjective homomorphism from \(V/L_0\) to \(\mathbb R/\mathbb Z\); domination by Haar is preserved. Its mass is unchanged and its one-dimensional curvature is at least \(\alpha/\|w\|^2\) by the orthogonal marginal principle. Equation (1) caps that mass and proves (5).

For the left bound in (6), use an independent product of the scaled one-dimensional optimal uniform lift in the \(v\)-direction and a uniform lift modulo \(L_0\). The product has the smaller of the two curvatures, and (7) holds by first summing in \(\lambda\), then summing over \(k\). In particular the shear \(a\) does not interfere with this construction. This is the familiar orthogonal product gluing of lifts, used here with the optimal one-dimensional factor.

It remains to show the necessity of the equality criterion in (6), even if \(K(L)\) is only a supremum. Take smooth positive lifts with \(\alpha_j\to\beta_0s^2\). By (8) the corresponding capped transverse mode slices have masses \(M_j\to1\). Normalize each to a probability and translate it to have mean zero. Its wrapped TV distance from Haar is at most \(1-M_j\): the unnormalized measure is dominated by Haar and is its \(M_j\)-mass component. Translation preserves that TV comparison and curvature. Brascamp–Lieb bounds the covariance of each normalized original slice by \(\alpha_j^{-1}\mathrm{Id}\); after recentering this gives tightness. Along a subsequence the measures converge weakly to a law whose residue is Haar by continuity of the quotient map. For any fixed centered Gaussian smoothing of variance \(\sigma^2>0\), the convolved slice densities converge pointwise to the convolution of that limit, since the Gaussian kernel is bounded continuous. They have curvature at least \(\alpha_j/(1+\alpha_j\sigma^2)\), so the log-concavity inequality passes pointwise to the limit with parameter \(\beta_0s^2/(1+\beta_0s^2\sigma^2)\). The convolved limit is a positive uniform lift. Letting \(\sigma\downarrow0\) proves \(K(L_0)\ge\beta_0s^2\). This argument does not require evaluation of a nonsmooth slice or assuming there is a maximizer for \(L\).

## 3. Dimension-free effects of a second shortest direction

Suppose \(v,v'\) are independent shortest dual vectors, each of length \(s\), and \(\rho=\langle v,v'\rangle/s^2\ne0\). The projection \(w=\pi_Vv'\) is in \(L_0^*\) and has length \(s\sqrt{1-\rho^2}\). Thus
\[
 \frac{K(L)}{s^2}\le a(\rho)<\beta_0,\qquad
 e^{a(\rho)/8}-1=C\!\left(\frac{a(\rho)}{1-\rho^2}\right).              \tag{9}
\]
The root is unique in \((\beta_0(1-\rho^2),\beta_0)\): the left side increases strictly, the right is continuous and nonincreasing and is strictly below 1 at the upper endpoint. The section test's deficit satisfies
\[
           \beta_0-a(\rho)\ \sim\
                \frac{2\beta_0}{3\sqrt{\beta_0-4}}|\rho|^3
           \qquad(\rho\to0).                                          \tag{10}
\]
Indeed with \(\delta=\beta_0-a(\rho)\) and \(\epsilon=a(\rho)/(1-\rho^2)-\beta_0>0\), (9) reads \(2(1-e^{-\delta/8})=1-C(\beta_0+\epsilon)\). First \(0<\delta<\beta_0\rho^2\) and (3) improve this to \(\delta=O(|\rho|^3)\). Then \(\epsilon\sim\beta_0\rho^2\) and (3) give the claimed leading coefficient. This is the sharp expansion of the necessary scalar test, not an assertion that all lattices attain it.

For the lattice whose dual is triangular with shortest length 1, take \(|\rho|=1/2\). Hence
\[
                 \tfrac34\beta_0\le K(L)<5.264 .
\]
The lower value uses the product construction since the transverse dual period has length \(\sqrt3/2\). The upper rational witness is certified by integrating \(1-S_{(5.264)/(3/4)}\) on \([4/25,21/25]\): its integral is strictly larger than \(2-e^{5.264/8}\) (the accompanying checker bounds both by rational Taylor estimates). The exact scalar upper bound in (9) is approximately \(5.2636834\), smaller here also than the determinant converse \(\pi\sqrt3\). Neither number determines \(K(L)\) exactly. Conversely, a shortest-vector equality need not imply an orthogonal lattice decomposition: for the sheared \(L=\mathbb Z(1,1/3)+\mathbb Z(0,1)\), the shortest dual vector \(v=(1,0)\) and the transverse \(L_0=\mathbb Z(0,1)\) meet (6), giving \(K(L)=\beta_0\).

## Sources and checks

[Letwin–Reis–Rothvoss, arXiv:2610.29238v2](https://arxiv.org/html/2610.29238v2), Theorem 1.1 gives the \(2\pi/e\) sufficient curvature for weakly stable duals and the determinant converse; their Section 3 uses product gluing on an orthogonal section and projection. This note uses that gluing as a known positive direction, and obtains a necessary near-saturation transfer by extracting a dominant section. For the marginal and variance inequalities see [Prékopa](https://acta.bibl.u-szeged.hu/14411/) and [Brascamp–Lieb](https://www.sciencedirect.com/science/article/pii/0022123676900045). The repository's earlier [one-dimensional uniform endpoint](strongly-logconcave-lattice-lift-sharp.md) treats mass exactly one, not the capped variational curve (1) or transverse tests (5)–(10).

The standalone script **verify-capped-lattice-lift.py** checks the rational triangular witness, periodization of the explicit extremizers, and the asymptotic constants. The proof of the exact capped theorem and the dimension-free transfer do not rely on numerical computation.
