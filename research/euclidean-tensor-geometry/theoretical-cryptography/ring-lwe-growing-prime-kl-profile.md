# An absolute-error forward KL computation at every growing prime

The [fixed-odd KL result](ring-lwe-fixed-odd-kl-profile.md) relies on a fixed family of proper ideals. When the prime grows, that family can have exponential size, and even the average effect of rare degenerate public designs cannot be bounded by their probability times the full log alphabet size. We prove a vanishing absolute error in this case as well. The crucial two steps are to subtract the impossible zero displacement from nonzero CRT differences, and to complete degenerate public designs by adding only the missing CRT lines.

## 1. Statement

In the model and on the compact heat scale of the [growing-prime Shannon theorem](ring-lwe-growing-prime-shannon-window.md), let \(n\to\infty\) dyadic, \(q=q_n\to\infty\) any odd primes, and \(\ell\ge2\) fixed. Thus \(R=(\mathbb F_q)[X]/(X^n+1)\), \(N=\ell n\); public rows are independent uniform ring elements; the **specified** input law is uniform on \(R\); noise has the same scalar wrapped heat \(t\) independently in all \(N\) coordinates; and \(tq^{2/\ell}/\pi\) belongs to a fixed compact subinterval of \((0,\infty)\). Write \(F_{A,t}\) for the resulting forward law, \(G_t\) for the product grid-phase reference, \(X=-\log p_t(J\mid U)\) for scalar digit surprisal given its phase, and
\[
 \tau=(\ell-1)n\log q,\qquad T=\tau-\sum_{i=1}^N X_i,\qquad
 z_n=\frac{\tau-N\mathbb E X}{\sqrt{N\operatorname{Var}X}} .
\]
Let \(h(a)=a\log a\) with \(h(0)=0\), and let \(\Phi\) be the standard normal CDF. Then, without any design conditioning in the statement,
\[
 \mathbb E_A\left|
  D(F_{A,t}\|G_t)-\mathbb E T_+-h(\Phi(-z_n))
             \right|\longrightarrow0.                            \tag{1}
\]
The convergence is sequentially uniform on the specified heat scale and includes \(z_n\to\pm\infty\). In particular the correction is absolute order one at the Shannon window, not a relative precision statement about the leading term, which is of order \(\sqrt n\) there.

For rational \(t\) and requested precision \(\varepsilon\), a deterministic calculation gives the estimator in (1) with extra error at most \(\varepsilon+o(1)\), in time polynomial in \(n\), \(\log q\), the input bit length and \(1/\varepsilon\), for fixed \(\ell\) and heat interval. The additional \(o(1)\) in the calculation is superpolynomially small in the fast-prime case below and zero in the slow case. This is a numerical guarantee for an aggregate of a completely known Gaussian forward law on typical fixed public designs; it is not arbitrary-point density evaluation, a decision test, input inference, or a classical or quantum solver. There is no practical scheme or parameter claim.

## 2. High-score terms: subtraction of the impossible zero

Use the notation of the growing-prime Shannon theorem: \(R=\mathbb F_Q^g\), \(f=\operatorname{ord}_{2n}(q)\), \(g=n/f\), \(Q=q^f\ge2n+1\), and \(g\le q+1\). Temporarily condition on the public column being nonzero at each CRT slot, so the conditional public vectors are independent uniformly random nonzero vectors in \(\mathbb F_Q^\ell\). For each phase \(u\), the product digit law \(p_u\) pushes to \(R^\ell/C_A\), \(C_A=\{As:s\in R\}\), with \(M=e^\tau\) quotient elements. The joint reference \(Q_0\) has the actual phase marginal and conditionally uniform quotient. The quotient likelihood ratio at the image of a digit tuple \(x\) is
\[
                 L_A(u,[x])=M\sum_{v\in R}p_u(x+Av).               \tag{2}
\]
Here \(\log(Mp_u(x))=T\) at the actual noise pair \((u,x)\). Relative entropy descends exactly to this likelihood ratio since conditional forward and reference measures are both constant within each image coset.

For a set \(B\) of retained CRT slots, let \(I_B\) be the ideal zero on \(B\); put \(s=g-|B|\), \(\tau_B=(\ell-1)|B|\log Q\) and \(T_B=\tau_B+\log p_{u,B}(x_B)\). There are \((Q-1)^s\) differences \(v\) zero exactly on \(B\). On each remaining slot, \(Av\) is uniform among the nonzero tuples in \(\mathbb F_Q^\ell\), independently. Set \(c=(1-Q^{-1})/(1-Q^{-\ell})\le1\). For \(s>0\) the contribution of this sector to the public mean of (2) is bounded both by \(c^s e^{T_B}\) and by
\[
      c^s Q^{-(\ell-1)s} e^T (e^{\mathcal L_B}-1),\qquad
      e^{\mathcal L_B}=\frac{p_{u,B}(x_B)}{p_u(x)} .                \tag{3}
\]
Indeed the sum over the possible displacements on the \(s\) active slots is at most the entire congruence fiber mass minus \(p_u(x)\): the displacement zero is excluded even after all other support restrictions are relaxed. The factor before the mass is \(M (Q-1)^s/(Q^\ell-1)^s\). Keeping the minus one in (3) is essential, since \(g/Q\) need not go to zero when \(\ell=2\).

Put \(b_0=1/(24\ell)\). The contribution of all proper sectors other than near-full \((1\le s\le b_0g)\) is bounded by an absolute constant (depending on \(\ell\) and the heat scale) uniformly over \(u,x\) for all large \(n\). To check this using the previously proved lattice estimates, for the low projections \(|B|\le b_0g\), the centered shifted-character bound gives \(p_{u,B}(x_B)\le Q^{-\ell|B|}(1+o(1))\) in the fast-prime case, uniformly. Summation uses \(\sum_B Q^{-|B|}\le e^{g/Q}\le e^{1/2}\). In the slow-prime case the bound is \(Q^{-\ell|B|}\exp(C n e_q)\) for nonempty \(B\), with \(e_q\le C\exp(-c_1 q^{c_2})\), \(c_1,c_2>0\), by the repeated base lattice; their sum is at most \(\exp(C n e_q)((1+Q^{-1})^g-1)=o(1)\) because \(\log Q\ge n\log q/(q+1)\) and \(e_q=o(\log q/q)\). Empty \(B\) contributes at most 1. For the middle projections \(b_0g<|B|<(1-b_0)g\), the same dimension-normalized theta estimate bounds \(T_B\le-c_3 n\log q\) uniformly, even after \(2^g\) terms. These bounds are exactly the estimates in §§3–4 of the growing-prime Shannon theorem. The split is called fast if \(q\ge(\log n)^{20\ell}\) and slow otherwise.

The near-full terms of (3) satisfy
\[
 R_u(x):=\sum_{1\le g-|B|\le b_0g}
              Q^{-(\ell-1)(g-|B|)}(e^{\mathcal L_B}-1),\qquad
                         \mathbb E_{u,x}\log(1+R_u(x))=o(1).      \tag{4}
\]
For the proof, the Gaussian affinity bound in §3 of the growing-prime theorem gives
\[
       \mathbb E\sqrt{e^{\mathcal L_B}-1}
             \le\Theta_{L_{I_B}}(\pi^2/(4q^2t))^\ell-1 .
\]
Here \(L_{I_B}\) is the integer coefficient preimage of \(I_B\). It follows directly by bounding the square root of the sum of nonzero shifted likelihood ratios by the sum of their square roots; each mean is a wrapped Gaussian affinity bounded by the unfolded Gaussian affinity sum. This uses the true joint phase/digits, which are unchanged in phase by every shift. The normalized lattice heat is at least \(c_4 q^{d_\ell}\), \(d_\ell=2/\ell-2b_0\). The cited reverse-Minkowski bounds give, uniformly in these sectors, \(C e^{-c_5 q^{d_\ell}}\) in the fast case and \(\exp(Cn e_q)\) in the slow case, with \(e_q=o(\log q/q)\). Since \(\log(1+x)\le2\sqrt x\), it remains to multiply each bound by
\[
             \sum_{s\ge1}\binom gs Q^{-(\ell-1)s/2}
                            =(1+Q^{-(\ell-1)/2})^g-1 .
\]
For fast primes its growth is bounded by \(\exp(C\sqrt q)\) for \(\ell=2\) using \(Q\ge2g\) and \(g\le q+1\). This is beaten by \(e^{-c_5 q^{d_2}}\) since \(d_2>1/2\). For \(\ell\ge3\) the factor is bounded. For slow primes the factor is \(O(g Q^{-(\ell-1)/2})\); together with the repeated-base bound this tends to zero. This proves (4). Combining the sectors yields the pointwise-in-\((u,x)\) public expectation bound
\[
               \mathbb E_A L_A(u,[x])\le e^T(1+R_u(x))+C.        \tag{5}
\]

## 3. KL slicing and removal of the public conditioning

Take \(\gamma=\log(n+1)\). The growing-prime Shannon theorem, §§2–4 and 6, constructs the light subprobability, obtained by retaining \(T\le-\gamma-C_*\) and then trimming the indicated proper-ideal tails. Let \(r_A\) be its quotient density with respect to \(Q_0\), and let \(c_u\) be its conditional mass. The established conclusions we use are:
\[
 \mathbb E_A \int(r_A-c_u)^2\,dQ_0=o(1),\quad
       \mathbb E_u|c_u-\Phi(-z_n)|=o(1),                            \tag{6}
\]
and the additional trimming costs \(o(1)\) mass. In particular the first statement uses exact CRT collision identity normalization, including the nonempty low projections when their total weight is not negligible. It is stronger than just small TV. The second uses uniform conditional scalar moments of Gaussian lifts and the vanishing phase-to-phase variation of the conditional mean. In that earlier proof both claims are stated by subsequences with \(z_n\) converging in the extended line; (6) follows for the displayed varying \(z_n\) by subsequence compactness.

Let \(s_A\) be the quotient density of the untrimmed heavy event \(T>\gamma\), and \(m_A=L_A-r_A-s_A\). Their phase marginal is not changed by the quotient. The heavy support has \(Q_0\)-mass at most \(e^{-\gamma}\) for every public design in this conditional setting, by counting heavy digit atoms separately at each phase. The total mass of \(m_A\) is \(o(1)\); it consists of the middle band \(-\gamma-C_*<T\le\gamma\) of mass \(O((1+\gamma)/\sqrt n)\) and the extra trimming on its lower side. The band bound follows from Berry–Esseen, using the uniformly bounded centered third moments and variance tending to \(1/2\) in the scalar calculation of the growing-prime theorem.

The low integral \(\int r_A\log L_A\) differs from \(\mathbb E_u h(c_u)\) by \(o(1)\) in public mean absolute error. Indeed (6) and \(|h(x)-h(y)|\le C(|x-y|^{1/2}+|x-y|^2)\) for \(x\ge0, y\in[0,1]\) control \(\int h(r_A)\). Middle contamination costs at most the middle mass. Heavy contamination costs at most \(2(\int_{\{s_A>0\}}r_A)^{1/2}\) by the square-root log bound and Cauchy–Schwarz; (6) and the support bound force this to zero in mean. As in the fixed-odd proof, each contamination increases the log, so these are bounds on absolute error.

On heavy draws, the self term \(e^T\) is present, and (5) followed by Jensen gives
\[
           0\le \mathbb E_A(\log L_A(u,[x])-T)
                      \le \log(1+R_u(x)+C e^{-\gamma}).
\]
Integrating uses (4), so the heavy contribution equals \(\mathbb E[T1_{\{T>\gamma\}}]+o(1)\) in mean absolute error. The difference from \(\mathbb E T_+\) is at most \(\gamma\Pr(0<T\le\gamma)=o(1)\). There is no need to multiply the extra-trimming probability by \(n\log q\).

For precisely that reason, we treat the middle negative and positive logs separately. If \(m_A\) has mass \(a=o(1)\), then, since \(0\le m_A\le L_A\),
\[
            \int m_A(\log L_A)_-\,dQ_0\le a\log(1/a)
\]
for sufficiently small \(a\). To see this, on \(L_A<1\) bound by \(m_A\log(1/m_A)\) and apply concavity after setting the subdensity zero elsewhere; \(x\log(1/x)\) is increasing up to \(e^{-1}\). For the positive log, (5) implies
\[
          \mathbb E_A (\log L_A(u,[x]))_+
                 \le \log(1+C+e^T)+\log(1+R_u(x)).
\]
The second term has expectation \(o(1)\) by (4). The first costs \(O(\gamma(1+\gamma)/\sqrt n)\) on the true middle band, and \(O(1)\) times the \(o(1)\) added-trimming probability on its lower side. Thus the middle integral has mean absolute error \(o(1)\). This proves (1) conditional on nonzero CRT columns, by (6) and uniform continuity of \(h\) on \([0,1]\).

For the unconditioned public distribution, couple every \(A\) with \(A'\) obtained by replacing each simultaneously zero CRT column with an independent uniform nonzero one. The completion has exactly the conditioned distribution. If \(d\) slots are replaced, \(C_A\subseteq C_{A'}\) with index \(Q^d\). The forward law of \(A'\) is obtained by uniformly mixing \(Q^d\) grid translates of \(F_{A,t}\), and each translate has the same relative entropy to \(G_t\), since \(G_t\) is grid-translation invariant. The entropy of the mixing label gives
\[
           0\le D(F_{A,t}\|G_t)-D(F_{A',t}\|G_t)\le d\log Q .
\]
Indeed the average of the component divergences equals the divergence of their mixture plus the mutual information between label and output. Here \(\mathbb E d=gQ^{-\ell}\), so the mean error is \(o(1)\) even when \(\ell=2\) and many CRT factors are linear. This verifies (1) without the conditioning.

## 4. Deterministic numerical evaluation

For slow primes, \(q\le(\log n)^{20\ell}\), so the positive scalar density and log evaluations, and uniform bounds on \(X\) and its derivative as a function of the phase for each digit, have polynomial scale in \(n\). More explicitly, at \(t\asymp q^{-2/\ell}\), the nearest-lift Poisson formula gives \(|\log f_t|=O(t^{-1}+|\log t|)\) and \(|(\log f_t)'|=O(t^{-1})\), uniformly on the circle. The latter is the Gaussian-weighted mean displacement divided by \(t\), whose magnitude is bounded using a nearest period lift and a Gaussian tail. The folded density \(f_{q^2t}\) and its derivative are uniformly bounded for large \(q\), with positive lower bound. Thus \(-\log p_t(j\mid u)\), its derivative, and the joint density of \((u,j)\) and its derivative are bounded in magnitude by a fixed polynomial in \(q\). The required scalar values are computed by normalizing the Gaussian lift around its nearest term, so even exponentially small probabilities do not cause a numerical division problem. For the folded density the Fourier series is rapidly convergent. A mesh with inverse-polynomial spacing computes the scalar moments to the precision required for \(z_n\). Rounding scalar costs then taking their \(N\)-fold finite-grid convolution, as in the fixed-odd KL note, computes \(\mathbb E T_+\) to \(\varepsilon\): the mesh is refined by the polynomial bounds above, and one pays at most \(N\) times the scalar cost error and \(N\) times the scalar TV error times the maximum payoff. The number of digit types \(q\), the magnitude of the costs, and the number of rounded sum states are polynomial in this case. Important here is the exact scalar entropy, not its leading \(q\to\infty\) equivalent, because it is multiplied by \(N\).

For fast primes, the scalar coupling in §5 of the growing-prime theorem approximates \(X\) in \(L^1\) by \(\frac12\log(q^2t/\pi)+\frac12\chi_1^2\), with error \(n^{-\omega(1)}\), and similarly its mean and centered variance. Summing the coupling and using the positive-part Lipschitz bound shows that \(\mathbb E T_+\) differs by \(n^{-\omega(1)}\) from \(\mathbb E(B-G_k)_+\) with
\[
 B=-n\log q-\tfrac N2\log(t/\pi),\qquad k=N/2,\qquad
                       G_k\sim\operatorname{Gamma}(k,1).
\]
Here \(B=O(N)\) on the allowed heat scale regardless of the bit size of \(q\). For \(B>0\) the expectation equals \(B P_k(B)-kP_{k+1}(B)\), where at integer \(j\),
\[
                     P_j(B)=1-e^{-B}\sum_{i=0}^{j-1}B^i/i! .
\]
For \(B\le0\) the expectation is zero. This follows by a one-dimensional integral of the gamma density. Compute the finite sum with polynomial-bit precision, using terms \(e^{-B}B^i/i!\le1\) or certified high precision of the unscaled terms, whose bit lengths are polynomial. The normal correction uses \(z_n=(B-k)/\sqrt k+n^{-\omega(1)}\), so its numerical approximation incurs only the same vanishing modeling error, by the modulus of continuity of \(h\) after the normal CDF. There is **no** enumeration up to \(q\) in this regime. All scalar computations and requested precision are therefore polynomial as stated.

The entropy calculation measures the prescribed input prior averaged over its known noise, not a posterior on an unknown sample. The prior TV theorem supplies clipping and scalar approximations, not an entropy result: TV alone would not bound absolute KL here. For classical random-codebook exponent context see [Hayashi](https://arxiv.org/abs/cs/0503088) and [Parizi–Telatar–Merhav](https://arxiv.org/abs/1601.04276). This note neither asserts a new general coding exponent nor covers other input laws, correlated noise, variable row count, arbitrary deterministic designs, or the computational problem.
