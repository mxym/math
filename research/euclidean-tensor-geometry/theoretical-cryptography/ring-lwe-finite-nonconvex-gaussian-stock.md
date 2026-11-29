# High-accuracy Gaussian stock with finitely many nonconvex auxiliary directions

A useful condition for sampling a given lattice Gaussian requires its continuous theta mixture to be globally log-concave. This can fail for *every* diagonal reference, even on a given principal dyadic ideal at the spherical width used by a Ring-LWE proof. We give a different sampling condition: a fixed number of possibly nonconvex directions are allowed. The other directions need only be well behaved after conditioning. The loss is exponential in the number of exceptional directions, not in the desired number of accuracy bits. No discrete Gaussian stock, partition-function oracle or hidden input is supplied.

## 1. The certificate

All coordinates below are specified by the input. Let \(Q\succ0\) be a rational \(N\times N\) matrix, \(c\in\mathbb Q^N\), and \(D=\operatorname{diag}(d_i)\succ0\) a positive rational diagonal with \(Q\preceq D\). Set \(V=Q^{-1}-D^{-1}\). Write
\[
 \phi_d(x)=\sqrt d\sum_{j\in\mathbb Z}e^{-\pi d(j-x)^2},\qquad
 \kappa(d)=8\pi^2\sum_{j\ge1}\frac{e^{-(2j-1)\pi/d}}{(1-e^{-(2j-1)\pi/d})^2}.
\]
Use a rigorously bounded rational diagonal \(\bar K=\operatorname{diag}(\bar\kappa_i)\succ0\) with \(\bar\kappa_i\ge\kappa(d_i)\). One explicit choice is
\[
 L_0=40+\lceil\log_2(2+\operatorname{tr}V)\rceil,\qquad
 \bar\kappa_i=
 \begin{cases}
 256\cdot 2^{-\min(L_0,\lfloor 4/d_i\rfloor)},&d_i\le1,\\
 256d_i^2,&d_i>1.
 \end{cases}                                                        \tag{1}
\]
Bounds and bit evaluation for these scalar functions follow from the [spectral-theta sampling note](https://github.com/mxym/math/blob/be42f110a4f181edd50c30292df321b9bd17e9b4/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-spectral-theta-stock-sampling.md), §2 and §4.

**Theorem.** Suppose rational positive semidefinite matrices \(V_g,V_b\) and an integer \(M\ge1\) satisfy
\[
 V=V_g+V_b,\qquad
 V_g\preceq3\bar K^{-1},\qquad
 V_b\preceq3M^2\bar K^{-1},\qquad \operatorname{rank}V_b\le k.          \tag{2}
\]
There is a classical randomized bit sampler for
\[
              \Pr[X=x]\ \propto\ e^{-\pi(x-c)^{\mathsf T}Q(x-c)},
              \qquad x\in\mathbb Z^N,                                \tag{3}
\]
to TV error \(2^{-P}\). Its worst-case bit time is polynomial in the input and \(P\) for fixed \(k\) and \(M\) bounded by a fixed polynomial in the input length. More quantitatively the grid size, the only step exponential in \(k\), is at most \((N+M+P+2)^{O(k)}\); other costs are polynomial in that size, the input length, \(M\), and \(P\). The guarantee is not polynomial in \(\log M\) when \(M\) is numerically large. In particular the algorithm does not require a bound on the numerical size of a unary width or a physical coordinate.

One can also obtain (2), not merely check it, from a spectral separation in the *given* \(Q,D\). If \(\bar K^{1/2} V\bar K^{1/2}/3\) has at most \(k\) eigenvalues above \(1/2\) and its maximum eigenvalue is at most \(M^2\), a valid rational split is computable in polynomial bit time. There is no lower bound on the nonzero eigenvalues of \(V\) in this assertion. To see this, among \(N+1\) disjoint short intervals in \([1/2,3/4]\), choose a midpoint with empty guarded neighborhood, using eigenvalue approximations at error \(1/(1000(N+1))\). For equally spaced midpoints separated by \(1/(4(N+1))\), at most one is excluded by each approximate eigenvalue if the exclusion radius is \(1/(20(N+1))\). Thus one cut has inverse-polynomial distance from the actual spectrum. The eigenspace \(U\) above the cut has dimension at most \(k\). For an exact orthonormal basis matrix of \(U\), the column matrix \(R=\bar K^{1/2}U\) gives the desired split via
\[
 V_b=VR(R^{\mathsf T}VR)^{-1}R^{\mathsf T}V,\qquad V_g=V-V_b.          \tag{4}
\]
With exact \(R\), this removes the top part of the eigenspectrum of \(\bar K^{1/2} V\bar K^{1/2}\). For a rational approximation \(R\), both matrices in (4) remain positive semidefinite: \(V_b=V^{1/2}P V^{1/2}\), where \(P\) is the orthogonal projector onto the range of \(V^{1/2}R\). Also \(V_b\preceq V\). At the exact \(R\), the least eigenvalue of \(R^{\mathsf T}VR\) is greater than \(3/2\) on its actual exceptional subspace, and the residual upper spectrum after normalization by \(3\) is at most \(3/4\). The margins persist at polynomial-bit precision. For example one may approximate the spectral projector by a polynomial sign approximation on the two separated spectral intervals, extract \(k\) stable spanning vectors by pivoted orthogonalization, and approximate the square roots in \(\bar K^{1/2}\). The use of a polynomial approximation here is in the stipulated polynomial numerical range of \(M\). Alternatively use certified symmetric eigenspace approximation with the same inverse-polynomial cut gap. All rational matrix magnitudes and the inverses of positive entries in \(\bar K\) have polynomial integer-bit bounds; multiplication and (4) therefore need only polynomially many guard bits. Exact rational PSD checks certify the final split. With no exceptional eigenspace take \(V_b=0\).

## 2. Exact latent law and the conditional sampler

Use independent standard real Gaussians \(w\in\mathbb R^a\), \(v\in\mathbb R^\ell\), where \(a=\operatorname{rank}V_g\le N\), \(\ell=\operatorname{rank}V_b\le k\), and \(B_jB_j^{\mathsf T}=V_j/(2\pi)\) for \(j=g,b\). Zero-dimensional blocks are allowed. The ordinary Gaussian convolution with \(D^{-1}/(2\pi)\) gives the positive joint representation of (3): draw \((w,v)\) with density proportional to
\[
        \gamma_a(w)\gamma_\ell(v)e^{J(w,v)},\qquad
 J(w,v)=\sum_i\log\phi_{d_i}\big(c_i+(B_gw+B_bv)_i\big),               \tag{5}
\]
then draw independent integer Gaussians of precisions \(d_i\) and the displayed shifts. Curve signs are not assumed to cancel. The theta product gives \(|(\log\phi_d)''|\le\kappa(d)\) and \(|(\log\phi_d)'|^2\le64\kappa(d)\) in the normalization above. Thus in (2) the derivatives of \(J\) in the two blocks have Euclidean norms bounded by \(8\sqrt N\) and \(8M\sqrt N\), respectively. Its Hessian in the \(w\)-block has norm at most \(3/(2\pi)<1/2\), globally for every \(v\). There is no joint convexity assumption on (5).

For fixed \(v\) available in the computation define \(f_v(w)=J(w,v)-J(0,v)\). For \(0\le t\le1\), the full conditional with density proportional to \(\gamma_a(w)e^{t f_v(w)}\) has negative log-potential with Hessian between \(I/2\) and \(3I/2\), and \(|f_v(w)|\le8\sqrt N\,\|w\|\). It has tails at most \(e^{C N-R^2/8}\) outside radius \(R\), and can be sampled at high accuracy uniformly in \(v,t,c\). Here and below \(C\) denotes a numerical constant. For completeness the proximal two-block chain used in §3–4 of the spectral-theta note applies with exactly these uniform bounds: it starts from a narrower standard Gaussian with density ratio \(e^{O(N)}\), uses \(y=w+\sqrt h\,Z\), then the log-concave conditional with added quadratic \(\|x-y\|^2/(2h)\). That conditional is obtained by tangent Gaussian rejection, with expected acceptance bounded below when \(h^{-1}=O(1+N+R^2)\) is chosen sufficiently large and \(\|y\|\le R\). The [Chen–Chewi–Salim–Wibisono proximal theorem, Theorem 4](https://proceedings.mlr.press/v178/chen22c/chen22c.pdf) applies with Poincaré constant at most two (also by Brascamp–Lieb). Thus polynomially many bounded updates suffice even when the sample precision is exponential in \(P\). Outside the radius, caps and Gaussian tails are accounted for in TV, not by omitting a fixed-mass set.

Fix an integer \(R=C(N+M+P+2)^2\) with a large absolute \(C\), and use boxes \([-R,R]\) in all latent coordinates. Their complement under the joint law (5) has mass below \(2^{-P-20}\). Indeed \(J(w,v)-J(0,0)\) is bounded in absolute value by \(8\sqrt{N(1+M^2)}\|(w,v)\|\), Jensen gives a lower bound on its exponential integral, and completing a square against the Gaussian gives this tail. The truncated \(w\) conditional at every \(v,t\) is obtained by rejecting outside its box from the full conditional in this paragraph; it has acceptance at least \(1/2\) uniformly. If a sharper per-call precision than \(2^{-P}\) is needed, the box is unchanged: the rejection is part of the desired conditional and all the conditional simulation caps can instead use the sharper auxiliary precision. Let \(\gamma_a^R\) be the standard Gaussian conditioned on its box. Put \(Z(v)=\mathbb E_{\gamma_a^R} e^{f_v(W)}\). On the box, \(|f_v|\le B:=1+8NR\).

## 3. A positive partition ratio, and the coarse outer grid

For a chosen \(v\), independently draw \(W_0,\ldots,W_{m-1}\) from the truncated \(w\) conditionals at temperatures \(j/m\). The positive random ratio
\[
 U(v)=\exp\left(\frac1m\sum_{j=0}^{m-1} f_v(W_j)\right)
\]
has expectation exactly \(Z(v)\): by independence each exponential increment contributes the ratio of adjacent normalizers and these telescope. This is the independent-exact-draw form of [Neal's annealed importance sampling identity](https://arxiv.org/abs/physics/9803008). Independence is used at *every* temperature, with new draws also for each use of \(U\).

Let \(L=\log U\). Hoeffding's lemma gives
\(\mathbb E e^{s(L-\mathbb EL)}\le e^{s^2B^2/(2m)}\), all real \(s\). Hence
\[
 0\le\log Z(v)-\mathbb EL\le B^2/(2m),\qquad
 \mathbb E[U(v)^2]/Z(v)^2\le e^{2B^2/m}.                              \tag{6}
\]
Uniformly in \(v\), for \(m\ge2^{12}B^2(H+1)\) the probability that
\(|L-\log Z(v)|>1/8\) is at most \(2^{-2H-10}\). Cauchy–Schwarz and (6) also give \(\mathbb E[(U/Z)\mathbf1_{\{L-\log Z>1/8\}}]\le 2^{-H-4}\). These are two distinct uses of the concentration estimate. Bounding the probability of clipping alone would not suffice for the second one.

Ignoring an overall constant, the \(v\) marginal of the joint box law is
\[
 A(v)=e^{-\|v\|^2/2+J(0,v)-J(0,0)} Z(v).
\]
For \(v\) in its box \(\log A\) is Lipschitz with constant \(R\sqrt \ell+8M\sqrt N\). In fact the pointwise bound on \(J(w,v)-J(w,v')\) transfers directly through the integral in (5). Partition the box into equal-volume rational cubes with Euclidean diameter at most the inverse of eight times this constant (using 1 if the constant is zero). Use one reference \(v_j\) in each cube. This costs \((N+M+P+2)^{O(k)}\) cells, not a mesh of size \(2^{-P}\). At each reference make a fresh estimate \(\widehat A_j\) by replacing \(Z(v_j)\) by a copy of \(U(v_j)\). By taking \(H\ge P+\lceil\log_2(2+\#\text{cells})\rceil+20\) the event that **all** reference log-weights are within \(1/8\) of their true values has probability at least \(1-2^{-P-10}\).

Conditional on those reference estimates, choose a cell with weights \(\widehat A_j\) and a uniform point \(v\) in that cell. On the good reference event, \(A(v)/\widehat A_j\in[e^{-1/4},e^{1/4}]\). Form a fresh estimate \(\widehat A(v)\) via \(U(v)\) as before and accept the point with probability
\[
                         \min\{\widehat A(v)/(2\widehat A_j),1\}.      \tag{7}
\]
Without clipping, the *expected* accept probability is \(A(v)/(2\widehat A_j)\). Clipping changes this by at most \(2^{-H-4}A(v)/(2\widehat A_j)\): clipping implies \(\log U(v)-\log Z(v)>\log2-1/4>1/8\), so use the **weighted** tail bound. The ideal average acceptance is bounded below by a positive numerical constant for sufficiently large \(H\). The conditional output law of \(v\) is therefore within \(O(2^{-H})\) TV of the box marginal \(A(v)\,dv\) divided by its integral. Cap the trials at \(O(P+1)\). After an acceptance, draw the \(t=1\) truncated \(w\) conditional *independently* of the weight estimator. Conditional independence is necessary here: reusing an estimator draw would weight its sample. Finish with the scalar Gaussian draws in (5). This proves the ideal-real claim, including a good event and caps. For \(\ell=0\) there is no grid and the conditional sampler suffices.

The coarse estimates alone are only constant-relative-accuracy estimates. High accuracy comes from the new, positively clipped and nearly unbiased accept coin, not treating coarse estimated weights as exact normalizers or using \(2^{P}\) independent estimates.

### Bit model

Factor \(V_j\) by rational LDL and evaluate square roots and \(1/\sqrt{2\pi}\) to finite precision. The size in bits of the rational factorizations, including integer parts, is polynomial by determinant bounds. The scalar theta log-values and first derivatives, by Fourier expansion for \(d_i\le1\) or closest-term extraction and real-space exponential tails for \(d_i>1\), have bit-polynomial evaluation at a known rational argument. The extraction matters when a log-value is negative of exponential magnitude. Gaussian generation and each proximal conditional can use the same finite-bit coupling as in the cited spectral-theta note: truncate the Gaussian uniform quantiles and the number of rejection comparisons with total small error, then compare the ideal probabilities and the dyadic ones on the same independent uniforms. This yields a real-valued ideal outcome of a polynomial-length chain of law within the required TV of the target, coupled to a dyadic outcome of Euclidean error arbitrarily \(2^{-b}\) except on a prescribed small failure probability. The statement is a coupling in Euclidean distance, **not** a TV comparison of continuous and dyadic laws. For the box tests, the stationary density of any conditional \(\gamma_a e^{t f_v}\), relative to a broader standard Gaussian, is bounded by \(e^{O(N)}\) by the Lipschitz bound and Jensen. The mass of the \(2^{-b}\)-neighborhood of any of the \(2a\) faces is at most \(e^{O(N)} a\,O(2^{-b})\). This, together with the ideal chain's TV error, permits the same coupling across the box decisions.

There are polynomially many calls after the grid and all caps are fixed. Choose each conditional approximation error, each Gaussian quantile-tail failure and each uniform comparison error smaller than \(2^{-P-20}\) divided by an upper bound for the total count. Changes to coordinates of size \(2^{-b}\) in the inputs \(v,w\) change the log-weights by \(2^{-b}\) times the displayed Lipschitz bounds; changes to the conditioning input \(v\) change the normalized \(w\) density by at most the exponentiated two-sided uniform log bound. Thus these comparisons also hold for adapted \(v\). Approximate the categorical probabilities by exponentiating log-weights relative to their maximum, discarding only the guaranteed tiny absolute tail. The map \(s\mapsto \min(e^s,1)\) in (7) is 1-Lipschitz, so approximation of its **log** ratio is safe even above the clipping point. Finally, changing a scalar shift by \(\delta\) changes its integer law by at most \(C(1+d_i)|\delta|\) in TV: differentiate the normalized masses and use \(\mathbb E|X-u|\) from the unary Gaussian, or the standard bounded unary moments after reducing the center modulo one. Thus evaluating \(B_g,B_b\) and the final shifts takes only polynomially many guard bits even if the physical matrices are numerically large. A union bound and the \(2^{-P-20}\) truncation/error slack yield \(2^{-P}\) TV for the final discrete output. None of the caps requires a number of steps polynomial in \(2^P\).

## 4. A dyadic ideal family within the original spherical stock condition

This example tests whether allowing exceptional directions adds anything at a spherical width actually used by the original proof. It also separates the new criterion from both old whole-latent convexity and the Gram–Schmidt mass budget in the stated basis. It is a family of **supplied** ideals, not a model for the distribution of arbitrary ideals.

Let \(n\) tend to infinity through powers of two, \(\zeta\) have order \(2n\), and \(R_0=\mathbb Z[\zeta]\). Let \(F\) be the normalized odd-root Fourier matrix with entries \(n^{-1/2}\zeta^{(2i+1)j}\), where \(0\le i,j<n\). There is a conjugation-invariant partition of the \(n\) frequencies into two sets \(S,T\) such that
\[
         \min\{\|P_SFz\|^2,\|P_TFz\|^2\}\ \ge\ \|z\|^2/16
       \quad\text{whenever}\quad |\operatorname{supp}z|\le h_n
       :=\lfloor n/(\log n)^6\rfloor .                                \tag{8}
\]
Indeed assign each conjugate pair independently with probability \(1/2\) to \(S\). Each of \(S,T\) can contain an auxiliary ordinary Bernoulli-\(1/8\) subset of all rows, with that subset's indicators jointly independent. For \(S\), on a pair placed in \(T\) choose no rows; on a pair placed in \(S\), use the product Bernoulli-\(1/8\) distribution with each nonempty outcome's probability doubled and the remaining probability on empty. The probabilities are legitimate since \(2(1-(7/8)^2)<1\). The roles are reversed for the auxiliary subset of \(T\). [Rudelson–Vershynin, Theorem 3.4, Eq. (8)](https://public.websites.umich.edu/~rudelson/papers/convex-relaxation.pdf) applied to each marginal subset gives normalized compressed-Gram deviation at most \(1/2\) with probability \(1-o(1)\), by taking their expectation bound \(1/\sqrt{\log n}\) and using Markov. The expected cardinality \(n/8\) exceeds the required \(O(h_n\log^5 n)\). Multiplying an ordinary Fourier matrix on the right by a diagonal phase does not change support or length. The two events need not be independent. Containment in the two row sets gives (8). This use of the theorem is an existence argument; the sampling algorithm does not have to test a restricted isometry promise.

Choose one conjugate pair \(E\subset S\). Supply a nonzero \(g\in\mathbb Q(\zeta)\), in rational power coordinates, with squared absolute values at the embeddings
\[
 |\sigma_j(g)|^2=
 \begin{cases}
 1+O(n^{-1}), &j\in T,\\
 n^{-1/1000}(1+O(n^{-1})), &j\in S\setminus E,\\
 n^{-1/10}(1+O(n^{-1})), &j\in E .
 \end{cases}                                                        \tag{9}
\]
This is possible with polynomial-size rational data. Take the inverse odd-root transform of the desired positive embedding magnitudes, with conjugate coordinates equal; the resulting coefficient vector is real. Round each to a rational mesh with denominator a power of two larger than \(n^4\). Each embedding incurs at most \(n\) times the coefficient error, giving the claimed relative errors. All \(g\zeta^j\) are a given exact rational basis for \(I=gR_0\). In that basis the rational trace Gram matrix is \(G=nF^*\operatorname{diag}(|\sigma_i(g)|^2)F\), real symmetric negacyclic. Set
\[
 r^2=n\log_2(n)/1000,\qquad Q=G/r^2,\qquad D=(2n/r^2)I_N,\quad N=n.
\]
Here \(d_i=2000/\log_2 n\) and \(r^2\) is rational. For large \(n\), (1) gives \(\bar\kappa(d_i)=O(n^{-1/500})\); its cut \(L_0\) does not intervene, since \(\operatorname{tr}V\gg n\). Outside \(E\), eigenvalues of \(V\) are \(O(n^{1/1000}\log n)\), so the normalized good spectrum tends to zero. The exceptional two-dimensional real spectrum is at most \(O(n^{1/10}\log n)\) before multiplying by \(\bar\kappa\), so \(M=n\) is more than sufficient. Formula (4) proves existence and computability of the *rational* split (2); merely using an irrational spectral projector as exact input would not suffice.

**The actual smoothing condition.** Uniformly for \(2\le q\le(\log n)^{1/4}\) (eventually), put \(s=r/(\sqrt2 q)\). The squared dual norm for the integer vector \(z\) is \(z^{\mathsf T}G^{-1}z\). For nonzero inputs of support at most \(h_n\), (8) and (9) yield
\[
 s^2 z^{\mathsf T}G^{-1}z\ \ge\ (s^2/n) n^{1/1000}\|z\|^2/32 .
\]
The contribution of all these vectors to the dual theta tail is bounded by the whole product-lattice theta at that coefficient minus 1; it is \(e^{-\Omega(n^{1/1000})}\). For the other vectors use \(G\preceq2nI\). The scalar positive-coordinate dual weight sum is at most \(C\exp(-\pi s^2/(2n))\le C\exp(-c\sqrt{\log n})\). Grouping by support gives an upper bound
\[
 \sum_{j>h_n}\left(\frac{Cen}{j}e^{-c\sqrt{\log n}}\right)^j
       \le e^{-\Omega(h_n\sqrt{\log n})}.
\]
Constants in these asymptotics need not be large, only positive and independent of the allowed \(q\). These two estimates give \(r\ge\sqrt2 q\,\eta_\epsilon(I)\) for a negligible \(\epsilon\) of the form \(e^{-c_0 n^{1/1000}}\). [Peikert–Regev–Stephens-Davidowitz (PRSD), Definition 2.4](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) explicitly permits unspecified negligible smoothing error. The example does not assert this radius at every stricter error function. The range allows \(q\to\infty\), but is not the full modulus range of the source.

**Where the old two tests fail.** The least scalar majorant \(D_*=d_*I\) has \(d_*=\lambda_{\max}Q\ge n/(2r^2)\). On \(E\) the covariance surplus \(Q^{-1}-d_*^{-1}I\) is \(\Omega(n^{1/10}r^2/n)\), while \(\kappa(d_*)\ge8\pi^2 e^{-\pi/d_*}\ge8\pi^2 e^{-2\pi r^2/n}\). Their product tends to infinity. The [transitive diagonal-recognition theorem](https://github.com/mxym/math/blob/b3da10f2e9d825a8a340934003ded2527f8af210/research/euclidean-tensor-geometry/theoretical-cryptography/gaussian-spectral-diagonal-recognition.md) says on this signed-cyclic chart that a nonscalar diagonal cannot improve the whole-latent convexity test over \(D_*\). Thus **every** diagonal reference fails that test on the given chart. Further, for any ordering of \(g\zeta^j\), the first \(h_n\) Gram–Schmidt lengths satisfy \(\beta_j^2\ge n/32\): every vector involved in those projections has support at most \(h_n\) and the coefficient of the projected column is one, so use the lower bound on \(T\) in (8). The [earlier GS mass budget](https://github.com/mxym/math/blob/e4789b482c1cdbb18de587e62ae51b6ae42e8cf7/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-determinant-compatible-gaussian-stock.md), evaluated at the displayed \(r\), is at least
\[
 \sum_j\log\Theta(r/\beta_j)\ge h_n n^{-1/3}
\]
for large \(n\), since \(32\pi/(1000\log2)<1/3\) and \(\log(1+2u)\ge u\) for sufficiently small \(u>0\). This compares the stated criteria and this monomial chart, not all algorithms or all alternative bases.

**Reduction interface.** The theorem above generates the shifted spherical Gaussian on the specified ideal at this width, including the centered one. The [single-width widening theorem](https://github.com/mxym/math/blob/b3da10f2e9d825a8a340934003ded2527f8af210/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-single-width-widened-stock.md) then supplies PRSD Definition 6.4 and Lemma 6.6's known Gaussian stock for this family at that radius. That inference uses \(r\ge2\eta_{1/8}(I)\), which follows here from \(q\ge2\) and the established smoothing. The rank-of-exception certificate need not survive widening. This removes the need to *supply* Gaussian draws on that recognized family, not the average-case decision oracle, its distinguishing advantage, the general ideal sampling problem, or the source's outer quantum reduction. No observations, unknown parameter, actual system or hidden center are used.

The source ideas in this note are the established theta augmentation and scalar curvature, the conditional log-concave sampler, annealed importance sampling, and the cited Fourier theorem. The added mechanism is the positive outer mass correction with a fixed-dimensional nonconvex block and bit precision logarithmic in the target error, plus the simultaneous genuine smoothing and failure-of-old-certificates example in a specified ideal chart. The companion standard-library script is finite arithmetic evidence for the split, ratio and clipping identities and does not implement lattice sampling or attempt to verify the asymptotic Fourier theorem.
