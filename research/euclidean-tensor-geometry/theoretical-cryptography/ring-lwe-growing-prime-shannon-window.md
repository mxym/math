# The conditional Shannon window for fixed-row forward ring mixtures at growing prime modulus

For a fixed number of independent uniform public ring rows, growing prime moduli allow splitting into an unbounded number of residue fields. We prove the exact phase-preserving total-variation window for the known uniform-input mixture, including fully split primes and arbitrarily slowly growing odd primes. A nonzero-vector conditioning corrects the CRT collision baseline. At low-dimensional projections, a Gaussian energy cutoff is asymptotically independent of the projected residues even after conditioning on every fine phase. This is what permits the sharp Shannon transition rather than a second-moment or peak-density transition.

The analysis concerns a fully specified forward law, not an inference method, a search/decision reduction, real system parameters, or a computational hardness result.

## 1. Model and statement

Let \(n\to\infty\) through powers of two, let \(q=q_n\) be any sequence of odd primes tending to infinity, and fix \(\ell\ge2\). Put \(R=(\mathbb F_q)[X]/(X^n+1)\), \(N=\ell n\), and use the coefficient torus. Given independently uniform \(A_1,\dots,A_\ell\in R\), let \(F_{A,t}\) denote the forward law of
\[
               (A_i S/q)_i+E\pmod{\mathbb Z^N},
\]
with **stipulated uniform** input \(S\in R\), and all coordinates of \(E\) iid with circle heat density \(f_t(y)=\sum_{k\in\mathbb Z}e^{-tk^2}e^{2\pi i k y}\). Use the phase-preserving product reference \(G_t=\prod_{j=1}^{N}f_{q^2t}(q y_j)\). For one scalar noise coordinate define its phase \(U=qE\bmod1\) and its grid digit \(J\in\mathbb F_q\), so \(E=(J+U)/q\bmod1\). Write
\[
 \begin{split}
  \iota&=-\log\Pr(J\mid U),\\
  H_q(t)&=\mathbb E\iota=\log q+h(f_t)-h(f_{q^2t}),\\
  V_q(t)&=\operatorname{Var}\iota,\qquad
  z_n=\frac{(\ell-1)n\log q-NH_q(t)}{\sqrt{N V_q(t)}} .           \tag{1}
 \end{split}
\]
Here \(h\) is differential entropy relative to circle Haar and logs are natural.

**Theorem.** Uniformly in the sequential sense for \(tq^{2/\ell}/\pi\) in a fixed compact subinterval of \((0,\infty)\),
\[
             \mathbb E_A\left|\operatorname{TV}(F_{A,t},G_t)
                                          -\Phi(z_n)\right|\longrightarrow0 .
                                                                    \tag{2}
\]
For clarity, this means (2) for every choice of the sequences in that compact interval, and includes \(z_n\) tending to either infinity. The result holds without conditioning any particular row to be a unit. The same leading profile holds for the infimum over all deterministic given designs in this model; the lower bound doing the work is pointwise in the design.

There is a unique \(t_{\rm TV}(q)\) with \(H_q(t_{\rm TV})=(1-1/\ell)\log q\). It satisfies
\[
        t_{\rm TV}(q)\sim \frac{\pi}{e}q^{-2/\ell},
        \qquad V_q(t)\to\frac12 .
\]
If \(t=t_{\rm TV}(q)\exp(\sqrt{2/N}\,x+o(N^{-1/2}))\), the limit in (2) is \(\Phi(-x)\). The \(1/n\) peak-density window in the [growing-prime pointwise theorem](ring-lwe-growing-prime-pointwise-window.md) has center \(t_\infty(q)\sim \pi q^{-2/\ell}\), so the two heat centers differ by a factor tending to \(e\). The formula centers at the **exact** \(t_{\rm TV}(q)\), not the leading equivalent, which need not locate a shrinking window for slowly growing \(q\). If \(n e^{-q^2t}\to0\), in particular in the fast-prime case in the proof, \(G_t\) tends to Haar even in supremum norm, and (2) remains valid with Haar as reference. More generally, if \(z_n\to z_*\) in the extended real line and \(N e^{-2q^2t}\to\lambda\in[0,\infty]\), put \(c_*=1-\Phi(z_*)\). The **actual Haar-reference** TV tends in \(L^1(A)\) to
\[
    \mathbb E(1-c_* e^{\sqrt{2\lambda}Z-\lambda})_+,
                      \qquad Z\sim N(0,1),                       \tag{1a}
\]
with the convention that the answer is one at \(\lambda=\infty\). At \(\lambda=0\) it is \(1-c_*\); when \(\lambda\) is finite positive and \(c_*>0\), it is
\(\Phi((\lambda-\log c_*)/\sqrt{2\lambda})-c_*\Phi((-\lambda-\log c_*)/\sqrt{2\lambda})\).
Thus a nonnegligible fine-phase contribution is not combined additively with the Shannon error.

## 2. Atomic cosets and a centered CRT collision identity

A uniform \(q\)-grid shift does not change fine phase and makes the digit uniform relative to that phase. Given a phase vector \(u\), the noise digit law \(p_u\) on \(R^\ell\) is a product of the scalar conditional digit laws. The law of the shifted digits under the forward mixture is constant on cosets of \(C_A=\{(A_i s)_i:s\in R\}\). Therefore the exact conditional TV equals the TV of \(p_u\) pushed to \(R^\ell/C_A\), against uniform there. Integrating the common phase marginal gives the actual TV.

Write \(R\cong\mathbb F_Q^g\), with residue degree \(f=\operatorname{ord}_{2n}(q)\), \(g=n/f\), \(Q=q^f\ge2n+1\). The CRT components of the public column \(A\) are independent uniformly random vectors of \(\mathbb F_Q^\ell\). The event that all are nonzero has probability at least \(1-gQ^{-\ell}\). Conditional on this event, they are independent uniform nonzero vectors, and \(|R^\ell/C_A|=L=Q^{(\ell-1)g}=q^{(\ell-1)n}\). In the upper bound work with this conditional design; the omitted probability is \(o(1)\). No specific row need be a unit.

For \(T\subseteq[g]\), let \(I_T\) be the ideal of residue vectors zero on \(T\); keeping \(T\) is projection mod \(I_T\). For any given subprobability \(p\) on \(R^\ell\) of mass \(c_p\), let \(p_T\) be its projection on all \(\ell\) rows onto \(T\), and let \(p_A\) be its projection modulo \(C_A\). Define
\[
      c=\frac{1-Q^{-1}}{1-Q^{-\ell}},\qquad W=Q^{\ell-1}/c-1.
\]
Then exactly, for the conditioned design,
\[
       \mathbb E_A L\|p_A\|_2^2=c^g\sum_{T\subseteq[g]}
                                      W^{|T|}\|p_T\|_2^2 .      \tag{3}
\]
Indeed, at a CRT slot, a nonzero difference of two tuples belongs to the random line with probability \((Q-1)/(Q^\ell-1)=Q^{-(\ell-1)}c\), and a zero difference with probability one. Expanding the product of these factors gives (3). Its uniform baseline is exact:
\[
                    c^g\sum_T W^{|T|} Q^{-\ell|T|}
                   = [c(1-Q^{-\ell})+Q^{-1}]^g=1.              \tag{4}
\]
Using \(Q^{-(\ell-1)}\) instead of the conditioned nonzero-slot probability would lose (4), notably when \(\ell=2\) and many factors are linear.

Write \(\tau=(\ell-1)n\log q\) and let \(S_0=-\log p_u(Z)\) at a noise digit tuple with its actual random phase. For any \(\gamma>0\) and **every** design, the pushforward of the inputs having \(S_0<\tau-\gamma\) lies in at most \(e^{\tau-\gamma}\) cosets. Since \(|R^\ell/C_A|\ge e^\tau\), their reference mass is at most \(e^{-\gamma}\). Therefore
\[
              \operatorname{TV}(F_{A,t},G_t)
                         \ge \Pr(S_0<\tau-\gamma)-e^{-\gamma}.  \tag{5}
\]
This is a measure inequality; no computational test is claimed.

In the upper bound, put \(\gamma=\log n\), choose a fixed \(C_*\) below, and trim away the full bad event \(S_0<\tau+\gamma+C_*\). For each \(T\) outside a low-projection class specified in §4, also remove inputs with
\[
 S_T=-\log p_{u,T}(Z_T)<\tau_T+\gamma_T,\quad
 \tau_T=(\ell-1)|T|\log Q,\quad
 \gamma_T=\gamma+\log\binom gs+2\log(s+1)+\log 2,\quad
 s=g-|T|.
                                                                    \tag{6}
\]
For \(T=[g]\) the stronger full cutoff is used. Thus \(\sum_T e^{-\gamma_T}\le e^{-\gamma}\) if the unstrengthened full cutoff is used, since \(\sum_{s\ge0}(s+1)^{-2}<2\). Let \(p_{u,\mathrm{good}}\) be the retained subprobability and \(c_u\) its mass. On clipped projections
\[
                  \|(p_{u,\mathrm{good}})_T\|_2^2
                         \le c_u Q^{-(\ell-1)|T|}e^{-\gamma_T}.
\]
Each corresponding coefficient in (3), after multiplying \(Q^{-(\ell-1)|T|}\), is \(c^{g-|T|}(1-cQ^{-(\ell-1)})^{|T|}\le1\). Hence clipped projections contribute at most \(e^{-\gamma}\). If the normalized squared mass in (3) is \(c_u^2+o(1)\) after phase/design averaging, the elementary inequality
\[
 \operatorname{TV}(p_{u,A},U_L)
 \le 1-c_u+\frac12
    \sqrt{L\|(p_{u,\mathrm{good}})_A\|_2^2-c_u^2}               \tag{7}
\]
gives the desired upper bound once extra trimming beyond the full cutoff has \(o(1)\) average mass. This follows by Cauchy–Schwarz on the conditional quotient.

## 3. Controlling all the nontrivial projections that are clipped

We recall two geometric facts established in §§2–3 of the [growing-prime pointwise theorem](ring-lwe-growing-prime-pointwise-window.md), with its exact scalar shifted-character bound from [the fixed-modulus pointwise theorem](ring-lwe-grid-pointwise-window.md), §2:

* For any ideal \(I\subseteq R\), its coefficient preimage \(L_I\subseteq\mathbb Z^n\), divided by \(\det(L_I)^{1/n}\), is stable and has stable dual. Indeed an orthogonal irreducible cyclotomic rotation forces the maximal-rank minimum-density subspace to be invariant by determinant submodularity. The ideals and duals are orthogonal repeated blocks of a base dimension \(n_0\le q+1\), with \(g\le q+1\) and \(\log Q\ge n\log q/(q+1)\). Write \(\Theta_\Lambda(v)=\sum_{x\in\Lambda}e^{-v\|x\|^2}\). By the [reverse Minkowski theorem](https://annals.math.princeton.edu/2024/199-1/p01), for stable determinant-one \(\Lambda\) of rank \(d\),
  \(\Theta_\Lambda(v)-1\le \tfrac12 e^{-v/2}\) above \(2\pi[10(\log d+2)]^2\), and
  \(\Theta_\Lambda(v)\le[C\log(2+d)\max(1,v^{-1/2})]^d\) at all \(v>0\).
* The magnitude of each conditional scalar digit Fourier coefficient is bounded by the centered one. This follows by Gaussian even/odd differences and the [Jacobi theta identity](https://dlmf.nist.gov/20.7.E4). Therefore for the projection of a single row onto \(R/I\), writing \(I^\perp\) for its coefficient annihilator,
\[
       |R/I|\max_x p_{u,T}^{(1)}(x)
               \le \frac{\Theta_{L_{I^\perp}}(t)}{\Theta(q^2t)^n},
       \qquad [\mathbb Z^n:L_{I^\perp}]=q^{\dim_{\mathbb F_q} I}.
                                                                    \tag{8}
\]
This is uniform over phases. The annihilator is an ideal because multiplication has adjoint given by \(X\mapsto X^{-1}\).

Call \(q\) fast when \(q\ge(\log n)^{20\ell}\), and otherwise slow. Define the small fixed number \(b_0=1/(24\ell)\); projections with \(|T|/g\le b_0\) are **not clipped**. First take an intermediate projection with
\[
    |T|/g>b_0,\qquad \beta:=\dim(I_T)/n=(g-|T|)/g>b_0 .
\]
Applying (8) with the stable bound in base dimension yields
\[
 S_T\ge \ell(1-\beta)n\log q
           -n(1-\ell\beta)_+\log q-O_\ell\bigl(n\log\log(q+3)\bigr).
\]
Indeed \(t\asymp q^{-2/\ell}\), the determinant scale of \(L_{I^\perp}\) is \(q^\beta\), and \(\Theta(q^2t)\ge1\). Relative to \(\tau_T\) this leaves a positive gap
\(n\min((\ell-1)\beta,1-\beta)\log q-o(n\log q)\). It is larger than any \(\gamma_T=O(n+\log n)\) in (6) for large \(q\). No such projection causes additional trimming.

For the near-full proper \(T\) with \(1\le s=g-|T|\le b_0 g\), the loss of surprisal from projection satisfies
\[
 L_T=S_0-S_T=\log\sum_{v\in I_T^\ell}
                 \frac{f_t^{\otimes N}(E+v/q)}{f_t^{\otimes N}(E)}\ge0 .
\]
The phases are unchanged by the translations, so here the product density ratio is exact. The following bound is for the actual phase and noise joint law, with no uniform-phase approximation:
\[
 \mathbb E\sqrt{e^{L_T}-1}
       \le \Theta_{L_{I_T}}\!\left(\frac{\pi^2}{4q^2t}\right)^\ell-1. \tag{9}
\]
Indeed, square root of a sum is at most the sum of square roots. For a torus shift \(v/q\) the Gaussian affinity is at most its unfolded sum
\(\sum_{w\in\mathbb Z^N} \exp[-\pi^2\|v/q+w\|^2/(4t)]\).
To see that bound, expand each periodized Gaussian into integer translates, bound the square root of their product by the sum over all pairs, then integrate and combine displacements using the ordinary real Gaussian affinity. Summing over nonzero residues in \(I_T^\ell\) removes the entire folded zero coset, in particular its origin; dropping all but that removal gives (9).

For \(s\ge1\) define the allowed loss
\[
 \Delta_s=(\ell-1)s\log Q-\log\binom gs-2\log(s+1)-\log 2+C_* .
\]
Because \(Q\ge 2g\) and \(\binom gs\le(eg/s)^s\), the right side is bounded below by
\(s\log(2s/e)-2\log(s+1)-\log 2+C_*\).
Choose \(C_*\) once so this is at least 1 at every \(s\ge1\), and \(C_*\ge\log 2\). For actual inputs passing the full cutoff, a violation of the proper \(T\) cutoff implies \(L_T>\Delta_s\).

The determinant scale of \(L_{I_T}\) is \(q^{1-\beta}\), so the normalized argument in (9) is at least \(c_1 q^{2(1/\ell-b_0)}\). In the slow case, the repeated base bound gives the right side of (9) at most \(\exp(Cn e_q)\), with \(e_q=\exp[-c_2 q^{2(1/\ell-b_0)}]\). Here \(e_q=o(\log q/q)\). Also \(g\le q+1\) is polylogarithmic in \(n\), and \(\log Q\ge n\log q/(q+1)\); thus \(\Delta_s\ge .9(\ell-1)s\log Q\) for large \(n\). Markov with \((e^{\Delta_s}-1)^{1/2}\ge c_3e^{\Delta_s/2}\), and a union bound over at most \(2^g\) subsets, gives \(o(1)\).

In the fast case, the full-dimension bound gives a uniform right side \(C e^{-c_4 q^{d_\ell}}\) in (9), where \(d_\ell=2/\ell-2b_0\). Choose any \(a_\ell\) with
\[
       \max(0,1-(\ell-1)/3)<a_\ell<\min(1,d_\ell).
\]
This is possible for each \(\ell\ge2\). For \(s\le g^{a_\ell}\) the total number of choices is at most
\(\exp(O(g^{a_\ell}\log(g+2)))\), negligible against the affine overlap bound because \(g\le q+1\). If \(g\) stays bounded all remaining cases also follow from the same overlap bound. Otherwise for \(s>g^{a_\ell}\) multiply Markov's bound by \(\binom gs\); up to a constant it is bounded by
\[
                  (s+1)\binom gs^{3/2}Q^{-(\ell-1)s/2}.
\]
The logarithm of the power-dependent part is at most
\(s[O_\ell(1)+(\frac32(1-a_\ell)-\frac{\ell-1}{2})\log g]\), with strictly negative coefficient of \(\log g\). Its sum tends to zero. This proves that all extra trimming beyond the full cutoff has mass \(o(1)\). The proof is in average over phase and digits, precisely the measure appearing in TV.

## 4. Low-dimensional projections after clipping the full energy

Take the unclipped class \(|T|\le b_0 g\). In the slow case, nonempty \(T\) in that class have \(\beta\ge1-b_0\) in (8). Now the primal argument in (8) is large on the repeated base lattice, giving the bound \(\exp(Cn e_q)\) on its normalized peak, for some \(e_q=\exp[-q^c]\) with a constant \(c>0\) (constant factors inside the exponential may be absorbed). Hence
\(\|(p_{u,\mathrm{good}})_T\|_2^2\le Q^{-\ell |T|}\exp(C'n e_q)\).
The aggregate of their terms in (3) is at most
\(\exp(C'n e_q)[(1+Q^{-1})^g-1]=o(1)\).
For \(T=\varnothing\) the term is \(c^g c_u^2\), with \(c^g=1-o(1)\) in the slow case since \(g/Q=o(1)\). Along with the clipped terms, this proves the average collision conclusion needed in (7) for slow \(q\).

For fast \(q\), treating all nonempty low projections as negligible need not be valid. We show instead that clipping the full surprisal does not concentrate mass on any point of these projections. Given phase \(u\), each digit \(J_j\) is the residue of an independent integer \(K_j\) with mass
\[
             p^{\rm lift}_{u_j}(k)
              =e^{-a(k+u_j)^2}/Z_{u_j}(a),\quad
             a=\pi^2/(q^2 t),\quad
             Z_{u_j}(a)=\sum_k e^{-a(k+u_j)^2}.
\]
This is Poisson's periodized Gaussian formula and is exact. An input passing the full cutoff satisfies
\(p^{\rm lift}_{u}(K)\le p_u(Z)\le e^{-\tau-\gamma-C_*}\).
Consequently its projected retained mass is bounded by the corresponding projected mass of the lifted law with **only** the energy restriction
\[
             a\|K+u\|^2\ge \tau+\gamma+C_*-\sum_j\log Z_{u_j}(a).
                                                                    \tag{10}
\]
The inequality is in the correct direction even at rare phases and rare projected values.

Uniformly in all \(|T|\le b_0g\), the lifted mass of each specified projection value in a row is
\[
                    Q^{-|T|}(1+n^{-\omega(1)}).
\]
Indeed it is a Gaussian mass in a shifted coset of \(L_{I_T}\), of determinant \(Q^{|T|}\). Poisson expresses the mass as its integral divided by determinant with relative error at most the centered dual theta tail. The determinant-normalized dual heat is at least constant times \(q^{2(1-1/\ell-b_0)}\) (use \(a\asymp q^{-2+2/\ell}\)); this is more than a sufficiently high power of \(\log n\) in the fast case. The bound is uniform in shifts and remains true after replacing \(a\) by \(a(1-z)\) for any \(|z|\le1/4\). The same argument applies to the one-dimensional \(Z_{u_j}\), so \(\sum_j\log Z_{u_j}(a)=\frac N2\log(\pi/a)+n^{-\omega(1)}\).

Under every specified projection and phase, the moment generating function of \(a\|K+u\|^2\) is thus \((1-z)^{-N/2}(1+n^{-\omega(1)})\) in that real interval. It is the ratio of the corresponding shifted-lattice Gaussian masses at \((1-z)a\) and \(a\), separately in all \(\ell\) rows. With centering \(N/2\) and scaling \(\sqrt{N/2}\), it tends to the standard normal moment generating function uniformly for each bounded rescaled \(z\). This implies a uniform conditional CLT: every adverse sequence of projection values and phases is tight by the bounds at positive and negative rescaled \(z\), and has any subsequential limit's moment generating function fixed by uniform exponential integrability and the displayed convergence. The resulting normal limit also controls thresholds tending to either infinity by uniform tightness.

Passing to a subsequence, let \(z_n\to z_*\in[-\infty,\infty]\), and put \(c_*=1-\Phi(z_*)\). The scalar calculation in §5 identifies the standardized threshold (10) with \(z_n+o(1)\) at finite \(z_*\) and with the same infinite sign otherwise. Therefore the probability of (10) conditional on every low projection value and phase is \(c_*+o(1)\) uniformly. Thus for each \(T\) in this class,
\[
         \|(p_{u,\mathrm{good}})_T\|_2^2
              \le Q^{-\ell |T|}(c_*+o(1))^2                     \tag{11}
\]
uniformly. For example, each mass on the right is bounded pointwise by \(Q^{-\ell|T|}(c_*+o(1))\) and there are \(Q^{\ell|T|}\) values. By exact normalization (4), the total contribution in (3) is at most \(c_*^2+o(1)\), not a sum of independent errors over the low projections. On the full lifted law, (10) has probability \(c_*+o(1)\) uniformly in phase, also by the conditional CLT with \(T=\varnothing\). The full wrapped cutoff differs from it in mean by \(o(1)\), since (10) dominates it and their unconditional asymptotic probabilities are the same by §5. Extra clipping costs \(o(1)\) by §3. Consequently \(c_u\to c_*\) in \(L^1\) over phase, and \(\mathbb E_u c_u^2\to c_*^2\). The clipped terms in (3) are \(o(1)\), so the difference from \(\mathbb E_u c_u^2\) tends to zero. Nonnegativity of that difference follows from Cauchy–Schwarz for each projected mass; this closes (7).

## 5. Scalar window and conclusion

The identity \(p_U(J)=f_t(E)/(q f_{q^2t}(qE))\) yields (1). For \(t\asymp q^{-2/\ell}\), let \(E\) be a wrapped real Gaussian lift \(Y\) with density \(\sqrt{\pi/t}\exp(-\pi^2 Y^2/t)\). Except on \(|Y|>1/4\), the periodic aliases in \(f_t(E)\) are relatively \(O(e^{-c/t})\), while the probability of that exception is \(O(e^{-c/t})\) and all polynomially weighted Gaussian tails there have that rate after weakening \(c\). The absolute log of the wrapped density on the entire circle is \(O(t^{-1}+|\log t|)\) by the nearest-translate lower bound and the Gaussian series upper bound. Since \(q^2t\to\infty\), \(\log f_{q^2t}(qy)=O(e^{-q^2t})\) uniformly. These estimates show that, after subtracting \(\frac12\log(q^2 t/\pi)\), the scalar surprisal differs in \(L^3\) from \(\pi^2 Y^2/t\), which has law \(\frac12\chi_1^2\), by a sum of exponentially small errors in \(1/t\) and \(q^2t\), possibly times fixed polynomial factors. Thus \(V_q(t)\to1/2\), the centered third moments are uniformly bounded, and
\[
       H_q(t)=\tfrac12\log(q^2t/\pi)+\tfrac12+o(1).
\]
In the fast case all the errors here are \(n^{-\omega(1)}\), after multiplication by \(N\) as well, which proves the asserted matching of lifted and wrapped thresholds. Berry–Esseen for the \(N\) independent scalar surprisals shows that the full probabilities for \(\tau-\gamma\) and \(\tau+\gamma+C_*\) both equal \(\Phi(z_n)+o(1)\) in the lower-tail convention, even at the extended limits.

The fixed-modulus strict log-time entropy comparison of [the conditional grid-resolvability note](ring-lwe-grid-forward-resolvability.md) proves uniqueness of \(t_{\rm TV}(q)\). The scalar asymptotic just proved localizes it at \(t_{\rm TV}(q)\sim \pi q^{-2/\ell}/e\). The derivative \(d H_q(t)/d\log t\to1/2\) uniformly on the stated compact scale as well: to verify this for \(h(f_t)\), differentiate \(-\int f_t\log f_t\), use the unwrapped Gaussian in \(|y|\le1/4\), and bound the derivatives of all other translates and the tails by the same exponential estimates multiplied by powers of \(1/t\). Explicitly \(t\partial_t (\sqrt{\pi/t}e^{-\pi^2(y+j)^2/t})\) multiplies that summand by \(-1/2+\pi^2(y+j)^2/t\). The log-density nearest-translate bound controls the exterior integral, and for \(h(f_{q^2t})\) direct Fourier differentiation gives a vanishing bound \(O((1+q^2t)e^{-q^2t})\). This justifies the exact shrinking-window reparameterization in §1.

The lower bound (5) is uniform in \(A\) and tends to \(\Phi(z_*)\). The upper bound (7) averaged over the conditioned design and phases is at most \(1-c_*+o(1)=\Phi(z_*)+o(1)\). The excluded public event has negligible probability. Pointwise lower plus averaged upper implies convergence in \(L^1(A)\) to the same limit, and also squeezes the best deterministic design. Every sequence has a subsequence of the standardized centers converging in the extended real line, which gives (2). The Haar clause follows from \(\|G_t-1\|_\infty=O(N e^{-q^2t})\) when \(N e^{-q^2t}\to0\).

## 6. The genuine Haar comparison, even when the phase is visible

We first extend \(c_u\to c_*\) in phase \(L^1\) to the slow case. At a scalar specified phase \(u\), use the lifted law in §4 with \(a=\pi^2/(q^2t)\to0\). The first three moments of \(a(K+u)^2\) tend uniformly in \(u\) to those of \(\frac12\chi_1^2\), by the uniformly translated Riemann sums for the integrable smooth functions \(x^{2j}e^{-x^2}\); \(\log Z_u(a)=\frac12\log(\pi/a)+o(1)\) uniformly. Under the lifted law, \(\Pr(|K+u|>q/4)\) and its polynomially energy-weighted analogues are \(O(e^{-c a q^2})\) uniformly, with the fixed exponent weakened if necessary. On the complement the ratio between the folded digit mass and the corresponding single lifted atom is \(1+O(e^{-c a q^2})\). Everywhere its log is bounded by \(a(K+u)^2+O(1)\), since the unnormalized mass in any progression of step \(q\) is at most the centered sum \(1+O(e^{-a q^2})\) by Poisson. Thus the scalar conditional mean \(h_u=\mathbb E(\iota\mid u)\) differs uniformly from \(\frac12\log(\pi/a)+1/2\) by \(o(1)\); the conditional variance tends uniformly to \(1/2\), and conditional centered third moments are uniformly bounded. Since the phases are independent, \(\sum_j h_{U_j}-NH_q(t)=o_{\mathbb P}(\sqrt N)\) by the variance bound \(N\operatorname{Var}(h_U)=o(N)\). Applying conditional Berry–Esseen at this center proves that the conditional probability of the full cutoff tends to \(c_*\) in probability over phase, hence in \(L^1\). Extra clipping has negligible mean by §3, proving the claimed convergence of \(c_u\). This argument needs no total variation approximation of all original digits by their unwrapped lifts.

By the collision proof in §§2 and 4, the retained output subprobability in the joint phase/quotient law is at \(o(1)\) expected \(L^1\) from the measure with conditional digit law \(c_u U_L\) and actual phase density. Replacing \(c_u\) by \(c_*\) costs \(o(1)\) by the preceding convergence. Split the discarded input law further into the low full-surprisal event \(S_0<\tau-\gamma\) and the rest. The latter has \(o(1)\) mass by the shrinking-band estimate in §5 and the proper-projection clipping bound. The former lives on a target Haar set of measure at most \(e^{-\gamma}\) by the coset count in (5), **uniformly in phase**, so this remains true against phase Haar rather than the actual phase. Consequently, with \(W_n(u)=\prod_{j=1}^N f_{q^2t}(u_j)\),
\[
 \operatorname{TV}(F_{A,t},\mathrm{Haar})
              =1-\int \min(1,c_* W_n(u))\,du+o_{L^1(A)}(1).
\]
For this comparison one can take the overlap of the target law with the forward law. Replacing the good measure costs its \(L^1\) error, the middle band's contribution is at most its mass, and adding the low-surprisal mass can increase overlap only on its small target support. This is the clipped likelihood mechanism in §§1–2 of [the distinct fixed-base random-hash Gaussian torus result](gaussian-quotient-double-window.md); here it is justified for correlated CRT ring rows by the preceding proof, not by independent full-field hash rows.

Put \(h=e^{-q^2t}\to0\). Under phase Haar, each log factor in \(\log W_n\) has mean \(-h^2+O(h^3)\), variance \(2h^2+O(h^3)\), and centered absolute size \(O(h)\), by \(f_{q^2t}(u)=1+2h\cos(2\pi u)+O(h^4)\). If \(Nh^2\to\lambda<\infty\), the independent sum tends to \(N(-\lambda,2\lambda)\), degenerate at zero when \(\lambda=0\). If \(Nh^2\to\infty\), Chebyshev gives \(\log W_n/(Nh^2)\to-1\) in probability under Haar. The bounded overlap integrand then gives (1a), and for \(0<\lambda<\infty\) the displayed formula follows by completing the square on the two tails of the standard normal. This does not assume independence of the actual phase and the raw input surprisal. No existence of a specially tuned prime sequence with both finite windows is required for these conditional limits.

## 7. Literature and limitations

The use of a heavy-set bound and an information-spectrum threshold is standard in resolvability; see [Watanabe–Hayashi](https://arxiv.org/abs/1404.5507) for second-order channel resolvability, and [Debris-Alazard–Ducas–Resch–Tillich](https://arxiv.org/abs/2205.10552) for random-code and lattice smoothing via Fourier analysis. The earlier [fixed-modulus ring result](ring-lwe-grid-forward-resolvability.md) uses a fixed finite collection of CRT ideals whose normalized conditional entropies are strictly separated. It does not provide uniform separation as \(q\) grows or cover the regime where a designated row is not typically a unit. The present additions are the normalized probability for a line in each CRT factor, the stability-based alias bound with all growing subsets, and the low-projection conditional energy CLT after the same full cutoff. The geometric input is the stable lattice bounds recalled from [Regev–Stephens-Davidowitz](https://annals.math.princeton.edu/2024/199-1/p01).

Our model is the dyadic spherical wrapped form used to study the [Ring-LWE distribution](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf). We only compare known measures with fixed row count. Neither this information-theoretic limit nor its Haar special case gives an algorithm or a change to the hypotheses in the [PRSD worst-case quantum reduction](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf). Growing composite moduli, growing row count, and non-product error laws are not claimed. The checker exercises the exact collision and cutoff calculations in generated small models; it does not replace the asymptotic proof.
