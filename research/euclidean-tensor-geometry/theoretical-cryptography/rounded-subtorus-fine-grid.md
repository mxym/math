# Discrete fine grids: Smith aliases and the first rounding correction

**Scope.** This concerns only explicitly given uniform linear fibers and bounded shifts. It extends [the continuous rounded-subtorus law](rounded-subtorus-spline-frontier.md) in a way that is not a mere limiting substitution: the finite grid has integer resonances and its first TV coefficient can be nonzero where the continuous coefficient vanishes. No unknown input, hardness reduction, implementation or scheme is involved.

## 1. The exact finite law and its resonant aliases

Keep a surjective integer matrix \(B:\mathbb Z^m\to\mathbb Z^r\), \(1\le r\le m\), and coarse level \(p\ge2\). Let \(L\) be a positive integer, \(q=pL\), and \(X_L\) uniform on the known kernel of \(B:(\mathbb Z/q)^m\to(\mathbb Z/q)^r\). Let \(E\in\mathbb Z^m\) be an independent supplied shift and round \(X_L+E\) coordinatewise to the nearest multiple of \(L\), recording the coarse label modulo \(p\); ties are assigned to the bin on the right. Thus bin \(k\) consists of \(Lk+\mathcal I_L^m\) modulo \(q\), where \(\mathcal I_L=[-L/2,L/2)\cap\mathbb Z\). Write \(\nu_L^E\) for the law of the label and \(\mu_L^E\) for the law of its syndrome \(s=Bk\bmod p\).

For \(U_L\) uniform on \(\mathcal I_L^m\),
\[
\mu_L^E(s)=L^r\,\Pr(BU_L-BE=-Ls\bmod q).
\tag{1}
\]
The coarse label is conditionally uniform on the syndrome fibers (each of size \(p^{m-r}\)). Thus TV between any two such laws is exactly their syndrome TV. To prove (1), for a fixed shift the number of original fine points in bin \(k\) is the number of \(u\in\mathcal I_L^m\) with \(Bu=BE-LBk\bmod q\), independent of \(k\) within its syndrome. Each original fine point has mass \(q^{-(m-r)}\). Multiply by the syndrome-fiber size and average the shift.

The finite Fourier analogue of the continuous alias formula is particularly simple. Let
\[
J_\ell=\{j:b_j\cdot\ell=0\bmod p\},\qquad
A_{\ell,L}=\{v\in(\mathbb Z/q)^r:v=\ell\bmod p,\ b_j\cdot v=0\bmod q\ (j\in J_\ell)\}.
\]
Then, with the positive-sign convention on \(\widehat\mu\),
\[
\widehat\mu_L^E(\ell)=
\sum_{v=\ell\bmod p}
 \left(\prod_{j=1}^m \frac1L\sum_{u\in\mathcal I_L}e^{-2\pi i u\,b_j\cdot v/q}\right)
 \mathbb E e^{2\pi i v\cdot BE/q}.
\tag{2}
\]
This follows by finite Fourier inversion in (1) and the coarse residue sum. The product before the noise factor is nonzero exactly on \(A_{\ell,L}\): a length-\(L\) geometric sum is zero exactly when its integer argument is a nonzero multiple of \(p\) modulo \(q\). Consequently uniformity for all supplied shifts is equivalent to \(A_{\ell,L}=\varnothing\) for every nonzero \(\ell\). Necessity follows by varying deterministic \(BE\) over the entire fine syndrome group (surjectivity), where the surviving characters are independent. This is not a uniformity criterion for a single preselected shift law.

For a fixed \(J=J_\ell\), put the integer matrix with rows \(b_j^\top\), \(j\in J\), into Smith form \(D=U B_J^\top V\) with nonzero invariant factors \(d_1,\ldots,d_a\) and \(U,V\) unimodular. In coordinates \(u=V^{-1}v\), \(A_{\ell,L}\ne\varnothing\) exactly when
\[
(V^{-1}\ell)_i\bmod p
\quad\text{is a multiple of}\quad
\gcd\!\left(p,\frac{q}{\gcd(q,d_i)}\right)
\qquad(1\le i\le a).
\tag{3}
\]
The coordinates past \(a\) are free. The continuous criterion requires those first \(a\) residues to be zero instead, because its aliases are integers with \(B_J^\top v=0\) exactly. Thus the extra finite aliases are precisely a torsion effect. If for every prime \(h\mid p\) and every relevant Smith factor one has \(v_h(L)\ge v_h(d_i)\), each modulus in (3) is \(p\), and existence of finite aliases agrees with existence of continuous ones in every coarse residue. This includes the case where \(p\) is coprime to all relevant \(d_i\).

**An exact resonance.** Take \(p=2\) and \(B=(1,2,\ldots,2)\) with at least one even column. The continuous law is uniform even with an arbitrary independent projected shift: a uniform length-two segment is already uniform modulo two. The fine law has no nontrivial alias when \(L\) is even. When \(L=2h+1\) is odd, its only alias in the nontrivial residue is \(v=L\), and
\[
\widehat\mu_L^E(1)=\frac{(-1)^h}{L}\,\mathbb E(-1)^{BE}.
\]
In particular the symmetric fine shift \(E=\pm e_1\) with equal probabilities reverses the sign, giving \(\|\nu_L^E-\nu_L^0\|_{\rm TV}=1/L\) for odd \(L\), and zero for even \(L\). The continuous difference is identically zero. This is not a tie artifact on the odd fine grids.

## 2. The general first grid correction without an exposed two-column wall

For fixed \(B,p\) and finite-support \(E\), the following expansions are exact eventually on some residue classes in \(L\): \(\mu_L^E(s)\) is a polynomial in \(L^{-1}\) of degree at most \(d=m-r\), with constant term given by the continuous zero-noise syndrome mass \(f_{B,p}(s)\). For zero shift this follows already for all positive \(L\) from ordinary Ehrhart theory; for bounded shifts the eventual claim will be justified below.

Here is an explicit coefficient for the **difference** \(\mu_L^E-\mu_L^0\) in a large class, including every scalar relation with at least three nonzero weights. Assume there is no hyperplane \(H\) spanned by columns of \(B\) for which exactly two columns lie outside \(H\) and their normal weights have even sum, where the normal is primitive integral. For \(r=1\), take \(H=\{0\}\). This is the same arithmetic assumption that rules out an order-one Gaussian wall response in the continuous comparison.

Let \(K=\ker B\cap\mathbb Z^m\); for each coordinate \(j\) put \(g_j\mathbb Z=\{k_j:k\in K\}\), with \(g_j=0\) if the coordinate is constant on the real kernel. For a target \(t\in\mathbb Z^r\), choose any integer lift \(S(t)\) of it under \(B\), e.g. via an integer section. Define the two face volumes \(v_{j,\pm}(t)\) as the normalized \((d-1)\)-dimensional volumes of
\[
[-1/2,1/2]^m\cap\{Bx=t,\ x_j=\pm1/2\}
\]
measured in the lattice \(K\cap\{x_j=0\}\) on its affine translate, with value zero if the face is empty or has dimension below \(d-1\). Only \(g_j>0\) will be used. Write \(a_L=-\lfloor L/2\rfloor,\ b_L=\lceil L/2\rceil\) for the two discrete endpoints. For a congruence \(u_j\equiv L S(t)_j\bmod g_j\), let
\[
N_j[v,w)=\#\{u_j\equiv L S(t)_j\bmod g_j : v\le u_j<w\}.
\]
Extend this by a minus sign when \(w<v\), so differences of endpoints are oriented.

**Theorem.** Suppose \(d\ge1\) and the no-exposed-two-column-wall assumption above holds. For fixed finite-support \(E\),
\[
\mu_L^E(s)-\mu_L^0(s)=\frac{C_L(s)}{L}+O(L^{-2}),
\tag{4}
\]
where the exact first coefficient is
\[
C_L(s)=\sum_{t=-s\bmod p}\ \sum_{j:g_j>0}
\left(
 v_{j,-}(t)\,\mathbb E N_j[a_L-E_j,a_L)
-
 v_{j,+}(t)\,\mathbb E N_j[b_L-E_j,b_L)
\right).
\tag{5}
\]
Only a finite set of \(t\)'s contributes. The coefficient is periodic with period dividing \(2\,\mathrm{lcm}_{j:g_j>0}g_j\). If its vector is nonzero on a residue class, the TV difference there is asymptotic to \(\|C_L\|_1/(2L)\); otherwise the TV is \(O(L^{-2})\) on that class. In particular, for centered \(E\) the first coefficient vanishes whenever \(E_j\) is supported on multiples of \(g_j\) for all \(g_j>0\). This includes the case \(g_j=1\) for all varying coordinates. When \(d=0\), bounded shifts do not change the rounded law for all sufficiently large \(L\).

**Why the expansion exists.** For a fixed integer projected shift \(e=BE\), the count in (1) is a sum over \(t=-s\bmod p\) of counts
\[
\#\{u\in\mathcal I_L^m:Bu=Lt+e\}.
\tag{6}
\]
There are uniformly finitely many relevant \(t\), by boundedness of \(u/L\) and \(e\). These are bounded integer sets given by linear inequalities with the single integer parameter \(L\): the box inequalities can be written \(-L\le2u_j\le L-1\). The eventual quasi-polynomial counting theorem applies, even on limiting faces. Their counts are \(O(L^d)\), by representing the kernel with a lattice basis. An integral section together with a kernel lattice basis gives a unimodular change of coordinates on \(\mathbb Z^m\), so the normalized slice volume in this basis is the density \(f_B(t)\) in the continuous model. On dividing by \(L^d\), the counts (6) converge to that volume by a mesh Riemann sum, also with the shift \(e/L\). Indeed any nonvarying coordinate of the slice at integer \(t\) is an integer, not a cube boundary, and all other coordinate boundaries have measure zero in kernel coordinates. The limiting volume can be zero, and the argument remains valid. For \(e=0\) ordinary exact quasi-polynomiality follows by applying Ehrhart to the closed slice and inclusion-exclusion on the excluded upper faces. Thus (1), which divides the counts by \(L^d\), gives the stated inverse-power expansion, with the same constant for every shift.

**Why the first coefficient is (5).** Move a fixed \(E\) off the equation in (6) by subtracting \(E\) from each feasible \(u\); this changes the box to bounds \([a_L-E_j,b_L-E_j)\), with the linear equation now \(Bu=Lt\). Telescope the changes one coordinate at a time. Each coordinate adds or removes exactly the signed layers counted by the two oriented intervals in (5); the other coordinates' bounds may have already shifted by bounded amounts. Coordinates with \(g_j=0\) do not contribute for large \(L\), as their fixed value divided by \(L\) is an integer.

For any one such layer at \(u_j\equiv LS(t)_j\bmod g_j\), the normalized count divided by \(L^{d-1}\) tends to \(v_{j,-}(t)\) or \(v_{j,+}(t)\). In detail, choose a vector of \(K\) with \(j\)-coordinate \(g_j\), plus a basis of \(K\cap\{x_j=0\}\). Translate the layer using \(LS(t)\) and the corresponding multiple of that vector, so a mesh Riemann sum in dimension \(d-1\) applies. Variable bounding coordinates have measure-zero boundaries. Any constant bounding coordinate on that layer is either constant on the full kernel, with its integral value at \(t\), or comes from a nonzero coordinate functional on the kernel proportional to the \(j\)-functional. In the latter case the two coordinate constraints cannot meet simultaneously at their limiting boundaries under the hypothesis: proportionality yields an integral row relation of \(B\) supported just on the two coordinates, both nonzero. The remaining columns span a hyperplane (if their rank were smaller, each of the two coordinates would be constant on the kernel). The corresponding primitive normal would have even sum of its two weights if both coordinates were half-integral boundaries above an integer \(t\), which is excluded. Thus all the constant inequalities in this lower-dimensional Riemann sum have stable signs. If the face is lower-dimensional, its limiting normalized count is zero. The assertion applies also in dimension one, with relative volume 1 for a single nonempty zero-dimensional face.

Taking the limit along residue classes of the endpoint counts gives the coefficient of \(L^{d-1}\) in the counts' difference. Combining those classes with a quasi-polynomial period removes an \(o(L^{-1})\) ambiguity and yields the \(O(L^{-2})\) remainder in (4). In dimension one the difference is just a constant on each class for large \(L\). The periodicity in (5) follows directly from the endpoints, the congruence, and bounded shifts. If \(E_j\) is divisible by \(g_j\), each oriented interval contains exactly \(E_j/g_j\) signed layers, regardless of the phase; centering then gives zero. If \(d=0\), the fine kernel has one point, and a bounded shift stays in its same coarse bin for large \(L\). \(\square\)

The relevant coordinate index \(g_j\) is also an integer-matrix invariant: when deletion of column \(j\) leaves real rank \(r\), the lattice of the remaining columns has index \(g_j\) in \(\mathbb Z^r\). Indeed the quotient is cyclic generated by \(b_j\), and its order is exactly the allowed subgroup of coefficients of \(b_j\) in integer kernel relations. Thus \(g_j=1\) is a saturation condition on the deletion, weaker than total unimodularity. This coordinate-index condition is not part of the continuous model.

### 2.1 Coincident walls: a general grouped formula

The geometric restriction in (4) is not needed if coincident walls are grouped before counting layers. The following rule gives the first coefficient for **every** surjective \(B\) and fixed finite-support shift law, including exposed two-column walls.

Choose a lattice basis matrix \(K_0\) for \(K\), and write \(u=LS(t)+K_0 z\) with \(z\in\mathbb Z^d\). Group the nonzero coordinate rows of \(K_0\) by proportionality, writing each as \(c_j\theta_\alpha\), where \(\theta_\alpha\) is a chosen primitive integral row for that group and \(c_j\ne0\) is integral. For a fixed shift \(E\), let \([l_\alpha^E,u_\alpha^E)\) be the intersection of the integer intervals for \(\theta_\alpha z\) specified by
\[
a_L-E_j-LS(t)_j\le c_j\theta_\alpha z<b_L-E_j-LS(t)_j
\qquad(j\in\alpha).
\]
Each individual integer interval is represented by integral half-open endpoints, taking the maximum of lower endpoints and the minimum of upper endpoints. Let \(A_\alpha,B_\alpha\) be the analogous limiting *real* endpoints obtained with \(a_L/L=-1/2,\ b_L/L=1/2,\ E/L=0\). Let \(P_t\subset\mathbb R^d\) be the closed limiting slice in these coordinates. Zero coordinate rows rule out the slice for large \(L\) if their integral value at \(t\) is outside the centered unit interval; otherwise they can be discarded. Along any residue modulo \(2\,\mathrm{lcm}_j|c_j|\), for large \(L\) the group endpoints equal \(L A_\alpha,L B_\alpha\) plus constants (an endpoint is a maximum or minimum of finitely many affine functions on that residue).

For each projected target \(t\), form the following first coefficient \(\mathcal L_{L,t}(E)\) for the deterministic-shift count difference in (6), divided by \(L^{d-1}\):

* If any \(A_\alpha>B_\alpha\), the coefficient is zero.
* If all \(A_\alpha<B_\alpha\), the coefficient is
\[
\sum_\alpha v_{\alpha,-}(l_\alpha^0-l_\alpha^E)
             +v_{\alpha,+}(u_\alpha^E-u_\alpha^0),
\]
where \(v_{\alpha,\pm}\) are the normalized \((d-1)\)-volumes of \(P_t\) on the lower or upper endpoint plane, relative to \(\ker\theta_\alpha\cap\mathbb Z^d\).
* If exactly one interval collapses, \(A_\alpha=B_\alpha\), the coefficient is
\[
v_\alpha\big[(u_\alpha^E-l_\alpha^E)_+
                    -(u_\alpha^0-l_\alpha^0)_+\big]
\]
with the common endpoint-plane volume \(v_\alpha\).
* If two or more different intervals collapse, it is zero.

Average this coefficient over \(E\) and sum over \(t=-s\bmod p\) to obtain \(C_L(s)\) in (4); the same period bound and the same TV conclusion hold. In the unexposed case this reproduces the simpler coordinate formula (5).

The proof is the same layer argument with the correct primitive direction groups. In the positive-width case telescope the groups, since each endpoint moves by \(O(1)\). On a layer of \(\theta_\alpha\), the different groups' normals are nonparallel to it and hence have measure-zero boundaries for the layer Riemann sum. This gives the normalized volume of the appropriate limiting face for each signed layer. With one collapsed group there are only \(O(1)\) layers; their number is exactly the displayed positive part. With two different collapsed groups, their normals are independent and the lattice points lie in \(O(1)\) translates of a sublattice of rank at most \(d-2\), so the count is \(O(L^{d-2})\). The inverse-power expansion proved above again upgrades these coefficient limits to the indicated error order.

This also exhibits the **reverse** discrepancy to Section 3. For \(B=(1,1)\), any \(p\ge3\), and \(E=\pm e_1\) equiprobable, the continuous distance is exactly \(1/L\) for all large \(L\) with the same scaled two-point shift. The fine distance is \(1/L\) on odd \(L\) and exactly zero on even \(L\). Verify this directly: in kernel coordinate \(z=u_1\), the two integer intervals are
\[
[a_L-E_1,b_L-E_1),\qquad [Lt-b_L+1,Lt-a_L+1).
\]
For odd \(L\) the centered slice at \(t=0\) loses one layer on average and each collapsed slice at \(t=\pm1\) gains half a layer. For even \(L\) the endpoint shifts average to the original interval lengths at \(t=0,-1,1\); all others remain empty. Here both coordinate indices are one, and the difference is entirely an exposed wall plus the tie phase; there is no deletion torsion.

## 3. A strict quadratic-to-linear separation on odd grids

Take \(B=(1,2,2)\), coarse level \(p=3\), and \(E=\pm e_1\) equiprobable. This falls under (4): there are three nonzero normal weights, not two. Its varying-coordinate indices are \(g_1=2\) and \(g_2=g_3=1\). On odd \(L=2h+1\), only coordinate 1 contributes, and for the class \(u_1=Lt\bmod2\),
\[
\mathbb E N_1[v-E_1,v)=-\tfrac12(-1)^{v-Lt}.
\]
The normalized face volumes at \(x_1=\pm1/2\) are \(\left(1-|t/2\mp1/4|\right)_+\), since the remaining constraint cuts a segment from a unit square. Substitution into (5) and periodization over \(t=-s\bmod3\) give, for \(s=0,1,2\),
\[
C_L(s)=(-1)^h(-3/4,\ 3/8,\ 3/8)_s,\qquad
\|\nu_L^E-\nu_L^0\|_{\rm TV}=\frac{3}{4L}+O(L^{-2}).
\tag{7}
\]
For comparison, in the continuous Haar model with the very same scaled two-point shift of syndrome size \(1/L\), each integer sample is away from the spline's half-integer knots. The symmetric shift has leading curvature coefficient \(1/(2L^2)\). That coefficient vector is nonzero by the scalar curvature theorem of the companion note (it concerns the curvature itself, not only Gaussian noise). So the continuous TV is of order \(L^{-2}\), whereas the finite-grid TV is of order \(L^{-1}\), even though there are no grid ties at odd \(L\) and the two laws differ by the same geometric shift. The first-order change in (7) is due to the missing fine congruence layers, not to a continuous kink.

## 4. Sources and finite checks

* [Bogart–Goodrick–Woods, *Parametric Presburger arithmetic*, theorem on finite one-parameter sets](https://discreteanalysisjournal.com/article/1254-parametric-presburger-arithmetic-logic-combinatorics-and-quasi-polynomial-behavior) supplies the eventual quasi-polynomiality for bounded shifted slices. [Sam, *A bijective proof for a theorem of Ehrhart*](https://arxiv.org/abs/0801.4432) addresses the classical lattice-point theorem; [Machado–Robins, *Coefficients of the solid angle and Ehrhart quasi-polynomials*, Theorem 6.3](https://arxiv.org/pdf/1912.08017v3) treats the first facet coefficient for closed rational polytopes. The fine-grid difference proof above instead telescopes the integer-shifted half-open bounds and groups proportional coordinate directions; it keeps the actual congruence phase and the contributions of collapsed intervals.
* [Bogdanov–Guo–Masny–Richelson–Rosen (2016)](https://www.iacr.org/archive/tcc2016a/95620202/95620202.pdf) studies sample-preserving security reductions with secret-dependent samples at finite moduli. That is separate from (1), (4) and (7), which are exact or asymptotic mass statements for given uniform fibers.
* The verifier uses exact synthetic fine counts, deletion periods, and layer slopes. The examples are deliberately tiny fixed arithmetic inputs.
