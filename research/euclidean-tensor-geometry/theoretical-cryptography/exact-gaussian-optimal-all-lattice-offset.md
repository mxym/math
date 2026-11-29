# The optimal additive four-thirds Gaussian offset on every fixed lattice

Let \(\Lambda\subset\mathbb R^d\) be any fixed full-rank Euclidean lattice, \(\Gamma=\Lambda^*\) its dual, and \(\lambda_1=\lambda_1(\Gamma)\) its shortest nonzero length. Write \(g_t(x)=t^{-d}e^{-\pi\|x\|^2/t^2}\), and let \(D_{\Lambda,s}\) have masses proportional to \(e^{-\pi\|u\|^2/s^2}\) on \(\Lambda\). An exact comparison means a single arbitrarily randomized Markov kernel sends the observation \(\theta+g_t\) to the law \(\theta+D_{\Lambda,s}\) for every lattice translate \(\theta\); it does not output or estimate \(\theta\).

**Theorem.** Put \(c_\Lambda=\log(2+\sqrt3)/(3\pi\lambda_1^2)\). For every \(\delta>c_\Lambda\), for all sufficiently large \(t\) an exact comparison exists whenever \(s^2\ge4t^2/3+\delta\). In particular
\[
      \lim_{t\to\infty}
      \left(\inf\{s^2:\text{exact comparison at input width }t\}
                         -\frac43t^2\right)=c_\Lambda.                \tag{1}
\]
This closes the asymptotic additive constant on arbitrary fixed lattices, including skew ones. It does not give the next term or feasibility at the exact offset for finite \(t\). There is no efficiency, lattice quotient, or protocol assertion.

The lower bound is the [previous Schwarz-strip obstruction](https://github.com/mxym/math/blob/36cab748c4bfb758d8c6d63970e98b09bb1a1f41/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-schwarz-offset.md). The earlier [rectangular attainment](https://github.com/mxym/math/blob/c0bad59280d3a98d6caea493249c5ee3cd72b898/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-optimal-rectangular-offset.md) used a single Poisson frequency packet independently in each orthogonal coordinate. We use several such packets even in dependent directions, with transverse localization for real positivity and transverse zeros for the weighted Fourier contacts. Only a high-shell residual survives, and its weighted correction cannot return to the difficult low shell.

## 1. Parity-minimal directions and positive tubes

For \(j\in\Gamma\) put \(\mu_j=\min_{r\equiv j\ (\mathrm{mod}\ 2\Gamma)}\|r\|^2\), and let \(\mathcal R\) be the finite set of all nonzero minimizing representatives of all classes. The zero class has only the minimizer 0. Every \(v\in\mathcal R\) is primitive on its real line: a nonzero even multiple is in the zero class, and an odd multiple of absolute value greater than one has a smaller representative. Thus choose one sign \(v\) for each line in \(\mathcal R\). Call this set \(\mathcal V\). Put \(\lambda_v=\|v\|\), \(e_v=v/\lambda_v\), and let \(P_v\) denote orthogonal projection onto \(e_v^\perp\).

For now use \(s^2=4t^2/3+\alpha/3\) with \(\alpha>3c_\Lambda\) fixed. We will exclude at most a discrete set of choices of \(\alpha\) and then fill it by adding continuous noise. Write
\[
  D=s^2-t^2,\qquad A=s^2/D=4-\alpha/D,\qquad
  \omega=(1-1/A)D=t^2/A.
\]
The [finite-packet lemma in the rectangular construction, §1](https://github.com/mxym/math/blob/c0bad59280d3a98d6caea493249c5ee3cd72b898/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-optimal-rectangular-offset.md) gives a finite exponential sum
\[
 f(z)=\sum_{\tau>0}b_\tau
          \left(e^{2\pi i\tau z}-e^{-6\pi\tau}e^{-2\pi i\tau z}\right),
 \qquad b_\tau\in\mathbb R,\quad f(0)=0,\quad
            \sup_{u\in\mathbb R}|f(u)|\le1,
\]
whose \(f(i)\) can be as close as desired to \(2-\sqrt3\) from below. (That lemma approximates the strip extremizer by a decaying, reflected, periodically continued Fejér packet with an exact boundary zero.) Choose \(f(i)>e^{-\pi\alpha\lambda_1^2}\). For each \(v\in\mathcal V\) set \(F_v=-r_v f\), with \(r_v=e^{-\pi\alpha\lambda_v^2}/f(i)\), and put \(r=\max_v r_v<1\).

The needed transverse factor is entire on the complexification of \(e_v^\perp\), namely
\[
 G_v(w)=\exp(-C_v\,w\cdot w)
      \prod_{\substack{a>0:\\ a=\|P_v u\|,\ u\in\mathcal R}}
                         \left(1+\frac{w\cdot w}{a^2}\right).
                                                                    \tag{2}
\]
The product is over distinct positive numbers, and the dot product is the complex bilinear extension of the real inner product. Thus \(G_v(0)=1\) and \(G_v(-iP_v u)=0\) whenever \(u\in\mathcal R\) and \(P_v u\ne0\). On the real transverse space \(G_v\) is nonnegative and at most
\(\exp[-(C_v-\sum_a a^{-2})\|w\|^2]\), by \(\log(1+x)\le x\). We are free to make this Gaussian tube as narrow as needed in the slow variable \(x/D\).

Set
\[
 z_v(x)=e^{2\pi i(A/2)v\cdot x}
         F_v\!\left(\frac{e_v\cdot x}{D\lambda_v}\right)
         G_v\!\left(\frac{P_v x}{D}\right).
\]
Consider \(1+\sum_v\bigl(\mathscr P(z_v(x))-1\bigr)\), where
\(\mathscr P(z)=1+2{\rm Re}\sum_{m\ge1}z^m=(1-|z|^2)/|1-z|^2\).
It is uniformly bounded below by a positive constant when the \(C_v\)'s are large enough. Indeed each \(|z_v|\le r\), so each Poisson density is at least \((1-r)/(1+r)>0\). Fix a small \(\epsilon>0\). In a fixed neighborhood of \(x/D=0\) all \(|z_v|\le\epsilon\) since \(f(0)=0\). Outside that neighborhood there is a fixed positive lower bound on \(\|P_v(x/D)\|\) for all but at most one \(v\): on the unit sphere the maximum of the distances to two distinct lines has a strictly positive minimum, and only finitely many pairs occur. Now increase \(C_v\) so those tubes have \(|z_v|\le\epsilon\) there. A term with \(|z|\le\epsilon\) changes the baseline 1 by at most \(2\epsilon/(1-\epsilon)\). Choosing \(\epsilon\) small relative to the number of lines and the positive Poisson margin proves the bound. With just one line the assertion follows directly from its Poisson margin.

Call \(h\) Gaussian-null if \((g_{\sqrt\omega}*h)(u/A)=0\) at every \(u\in\Lambda\). We modify the finite harmonic truncation of each tube so every term is exactly null. Transverse factors \(G_v(P_vx/D)^m\) do not affect this condition for a longitudinal null pair: the centered Gaussian factors in the two orthogonal spaces. With signed scalar frequencies \(\gamma,\beta\) on direction \(e_v\), a cosine pair
\[
 \cos(2\pi\gamma\,e_v\cdot x)
       -e^{-\pi\omega(\gamma^2-\beta^2)}
                          \cos(2\pi\beta\,e_v\cdot x)                  \tag{3}
\]
is longitudinally null if \(\gamma-\beta\in A\lambda_v\mathbb Z\). The phase change at \(u/A\) is a multiple of \(2\pi\) because \(v\in\Gamma\).

In the first harmonic replace the factors \(e^{-6\pi\tau}\) of \(F_v\) by \(e^{-2\pi(A-1)\tau}\), using a finite polynomial denoted \(F_{v,D}\). Indeed the pair \(\gamma=A\lambda_v/2+\tau/(D\lambda_v)\), \(\beta=\gamma-A\lambda_v\) then has the exact damping in (3). Its real function tends uniformly to the uncorrected harmonic (comparing at the same carrier) because the coefficients converge. In harmonic \(m\ge2\), expand \(F_v^m\) as a finite sum with real coefficients. For its primary frequencies \(\gamma=mA\lambda_v/2+\xi/(D\lambda_v)\), choose the longitudinal alias \(\beta=\gamma-b A\lambda_v\) with \(|\beta|\le A\lambda_v/2\), where \(b\in\mathbb Z\). Then the damping in (3) is \(O(e^{-cD})\) for each member of the finite collection of harmonics, since its limiting squared-frequency gap is at least \(12\lambda_v^2\). Both the primary and the alias get the common transverse factor \(G_v^m\). Use both signs as in the real cosines.

Truncate at a fixed sufficiently large \(m\le M_0\) so that the total omitted Poisson tail is small relative to the positive margin. For large \(D\) the changes just described are uniformly small. We obtain a bounded even real \(H_D^0>c_0>0\) on the whole real space, with \(H_D^0-1\) Gaussian-null. The scalar \(c_0\) is fixed once \(\Lambda,\alpha\) and the finitely many packets have been chosen.

## 2. The only surviving weighted Fourier residuals

Use the Fourier transform convention \(e^{-2\pi i j\cdot x}\). In the [previous weighted matrix](https://github.com/mxym/math/blob/204e5b3ee956d7b17ed20daa6e1400f00a7a29fd/research/euclidean-tensor-geometry/theoretical-cryptography/exact-lattice-gaussian-four-thirds.md), the row weights at \(\delta'=\alpha/D\) are \(\phi_j=(1-\kappa\delta')\mu_j\), with \(\kappa>0\) fixed depending only on the lattice. We prove that the vector
\[
              b_D(j)=e^{\pi D\phi_j}
                           \widehat{g_{\sqrt D}H_D^0}(j),
                  \qquad j\in\Gamma\setminus\{0\},                   \tag{4}
\]
converges in \(\ell^1\), and its limit is supported only on points
\[
         j=\pm(2m\pm1)v\quad\text{with }\ |2m\pm1|\ge3,\quad
                            v\in\mathcal V,\quad 1\le m\le M_0.      \tag{5}
\]

Here is the exact rule for transverse factors in this claim. For a fixed integer power \(G=G_v^m\) and any longitudinal frequency vector \(\xi_D=\gamma e_v\), writing \(h=j-\xi_D\), the Fourier coefficient of \(g_{\sqrt D}(x)e^{2\pi i \xi_D\cdot x}G(P_vx/D)\) is
\[
        e^{-\pi D\|h\|^2}
           \mathbb E\,G(Z/\sqrt D-iP_v h),                            \tag{6}
\]
where \(Z\) has the transverse \(g_1\) density. Complete the square in the transverse coordinates and shift the contours by \(-i P_v h\) in the slow variable. Each shift is legitimate because \(G\) is a polynomial times \(\exp(-mC_v w\cdot w)\), which decays along translated real lines after multiplication by the Gaussian. The parallel Gaussian contributes its usual transform. For all real \(h\) and \(D\ge1\), the expectation in (6) is at most \(C(1+\|h\|)^N e^{C'\|h\|^2}\) in modulus: the real part of \((Z/\sqrt D-iP_vh)\cdot(Z/\sqrt D-iP_vh)\) is \(\|Z\|^2/D-\|P_vh\|^2\). For fixed \(h\) it tends to \(G(-iP_v h)\) by dominated convergence.

Every carrier frequency of a primary or companion (with either sign) is within \(O(D^{-1})\) of a point \(\xi_0\in 2\Gamma\). For companions with varying alias choices there is a fixed finite set of possibilities. Thus \(\|j-\xi_0\|^2\ge\mu_j\). Applying (6), with (4)'s weight, all noncontact points with \(\|j-\xi_0\|^2>\mu_j\) vanish even in total \(\ell^1\) over them: outside a fixed ball the gap grows at least quadratically in \(\|j\|\), whereas the \(O(D^{-1})\) frequency shift changes \(D\|j-\xi_0\|^2\) by only \(O(1+\|j\|)\). Inside that ball all noncontacts have a fixed positive gap. These estimates also make the damped higher aliases \(\ell^1\)-negligible even at contacts; their damping has an extra \(e^{-cD}\). The constant term of \(H_D^0\) has support in the limit only on \(j\in\mathcal R\), because \(e^{-\pi D(\|j\|^2-\mu_j)}\) decays away from those points by the same argument.

At a contact of a positive primary \(2m v\) put \(u=j-2m v\). If \(P_vu\ne0\), it is a nonzero minimizing representative, and the factor \(G_v(-iP_vu)^m\) vanishes by (2). If \(P_vu=0\), primitivity of \(v\) gives \(u=kv\) with \(k\in\mathbb Z\); minimality forces \(k=0,1,-1\) (even \(k\) must give 0, odd must give a shortest representative of the class of \(v\)). At \(j=2m v\) the packet's \(F_v(0)^m=0\) makes the limit vanish, including the first harmonic whose coefficients now converge. At \(j=v\) coming from the first harmonic, multiply the coefficient first by \(e^{\pi D\lambda_v^2}\). Since the frequencies are
\[
             2\lambda_v+\frac{\xi/\lambda_v-\alpha\lambda_v/2}{D},
\]
each signed first-band term gives the multiplier \(e^{\pi\alpha\lambda_v^2-2\pi\xi}\) after taking the limit. The conjugate opposing carrier gives no contact at \(j=v\). The transverse limit is \(G_v(0)=1\) and the amplitudes combine to \(e^{\pi\alpha\lambda_v^2}F_v(i)=-1\). In (4) the additional factor \(e^{-\pi\kappa\alpha\lambda_v^2}\) is the same for the baseline and this cancellation. The reflected calculation applies at \(-v\). Distinct tubes make no contribution to these contacts unless collinear in the surviving calculation; a collinear contact at \(j=v'\in\mathcal R\) has \(v'=\pm v\). This cancels all remaining baseline terms. Every other collinear odd contact is of the form (5). Estimates above and finiteness of the contact sets prove the stated \(\ell^1\) convergence. We do not require the residual at (5) itself to vanish at the weighted scale.

## 3. The weighted operator is generically invertible, with no return from (5)

We describe the use of the [all-lattice weighted correction construction at 204e5b3e, §§1–3](https://github.com/mxym/math/blob/204e5b3ee956d7b17ed20daa6e1400f00a7a29fd/research/euclidean-tensor-geometry/theoretical-cryptography/exact-lattice-gaussian-four-thirds.md). That construction supplies, for every nonzero \(j\in\Gamma\), a uniformly bounded Gaussian-null column
\[
       U_j(x)=e^{2\pi i\alpha_j\cdot x}
                     - e^{-\pi D\Delta_j}e^{2\pi i\zeta_j\cdot x},
       \qquad \zeta_j=\alpha_j-A v_j,\quad \Delta_j\ge0
\]
with choices made in opposite pairs. Its \(\alpha_j\) is not the fixed scalar offset \(\alpha\). Its transmitted physical coefficient is \(e^{-\pi D(\phi_j-q_j)} z_j\), where \(q_j=\|\alpha_j-j\|^2\le\phi_j\). In the weighted rows (4) the matrix \(W_D\) acting on \(z\in\ell^1\) has entries
\[
             e^{-\pi D P_{ij}(\delta')}
                          -e^{-\pi D Q_{ij}(\delta')},
                    \qquad \delta'=\alpha/D,                        \tag{7}
\]
with exactly the exponent and contact definitions of that construction. In particular the primary diagonal is always 1. We recall the facts about those exponents needed here, including why an arbitrary fixed small offset does not require a Neumann-small weighted matrix:
- Low columns \(j\) are the finitely many nonzero points in the interior of four times the dual Voronoi cell. For them \(P_{ij}(0),Q_{ij}(0)\ge0\), and at each off-diagonal primary contact \(P_{ij}(0)=0\) and each companion contact \(Q_{ij}(0)=0\) the \(\delta'\)-derivative is strictly positive. These are the finite low contact derivatives of equations (7)–(8) in that work, for fixed sufficiently small choices of its \(\varepsilon,\kappa>0\).
- A high column has \(\alpha_j=j\) and \(q_j=0\). Its primary exponent at zero is \(\|i-j\|^2+\mu_j-\mu_i\ge0\), by the weighted triangle inequality. Off-diagonal primary contacts strictly increase \(\mu\); their \(\delta'\)-slope is \(\kappa(\mu_i-\mu_j)>0\).
- A high companion at zero has exponent
\(\|i-j+4v_j\|^2+\mu_j-\mu_i+3\Delta_j^0\), with \(\Delta_j^0\ge0\) the maximal signed facet excess of \(j\) outside the four-times cell. The first three terms without \(3\Delta_j^0\) are nonnegative by parity invariance and the weighted triangle inequality. Since \(\Delta_j^0\) tends to infinity as \(\|j\|\to\infty\), companion contacts occur in only finitely many high columns, all with \(\Delta_j^0=0\). Their slopes are strictly positive by the high companion derivative in that work.

For fixed \(\alpha>0\), it follows that \(W_D\) converges in column-sum operator norm on \(\ell^1\) to an operator
\[
                    W(\alpha)=I+N(\alpha)+L(\alpha),                 \tag{8}
\]
where \(N\) consists only of off-diagonal contact primary entries in high columns, and \(L\) has only finitely many nonzero rows and columns. Every contact entry has limiting magnitude \(e^{-\pi\alpha \,\partial_{\delta'} P_{ij}(0)}\) or \(e^{-\pi\alpha \,\partial_{\delta'} Q_{ij}(0)}\) respectively. To check the operator-norm convergence, finite low columns and finite high companion contact columns may be cut to finitely many rows with exponentially small tails, from the squared lattice distances and bounded weights. For high primary columns the difference vectors \(i-j\) in any bounded ball have finitely many values, and so do the \(\mu\)'s. Hence their positive noncontact exponents have a uniform gap there at zero, while large differences give a uniform quadratic tail. Contact slopes in those primary columns depend only on the finitely many weight differences, and the contact differences are bounded. For the other high companions, set \(r'=i-j+4v_j\), with \(v_j\) in a fixed finite set. Large \(r'\) gives a uniform quadratic tail. For bounded \(r'\), columns with large \(\Delta_j^0\) have a uniform gap from that term; the remaining columns are finite and their noncontacts again have a gap. Perturbations of the bounded squares and weights are \(O(\delta')\); the multiplier of \(\Delta_j^0\) remains bounded below by 2. These observations bound the supremum of column sums of all omitted terms by \(o(1)\), as required.

\(N(\alpha)\) strictly increases \(\mu\), which takes only finitely many values, so \(N\) is nilpotent with a bounded nilpotence index. It has finite support in each column, uniformly bounded in cardinality because differences at contact are bounded. Thus \(I+N\) has an inverse that is a finite polynomial in \(N\). All entries of \(N,L\) are real analytic in \(\alpha\); their norms tend to zero as \(\alpha\to+\infty\) since all slopes above are positive and only finitely many distinct slopes occur. Factor \(L=U V\) with \(V\) the restriction to its finite column set. The remaining invertibility condition is that the finite matrix \(I+V(I+N)^{-1}U\) be invertible. This follows by solving \(z+(I+N)^{-1}UVz=b'\) for \(Vz\) (or obtaining a nonzero kernel from a finite-matrix kernel). Its determinant is real analytic, as finite powers of \(N\) applied to finite supports use finite sums in the displayed entries. It tends to 1 as \(\alpha\to+\infty\). Its real zero set in \((0,\infty)\) is therefore discrete. We fix \(\alpha>3c_\Lambda\) outside that set, so \(W_D^{-1}\to W(\alpha)^{-1}\) in operator norm.

The following invariant prevents a large physical correction from the limiting high residual. For each \(v\in\mathcal V\), let \(\mathcal I_v\) consist of those \(j\) for which
\[
 |j\cdot v|\ge 3\lambda_v^2,\qquad
 \text{two minimizing representatives of \(j\bmod2\Gamma\) differ by }2v.
\]
All points (5) are in some \(\mathcal I_v\) since the two choices \(v,-v\) minimize that odd class. Every \(j\in\mathcal I_v\) is strictly outside the four-times Voronoi cell by the inequality from \(v\) or \(-v\). Thus \(q_j=0\), \(\Delta_j^0>0\), and \(L\) has no column there. If a high primary contact sends \(j\) to \(i=j+h\), contact means \(\mu_i=\mu_j+\|h\|^2\). For every minimizing representative \(u\) of \(j\), both \(h+u\) and \(h-u\) represent \(i\); minimality forces \(h\cdot u=0\) and then both minimize. In particular if \(u_+-u_-=2v\) is the defining pair, \(h\cdot v=0\) and \(h+u_\pm\) still form such a pair. Therefore \(i\in\mathcal I_v\). On the subspace of sequences supported on \(\bigcup_v\mathcal I_v\), (8) is just \(I+N\) and its finite-polynomial inverse stays there. At all these indices \(\mu_j\ge\lambda_1^2\), since a pair of distinct minimizers cannot belong to the zero class.

Let \(b_\infty\) denote the \(\ell^1\) limit of (4), supported in that invariant subspace. Solving \(z_D=-W_D^{-1}b_D\) gives \(z_D\to z_\infty=-W(\alpha)^{-1}b_\infty\) in \(\ell^1\); \(z_\infty\) is supported in the same subspace by the previous paragraph and global invertibility. The physical coefficient multipliers \(e^{-\pi D(\phi_j-q_j)}\) are at most 1 everywhere and tend uniformly to zero on that subspace because \(q_j=0,\ \phi_j\ge(1-o(1))\lambda_1^2\) there. Consequently the physical coefficient vector has \(\ell^1\) norm \(o(1)\). This is why we need only generic invertibility of the weighted operator, not a small weighted residual and not a uniformly small weighted inverse at all possible offsets.

## 4. Exact completion and all offsets above the sharp constant

The correction to \(H_D^0\) is the absolutely uniformly convergent combination of the \(U_j\)'s with the physical coefficients just obtained. The opposing pairs and real system yield real even corrected \(H_D\). It is positive because the correction is globally \(o(1)\), and \(H_D-1\) is Gaussian-null. Equations (4) and (7) give
\(\widehat{g_{\sqrt D}H_D}(j)=0\) at all nonzero \(j\in\Gamma\) exactly.

Normalize \(p_0=g_{\sqrt D}H_D\) to its integral to get \(p\). Its \(\Lambda\)-periodization is continuous (uniformly summable Gaussian tails on a fundamental domain) and constant by vanishing Fourier coefficients; the constant is \(1/\operatorname{covol}\Lambda\). The Markov probabilities are therefore \(\operatorname{covol}(\Lambda)p(u-x)\) for \(u\in\Lambda\). Completing the square,
\(g_t(u-x)g_{\sqrt D}(x)=g_s(u)g_{\sqrt\omega}(x-u/A)\);
nullity gives \((g_t*p_0)(u)=g_s(u)\) exactly at every lattice point. After normalization the output is the discrete Gaussian at zero, and equivariance gives it at every translate.

For any requested \(\delta>c_\Lambda\), choose a nonexceptional \(\alpha/3\in(c_\Lambda,\delta)\), possible because the exceptional set above is discrete. The equality construction works there for all large \(t\). To treat \(s^2\ge4t^2/3+\delta\), add independent continuous Gaussian noise to reach input width \(\widetilde t\) with \(\widetilde t^2=3(s^2-\alpha/3)/4\ge t^2\), and use the equality construction at that width. The older lower bound holds along every feasible sequence, hence for the liminf of the infimum by approximation. This proves (1).

## Dependencies and replay

The two necessary fixed inputs are the [Schwarz strip necessary bound](https://github.com/mxym/math/blob/36cab748c4bfb758d8c6d63970e98b09bb1a1f41/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-schwarz-offset.md) and the [weighted Voronoi exponent construction and its contact slopes](https://github.com/mxym/math/blob/204e5b3ee956d7b17ed20daa6e1400f00a7a29fd/research/euclidean-tensor-geometry/theoretical-cryptography/exact-lattice-gaussian-four-thirds.md). We also use the concrete finite-packet lemma from the [rectangular attainment](https://github.com/mxym/math/blob/c0bad59280d3a98d6caea493249c5ee3cd72b898/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-optimal-rectangular-offset.md). The new argument is not a repeat of any of those conclusions: the baseline is simultaneously positive and correct at all parity minimal directions, and the entire limiting high residual is eliminated with physical norm \(o(1)\) despite order-one weighted terms. This mathematical comparison differs from randomized approximate Gaussian rounding (e.g. [Peikert](https://web.eecs.umich.edu/~cpeikert/pubs/pargauss.pdf)) and makes no such implementation claim.

The adjacent standard-library checker replays exact parity contacts and invariant propagation in fixed skew Gram examples and tests the transverse analytic identity and positivity on finite instances. These tests are not the proof of the uniform analytic limit or the absence of an exceptional interval.
