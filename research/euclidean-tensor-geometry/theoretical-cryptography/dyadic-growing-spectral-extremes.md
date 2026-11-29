# Rare Gaussian comparison for growing dyadic spectral blocks

Let \(d\to\infty\) through powers of two and take one root of each conjugate pair of \(Y^d+1\), indexed by odd \(u\in\{1,3,\ldots,d-1\}\). Put \(N=d/2\). For a supplied shape \(m=m_d,r=r_d\), let the coefficient matrices \(Z_i\in\mathbb R^{m\times r}\), \(0\le i<d\), have independent entries, centered with common variance \(v_d>0\). Different positions and entries may have different laws. Define the normalized complex blocks
\[
        B_u=\frac{1}{\sqrt{d v_d}}\sum_{i=0}^{d-1}
                      Z_i e^{\pi \mathrm i ui/d}.
\]
For polynomial matrices over a dyadic ring these are their canonical place blocks; the Euclidean operator norm in the canonical metric is \(\sqrt{d v_d}\max_u\|B_u\|_{\rm op}\). This note studies only the forward distribution of the blocks.

Let \(W=(Z_i)_{ab}/\sqrt{v_d}\) be a standardized entry and assume, uniformly over every entry and position, that for fixed \(c,C>0\) and some \(0<\nu_d\le1\),
\[
          \mathbb E\!\left[|W|^4e^{c\sqrt{\nu_d}|W|}\right]\le C/\nu_d .
                                                                         \tag{1}
\]
Assume \(d\nu_d\ge d^\gamma\) for some fixed \(\gamma\in(0,1]\), and \(E_d=m_dr_d\le d^\rho\) for some \(\rho\ge0\). We allow \(\rho<\gamma\) if all standardized coefficient laws are symmetric, and \(\rho<\gamma/2\) without symmetry. There is no restriction on the aspect ratio. In particular centered discrete Gaussians satisfy (1) with \(\nu_d=\min(1,v_d)\); see [the fixed-shape proof, (8)](dyadic-spectral-extreme.md).

Let \(H_d\) be an \(m_d\times r_d\) matrix of independent complex Gaussians with density \(\pi^{-1}e^{-|z|^2}\), and write
\[
 \overline F_d(t)=\Pr[\|H_d\|_{\rm op}>t],\qquad
 x_{d,u}=-\log\!\left(N\,\overline F_d(\|B_u\|_{\rm op})\right).
\]
The Gaussian survival here is that of the **actual shape at dimension \(d\)**, not a fixed-shape asymptotic formula.

**Theorem.** Under the stated assumptions the point process \(\sum_u\delta_{x_{d,u}}\) converges to the Poisson point process of intensity \(e^{-x}\,dx\); joint counts on finitely many disjoint intervals bounded below converge to independent Poisson counts of those masses. Thus the maximum, calibrated by its complex Gaussian reference survival, has the standard Gumbel limit. More precisely, for fixed \(j\) and fixed \(x_1,\ldots,x_j\), if \(t_d(x)\) is the unique positive solution of \(\overline F_d(t_d(x))=N^{-1}e^{-x}\), then uniformly over distinct conjugacy representatives \(u_1,\ldots,u_j\),
\[
        \Pr\big[\|B_{u_i}\|_{\rm op}>t_d(x_i)\ \text{for }1\le i\le j\big]
             =(1+o(1))\,N^{-j}\exp\!\left(-\sum_i x_i\right).             \tag{2}
\]
Existence of \(t_d(x)\) is for sufficiently large \(d\); the Gaussian norm has continuous strictly decreasing survival on positive thresholds.

The earlier [fixed-shape theorem](dyadic-spectral-extreme.md) gives an explicit fixed-shape expansion and covers a sparse critical mixture not addressed here. The new issue is a **relative** approximation simultaneously across \(m_dr_d\) independent entries and several dependent Fourier places, in events of probability of order \(d^{-j}\). In the symmetric, bounded-variance case this handles \(m_dr_d\) up to \(d^{1-\epsilon}\) for each fixed \(\epsilon>0\). No hard-edge assertion, critical sparse crossover, scheme inference or computational result is made.

## 1. A quantitative comparison at finitely many places, per matrix entry

Fix \(j\), and temporarily write \(D=2j\), \(L=\log N\), and \(V=d\nu_d\). For a single matrix entry the real coordinate vector at \(j\) specified places uses \((\sqrt2\operatorname{Re},\sqrt2\operatorname{Im})\) and has the form \(S=\sum_{\ell} a_\ell W_\ell\). The deterministic \(a_\ell\in\mathbb R^{D}\) are the sine and cosine rows with factor \(\sqrt{2/d}\). They obey
\[
                 \|a_\ell\|^2=D/d,\qquad \sum_\ell a_\ell a_\ell^{\mathsf T}=I_D .        \tag{3}
\]
For (3), sums and differences of chosen odd frequencies are even, and their exponential sums over \(d\) consecutive positions vanish unless the frequency is zero modulo \(2d\). Only the identical-frequency difference terms survive. The identity is uniform over every allowed tuple.

Use \(b_*=4\) if all coefficient laws are symmetric and \(b_*=3\) otherwise. From (1), \(\mathbb E|W|^3\le (C/\nu_d)^{1/2}\) by Cauchy–Schwarz and unit variance. The same bound up to a fixed factor holds for \(\mathbb E|W|^3 e^{c'\sqrt{\nu_d}|W|}\) for \(0<c'<c\): subtract the unweighted moment and use \(e^x-1\le xe^x\) for \(x\ge0\). Taylor expansion of the centered one-variable transform, using symmetry when available, yields
\[
     \log\mathbb E e^{zW}
          =z^2/2+O\big(|z|^{b_*}/\nu_d^{(b_*-2)/2}\big),
                   \qquad |z|\le b\sqrt{\nu_d},                       \tag{4}
\]
for fixed sufficiently small \(b>0\). This holds also for complex \(z\) on the local power-series branch: the transform is \(1+O(|z|^2)\) there. Under a real tilt by \(s\) in this region its variance is at least \(1/2\), upon reducing \(b\). In fact the transform is near one, its first derivative is \(O(|s|)\), and the second differs from one by at most \(C|s|/\sqrt{\nu_d}\), by the weighted third moment. The tilted fourth moment is \(O(1/\nu_d)\). If \(W'\) is an independent copy under that tilt, the identity for \(|\mathbb E_s e^{iwW}|^2=\mathbb E_s\cos(w(W-W'))\) and the fourth-order cosine remainder show
\[
          |\mathbb E_s e^{iwW}|\le \exp(-c_0 w^2)
                      \qquad(|w|\le b_0\sqrt{\nu_d})                   \tag{5}
\]
with fixed positive constants.

Let \(K_S(z)\) be the sum of the component log transforms for \(S\). From (3)–(4), for \(\|z\|\le c_1\sqrt V\),
\[
                K_S(z)=z\cdot z/2+
                       O\big(\|z\|^{b_*}/V^{(b_*-2)/2}\big),            \tag{6}
\]
where \(z\cdot z\) is complex bilinear. The remainder follows by taking the maximum of \(|a_\ell\cdot z|^{b_*-2}\) and summing their squared absolute values using (3). For real tilt \(t\) of size \(O(\sqrt L)\), (5) multiplied over positions gives a characteristic-function bound \(e^{-c_2\|w\|^2}\) for \(\|w\|\le c_3\sqrt V\), uniformly over entries and allowed frequency tuples.

Choose \(\beta\) with \(\rho/2<\beta<\gamma/2\), and put \(h=d^{-\beta}\). Add an independent \(hU\) to \(S\), where \(U\) has a fixed symmetric \(C^\infty\) density supported in the unit ball of \(\mathbb R^D\). For any fixed \(C_1\) and \(A_1>0\) the density \(p_h\) of \(S+hU\) satisfies
\[
 \sup_{\|z\|\le C_1\sqrt L}
 \left|\frac{p_h(z)}{\phi_D(z)}-1\right|
   \le C_2\left(\frac{L^{b_*/2}}{V^{(b_*-2)/2}}+h^2L+d^{-A_1}\right).    \tag{7}
\]
Here \(\phi_D\) is the standard Gaussian density and the constants may depend on \(j,C_1,A_1,\beta,\gamma\) and (1), but are uniform in the entries and tuples. We verify (7) because small *absolute* approximation errors would not suffice.

Tilt the smoothed law at \(t=z\), use Fourier inversion for its density at \(z\), and then undo the tilt. The symmetric smoothing factor's log normalizer is \(O(h^2\|t\|^2)\), and its tilted characteristic factor differs from one by \(O(h^2(\|t\|+\|w\|)^2)\) on \(\|w\|\le C_3\sqrt L\). These estimates follow by Taylor expansion of the numerator \(\mathbb E e^{h(t+\mathrm i w)\cdot U}\) and its real denominator; the linear terms vanish. On the same Fourier ball (6) gives
\[
 K_S(t+\mathrm i w)-K_S(t)-\mathrm i w\cdot t
    =-\|w\|^2/2+O\big(L^{b_*/2}/V^{(b_*-2)/2}\big).
\]
The error is \(o(1)\), so integration against the Gaussian factor gives the same order, plus \(O(h^2 L)\), for the error in the tilted inversion integral. For \(C_3\sqrt L<\|w\|\le c_3\sqrt V\) use (5), making the integral \(O(d^{-A_1})\) by enlarging \(C_3\). Beyond this radius, the tilted smoothing factor alone is bounded by \(C_M(1+h\|w\|)^{-M}\) for every fixed \(M\), by integration by parts; the constants are uniform since \(h\|t\|=o(1)\). The integral there is bounded by
\[
             C'_M h^{-D}(h c_3\sqrt V)^{D-M},
\]
which is \(O(d^{-A_1})\) for sufficiently large \(M\), since \(h\sqrt V\ge d^{\gamma/2-\beta}\). Undoing the tilt multiplies by \(\exp(K_S(t)+O(h^2 L)-\|z\|^2)\), whose ratio to \(\exp(-\|z\|^2/2)\) has the error stated in (7). This proves it.

Also \(\Pr[\|S\|>C_4\sqrt L]=O(d^{-A_1})\) for a sufficiently large fixed \(C_4\), by coordinate Chernoff bounds using (6) at real tilts of size \(O(\sqrt L)\). The same is true after smoothing, which shifts by at most \(h\), and for the reference Gaussian. These tail bounds are uniform in the same sense.

## 2. Tensoring the comparison over a growing matrix and removing smoothing

Apply §1 independently to each of the \(E=E_d\) matrix entries, using fresh symmetric smoothing vectors. On the set where every one of the \(E\) fixed-dimensional vectors has norm at most \(C_4\sqrt L\), their joint density relative to independent reference vectors is \(1+o(1)\) uniformly. Indeed under the stated growth conditions the right side of (7), multiplied by \(E\), tends to zero. The probability of leaving this set is \(O(E d^{-A_1})\) under either law, which can be made \(o(N^{-j})\). Under the reference law the \(j\) resulting complex matrices are iid copies of \(H_d\). Thus for **every** event of the selected smoothed matrices, its probability is bounded above and below by \(1+o(1)\) times its reference probability plus an absolute \(o(N^{-j})\) error. This comparison is uniform in the frequency tuple.

The smoothing difference \(D_i\) in a complex block has independent centered entries of magnitudes at most \(h\). For every \(A_2>0\),
\[
             \Pr\big[\|D_i\|_{\rm op}>
                      C_{A_2}h\sqrt{m+r+L}\big]=O(d^{-A_2}) .          \tag{8}
\]
Indeed for fixed unit complex vectors \(a,b\), the real and imaginary parts of \(a^*D_i b\) are sums of independent centered bounded variables with squared bounds summing to at most \(h^2\). Apply Hoeffding's inequality to both parts and use \(1/4\)-nets in the two complex unit spheres of sizes at most \(9^{2m},9^{2r}\). The supremum over both spheres is at most twice the supremum over the nets by the triangle inequality and the operator norm definition. The claimed dimension and polynomial failure budget follow. Entries in two different smoothing blocks may be correlated, but a union bound over the \(j\) fixed blocks in question suffices. Take \(A_2>j+1\). By the operator norm triangle inequality we can compare the unsmoothed exceedances to the smoothed ones with thresholds perturbed by at most
\(\Delta=C_{A_2}h\sqrt{m+r+L}\), up to \(o(N^{-j})\) failure probability.

## 3. Reference tail stability with dimension-dependent cancellation

For each fixed \(x\), the reference threshold \(t=t_d(x)\) satisfies
\[
                        t\ge c\sqrt{\max(m,r)+L}.
\]
One entry gives \(\overline F_d(t)\ge e^{-t^2}\), so \(t^2\ge L+x\). A longest row or column has squared norm \(\operatorname{Gamma}(\max(m,r),1)\), which is at least half its mean with probability at least \(1/8\) by its second moment and Paley–Zygmund. The reference quantile therefore also satisfies \(t^2\ge\max(m,r)/2\) for all large \(d\). In particular \(\Delta/t=O(h)\).

If \(Q=\|H_d\|_F^2\), then \(Q\sim\operatorname{Gamma}(E,1)\). For a sufficiently large fixed \(C_5\), the event
\[
                    |Q-E|\le C_5(\sqrt{E L}+L)                        \tag{9}
\]
fails with probability \(o(N^{-1})\), uniformly in the shape. This follows from \(\log\mathbb E e^{a(Q-E)}=E[-a-\log(1-a)]\le C E a^2\) on \(|a|\le1/2\) and Chernoff's bound with \(|a|\) a suitable multiple of \(\min(1,\sqrt{L/E})\).

Dilation of a complex Gaussian matrix by a positive factor \(1+\epsilon\) changes the integration density by
\[
      (1+\epsilon)^{2E}e^{-((1+\epsilon)^2-1)Q}.
\]
On (9) its logarithm is
\[
       2\epsilon(E-Q)+O(\epsilon^2(E+Q))
          =O\big(h(\sqrt{E L}+L)+h^2(E+L)\big)=o(1)
                 \quad\text{when }|\epsilon|=O(h).                  \tag{10}
\]
The cancellation of the deterministic order-\(\epsilon E\) terms is essential for the symmetric range \(\rho\) close to \(\gamma\). Apply this change of variables to map \(\{\|H_d\|>t\}\) to \(\{\|H_d\|>t+\Delta\}\), dropping at most \(o(N^{-1})\) reference mass before dilation. Monotonicity gives the reverse bound, so the two probabilities have ratio tending to one. Likewise dilate \(\{\|H_d\|>t-\Delta\}\) to \(\{\|H_d\|>t\}\) to bound its probability by \((1+o(1))\overline F_d(t)+o(N^{-1})\); the opposite inequality is monotonicity. Thus both perturbed thresholds preserve the reference exceedance to relative \(o(1)\).

The \(j\) reference matrices are independent, so the same comparison applies to their joint event by multiplication. Combining (7)–(10) and taking the negligible failure budgets relative to \(N^{-j}\) proves (2). This avoids relying on a fixed-shape asymptotic at a threshold that itself changes with shape.

## 4. Extreme process and a rank-one affine normalization

For any finite interval \((a,b]\), its count can be expressed as the difference of the two threshold counts, with the same strict exceedance convention in (2). Expanding mixed factorial moments for finitely many disjoint intervals bounded below, the distinct frequency terms have probabilities given by finite differences of (2). Summing over the tuples gives exactly the mixed factorial moments of independent Poisson variables with means \(\int_a^b e^{-x}\,dx\), including \(b=\infty\). The limiting factorial moments determine the law. Tightness on bounded intervals follows from their first moments, giving the point process assertion; equivalently the asserted counting characterization suffices for the extreme law. The no-point probability on \((x,\infty)\) is asymptotically \(\exp(-e^{-x})\).

If \(\min(m,r)=1\) and \(\ell=\max(m,r)\), one can also use an ordinary affine normalization for the squared maximum. Let \(b_d\) be the upper \(1/N\) quantile of \(\operatorname{Gamma}(\ell,1)\), with density \(g_\ell\), survival \(Q_\ell\), and put \(R_\ell=Q_\ell/g_\ell\). Then
\[
             \frac{\max_u\|B_u\|_{\rm op}^2-b_d}{R_\ell(b_d)}
                         \ \Longrightarrow\ \mathrm{Gumbel}.
\]
To check this reference change, set \(a=\ell-1\) and for \(y>a\) write
\[
 R_\ell(y)=\int_0^\infty \exp(-s+a\log(1+s/y))\,ds .
\]
This is at most \(y/(y-a)\). Differentiation under the integral and \(\log(1+s/y)\le s/y\) give \(0\le -R_\ell'(y)\le a/(y-a)^2\). If \(\ell\) stays bounded then \(b_d\to\infty\); if \(\ell\to\infty\) then \((b_d-\ell)/\sqrt{\ell}\to\infty\), since the gamma central limit theorem puts positive mass beyond any fixed number of standard deviations while \(1/N\to0\). This proves that the derivative bound tends to zero uniformly on \(b_d+O(R_\ell(b_d))\), since \(R_\ell(b_d)/(b_d-a)\le b_d/(b_d-a)^2=o(1)\). The reciprocal hazard \(R_\ell\) is therefore asymptotically constant on that window in relative terms. Integrating the hazard yields \(NQ_\ell(b_d+R_\ell(b_d)x)\to e^{-x}\), and (2) by monotone bracketing gives the displayed limit. This is a transfer to the dependent Fourier blocks, not a new claim for independent gamma maxima.

## Prior work and validation

- [Davis–Mikosch, *The maximum of the periodogram of a non-Gaussian sequence*](https://pure.rug.nl/ws/portalfiles/portal/72126009/euclid.aop.1022677270.pdf) is the scalar Fourier-extreme precedent; it uses finite-frequency densities. [Liu–Shao](https://doi.org/10.1214/09-AOS774) gives scalar Cramér-type periodogram refinements. The [fixed-shape dyadic theorem](dyadic-spectral-extreme.md) supplies fixed-block comparisons including a sparse critical regime. Here the novelty is the per-entry product error at growing shape and the radius-centered scaling that lets one transfer actual Gaussian quantiles without a uniform Wishart tail expansion.
- [Deitmar, *Marchenko–Pastur Laws for Daniell Smoothed Periodograms*](https://doi.org/10.1111/jtsa.70059) concerns empirical spectral laws for smoothed periodogram matrices, not the rare joint tails in (2). [Bose–Dasgupta–Maulik, *Maxima of Dirichlet and triangular arrays of gamma variables*](https://arxiv.org/abs/0803.3518) treats independent reference gamma maxima; the elementary hazard calculation above is included to state a single usable calibration across the allowed shapes.
- The [fixed-shape dyadic hard-edge note](dyadic-hard-edge.md) concerns the smallest singular values at far smaller absolute scales; the smoothing removal above is not asserted there. All coefficient arrays here are generated mathematical inputs.

Run the adjacent Python verifier for finite checks of the Fourier orthogonality, the quadratic cancellation in Gaussian dilation, and the independent gamma hazard normalization. These checks do not replace the relative asymptotic proof.
