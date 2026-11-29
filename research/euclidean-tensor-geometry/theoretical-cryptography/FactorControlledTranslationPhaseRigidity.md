# Low-degree phase rigidity from one controlled translation

This is a distribution-level inverse theorem for the prime-field phase-state class used by [the deterministic trajectory simulator](FactorLowDegreePhaseTrajectories.md). A polynomial-size family of single-copy measurements has deficits controlling distance to that class for any complex pure state. It is not a claim that estimating the full distributions from samples is efficient.

## 1. Diagnostics and statement

Fix a prime \(p\), a degree \(d\ge1\), \(n\ge1\), \(G=\mathbb F_p^n\), \(M=p^n\), and \(\omega=e^{2\pi i/p}\). Put \(m=d+1\). Let \(\mu\) be any direction distribution with all nontrivial additive character biases of modulus at most \(1/4\). Write \(w_x=\sqrt M\,\langle x|\psi\rangle\) for a pure normalized state.

For each direction \(a\), use a qubit initialized in \(|+\rangle\) and controlled translation of the work register by \(-a\). Measure the work in its standard basis and the qubit in either \(X\) or \(Y\). Use the observable contrast
\[
 C_a(x)=M\{P_{X+}(x)-P_{X-}(x)+i[P_{Y+}(x)-P_{Y-}(x)]\}
       = w_{x+a}\overline w_x .                                       \tag{1}
\]
The probabilities here are joint probabilities of the qubit outcome and the indicated work value. Indeed the unnormalized ancilla at work value \(x\) has coordinates \((\langle x|\psi\rangle,\langle x+a|\psi\rangle)/\sqrt2\). No multiple-copy operation is used.

Write \(\Omega_p=\{\omega^j:0\le j<p\}\). Let \(\ell_a(x)\in\mathbb F_p\) be the nearest-root index to \(C_a(x)\), with a fixed rule for ties. Define
\[
\begin{split}
 \delta_0&=\tfrac12\mathbb E_x\big||w_x|^2-1\big|,\\
 \delta_{\rm edge}&=\mathbb E_{x,a\sim\mu}{\rm dist}(C_a(x),\Omega_p),\\
 Q&=\Pr_{x,a_1,\ldots,a_m}
  [\,D_{a_2}\cdots D_{a_m}\ell_{a_1}(x)\ne0\,],\\
 L&=\delta_0+\delta_{\rm edge}+Q,
\end{split}
\]
where \(D_a F(x)=F(x+a)-F(x)\), \(x\) is uniform, and all the \(a_i\) are independent from \(\mu\). The last expression is classical arithmetic on the inferred edge labels, not a further measurement setting. Let \(D\) be the trace distance of \(\psi\) to the nearest degree-\(\le d\) phase ray \(\Phi_F=M^{-1/2}\sum_x\omega^{F(x)}|x\rangle\) in the same coordinates.

**Theorem.** There is a dimension-independent \(K_{p,d}<\infty\) with
\[
                  D^2\le K_{p,d} L,\qquad
                  L\le(5+2^m p)D .                                  \tag{2}
\]
In particular \(L=0\) is exactly membership in this class up to common phase. The standard trace-powering small-bias family gives a uniformly specified list of \(O(n^2)\) directions, so all the probabilities used here come from \(O(n^2)\) measurement settings on a single copy at a time, each with one controlled translation or none. We do not estimate any unknown \(M\)-point law in polynomial samples.

## 2. Rounding an arbitrary complex state and its edges

Put \(r_x=|w_x|\) and \(z_x=w_x/r_x\) when \(r_x\ne0\), with \(z_x=1\) otherwise. For any pair of nonnegative radii,
\[
 |r_xr_y-1|\le |r_x^2-1|+|r_y^2-1|.
\]
For radii straddling 1 bound by the deviation on the appropriate side; when both are above 1 use the arithmetic mean of their squares, and when both are below use \(1-r_xr_y\le(1-r_x)+(1-r_y)\). Since both endpoints are marginally uniform, (1) then gives
\[
 \mathbb E\,{\rm dist}(z_{x+a}\overline z_x,\Omega_p)
                 \le\delta_{\rm edge}+4\delta_0 .
\]
Let \(v_x=z_x^p\). For a unit complex value \(u\), \(|u^p-1|\le p\,{\rm dist}(u,\Omega_p)\) by factoring the power difference, and \(|u^p-1|\le2\). The averaging operator of \(\mu\) has eigenvalues with real part at most \(\epsilon=1/4\) off constants, by the Fourier bias assumption. Thus
\[
  \operatorname{Var}(v)\le\frac{\mathbb E|v_{x+a}-v_x|^2}{2(1-\epsilon)}
       \le\frac{p(\delta_{\rm edge}+4\delta_0)}{1-\epsilon}.
\]
Choose \(\alpha\) on the unit circle with \(\alpha^p\) in the direction of \(\mathbb E v\), arbitrary when that mean vanishes. Choose \(f_x\) with \(\alpha\omega^{f_x}\) nearest to \(z_x\). The angular error is at most \(\pi/p\), on which \(|z_x-\alpha\omega^{f_x}|\le |z_x^p-\alpha^p|\) by sine monotonicity. Hence
\[
       e:=\mathbb E|z_x-\alpha\omega^{f_x}|^2
             \le 2\operatorname{Var}(v).
\]
Using the real part of the overlap with \(\alpha\Phi_f\), the squared trace distance to \(\Phi_f\) is at most \(e+2\mathbb E|r_x-1|\le e+4\delta_0\).

Distances between distinct \(p\)-th roots are at least \(4/p\). If both endpoints have nonzero radius and both phase errors have modulus strictly less than \(1/p\), the nearest-root label of \(C_a(x)\) equals \(f_{x+a}-f_x\). In fact multiplying by a positive radius does not change which unit root maximizes the real overlap; the normalized edge product differs from the indicated root by strictly less than \(2/p\). By the two endpoint marginals and Markov's inequality, the edge-label disagreement probability is at most
\[
                       \eta=4\delta_0+2p^2 e .
\]
All shifted base points in the definition of \(Q\) are uniform conditional on the directions. Let \(Q_\mu(f)\) denote the true order-\(m\) cube failure probability of \(f\). Its test uses \(2^{m-1}\) edge labels with first direction \(a_1\), so
\[
                           Q_\mu(f)\le Q+2^{m-1}\eta .                 \tag{3}
\]

## 3. From a small-bias cube defect to Reed–Muller proximity

First compare the shift distribution to uniform at the level of the nonnegative real defect
\[
                 J=1-\mathbb E_{x,a_1,\ldots,a_m}\operatorname{Re}
                            \omega^{D_{a_1}\cdots D_{a_m}f(x)}.
\]
Hold every direction but one fixed. For \(h(x)=\omega^{(\prod_{j\ne i}D_{a_j}) f(x)}\), the remaining expectation is the real part of \(\mathbb E_{x,a_i}h(x+a_i)\overline{h(x)}\). By Fourier expansion its defect under \(\mu\) is at least \(1-\epsilon\) times its defect under a uniform direction: the Fourier weights are nonnegative, sum to 1, and each nonconstant eigenvalue has real part at most \(\epsilon\). Replace the \(m\) directions in succession, averaging the fixed-direction inequalities over the others. With \(c_p=1-\cos(2\pi/p)>0\) this proves
\[
       Q_{\rm unif}(f)\le \frac{2}{c_p(1-\epsilon)^m}\, Q_\mu(f),       \tag{4}
\]
since for either choice \(c_p Q(f)\le J\le2Q(f)\).

For clarity, a uniform cube with each derivative direction appearing once suffices **also for odd primes**; it need not be identified without proof with the full affine-flat test. Write \(T_v f(x)=f(x+v)\). For any fixed shifts \(u_1,\ldots,u_m\), use
\[
        D_{u_i}=T_{-v_i}(D_{u_i+v_i}-D_{v_i}),
\]
where the \(v_i\) are independent uniform. Expanding the product yields \(2^m\) terms with directions individually forming an independent uniform \(m\)-tuple in each term. Its shifted base \(x-\sum v_i\) is uniform conditional on all directions, since \(x\) was independent uniform. If the original repeated- or fixed-shift derivative is nonzero, some term is nonzero. Thus for every fixed list \(u_i\),
\[
      \Pr_x[D_{u_1}\cdots D_{u_m} f(x)\ne0]\le 2^m Q_{\rm unif}(f).    \tag{5}
\]

Set \(t=\lceil(d+1)/(p-1)\rceil\). If \(n<t\), every function has reduced degree at most \(d\), so the Hamming distance below is zero. Otherwise take a uniform affine \(t\)-flat by choosing a uniform independent ordered basis \(b_1,\ldots,b_t\) of its directions and a uniform base. If its restriction has degree \(>d\), choose a top monomial of exponent \(\beta\) in its reduced polynomial, and an exponent \(\gamma\le\beta\) with total \(d+1\). The derivative using each coordinate direction \(\gamma_i\) times still has the highest term coming from \(\beta\) with nonzero coefficient: exponents are at most \(p-1\), and distinct top monomials give distinct resulting top terms when they survive. Thus it is nonzero at some point of the flat. Union over at most \(p^t\binom{t+d}{d+1}\) choices of base-coordinate and derivative exponent. Conditional on the flat directions, each such base is uniform globally, so (5) bounds the affine-flat test's rejection probability by \(p^t\binom{t+d}{d+1}2^m Q_{\rm unif}(f)\).

The [Haramaty–Shpilka–Sudan affine-flat theorem, Theorem 1.3](https://people.csail.mit.edu/madhu/papers/2011/hss-eccc.pdf) lower-bounds this flat rejection probability by \(\min(c_1 p^t \tau,c_2)\) for constants depending on \(p\), where \(\tau\) is the relative Hamming distance to degree-\(\le d\). Since \(\tau\le1\) and \(d,p\) are fixed, it follows that \(\tau\le A_{p,d}Q_{\rm unif}(f)\) for a finite constant. Equations (3) and (4) then bound \(\tau\) by another fixed multiple of \(L\). Replacing \(f\) on a \(\tau\)-fraction of coordinates changes its phase state by Euclidean norm at most \(2\sqrt{\tau}\). The trace-distance triangle inequality, with the previous bound \(e+4\delta_0\), proves the first part of (2).

## 4. The reverse estimate, explicit family, and scope

For an exact phase codeword \(\Phi_F\), \(C_a(x)=\omega^{F(x+a)-F(x)}\) and all three defects vanish. For a general state at trace distance \(D\) to a minimizing \(\Phi_F\), each measurement distribution is within total variation \(D\) of the exact-center distribution. Therefore \(\delta_0\le D\), and by (1),
\[
 \mathbb E_x|C_a(x)-C_a^{\,F}(x)|\le4D
\]
for every \(a\): each qubit basis contributes at most the sum of absolute differences of its joint probabilities. This bounds \(\delta_{\rm edge}\le4D\). An incorrect root index requires \(|C_a(x)-C_a^{\,F}(x)|\ge2/p\), so its probability is at most \(2pD\). Union over \(2^{m-1}\) edges gives \(Q\le2^m pD\), proving (2).

For completeness, put \(q=p^r\in[4n,4pn)\) and choose \(u,v\) uniformly from \(\mathbb F_q\). The direction \((\operatorname{Tr}_{q/p}(u v^j))_{j=0}^{n-1}\) has each nontrivial bias equal to the probability that a nonzero polynomial of degree at most \(n-1\) vanishes at \(v\), hence less than \(1/4\). The trace is a nonzero map (its polynomial degree is less than \(q\)), so the average over \(u\) is zero off those roots. This standard [powering family](https://doi.org/10.1002/rsa.3240030308) has \(q^2=O_p(n^2)\) equally weighted labels. Each controlled translation is a product of controlled constant-size additions. All the higher derivatives for \(Q\) are computed on the labels from just those directions and arbitrary work outcome indices.

Combined with the [trajectory theorem](FactorLowDegreePhaseTrajectories.md), sufficiently small pointwise \(L\) gives a concrete alternative decision-simulation promise with the same fixed degree. Unlike the [two-turn criterion](FactorTwoTurnFlatnessRigidity.md), this one uses an auxiliary qubit, directly resolves edge phases, and covers all fixed degrees and primes rather than the character class. The classical flat-testing result operates on a supplied function; the transfer here is from arbitrary complex amplitudes to a globally consistent discrete phase and then to a derandomized family of shifts. [Quantum copy-testing lower bounds](https://arxiv.org/abs/2608.00265) are not contradicted: the numerical defects use whole outcome laws, not a bounded number of copies. Mixed-state rigidity or a general \(P\) versus \(BQP\) conclusion is not claimed.

[Exact small-instance regression](verify_factor_controlled_translation_phase_rigidity.py) checks the contrast, fixed-direction randomization identity and inequality, and the small-bias replacement over binary and ternary groups.
