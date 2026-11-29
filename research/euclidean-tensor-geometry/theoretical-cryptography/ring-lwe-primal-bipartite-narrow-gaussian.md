# Classical narrow Gaussian stock on the primal two-prime cyclotomic lattice

Let \(p,r\ge2\) grow with bounded aspect ratio. A centered discrete Gaussian on \(A_{p-1}^*\otimes A_{r-1}^*\) can be generated in classical polynomial **bit** time at every sufficiently large **fixed** inverse width, and at all narrower widths. Neither factor has to stay fixed. The computation uses a continuous auxiliary torus, but handles even exponentially small contributions from outside its principal lift by rejection, rather than losing them in a total-variation claim.

This is forward generation on a **supplied** primal lattice. In the cyclotomic application the lattice is the full integer ring (or a known rational scale), with the spherical canonical trace metric. There is no noisy input, unknown center, recovery, deployment, or implication about a general Ring-LWE solver.

## 1. Statement

Give real \(p\times r\) arrays their Frobenius metric. Let
\[
 G=\{g:g_{ij}=u_i+v_j\},\qquad B=G\cap\mathbb Z^{p\times r},\qquad
 \Pi=P_{G^\perp},\qquad \Lambda=\Pi\mathbb Z^{p\times r}.
\]
The lattice \(\Lambda=(A_{p-1}\otimes A_{r-1})^*=A_{p-1}^*\otimes A_{r-1}^*\) lies in the zero-row-sum and zero-column-sum subspace. For example \(\Pi X=(I-\mathbf1\mathbf1^{\mathsf T}/p)X(I-\mathbf1\mathbf1^{\mathsf T}/r)\), and the dual lattice is exactly the integer arrays in that subspace, since the ambient lattice is self-dual. Put \(N=pr\), \(s=p+r-1\), and let the prescribed target be
\[
            \mathbb P_t[Y=y]=Z_\Lambda(t)^{-1}e^{-t\|y\|^2},
            \quad Z_\Lambda(t)=\sum_{y\in\Lambda} e^{-t\|y\|^2}.
\]
Here \(t\) is the positive inverse squared-width parameter, including the factor \(\pi\) if ordinary lattice widths are used.

**Theorem.** For each fixed \(D\ge1\) there is a constant \(T_D\) such that, if \(D^{-1}\le p/r\le D\) and the rational \(t\ge T_D\) is supplied, then for any supplied \(P\ge1\) this law has a classical sampler with TV error \(2^{-P}\) in time polynomial in \(N,P\) and the binary input length. There is no numerical upper bound on \(t\). One can also estimate \(\log Z_\Lambda(t)\) to additive \(\varepsilon\) with failure probability at most \(\delta\), in time polynomial in the input, \(1/\varepsilon\), and \(\log(1/\delta)\). This latter statement is not deterministic evaluation to \(P\) bits. The input size is measured in the explicit dimension, not in \(\log p+\log r\) alone.

For distinct odd primes \(p,r\), take \(R=\mathbb Z[\zeta_{pr}]\). The map \(X\mapsto\sum_{ij}X_{ij}\zeta_p^i\zeta_r^j\) has kernel exactly \(B\) on integer arrays: the \(p-1\) by \(r-1\) chart from setting one row and column to zero is the tensor power basis for the full integer ring. Its squared canonical norm equals \(pr\|\Pi X\|^2\), by the two prime trace Grams \(pI-\mathbf1\mathbf1^\mathsf T\), \(rI-\mathbf1\mathbf1^\mathsf T\). Consequently the theorem samples the standard primal ideal \(I=R\) at spherical squared width \(\sigma^2\) when \(t=\pi pr/\sigma^2\ge T_D\). A rational ratio \(\sigma^2/\pi\) is not required: the bit proof also accepts computable positive \(t\) with polynomial-precision approximations and declared binary magnitude bounds, e.g. the displayed multiple of \(\pi\). A supplied lattice translate of the zero center is handled by adding that translate. Arbitrary off-lattice centers, anisotropic widths and arbitrary ideals are not asserted. This is not just the range in which returning zero is already adequate: (1) and (5) imply \(Z_\Lambda(t)\ge c_t^N/2\), so the probability of zero decays exponentially in \(N\) at any fixed \(t\ge T_D\).

## 2. An exact positive lift

Write \(\vartheta_t(z)=\sum_{m\in\mathbb Z}e^{-t(m+z)^2}\) and \(c_t=\vartheta_t(0)\). The normalized Haar measure on \(G/B\) is \(d\mu\). A fixed anchor column \(j_0\) gives circle coordinates
\[
        x_i=g_{ij_0}\bmod1,\qquad v_j=g_{ij}-g_{ij_0}\bmod1\quad(j\ne j_0),
\]
independent of the choice of \(i\) in the definition of \(v_j\). Set \(v_{j_0}=0\). These are a product-coordinate fundamental domain, not an orthonormal chart. In the real unwrapped chart the Gram determinant of \(g_{ij}=x_i+v_j\) is \(r^{p-1}p^{r-1}\): diagonal blocks are \(rI_p,pI_{r-1}\), with off-diagonal all-ones blocks, so the Schur complement has the single exceptional factor \(1/r\). Write
\[
        B_t^0=(\pi/t)^{s/2}(r^{p-1}p^{r-1})^{-1/2}.
\]
This is the integral of \(e^{-t\|g\|^2}\) over all of \(G\) in chart coordinates.

First draw \(\bar g\in G/B\) with density proportional to \(F_t(\bar g)=\prod_{ij}\vartheta_t(g_{ij})\). At any real representative \(g\), draw integer entries \(X_{ij}\) independently with masses proportional to \(e^{-t(X_{ij}+g_{ij})^2}\), and return \(\Pi X\). Joint unnormalized mass with respect to counting \(X\) and Haar \(\bar g\) is \(e^{-t\|X+g\|^2}\). At a fixed output \(y=\Pi X\), the lifts \(X\) form exactly one translate of \(B\). Tiling \(G\) by those translates and factoring the squared norm orthogonally gives \(B_t^0 e^{-t\|y\|^2}\). This proves the sampling identity and
\[
                     \int F_t\,d\mu=B_t^0 Z_\Lambda(t).                  \tag{1}
\]

Let \(d(z)=\operatorname{dist}(z,\mathbb Z)\), \(E(\bar g)=\sum_{ij}d(g_{ij})^2\). For \(t\ge1\) one has
\[
      1\le \frac{\vartheta_t(z)e^{t d(z)^2}}{c_t}
                  \le e^{C_0d(z)^2},\qquad C_0=16.                       \tag{2}
\]
In fact on \([-1/2,1/2]\) the ratio is \(\mathbb E e^{2t z M}\), for \(M\) with integer Gaussian masses proportional to \(e^{-tM^2}\); symmetry makes the sign irrelevant. The ratio \((\cosh(2tm z)-1)/z^2\) increases in \(|z|\), so at any \(0<|z|\le1/2\) it is bounded by \(4(\cosh(tm)-1)\). Summing the symmetric Gaussian pairs gives an excess at most \(8d(z)^2\sum_{m\ge1}e^{-tm(m-1)}\le16d(z)^2\). The lower inequality follows by symmetry. In particular \(F_t/c_t^N\le e^{-(t-C_0)E}\) on the whole torus.

## 3. Principal lifts and the quartic remainder

Fix \(K_0=100\) and let \(L=K_0s/t\). On any torus gauge point, the relation on a rectangle gives
\[
 N d(g_{ij})^2
  \le 3\!\left(p\sum_k d(g_{ik})^2+r\sum_\ell d(g_{\ell j})^2+E\right)
  \le 3(p+r+1) E .                                                       \tag{3}
\]
This follows by bounding a circle distance by the sum of the three other rectangle distances and averaging over their row and column. On \(E\le2L\), all principal lifts therefore have magnitude at most \(a_0/\sqrt t\) for a fixed \(a_0\ge1\) depending only on \(D\) (e.g. an integer with \(a_0^2\ge 24K_0(D+D^{-1}+3)\)). By taking \(T_D\) larger, assume this is less than \(1/8\). The principal lifts then belong to \(G\), since each rectangle cross difference is integral with magnitude \(<1\). Conversely, any real \(g\in G\) with \(\|g\|^2\le2L\) has the same small-coordinate property: the diagonal of the orthogonal projector onto \(G\) is \(s/N\), so \(|g_{ij}|^2\le (s/N)\|g\|^2\). Thus the low region has a unique small lift, with \(E=\|g\|^2\).

Put \(M\sim D_{\mathbb Z,t}\) and
\[
 a(t)=2t^2\mathbb E M^2,\qquad t'=t-a(t).
\]
For \(|z|\le a_0/\sqrt t\) let
\[
      R_t(z)=\log\big(\vartheta_t(z)/c_t\big)+t' z^2 .
\]
There is an absolute constant \(C_*\) (for example \(2^{20}\) with the enlarged cutoff below) such that
\[
         |R_t(z)|\le b(t) z^4,\qquad
         b(t)=C_* t^4 e^{-t+2a_0\sqrt t},\qquad t/2\le t'\le t,           \tag{4}
\]
after enlarging \(T_D\). To see this, write \(\log(\vartheta_t(z)/c_t)+tz^2=\log\mathbb E e^{uM}\) for \(u=2tz\). At \(u=0\) the first and third derivatives vanish and the second derivative is \(\mathbb E M^2\). On \(|u|\le2a_0\sqrt t\le t/2\), each absolute tilted moment of order one through four is \(O(e^{-t+|u|})\), by summing \(2\sum_{m\ge1} m^j e^{-tm^2+|u|m}\) and using \(\mathbb E e^{uM}\ge1\). The fourth derivative of the log moment is its fourth cumulant and hence \(O(e^{-t+|u|})\). Taylor's theorem gives (4); the variance at zero similarly bounds \(a(t)\). For an explicit bound, the tilted moments through order four are each at most \(301e^{-t+|u|}\), since \(\sum_{m\ge1}m^4/2^m=150\). When \(t/2\ge\log 301\) they are also at most one, and each of the at most 26 terms counted with multiplicity in the fourth cumulant is bounded by the same moment bound. This justifies the stated generous \(C_*\) after Taylor's factorial and the factor \((2t)^4\). The crucial feature is \(b(t)/(t')^2\to0\) as \(t\to\infty\), uniformly in \(p,r\).

Use a continuous cutoff \(w(E)\) equal to one on \(E\le L\), zero on \(E\ge2L\), and linear between. We will generate the positive low and high densities \(wF_t/c_t^N\) and \((1-w)F_t/c_t^N\) with one shared envelope. Under an ordinary real gauge Gaussian of density proportional to \(e^{-t'\|g\|^2}\), the probability of \(\|g\|^2>L\) is at most \(1/K_0\) by its mean \(s/(2t')\). Also
\[
                 \mathbb E\sum_{ij}g_{ij}^4
                     =\frac{3s^2}{4N(t')^2}=O_D((t')^{-2}).
\]
On the low lift the weight after the curvature adjustment is \(e^{\sum R_t(g_{ij})}\); by (4) it is at least \(1-b(t)\sum g_{ij}^4\). It follows that
\[
                   \int w(E) F_t/c_t^N\,d\mu\ \ge\ \tfrac12 B_{t'}^0     \tag{5}
\]
for sufficiently large fixed \(T_D\).

## 4. A bounded positive low proposal

Generate independent real coordinates \(U_i,V_j\) with Gaussian baseline variances \(1/(2t'r)\) and \(1/(2t'p)\). Write \(\bar V=r^{-1}\sum_j V_j\) and \(g_{ij}=U_i+V_j-\bar V\). Then \(g\) has exactly the real gauge Gaussian just used, and \(\bar V\) is independent of it with variance \(1/(2t'pr)\). This follows by splitting the column vector into its mean and its centered part; \(\|g\|^2=r\sum_iU_i^2+p\sum_j(V_j-\bar V)^2\).

Tilt the \(U_i\) baselines by \(e^{8b(t)r U_i^4}\) on \(|U_i|\le a_0/\sqrt t\), and tilt the \(V_j\) baselines by \(e^{128b(t)p V_j^4}\) on \(|V_j|\le3a_0/\sqrt t\), removing their outside mass. Use their normalized independent product as the proposal, with \(Q_\mathrm{lo}\) the product of their individual normalizers relative to the baseline. The bounds
\[
        \sum_{ij}g_{ij}^4
             \le 8r\sum_i U_i^4+128p\sum_j V_j^4 
\]
follow from \((u+v)^4\le8(u^4+v^4)\) and Jensen for \(\bar V\). Call the product tilt exponent \(J(U,V)\), including the factor \(b(t)\) as above. For each scalar, write its baseline density as proportional to \(e^{-t'h z^2}\), \(h=p\) or \(r\). On its declared cutoff, the quartic exponent is at most \(t'h z^2/2\) if \(T_D\) is large. The baseline expectation of the increase due to the tilt is at most \(O(b(t)/((t')^2h))\) by \(e^v-1\le ve^v\) and the fourth moment integral of a Gaussian with doubled variance. Each truncated normalizer is at least \(1/2\), by the original Gaussian mass in its cutoff, and their product is at most
\[
          \exp\!\left(O\!\left(\frac{b(t)}{(t')^2}(p/r+r/p)\right)\right)\le2 .
\]
Thus each scalar is itself generated with constant acceptance using the doubled-variance normal.

Accept this low proposal with probability
\[
  w(\|g\|^2)\mathbf 1_{|\bar V|\le a_0/\sqrt t}
        \exp\!\left(\sum_{ij} R_t(g_{ij})-J(U,V)\right).                  \tag{6}
\]
Only evaluate the exponent when the prefactor is nonzero. By (4) the exponential is at most one on that set. Conversely any small lift \(g\) with \(\|g\|^2<2L\) and any \(|\bar V|\le a_0/\sqrt t\) meets the proposal cutoffs: \(U_i\) is the row mean of \(g\), and \(V_j-\bar V\) is its column mean minus the grand mean. Let \(p_\mathrm{av}\ge1/2\) be the independent Gaussian probability of this mean cutoff. Integrating out the mean therefore shows that the accepted low density is the desired density \(wF_t/c_t^N\) divided by the known envelope integral
\[
                        C_\mathrm{lo}=B_{t'}^0 Q_\mathrm{lo}/p_\mathrm{av}
                              \ \le\ 4 B_{t'}^0.                         \tag{7}
\]
In particular using the original curvature \(t\) is not necessary. Even when the per-entry quadratic correction is small, using \(t\) throughout would pay a ratio exponential in \(s\) at a fixed \(t\); adjusting that curvature and distributing the fourth powers are what keep (7) bounded relative to the mass in (5).

## 5. Positive high proposals and all-precision implementation

For each anchor \(j\), take principal representatives in its chart from §2 and write
\[
 S_j=r\sum_i x_i^2+p\sum_{\ell\ne j}v_\ell^2 .
\]
At least one \(j\) satisfies \(S_j\le5E\). Choose a column with \(\sum_i d(g_{ij})^2\le E/r\), which ensures the first term is at most \(E\). For each \(\ell\), bound \(d(v_\ell)^2\le 2d(g_{i\ell})^2+2d(g_{ij})^2\) for every \(i\); averaging and summing proves the bound \(4E\) for the second term. For \(E\ge L\) define the continuous weights
\[
              h_j=\frac{(6E-S_j)_+}{\sum_{\ell}(6E-S_\ell)_+}.
\]
The denominator is at least \(E\), the weights sum to one, and \(h_j>0\) only where \(S_j<6E\). Each density \(h_j(1-w)F_t/c_t^N\) is bounded above in the anchor cube by
\[
                 e^{-(t-C_0)L/2}\,e^{-(t-C_0)S_j/12}.                   \tag{8}
\]
This is (2) with half of the exponent paying \(E\ge L\), and the other half paying \(S_j\le6E\). The envelope is a product of ordinary Gaussians on the **whole real** anchor chart, with rejection outside the chart cube. Its integral is
\[
        C_j=e^{-(t-C_0)L/2}\,
            \big(12\pi/(t-C_0)\big)^{s/2}
                     (r^p p^{r-1})^{-1/2}.
\]
The sum over all \(r\) anchors, divided by \(B_t^0\), is at most
\(\sqrt r\,24^{s/2}e^{-K_0s/4}\le1\) when \(t\ge2C_0\), and \(B_t^0\le B_{t'}^0\). Use the \(j\)-th high proposal with ordinary acceptance equal to its exact density divided by (8). No oracle for Gaussian lattice masses is needed. Choosing among the low and high proposals in proportion to \(C_\mathrm{lo},C_1,\ldots,C_r\) and repeating until success gives the exact continuous auxiliary density in the ideal real model. Equation (5) and the upper envelope integrals prove success probability at least \(1/10\). The high term is not thrown away when \(P\) exceeds the gauge dimension.

Here are details that turn this into a bit algorithm. Use the capped version of independent scalar Gaussian rejection in the low product and of the top-level rejection loop; a cap \(O(P+\log(N+2))\) with a sufficiently large universal factor makes the combined failure negligible compared to \(2^{-P}\). All needed scalar normalizers can be approximated with certified error \(2^{-H}\) in polynomial bit time for arbitrary \(H\):
* Gaussian integrals with a one-sided cutoff are computed in standardized coordinates. The tilted one-dimensional normalizer in §4, after standardization, has integrand \(e^{-y^2+\gamma y^4}\) on a symmetric bounded interval, with \(\gamma y^4\le y^2/2\) throughout it. Truncate additionally at \(|y|\le O(\sqrt{H+1})\) using \(e^{-y^2/2}\). On the remaining interval use the Taylor series of the exponential of the quartic, at degree \(O(H+1)\) with a sufficiently large constant. Its argument is \(O(H+1)\); the exponential Taylor remainder gives error \(2^{-H-O(1)}\) uniformly. Integrate the finite polynomial using rational endpoint enclosures. Gaussian mean-cut probabilities are the \(\gamma=0\) case.
* For \(\vartheta_t(z)\), use a principal representative of \(z\) to divide out \(e^{-t d(z)^2}\) before summation. The divided sum is bounded away from zero and its tails over \(|m|>O(H+1)\) are uniformly \(2^{-H-O(1)}\) since \(t\ge1\). The same tail estimates handle the variance in \(a(t)\). Large negative real exponents may be set to zero to the requested absolute accuracy. To compute branch probabilities use ratios, e.g. \(B_t^0/B_{t'}^0=(t'/t)^{s/2}\), not binary expansions of very small volumes. All logarithmic density comparisons and scalar normalization calculations have a polynomial bit guard in \(H,N,\log(2+t)\) and the input.
* One may generate each required normal by a finite dyadic approximation coupled to the continuous draw from uniform bits (e.g. couple the uniforms used in Box–Muller away from an exponentially small endpoint event). There are polynomially many capped draws. On bounded standardized ranges, all smooth inputs to the acceptance expressions have Lipschitz constants polynomial in \(N,1+t\), so a coordinate precision with \(H=O(P+\log(2+t)+\log(N+P+2))\) times a sufficiently large fixed factor controls the sum of acceptance errors. In the high weights one can replace the denominator by its maximum with \(L\); this does not change them on \(1-w>0\) and retains the inverse-polynomial-in-\(1+t\) Lipschitz guard. Working with clipped log acceptance exponents \(\min(0,\cdot)\) avoids ever evaluating a large positive exponent and leaves the exact ratios unchanged on their support. Squared circular distance is continuous Lipschitz even where a principal representative switches. The hard boundaries are only ordinary chart cutoffs and the scalar and mean cutoffs. Every coordinate tested against such a cutoff has density bounded by a polynomial in \(N,1+t\): the raw scalar Gaussians do, the tilted scalars are bounded by a constant multiple of doubled-variance Gaussians, and for the mean condition on all but one independent tilted variable and scale its density by \(r\). The probability of falling within a rounding margin of any cutoff is thus controlled by the same guard. Low-region membership uses a continuous taper. In particular a binary-encoded very large \(t\) does not make a required bit budget proportional to its numerical value.
* After a successful proposal, sample the \(N\) stipulated scalar conditional integer Gaussians from §2. Their real centers stay in a bounded interval in either chart. Subtract the exponent of the nearest integer before exponentiating; the resulting total mass is at least one. Truncate integer tails at \(O(P+\log(N+2))\), and approximate the resulting positive probability lists jointly to error \(2^{-P-O(1)}\). The shifted scalar law is stable under the same input precision, because after truncation the log weights and squared distance have derivatives bounded polynomially in \(N,P,1+t\). Finally compute \(\Pi X\) by exact rational row and column means. It is not necessary to output an approximation to an unquantized continuous law.

All finite categorical and Bernoulli decisions can use coupled dyadic uniform numbers, so the preceding per-decision errors and cutoff probabilities add by a union bound. Enlarging guard constants makes their sum \(<2^{-P}\). The ideal success probability is bounded below by \(1/10\); the displayed output sampler thus has worst-case polynomial bit cost after capping. For the log normalizer, if the exact envelope loop succeeds with probability \(a\), equation (1) gives
\[
       \log Z_\Lambda(t)
          =N\log c_t+\log[(C_\mathrm{lo}+\sum_j C_j)/B_t^0]+\log a .
\]
Here \(a\ge1/10\). Independent repetitions estimate it to additive \(O(\varepsilon)\) in \(O(\varepsilon^{-2}\log(1/\delta))\) trials, and all other terms can be evaluated to the stated accuracy. No deterministic bit-precision mass claim follows from this probability estimate.

## 6. Comparison with related results

[Espitau–Wallet–Yu, *On Gaussian Sampling, Smoothing Parameter, and Ideal Lattices over Cyclotomic Fields*, §2.4 and §6.2, Algorithm 5 / Corollary 2](https://eprint.iacr.org/2023/1654.pdf) give cyclotomic tensor identifications and a sampler under a width condition involving smoothing of a tensor factor and the spectral norm of the other. Those identifications are not new here. The earlier [circulation calculation](ring-lwe-codifferent-circulation-gaussian.md) handles the **dual of the projected lattice**, the zero-margin integer lattice, not its orthogonal projection quotient. The [bipartite torus calculation](bipartite-cycle-torus.md) gives a wrapped-continuous mixing profile and a zero-margin dual theta window, not a sampler of the present centered discrete **primal** law. The [mixed tower calculation](ring-lwe-mixed-tower-gaussian-stock.md) can use a fixed extension base and a vector checksum. Here both prime sizes can grow and the finite checksum enumeration would be exponential in the smaller factor dimension. The Gaussian periodization in §2 is the usual positive Villain weight (compare [Bauerschmidt, *Ferromagnetic spin systems*, §5.3.3](https://cims.nyu.edu/~bauerschmidt/teaching/math253x/spin.pdf)); the contribution here is the bounded rejection envelope from curvature matching and complete-bipartite anchors, not the periodization identity itself.

In the [PRSD reduction](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), a prescribed ideal-lattice Gaussian is a genuine classical/quantum interface. Our narrower regime on the supplied full primal ideal alone does not cover the general smoothing-width stock of that reduction, nor its initial decision oracle or quantum step. The result directly reduces the classical cost of sampling these specified narrow canonical laws across two growing field factors. Nothing in the construction infers a center from data. The accompanying finite verifier exercises chart geometry and arithmetic bounds; the positive envelopes and precision analysis above are the proof.
