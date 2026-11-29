# Rounding a known subtorus: periodic box splines and the small-noise frontier

**Scope.** This is a forward-law comparison for a completely specified Haar subtorus and additive Gaussian noise. It has no hidden input, statistical hardness hypothesis, or inference about security parameters. The LWE-to-LWR literature motivates the question of when small pre-rounding perturbations change a rounded distribution, but the present model is not a reduction between those problems.

## 1. Exact compression before comparing the distributions

Let \(B:\mathbb Z^m\to\mathbb Z^r\) be surjective, \(1\le r\le m\), with columns \(b_j\). Write \(X\) for Haar probability on the connected kernel of \(B:\mathbb T^m\to\mathbb T^r\), where \(\mathbb T=\mathbb R/\mathbb Z\). Fix \(p\ge2\). Componentwise nearest rounding sends a torus point \(x\) to \(R_p(x)=\lfloor p x\rceil\bmod p\); its cubes are centered at \(k/p\) and have side \(1/p\). Take a centered Gaussian \(E\) in \(\mathbb R^m\), independent of \(X\), with positive definite covariance \(\Sigma\). Set \(C=B\Sigma B^\top\). Compare the given laws
\[
\nu_\tau=\mathcal L\!\left(R_p(X+\tau E/p)\right),\qquad \nu_0=\mathcal L(R_p(X)).
\]
Let \(f_B\) be the density of \(B U\) for \(U\) uniform on \([-1/2,1/2]^m\), and let \(f_{B,p}(s)=\sum_{z\in\mathbb Z^r} f_B(s+pz)\) on the \(p\)-torus, using the continuous germ at the integer samples. The Gaussian convolution on that torus is denoted by \(G_{\tau,C}\).

**Theorem 1.** The output \(k\) is uniform conditionally on its syndrome \(s=Bk\bmod p\), and the syndrome law is
\[
\mu_\tau(s)=(G_{\tau,C}*f_{B,p})(s),\qquad
\mu_0(s)=f_{B,p}(s).
\tag{1}
\]
Thus the TV distance, and indeed any divergence unchanged by a common conditional uniform refinement, is exactly that of the syndrome laws. All the covariance information in the forward law is the projected covariance \(C\).

**Proof.** Surjectivity over \(\mathbb Z\) implies surjectivity modulo \(p\), and every syndrome fiber has size \(p^{m-r}\). Translation by \(k/p\) for \(Bk=0\bmod p\) belongs to the subtorus, and acts transitively within a fiber. For an unrestricted Haar point of \(\mathbb T^m\), conditioning on the rounding cell \(k\) makes \(B x\) have torus density \(p^r f_{B,p}(p\,\cdot-Bk)\); the cell has unconditional probability \(p^{-m}\). On the other hand \(B x\) is Haar on \(\mathbb T^r\). By Haar disintegration, conditioning on \(B x=y\) gives Haar on the translated kernel, hence the displayed cell formula at that \(y\). There is no ambiguity of version at \(y=0\): each coordinate projection of the connected kernel is either Haar on a circle or constantly zero, so the centered quantization boundaries have Haar probability zero. Choosing a continuous local section through \(y=0\) and translating the kernel makes the cell probabilities continuous there by dominated convergence. Equivalently the box spline has a continuous germ at each integer sample, as proved below. For fixed noise the translated measure stays Haar on its fiber, now with syndrome displacement \(\tau BE\); averaging gives convolution in (1). The exact TV identity follows by summing over the equal-size fibers. \(\square\)

An exact criterion describes the case when all projected Gaussian directions give the uniform law. For \(\ell\in(\mathbb Z/p)^r\), let
\[
J_\ell=\{j:b_j\cdot\ell=0\bmod p\},\qquad
A_\ell=\{k\in\mathbb Z^r:k=\ell\bmod p,\ b_j\cdot k=0\ (j\in J_\ell)\}.
\tag{2}
\]
Then the law is uniform for **every** covariance and width \(\tau\ge0\) if and only if \(A_\ell=\varnothing\) for every \(\ell\ne0\). If an \(A_\ell\) survives, then for almost every positive definite covariance the law is nonuniform at every sufficiently large finite width. This is a criterion for universality of uniformity, not a claim about exceptions at one covariance and one width.

Indeed, for \(\tau>0\) the Fourier coefficient in residue \(\ell\) is the absolutely convergent sum
\[
\widehat\mu_\tau(\ell)=
\sum_{k=\ell\bmod p}
 \prod_{j=1}^m \mathrm{sinc}\!\left(\frac{\pi b_j\cdot k}{p}\right)
 \exp\!\left(-\frac{2\pi^2\tau^2}{p^2}k^\top C k\right),
\tag{3}
\]
where \(\mathrm{sinc}(x)=\sin(x)/x\) and \(\mathrm{sinc}(0)=1\). This follows from the characteristic function of the independent cube coordinates, the periodization, then summing over the integer samples. A term survives exactly on \(A_\ell\). For generic \(C\) the shortest surviving vector is unique up to sign: excluded equalities of lengths for \(k'\ne\pm k\) are countably many proper linear hyperplanes in the space of quadratic forms. The one or two minimum terms have the same nonzero coefficient and dominate as \(\tau\to\infty\), by absolute Gaussian summability. In the no-survivor case all nontrivial modes vanish, also at zero by continuity. The sets (2) are ordinary integer affine congruence sets.

## 2. Polynomial and arithmetic control of the TV exponent

For a hyperplane \(H\subset\mathbb R^r\) spanned by columns of \(B\), let \(w_H\in\mathbb Z^r\) be a primitive normal, and put \(c_H=\#\{j:b_j\notin H\}\). We refer to \(c_H\) simply as the number of columns outside that wall direction. Include \(H=\{0\}\) when \(r=1\). The candidate affine walls with that direction occur at
\[
w_H\cdot x=\tfrac12\sum_{j:b_j\notin H}\epsilon_j\,w_H\cdot b_j,\quad \epsilon_j\in\{-1,1\}.
\tag{4}
\]
For the periodic spline add \(p\mathbb Z^r\) translates. In particular all these walls are either on integer normal levels or on half-integer levels, set by the parity of \(w_H\cdot\sum b_j\). In the latter case none meet an integer sample.

**Theorem 2.** The TV distance in (1) is always \(O(\tau)\). It is \(O(\tau^2)\) if every wall direction with \(c_H=2\) has odd \(w_H\cdot\sum b_j\). For **even \(p\)**, it is of order \(\tau\) if and only if there exists such a direction with even \(w_H\cdot\sum b_j\). For odd \(p\), even normal level is still necessary for order \(\tau\), but there are pairs with the very same two nonzero normal weights for which one has quadratic loss and the other linear loss.

More precisely, put \(d=m-r\). At each sample \(s\), there exist homogeneous pieces \(P_{s,j}\) of degree \(j=1,\ldots,d\) on the cones cut out by walls through \(s\) such that, for fixed \(B,p,C\),
\[
\mu_\tau(s)-\mu_0(s)
=\sum_{j=1}^d \tau^j\,\mathbb E P_{s,j}(Z)
 +O(e^{-c/\tau^2}),\qquad Z\sim N(0,C).
\tag{5}
\]
A polynomial over a cone is meant on its open sectors, and measure-zero boundaries do not affect (5). The first nonzero coefficient vector gives the exact leading TV order and half its \(\ell^1\)-norm as constant. If all are zero the difference is exponentially small. For generic \(C\), the first nonzero index is the least \(j\) for which \(P_{s,j}(z)+P_{s,j}(-z)\) is not identically zero on the open cones for at least one sample. If there is no such index, every covariance gives the exponential bound.

**Proof of the local expansion and short-wall criterion.** The box spline \(f_B\) is piecewise polynomial of degree at most \(d\), supported in the projected cube, with candidate walls (4). Here is one direct justification. The density is a constant multiple of the \(d\)-dimensional volume of the fiber of the cube at \(x\). In kernel coordinates the fiber has fixed inequality normals and right sides affine in \(x\). Its possible vertices are affine in \(x\); their feasibility changes only at projections of cube faces with at most \(r-1\) free coordinates, because a vertex is defined by \(d\) independent active constraints and a change of feasibility activates another. On each chamber the vertex list and incidences are constant and a fixed ordered triangulation gives a volume polynomial of degree at most \(d\). A projection of a face with fewer independent directions can be embedded in an affine hyperplane spanned by \(r-1\) independent columns, obtaining (4). Empty chambers give zero. Only finitely many translated chambers occur on the \(p\)-torus.

Across a generic point of a wall in direction \(H\), the difference of adjacent polynomial pieces is divisible by the defining affine linear form to order at least \(c_H-1\). To see this, note that the derivative along \(b_j\) of its uniform segment measure is the signed difference of the two endpoint point masses. Applying the product of the \(c_H\) derivatives in the outlying directions to \(f_B\) gives a signed measure supported on translates of \(H\), since the other columns lie in \(H\). If the adjacent piece difference starts in transverse degree \(q<c_H-1\), these derivatives create a nonzero normal \(\delta^{(c_H-q-1)}\) singularity: its coefficient is the first nonvanishing face trace multiplied by the nonzero transverse components of the derivative directions. No tangential differentiations can contribute at that highest derivative order. Such a singularity cannot occur in a measure. Thus the stated divisibility holds across open wall faces for \(f_B\) and its translates. The piece identities on faces extend to their closures.

A wall with \(c_H=1\) has its single nonzero normal weight equal to \(\pm1\) by primitivity and surjectivity, hence misses all integer samples. All pieces near each sample consequently agree in value there, including intersections (the adjacent chambers of the local fan connect). This proves the continuity used above. Expand each chamber's polynomial at \(s\) in its homogeneous parts. The resulting formula is exact in a sufficiently small ball using only the fan through \(s\). Scaling the Gaussian by \(\tau\) gives (5); the bounded periodized spline and Gaussian tail moments outside this fixed ball contribute \(O(e^{-c/\tau^2})\) for some \(c>0\). If no wall with \(c_H=2\) and integer level is possible, gradients agree across every incident face as well. The first homogeneous piece is then a single linear form at each sample, and its centered expectation vanishes. This proves the upper bounds.

For the generic statement of (5), each Gaussian integral in the positive definite covariance is real analytic (local complex neighborhoods of the inverse covariance give uniform decay dominating each polynomial sector). If an even part is nonzero on an open cone, choose \(v\) in that cone avoiding all fan walls. Covariances \(v v^\top+\varepsilon I\) converge to a rank-one Gaussian on the line through \(v\); the two open cone limits and polynomial domination give a nonzero expectation in the limit. Thus the analytic coefficient is not identically zero and its zeros have measure zero. Conversely an odd piece integrates to zero for all centered Gaussian covariances. This proves the assertion.

**Detection by a two-column wall.** Suppose \(c_H=2\), with outliers \(i,j\), and write \(a_1=w_H\cdot b_i,\ a_2=w_H\cdot b_j\). These two nonzero weights are coprime by surjectivity. Projection of the known subtorus onto those two coordinates is exactly \(\ker(a_1,a_2)\) in \(\mathbb T^2\): on the Lie algebras every point in the one-dimensional kernel lifts, since the other columns span \(H\), and both image and kernel are connected (the latter by coprimality). The syndrome projection \(s\mapsto w_H\cdot s\bmod p\) depends only on these two rounded coordinates. It therefore has exactly the univariate two-weight law of Section 3, with noise variance \(w_H^\top Cw_H\). If both weights are odd and neither is divisible by \(p\), that law changes linearly in \(\tau\), giving a lower bound for the full syndrome TV. When the normal sum is even the weights must both be odd, and for even \(p\) neither is divisible by \(p\). This proves both implications in the even-\(p\) claim.

**Odd-\(p\) examples.** Let \(p\ge3\) be odd, and in two syndrome dimensions take the columns
\[
(b_1,b_2,e_1,e_1,e_1),\qquad
 b_2=(0,1),\qquad b_1=(0,p)\ \text{or}\ (1,p).
\]
Both matrices are surjective. The horizontal wall is the only one with two outliers, and its normal weights are \((p,1)\) in both examples. The corresponding scalar syndrome marginal is uniform, since weight \(p\) alone is uniform modulo \(p\). In the untilted example the periodized spline is a product, this marginal stays uniform, and the horizontal factor has three weights 1, yielding quadratic joint distance by Section 3. In the tilted example the full law changes linearly. To verify this, write \(g\) for the periodic one-dimensional spline for three horizontal unit segments. At the horizontal wall level \(s_2=(p-1)/2\), the signed endpoint derivative \(D_{b_1}D_{b_2} f_{B,p}\) has normal wall density \(g(x+1/2)-g(x-1/2)\): the two contributing endpoint combinations are \((-,-)\) and \((+,-)\) up to periods. Dividing by the product of transverse weights \(p\cdot1\) gives the normal derivative jump. At \(x=1\) it is \(-1/(2p)\), since \(g(3/2)=0\) and \(g(1/2)=1/2\). Other wall directions have at least three outliers so their gradient jumps vanish. Thus at this sample the first directional piece is a linear function plus a nonzero multiple of \((w_H\cdot z)_+\). Its centered Gaussian expectation is nonzero for every positive definite covariance. This proves linear joint distance even though the two-outlier scalar marginal is exactly insensitive. \(\square\)

## 3. Complete sharp classification with one relation

Take \(r=1\), omit zero columns, and reverse signs as needed (a cube coordinate is symmetric). Write the positive weights \(a_1,\ldots,a_n\) with \(\gcd(a_1,\ldots,a_n)=1\), and put \(\sigma=\tau\sqrt C\), the scalar syndrome standard deviation in grid units. Let \(F\) be the periodic centered spline for these weights, of period \(p\). All asymptotics below are at fixed weights and \(p\) as \(\sigma\downarrow0\).

**Theorem 3.**

* If any weight is divisible by \(p\), the syndrome law is exactly uniform at every width, including zero.
* If \(n=1\), the weight is 1 and the TV distance is asymptotic to \(4\sigma e^{-1/(8\sigma^2)}/\sqrt{2\pi}\).
* If \(n=2\), and neither weight is divisible by \(p\), the TV is of order \(\sigma\) for even \(a_1+a_2\), and of order \(\sigma^3e^{-1/(8\sigma^2)}\) for odd \(a_1+a_2\). The coefficients are explicit signed-knot norms below.
* If \(n\ge3\), and no weight is divisible by \(p\), the TV is asymptotic to
\[
\frac{\sigma^2}{4}\sum_{s\bmod p}|F''_*(s)|,
\tag{6}
\]
with a strictly positive coefficient of \(\sigma^2\).
Here \(F''_*\) is the mean of the two one-sided second derivatives, so this includes the corner-of-curvature case \(n=3\).

**The one- and two-weight constants.** A segment whose length is a multiple of \(p\) is already uniform modulo \(p\), proving the first case. For one unit segment, the initial syndrome is zero, and the nearest nonzero cells begin at distance \(1/2\) on both sides. Its loss is \(2\overline\Phi(1/(2\sigma))\) up to farther Gaussian tails, giving the stated equivalent. Here \(\overline\Phi\) is the standard normal upper tail.

For two weights \(a,b\), let \(\Delta\) be the signed measure with atoms at
\[
-\tfrac{a+b}{2},\quad \tfrac{a-b}{2},\quad \tfrac{b-a}{2},\quad \tfrac{a+b}{2}
\]
and respective coefficients \((+1,-1,-1,+1)/(ab)\), counting repetitions. Let \(\Delta_p\) be these masses modulo \(p\). If \(a+b\) is even the coefficient of \(\sigma\) is
\[
\frac1{2\sqrt{2\pi}}\sum_{s\bmod p}|\Delta_p(s)|.
\tag{7}
\]
If odd, put \(J_s=\Delta_p(s-1/2)+\Delta_p(s+1/2)\). Then the equivalent is
\[
\frac{2}{\sqrt{2\pi}}\sum_{s\bmod p}|J_s|\,
\sigma^3 e^{-1/(8\sigma^2)} .
\tag{8}
\]
Indeed the unwrapped two-segment spline is the sum of the four signed ramps with knots \(\Delta\). Heat convolution changes a ramp at distance \(h\) from its knot by
\[
\psi_\sigma(h)=\sigma\varphi(h/\sigma)-h\,\overline\Phi(h/\sigma),
\]
where \(\varphi\) is the standard normal density. At zero this is \(\sigma/\sqrt{2\pi}\), and for fixed \(h>0\) it is asymptotic to \(\sigma^3 e^{-h^2/(2\sigma^2)}/(h^2\sqrt{2\pi})\), by the Gaussian tail expansion (or two integrations by parts). Periodization of the changes is absolutely summable; only the nearest knots contribute in (7) or (8), as all farther distances are separated by at least one grid unit. The norm in (7) is nonzero: its Fourier coefficient at the primitive character is, up to a nonzero phase, \((1-e^{2\pi i a/p})(1-e^{2\pi i b/p})/(ab)\). In the half-integer case the two-neighbor sum adds the nonzero factor \(2\cos(\pi/p)\) up to phase; the exception \(p=2\) is impossible here without a weight divisible by \(p\). The leading norm is therefore again positive.

**Proof of the strictly positive quadratic coefficient.** For \(n\ge3\), the centered interval spline is \(C^1\) and piecewise polynomial (also immediate by the ramp formula with powers \(n-1\)); the centered Gaussian samples have expansion \(F(s)+\sigma^2 F''_*(s)/2+o(\sigma^2)\). Thus only strict positivity needs proof. In the mode \(\ell=1\bmod p\) the Fourier coefficient (3) is a nonzero real constant times
\[
H(v)=\sum_{j\in\mathbb Z} \frac{(-1)^{Aj}}{(j+x)^n}e^{-v(j+x)^2},
\qquad A=\sum_i a_i,\quad x=1/p,\quad v=2\pi^2\sigma^2 .
\tag{9}
\]
In fact \(\sin(\pi a_i(j+x))=(-1)^{a_i j}\sin(\pi a_i x)\), and the constant is nonzero by the hypothesis that none of the \(a_i\) are divisible by \(p\). Differentiating for \(v>0\) reduces the exponent in the denominator to \(k=n-2\ge1\) and contributes a minus sign. Pair \(j\ge0\) with \(-j-1\). As \(v\downarrow0\), the derivative (up to that sign) tends to the paired sum
\[
\sum_{j\ge0}(-1)^{Aj}
   \left[(j+x)^{-k}+(-1)^{A+k}(j+1-x)^{-k}\right].
\tag{10}
\]
Here passing to the boundary is valid even at \(k=1\). For the nonalternating difference, the derivative in \(y>0\) of \(y^{-k}e^{-v y^2}\) is uniformly bounded in modulus by \((k+2/e)y^{-k-1}\); for the alternating cases, the paired magnitudes are decreasing (a difference over equal positive increments is decreasing by convexity), with a uniform alternating remainder tending to zero. The nonalternating sum case is absolutely convergent since \(k\) is then even and at least two. The same checks apply to (10) at \(v=0\). Thus \(H\), continuous at zero, has right derivative equal to the limit of its derivatives.

The limit sum is strictly positive. If \(p>2\), then \(x<1/2\) and all nonalternating paired terms are positive; also each alternating sum begins with a positive term and has strictly decreasing positive magnitudes. If \(p=2\), all weights are odd, so \(A\) and \(k=n-2\) have the same parity; the pairs are sums, with the same positivity conclusion. Consequently the mode's first derivative is nonzero, and the vector of mean second derivatives sampled in (6) cannot vanish. This proves the full classification. The theorem separates exact uniformity, first-order sensitivity, second-order sensitivity, and two different exponentially small losses in a single exact model. \(\square\)

## 4. Relation to earlier work and checks

* [Dahmen–Micchelli, §3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BB43AAC1F658BA07732CA32E3D648F70/S033427000000446Xa.pdf/on-the-approximation-order-from-certain-multivariate-spline-spaces.pdf) and [de Boor–Höllig–Riemenschneider, *Box Splines*](https://link.springer.com/book/10.1007/978-1-4757-2244-4) give the projected-cube density, chamber polynomials and standard deletion/smoothness relation. [Lenz, *Interpolation, box splines, and lattice points in zonotopes*](https://dmtcs.episciences.org/en/articles/12820) treats wall crossing and lattice interpolation of related splines. Classical chamber and smoothness facts are not claimed new. The application here is the exact finite syndrome law, its arithmetic distinction at sample points, the even/odd modulus detection result, and strictness with all aliases present in the scalar quadratic case.
* [Alwen–Krenn–Pietrzak–Wichs (2013)](https://research-explorer.ista.ac.at/record/2259) and [Bogdanov–Guo–Masny–Richelson–Rosen (2016), §1](https://www.iacr.org/archive/tcc2016a/95620202/95620202.pdf) concern hardness reductions and finite secret-dependent sampling. Their boundary-crossing coupling is a motivation, not a statement about TV of the two fixed continuous Haar forward laws here. No conclusion about worst-case hardness, cryptographic parameters, or unknown inputs is made.
* The independent finite arithmetic verifier checks explicit segment convolution and integer/half-integer knot formulae, scalar curvature strictness for small exhaustive weight triples and quadruples, and exact rational chamber data in the odd-modulus counterexample. It does not substitute for the general alias-sign proof.
