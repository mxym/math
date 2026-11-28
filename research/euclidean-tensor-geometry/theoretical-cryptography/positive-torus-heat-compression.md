# Positive compression of a flat-torus heat channel: spectral dimension versus packing density

A forward heat channel on a fixed flat torus takes an explicitly supplied \(x\) to \(x+Z\), where \(Z\) is wrapped Gaussian noise. How many intermediate symbols are necessary to simulate its full family of output laws? Every symbol must select a probability law, not a signed Fourier term. At fixed positive heat time a constructive positive factorization attains the unrestricted spectral leading constant in every dimension. Requiring the intermediate output laws to come from a normalized Gaussian bridge instead incurs a sphere-packing obstruction in higher dimensions.

## 1. Model and results

Let \(X=\mathbf R^d/\Gamma\), with normalized Haar measure and \(\Gamma\) a fixed full-rank lattice. The heat density and its time normalization are
\[
 p_t(x)=\operatorname{covol}(\Gamma)t^{-d/2}
                   \sum_{v\in\Gamma}e^{-\pi|x+v|^2/t},\qquad
 \widehat p_t(k)=e^{-\pi t|k|^2}\quad(k\in\Gamma^*).
\]
A channel through \(r\) symbols has laws
\(Q(x,dy)=\sum_{j=1}^r a_j(x)\nu_j(dy)\), where the weights are nonnegative, measurable and sum to one, and the \(\nu_j\) are arbitrary probability measures. Its error is \(\sup_x\|Q(x,\cdot)-p_t(x-\cdot)\|_{\rm TV}\). There is no shared random variable outside the \(r\)-symbol bottleneck. Denote the minimum possible cardinality at error at most \(\varepsilon\) by \(r_+(t,\varepsilon)\).

A specific positive architecture, called a heat bridge **in this note**, fixes times \(a+b=t\), a probability measure \(\mu=\sum_{j=1}^r w_j\delta_{z_j}\) on \(r\) points, and uses
\[
 Q_{a,b,\mu}(x,y)=
 \frac{\int p_a(x-z)p_b(y-z)\,d\mu(z)}
      {\int p_a(x-z)\,d\mu(z)}.                                          \tag{1}
\]
Here \(a_j(x)\) are normalized heat weights and the \(\nu_j\) are translates of \(p_b\). The grid architecture is the special case in which \(\mu\) is uniform on a coset of a finite subgroup. Fix \(0<\kappa<1/2\), and permit any split \(a/t\in[\kappa,1-\kappa]\) for either architecture. Write \(r_{\rm bridge},r_{\rm grid}\) for the respective minimum cardinalities.

Let
\[
 L=\log(1/\varepsilon),\qquad R=\sqrt{L/(\pi t)},\qquad
 B=\operatorname{covol}(\Gamma)\,v_d R^d,
\]
where \(v_d\) is the volume of the Euclidean unit ball. Write \(\Delta_d^{\rm lat}\) for optimal lattice sphere-packing density. As \(L,R\to\infty\), jointly and with \(d,\Gamma\) fixed,
\[
 (1-o(1))B\ \le r_+(t,\varepsilon)
      \ \le r_{\rm bridge}(t,\varepsilon)
      \ \le r_{\rm grid}(t,\varepsilon)
      \ = (1+o(1))\,B/\Delta_d^{\rm lat}.                                  \tag{2}
\]
In particular on the unit circle (2) is sharp among **all** positive factorizations:
\[
 r_+(t,\varepsilon)\sim 2\sqrt{\log(1/\varepsilon)/(\pi t)}.                \tag{3}
\]

More generally, **for every fixed lower bound \(t_0>0\)**, with \(t\ge t_0\) and the same \(L,R\to\infty\),
\[
                       r_+(t,\varepsilon)\sim B.                         \tag{9}
\]
The construction uses one probability-law symbol per real high-frequency mode, plus a fixed number of symbols for the low frequencies. It does not use an interpolating grid of heat translates.

A packing result for bridges holds for any real even Schwartz auxiliary function \(f\) with \(f(0),\widehat f(0)>0\), \(\widehat f\ge0\), and \(f(x)\le0\) for \(|x|\ge r_0\). Put
\(\Delta_f=v_d(r_0/2)^d f(0)/\widehat f(0)\), the ordinary Cohn--Elkies upper bound for packing density. If also \(\log_+(1/t)=o(L)\), then
\[
                   r_{\rm bridge}(t,\varepsilon)
                  \ \ge (1-o(1)) B/\Delta_f.                              \tag{4}
\]
Thus the optimal lattice-grid leading constant in dimensions 8 and 24 remains necessary even for **arbitrary positively weighted sites** in (1), with any of the permitted splits. For \(d=8\) it is \(16\,\operatorname{covol}(\Gamma)R^8\); for \(d=24\) it is \(\operatorname{covol}(\Gamma)R^{24}\). Combining them with (9) gives a strict factor \(1/\Delta_d^{\rm lat}>1\) loss from requiring Gaussian bridges in dimensions 8 and 24 at fixed positive time. The upper and lower bounds concern the formula (1), not all mixtures whose decoding distributions happen to be Gaussian. The extra condition for (4) includes fixed positive time, and allows varying time; it is not needed in (2).

## 2. Necessary spectral dimension for any bottleneck

For a continuous function \(F\) write \(P_tF(x)=\int p_t(x-y)F(y)\,dy\) and \(QF(x)=\int F(y)Q(x,dy)\). Real bounded tests give \(\|P_t-Q\|_{\infty\to\infty}\le2\varepsilon\). On the real space \(\mathcal T_M\) of trigonometric polynomials with frequencies in \(\Gamma^*\cap B(0,M)\), the dimension is precisely the number of such frequencies, treating each conjugate pair as two real coordinates. If \(r<\dim\mathcal T_M\), the \(r\) linear functionals \(\int F\,d\nu_j\) have a common nonzero real null vector \(F\in\mathcal T_M\). Thus \(\sup|P_tF|\le2\varepsilon\sup|F|\). No regularity of the decoding laws is needed.

For \(A=\pi tM^2\ge1\) choose a smooth radial cutoff \(\chi_A(\xi)\) equal to one on \(|\xi|\le1\), zero for \(|\xi|\ge1+A^{-1/2}\), with each fixed-order derivative bounded by a fixed polynomial in \(A\). This follows by composing a fixed smooth step function with \(A^{1/2}(|\xi|-1)\) on the transition annulus and setting it constantly one near zero. Let \(b_A(\xi)=\chi_A(\xi)e^{A|\xi|^2}\). A derivative estimate of any fixed order on its bounded support is \(A^{O_d(1)} e^{A+2\sqrt A+1}\). Integrating the Euclidean inverse Fourier transform by parts, using orders up to any fixed even integer exceeding \(d\), gives
\[
 \|\check b_A\|_1\le C_d A^{C_d}e^{A+2\sqrt A+1}.
\]
The torus convolution with multipliers \(b_A(k/M)\) has kernel obtained by periodizing \(\operatorname{covol}(\Gamma)M^d\check b_A(Mx)\); its \(L^1\)(Haar) norm is at most \(\|\check b_A\|_1\). This kernel inverts \(P_t\) on \(\mathcal T_M\). Taking \(A=L-4\sqrt L\) makes \(2\varepsilon\|\check b_A\|_1<1\) for large \(L\), a contradiction to the nonzero null vector. Since \(M/R\to1\) and \(R\to\infty\), counting lattice points between translates of a fixed fundamental region gives \(\dim\mathcal T_M\sim B\). This calculation avoids a factor polynomial in \(M\) in the inverse bound, which would matter if \(t\) were extremely small.

For the unit circle a simpler finite bound is available: on frequencies \(|k|\le m\), the inverse is \(e^{-(t/4\pi)\partial_x^2}\). Bernstein's inequality for trigonometric polynomials gives inverse norm at most \(e^{\pi t m^2}\) by the exponential series. In particular any \(r\)-symbol channel has error at least \(\tfrac12 e^{-\pi t\lceil r/2\rceil^2}\). The asymptotic in (3) follows even without using that finite refinement.

## 3. Positive upper bound via Gaussian completion and an optimal grid

Put \(s=ab/t\). Complete the square on pairs of Euclidean lifts of \(x,y\). For each fixed difference \(v\in\Gamma\) of the two lift displacements, the weighted center is \((b x+a y+b v)/t\) modulo \(\Gamma\); summing the other displacement periodizes the factor with time \(s\). Consequently
\[
 \frac{p_a(x-z)p_b(y-z)}{p_t(x-y)}
  =\sum_{v\in\Gamma}
    \frac{e^{-\pi|x-y+v|^2/t}}{\sum_{v'\in\Gamma}e^{-\pi|x-y+v'|^2/t}}\,
                 p_s\!\left(z-\frac{b x+a y+b v}{t}\right).                \tag{5}
\]
The identity uses the Haar normalization; the Euclidean prefactor equality is \((ab)^{-d/2}=(st)^{-d/2}\).

When \(\mu\) is a uniform grid on a translated subgroup, write \(J\subset\Gamma^*\) for its annihilator lattice. Its Fourier coefficients have absolute value 1 on \(J\) and 0 elsewhere. Then \(|(p_s*\mu)(x)-1|\le\delta_s(J):=\sum_{0\ne k\in J}e^{-\pi s|k|^2}\). By (5) the unnormalized density in (1) divided by \(p_t\) is within \(\delta_s(J)\) of 1 uniformly; its row sum is also within this interval. Normalizing gives TV error no more than \(\delta_s(J)/(1-\delta_s(J))\) when \(\delta_s(J)<1\).

If \(\lambda=\lambda_1(J)\), disjoint balls of radius \(\lambda/2\) give at most \((2j+3)^d\) vectors of length at most \((j+1)\lambda\). Summing shells gives \(\delta_s(J)\le C_de^{-\pi s\lambda^2}\) for \(\pi s\lambda^2\ge1\). Use \(s=t/4\), the equal split. Any target lattice of minimum length 1 can be scaled to minimum length \(2R(1+o(1))\) with \(\pi s\lambda^2\ge L+O_d(1)\), then realized asymptotically inside \(\Gamma^*\): round each scaled basis vector to a closest vector in the fixed lattice \(\Gamma^*\). The perturbed basis matrix is \((I+O(1/R))B_0\) in Euclidean relative operator norm for the scaled basis \(B_0\). Therefore minimum length is lost by at most a factor \(1-O(1/R)\) and determinant by a relative \(O(1/R)\). Choose prior scale margin of order \(O(1/R+1/L)\) with large enough constants. The resulting grid cardinality is the index \([\Gamma^*:J]=\operatorname{covol}(\Gamma)\operatorname{covol}(J)\). Taking any fixed lattice with density arbitrarily close to \(\Delta_d^{\rm lat}\) proves the limsup in (2), since a lattice with minimum length \(2R\) has density \(v_d R^d/\operatorname{covol}(J)\).

## 4. Extracting discrepancy from a *normalized* heat bridge

Write \(w(x)=(p_a*\mu)(x)>0\); this is a probability density on the input torus. Multiply the row difference in (1) by \(w(x)\) and integrate in \(x\). The resulting two joint probability measures have TV at most \(\varepsilon\), even when \(w\) is far from uniform. This step is necessary: one cannot discard the normalization when proving a lower bound.

For \(i,j\in\Gamma^*\), \(k=i+j\), the double Fourier coefficient of the resulting signed measure is
\[
 \widehat\mu(k)e^{-\pi(a|i|^2+b|j|^2)}
                    (1-e^{-2\pi a\, k\cdot j}).
\]
Indeed, the unnormalized bridge has coefficient \(\widehat\mu(k)e^{-\pi(a|i|^2+b|j|^2)}\), whereas the baseline \(w(x)p_t(x-y)\) has coefficient \(\widehat\mu(k)e^{-\pi(a|k|^2+t|j|^2)}\). Also
\(a|i|^2+b|j|^2=s|k|^2+t|j-(a/t)k|^2\).
A test of modulus one now shows, for every \(i,j\) with sum \(k\),
\[
 |\widehat\mu(k)|\,e^{-\pi s|k|^2-\pi t|j-(a/t)k|^2}
             |1-e^{-2\pi a\,k\cdot j}|\le2\varepsilon.                   \tag{6}
\]
The following estimates are uniform on the compact split interval. For \(k\) sufficiently large in norm, choose \(j\) closest in \(\Gamma^*\) to \((a/t)k\). The gap is bounded by a fixed covering radius and \(k\cdot j\ge(\kappa/2)|k|^2\). For the finite set of remaining nonzero \(k\) choose \(j=k\), preserving the two estimates with a larger fixed gap constant. It follows that
\[
 |\widehat\mu(k)| \ \le C(1+t^{-1})\varepsilon\, e^{\pi s|k|^2+Ct}
 \qquad(k\ne0).                                                         \tag{7}
\]
Here the positive minimum length of \(\Gamma^*\) and \(1-e^{-z}\gg\min(z,1)\) give the prefactor.

For a **grid**, take a shortest nonzero \(k\in J\), with \(|\widehat\mu(k)|=1\). We first show \(t|k|^2\) is bounded below as \(\varepsilon\to0\): otherwise along a sequence \(t\to0\), and a positive integer multiple \(k'=mk\) has \(1\le\sqrt t\,|k'|\le2\). This is still an alias of absolute Fourier mass 1. Its nearest grid frequency \(j\) as above gives \(t|j-(a/t)k'|^2=o(1)\), bounded \(\pi s|k'|^2\), and \(a\,k'\cdot j\) bounded below by a positive constant. This contradicts (6). With \(t|k|^2\) bounded below, the last factor in (6) at the original \(k\) is bounded below by a positive constant. Hence \(\pi s\lambda_1(J)^2 \ge L-O(t+1)\). Here \(t=o(L)\) from \(R\to\infty\); since \(s\le t/4\), we get \(\lambda_1(J)\ge(2-o(1))R\). Applying the definition of optimal lattice density to this \(J\) proves the liminf for grids in (2), without assuming \(\log_+(1/t)=o(L)\).

## 5. From Fourier discrepancy to a Cohn--Elkies cardinality bound

For the general positive architecture assume \(\log_+(1/t)=o(L)\). We have \(t=o(L)\) and \(\log R=o(L)\). Use \(R_s=\sqrt{L/(\pi s)}\) and a radius \(\rho=(1-\eta)R_s\) with \(\eta\to0\) slowly enough that
\(\eta L\gg 1+t+\log_+(1/t)+\log R\).
On the \(O_\Gamma(R^d)\) frequencies \(0<|k|\le\rho\), (7) gives
\[
                \sum_{0<|k|\le\rho}|\widehat\mu(k)|^2=o(1).
\]
For example one can take \(\eta=\sqrt{(1+t+\log_+(1/t)+\log R)/L}\) for all sufficiently large \(L\). The split condition gives \(R_s\asymp R\). This is the only step using the logarithmic lower bound on time.

Let \(l=\rho/r_0\) and periodize \(\operatorname{covol}(\Gamma)l^d\widehat f(lx)\), obtaining a nonnegative continuous function \(F_l\) on the torus. The Fourier coefficients are \(f(-k/l)\); the sign conditions are invariant under reflection. We have \(F_l(0)\ge\operatorname{covol}(\Gamma)l^d\widehat f(0)\). The standard positive diagonal argument now goes in the **dual** direction from a packing estimate:
\[
 \frac{F_l(0)}{r}
 \le F_l(0)\sum_j w_j^2
 \le \sum_{j,k} w_j w_k F_l(z_j-z_k)
 =\sum_{k\in\Gamma^*} f(-k/l)\,|\widehat\mu(k)|^2
 \le f(0)+o(1).                                                         \tag{8}
\]
The last step uses the wrong-sign coefficients outside \(|k|\le\rho\) and the total square mass estimate inside; Schwartz decay justifies the identities. No spacing, equal weights, or group structure of the intermediate points is assumed. This gives
\[
 r\ge(1-o(1))\,\operatorname{covol}(\Gamma)\,
       (\rho/r_0)^d\,\widehat f(0)/f(0)
   \ge(1-o(1)) B/\Delta_f,
\]
since \(R_s\ge2R\). The equal split attains the optimal grid count and no other split in the prescribed interval can improve its leading constant in the sharp LP dimensions. In dimension 8 use \(r_0=\sqrt{2}\), \(f(0)=\widehat f(0)=1\); in dimension 24 use \(r_0=2\) and the same normalization. Their known optimal lattices have covolume 1 in those scalings. This yields the two stated constants.

## 6. One symbol per real mode at positive time

Here the decoder laws need not be heat translates. Fix \(t_0>0\). The minimum of \(p_t\) for \(t\ge t_0\) is bounded below by \(\min p_{t_0}>0\), because convolution with a probability density cannot decrease the minimum. Choose a fixed \(0<\beta<1/4\) with \(p_t\ge4\beta\) and a fixed radius \(M_0\) large enough that the sum of the real-mode coefficients above \(M_0\), described next, is uniformly at most \(\beta/8\).

Using one representative of each conjugate pair writes the heat kernel as 1 plus a sum of real separated modes \(c_\alpha\phi_\alpha(x)\psi_\alpha(y)\). The two modes for \(\{k,-k\}\) are the cos-cos and sin-sin products, each with coefficient \(2e^{-\pi t|k|^2}\); all features have absolute value at most one and zero Haar mean. The preceding uniform tail requirement is possible since \(t\ge t_0\). For a finite cutoff \(M\ge M_0\) split the resulting polynomial kernel into:
* the low core \(p_{t,\le M_0}(x-y)-\beta\), of constant mass \(1-\beta\) and density at least \(2\beta\);
* the uniform mass \(\beta\) plus the real tail modes \(M_0<|k|\le M\).

The low core has a positive factorization of cardinality bounded independently of \(M\), \(t\ge t_0\), and \(\varepsilon\). In its fixed real Fourier coordinate system the nonconstant coefficient vectors are in a fixed bounded box. Choose a small fixed cubic mesh so that changing each coordinate by a mesh width changes a density by at most \(\beta\) in sup norm (sum the finitely many coordinate changes). Every mesh vertex of any cube containing a core vector thus defines a nonnegative density of the same constant mass. There are only finitely many such vertices across all inputs and all \(t\ge t_0\). Multilinear interpolation in each cube represents the core exactly through those vertices. Boundary choices can be made measurably, and the vertex densities can be normalized to mass one.

For the real tail, set
\[
 g_0(y)=1-\beta^{-1}\sum_\alpha c_\alpha\psi_\alpha(y),\qquad
 g_\alpha(y)=g_0(y)+\tfrac12\psi_\alpha(y).
\]
Each is a probability density by the coefficient budget and zero means. Use row weights \(w_\alpha(x)=2c_\alpha(1+\phi_\alpha(x))\) and \(w_0(x)=\beta-\sum_\alpha w_\alpha(x)\). The sum being subtracted is at most \(\beta/2\), so all weights are nonnegative. Direct substitution gives
\[
 w_0g_0+\sum_\alpha w_\alpha g_\alpha
     =\beta+\sum_\alpha c_\alpha\phi_\alpha(x)\psi_\alpha(y).
\]
This baseline compensation is what gives **one**, not two, decoding laws per real tail mode. Together with the low core it is an exact positive representation of the finite Fourier truncation, not a use of signed output probabilities.

For \(t\ge t_0\), the omitted Fourier absolute mass is bounded by \(C_{\Gamma,t_0}(M+1)^d e^{-\pi t M^2}\): count frequencies in shells \([M+j,M+j+1]\), \(j\ge0\), and compare the remaining Gaussian sum with the fixed-time tail. Choose \(\pi t M^2=L+C_1\log(2+L)+C_2\) with fixed large constants, so \(M/R\to1\) and the TV error is at most \(\varepsilon\). The number of real retained tail modes is asymptotic to \(B\), and the additional bounded core cardinality is \(o(B)\). With §2 this proves (9). This proof uses a strictly positive fixed-time floor and does not give an all-width result in dimensions above one.

## 7. Context and reproducibility

* The Gaussian square completion and Fourier mass in §3 are the elementary torus forms of standard Gaussian smoothing and convolution. Compare Peikert's [An Efficient and Parallel Gaussian Sampler for Lattices](https://eprint.iacr.org/2010/088), Theorem 3.1. We are not constructing a lattice sampler or using a hidden center. Each input \(x\) is supplied; the object being compared is the forward family of wrapped output laws.
* For signed numerical rank of Gaussian matrices, see Bermanis, Wolf and Averbuch, [Cover-based bounds on the numerical rank of Gaussian kernels](https://www.cs.tau.ac.il/~amir1/PS/cover_nr1.pdf). A matrix spectral tolerance or a signed eigenfunction truncation is not a factorization into probability laws with uniform row TV. Classical cyclic convolution width theory includes Pinkus / Tikhomirov; see the primary [On the precise values of n-widths](https://www.mathnet.ru/links/e684c184fb812efd012ba404cf418dc4/sm259_eng.pdf), §4. The bandwidth inverse argument and exact circle leading constant here concern the positive channel, not a priority claim about its underlying signed width.
* The function class in §5 is Cohn--Elkies [New upper bounds on sphere packings I](https://arxiv.org/abs/math/0110009), Theorems 3.1–3.2. The sharp functions are in Viazovska [dimension 8](https://arxiv.org/abs/1603.04246), Theorem 3, and Cohn–Kumar–Miller–Radchenko–Viazovska [dimension 24](https://arxiv.org/abs/1603.06518), §4. The use of these functions is through the Fourier discrepancy of a normalized bridge, not new sphere-packing results.
* The sibling checker verifies the two quadratic identities in (5)–(6) and the low-budget positivity correction in §6 exactly, and tests the normalized Fourier coefficient and both finite-grid estimates on the circle in bounded precision. The proof is analytic, not fitted from those evaluations.
* All results concern this fixed-dimensional flat torus, uniform row TV and a single finite intermediate alphabet. In the regime (t	o0) the unrestricted positive leading constants in dimensions above one are not settled here; neither are heat splits approaching zero or all-width asymptotics for non-grid bridges. No cryptosystem, security reduction or hardness conclusion follows.
