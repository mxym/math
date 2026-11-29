# Constant-error product approximation at the ring forward Shannon window

For a fully supplied dyadic, fixed-odd-prime ring forward law, its distance to a particular one-product approximation has a deterministic bit-polynomially evaluable Gaussian profile in the critical window. The same Gaussian quantile controls a converse across every whole-row split: asking for any fixed positive improvement over that profile forces at least stretched-exponentially many positive product terms. The approximating terms in the converse are arbitrary probability laws, not restricted to heat kernels. This is a representation statement about a known forward law.

## 1. Model and results

Fix an odd prime \(q\), integers \(1\le k<\ell\), and a fixed compact interval of positive heat times. For dyadic \(n\) set \(R=\mathbb F_q[X]/(X^n+1)\), and let \(A\in R^{\ell\times k}\) have independent uniform entries. Conditional on a particular public \(A\), the fully specified forward law \(P_A\) is that of
\[
                 Y=(AS)/q+E\pmod1,
\]
where the grid label \(S\) has the stipulated independent uniform law on \(R^k\). The \(\ell n\) coefficient noises in \(E\) are independent of everything else and have the same density
\[
                 f_t(u)=\sum_{h\in\mathbb Z}e^{-th^2}e^{2\pi i h u}
\]
on \(\mathbb R/\mathbb Z\). The phases \(U_i=qY_i\bmod1\) are unchanged by the grid shift. The reference \(G_t\) has density \(\prod_i f_{q^2t}(q y_i)\); conditional on the same independent phases, its digits are uniform independent. We distinguish this reference from Haar.

For scalar noise let \(U=qE\bmod1\), \(J=\lfloor qE\rfloor\bmod q\), and define
\[
 p_u(j)=\frac{f_t((u+j)/q)}{q f_{q^2t}(u)},\qquad
 X=-\log p_U(J),\qquad H=\mathbb E X,\quad V=\operatorname{Var}X,\quad C=\log q-H.
\]
All logarithms are natural. Write \(b=k\log q\), \(M=q^{\ell n}\), and
\[
      \mu_n=n(\ell C-b),\qquad s_n=\sqrt{\ell nV},\qquad z_n=\mu_n/s_n .
\]
Denote the standard normal CDF by \(\mathsf N\). Consider heat times \(t=t_n\) in the fixed compact interval with \(|z_n|\le B\) for a fixed \(B\). For any nontrivial split of complete output rows \(L\mid R'\), denote by \(r_\delta(A)\) the least number of terms of a positive probability mixture of products across this split within TV \(\delta\) of \(P_A\). This is finite, since the supplied forward law itself is a finite such mixture.

For sufficiently large dyadic \(n\), with probability \(1-O(n^{-2})\) over \(A\), simultaneously,
\[
 \left|\operatorname{TV}(P_A,G_t)-\mathsf N(z_n)\right|
                                      =O\!\left(\frac{\log n}{\sqrt n}\right),     \tag{1}
\]
and, for every whole-row split and \(\delta\) in any fixed compact subinterval of \((0,1)\),
\[
                   \log r_\delta(A)
       \ \ge\ s_n\,[z_n-\mathsf N^{-1}(\delta)]_+ - O(\log n).                    \tag{2}
\]
Constants can depend on the indicated compact intervals, \(q,k,\ell,B\), not the chosen \(A\) in the good event. Bound (1) also holds in mean absolute error. The Gaussian profile in (1) can be evaluated within any additional numerical error \(\varepsilon\) by deterministic computation polynomial in the binary encoding length of \(t\) (rational input), \(\log(2+n)\), and \(\log(2+1/\varepsilon)\). This computes the profile; it is not an arbitrarily precise approximation to the true design-specific TV beyond the statistical error in (1).

In particular if \(z_n\to z\), for \(\delta>\mathsf N(z)\) the explicitly given rank-one \(G_t\) works with probability tending to one. For \(\delta<\mathsf N(z)\), with probability tending to one **every** approximate positive product mixture at error \(\delta\) has at least \(\exp(c_\delta\sqrt n)\) components. We do not give a matching high-rank construction, an exact transition at \(\delta=\mathsf N(z)\), bounds for arbitrary coordinate cuts, or restrictions on signed representations or arbitrary algorithms.

## 2. A one-shot robust converse for product mixtures

Let \(P\) be a probability law on a product of standard Borel spaces, absolutely continuous with respect to \(D=P_L\otimes P_{R'}\). Let \(Q=\sum_{i=1}^r w_i Q_{i,L}\otimes Q_{i,R'}\) be a probability mixture with TV at most \(\delta\) from \(P\). For any \(0<\eta<1\), \(K>1\), and \(\tau>0\),
\[
 P\!\left\{\log(dP/dD)>\log(r/\eta)+2\log K+\tau\right\}
           \le \delta+\eta+2/K+e^{-\tau}.                                         \tag{3}
\]
To prove it, omit the labels with \(w_i<\eta/r\); the lost \(Q\)-mass is at most \(\eta\). On each side let \(\pi_i=w_i\,dQ_{i,L}/dQ_L\) and \(\rho_i=w_i\,dQ_{i,R'}/dQ_{R'}\) be the posterior label masses. Relative to \(Q_L\otimes Q_{R'}\), the retained mixture has density \(\sum_{\mathrm{kept}}\pi_i\rho_i/w_i\le r/\eta\), since each full posterior vector has sum one. On each side exclude a \(P\)-null set supporting the singular part of the \(Q\)-marginal and the points where its remaining density relative to the corresponding \(P\)-marginal exceeds \(K\). The total loss under \(P\) is at most \(2/K\), by the marginal mass bounds. In the remaining rectangle the retained \(Q\)-law is at most \((r/\eta)K^2D\). The event on the left has \(D\)-mass at most \((\eta/r)K^{-2}e^{-\tau}\) by integration against \(P\). Restore the lost labels and use TV to transfer this last estimate from \(Q\) to \(P\). This proof allows singular product competitors even when the studied law has a positive continuous density.

## 3. Proper quotient modes have strict entropy slack

For sufficiently large dyadic \(n\) each factor of \(X^n+1\) is the lift \(F(X^m)\) of an irreducible factor of \(X^{n_0}+1\), where \(n_0\) is fixed and \(m=n/n_0\). In fact its roots have order \(2n\), so all irreducible degrees are \(\operatorname{ord}_{2n}(q)\). For fixed odd \(q\) the order doubles at each sufficiently late doubling of \(n\), by the valuation formula \(v_2(q^{2^h}-1)=v_2(q-1)+v_2(q+1)+h-1\) for \(h\ge1\). Thus every lifted factor has exactly the requisite degree, and the factors are distinct. If \(I\) is an ideal, write \(d_I=\dim_{\mathbb F_q}R/I\). For a proper nonzero \(I\), the quotient decomposes additively into \(m\) disjoint coefficient blocks with common base projection \(\mathbb F_q^{n_0}\to R_{n_0}/I_0\) of dimension \(d_I/m\): expand polynomials as \(\sum_{j=0}^{m-1}X^j g_j(X^m)\), and reduce each \(g_j\) by the base generator of the ideal. There are only a bounded number of ideals.

In one such base block, select a basis of output consisting of \(d=d_I/m>0\) pivot columns, and condition on all phases. The pivot law has conditional entropy equal to the sum of the pivot digit entropies. Adding the remaining digits convolves it with independent translations, and at least one remaining digit exists since \(d<n_0\). Every column is nonzero, since monomials are units in every nonzero quotient. Each other digit has full conditional support. Near phase \(u=0\), the pivot table has unique mode at the zero digit because \(f_t(0)>f_t(j/q)\) for \(j\ne0\) (compare the positive Fourier coefficients in the difference). On a positive-measure neighborhood of zero phases on the pivot block the pivot product has unique mode at zero and therefore is not equal to any of its nonzero translates. Strict concavity of finite-alphabet entropy gives a strict increase there, and monotonicity under addition of independent noise gives a nonnegative increase everywhere else. Averaging gives a per-block excess over \(dH\) bounded below by a positive constant, uniformly on the heat compact interval, by continuity and finiteness of the base quotient list.

Write \(K_\phi\) for the full conditional error-digit law, and \(K_{\phi,I}\) for its projection to \((R/I)^\ell\). On the true phase/noise draw define
\[
   T_I=d_I(\ell\log q-b)+\log K_{\phi,I}(J+I^\ell),\quad
   T=T_0=(\ell-k)n\log q-\sum_{i=1}^{\ell n}X_i .
\]
The log projected mass is a sum of \(m\) independent bounded block contributions (each summing over the \(\ell\) independent rows). Probabilities in the finite base conditional tables are bounded away from zero uniformly on the compact interval. Because \(\mu_n=O(\sqrt n)\) and \(d_I\le n\), the strict entropy excess implies \(\mathbb ET_I\le-c n\) for every \(0<I<R\), uniformly for large \(n\). Hoeffding's inequality gives an exponentially small upper bound on the probability that any such \(T_I>-\gamma\), for \(\gamma=12\log n\).

We will also use the strict product approximation on a set of \(h<\ell\) complete rows. Here \(hC-b\) is negative by a fixed margin because \(\ell C=b+O(n^{-1/2})\). For each proper \(I\), including \(I=0\), the projected entropy in these rows is at least \(h d_IH\) by the pivot argument, and \(d_I\ge c_q n\). Thus the analogous \(T_I\le-c n\) apart from an exponentially small probability. The same collision argument below, now trimming every proper ideal at \(-c n\) and with \(M=q^{hn}\), shows
\[
          \mathbb E_A\operatorname{TV}(P_{A,h},G_{t,h})=O(e^{-c'n}).              \tag{4}
\]
This is the strict-margin mechanism already used in the [first-order product-rank comparison](ring-lwe-positive-mixture-rank.md). The quotient-block gap and normal-window TV for \(k=1\) were treated in the [grid forward resolvability note](ring-lwe-grid-forward-resolvability.md). We supply the argument with arbitrary fixed \(k\) and the separate robust cut consequence here.

## 4. Finite-window TV for a typical design

At each phase \(\phi\), clip the noise to the set where all proper ideals have \(T_I\le-\gamma\). Let \(K'_\phi\) be the retained subprobability, with mass \(\alpha(\phi)\), and \(P'_A\) the resulting output subprobability on the \(M\) digits. For a label difference \(v\in R^k\), each row of \(Av\) is uniform on the ideal \(I(v)=\sum_j Rv_j\), independently across rows; it is an onto additive map to that ideal, so the fibers have equal size. Let \(N_I\) count differences generating \(I\), so \(N_I\le |I|^k\). Expand the collision of two independent conditional draws with clipped noise. Their label difference is uniform and the errors must agree modulo its ideal, yielding
\[
   \mathbb E_A M\sum_z (P'_A(z)-\alpha/M)^2
          =q^{-kn}\sum_I N_I\,q^{\ell d_I}
                           \sum_u K'_{\phi,I}(u)^2-\alpha^2.                  \tag{5}
\]
The full-ideal term is no more than \(\alpha^2\). Any nonzero clipped quotient mass comes from an originally good atom, so the respective original quotient mass is at most \(\exp[-d_I(\ell\log q-b)-\gamma]\). Consequently its contribution is at most \(e^{-\gamma}\). Cauchy–Schwarz and phase averaging give a nonnegative residual \(\epsilon_A=\int\frac12\sum_z|P'_A(z)-\alpha/M|\,dP(\phi)\) with \(\mathbb E_A\epsilon_A=O(e^{-\gamma/2})\). Restoring the rejected mass and the missing uniform mass via the triangle inequality costs at most the rejection probability. Thus, for every design,
\[
    \operatorname{TV}(P_A,G_t)\le \Pr(T>-\gamma)+O(e^{-c n})+\epsilon_A.         \tag{6}
\]
For the matching fixed-design lower bound, at each phase, \(T>\gamma\) specifies a set of error atoms of conditional mass individually exceeding \(q^{-(\ell-k)n}e^\gamma\). It contains at most \(q^{(\ell-k)n}e^{-\gamma}\) atoms. All of its translates by the supplied grid image together have at most \(M e^{-\gamma}\) atoms, since the grid image has size at most \(q^{kn}\). This set has conditional mass at least \(\Pr(T>\gamma\mid\phi)\) under the true law, and at most \(e^{-\gamma}\) under the reference. Measurability follows from finite union and continuous conditional masses. Integrating yields
\[
                 \operatorname{TV}(P_A,G_t)\ge \Pr(T>\gamma)-e^{-\gamma}.       \tag{7}
\]
The scalar \(X\) is uniformly bounded on the heat compact interval. Its variance is strictly positive from the different digit masses on the open phase neighborhood used above; continuity gives a uniform lower bound. Berry–Esseen for the scalar independent summands therefore gives, uniformly in the real threshold \(h\),
\[
                  \Pr(T>h)=\mathsf N(z_n-h/s_n)+O(n^{-1/2}).                    \tag{8}
\]
With \(\gamma=12\log n\), Markov gives \(\epsilon_A\le n^{-2}\) except with probability \(O(n^{-4})\); (6)–(8) prove (1) and the mean statement.

## 5. From a forward profile to a representation barrier

Fix a good design on which the TV distances in (4) for all proper row subsets are at most \(e^{-c''n}\); by Markov and the finite number of subsets this excludes probability \(O(e^{-c''n})\) for a possibly smaller \(c''>0\). For the true draw one term of the known grid mixture is its generating label, so pointwise
\[
                       \log (dP_A/dG_t)(Y)\ \ge\ T .
\]
No identification of this term from the output is involved. For any positive densities \(P',Q'\), the mass of \(\{dP'/dQ'>e^\gamma\}\) under \(P'\) is at most \(\operatorname{TV}(P',Q')/(1-e^{-\gamma})\), by subtracting the two masses on that set. Apply this to the two true marginals against their respective product references. Except on an exponentially small event under \(P_A\), their two log density ratios are each at most \(\gamma\). As \(G_t\) is a product across the cut, at the true draw off these exceptional events,
\[
            \log\frac{dP_A}{d(P_{A,L}\otimes P_{A,R'})}(Y)\ \ge T-2\gamma .
\]
Apply (3) with \(\eta=e^{-\gamma}\), \(K=e^\gamma\), \(\tau=\gamma\). Every admissible \(r\)-term mixture satisfies
\[
                       \Pr(T>\log r+6\gamma)\le
                                     \delta+4e^{-\gamma}+O(e^{-c''n}).         \tag{9}
\]
Using (8), invert \(\mathsf N\) on an enlargement of the fixed compact \(\delta\)-interval. Its inverse is Lipschitz there, so the quantile error times \(s_n\) is \(O(1)\). Combining this with \(\log r\ge0\) gives (2). This avoids the order-\(\delta n\) loss of an entropy-continuity bound at a constant approximation tolerance. It only excludes small **positive** mixtures across the specified whole-row cuts, not other forms of computation.

## 6. Deterministic evaluation of the scalar profile

Both \(\mathbb E X\) and \(\mathbb E X^2\) are integrals from 0 to 1 of
\[
       \sum_{j=0}^{q-1}\frac{f_t((u+j)/q)}q
                    \big[\log(q f_{q^2t}(u))-\log f_t((u+j)/q)\big]^a,
                   \qquad a=1,2 .
\]
The summands extend to a fixed complex strip around the real axis: the heat Fourier series and its derivatives converge uniformly on any fixed strip, and on the real axis the densities are uniformly bounded below on the fixed heat interval. Take a sufficiently small strip so their real parts remain strictly positive, and use the principal holomorphic logarithm separately on each heat factor. The integrands are uniformly bounded and periodic of period one; a unit shift permutes the digits. Contour shift thus bounds their Fourier coefficients by \(D e^{-2\pi h_0|m|}\) for some fixed \(D,h_0>0\). The periodic \(L\)-point trapezoid average incurs error \(O(e^{-2\pi h_0L})\), since only frequencies divisible by \(L\) survive.

Compute the two moments with error \(O(\varepsilon/\sqrt n)\) to evaluate \(z_n\) with error \(O(\varepsilon)\), using \(V\ge c\) and bounded \(|z_n|\). This requires \(L=O(\log(n+2)+\log(2+1/\varepsilon))\) samples with that many bits up to constants. The real scalar heat tails are bounded by Gaussian tails uniformly on the compact interval, and evaluating the retained exponentials, cosines and logarithms at polynomial bit precision uses their usual convergent series with range reduction. The normal CDF at bounded \(z_n\) is likewise computable with a factorial-decaying Taylor tail. If the product density itself is required at a known rational torus point, its log is a sum of \(\ell n\) scalar terms with the same lower bound on each heat factor, hence has an additive log approximation in deterministic time polynomial in the point's input length and the precision bits. This is a usable forward approximation in the error regime of (1), not a uniform relative-density approximation to \(P_A\).

## Sources and limits

Channel resolvability, positive-mixture/common-information comparisons, and Gaussian second-order asymptotics are established tools; compare [Watanabe–Hayashi](https://arxiv.org/abs/1404.5507), [Braun–Jain–Lee–Pokutta](https://eccc.weizmann.ac.il/report/2013/158/), [Jain–Shi–Wei–Zhang, Theorem 1.3](https://www.comp.nus.edu.sg/~rahul/allfiles/QStateGen.pdf) for a different one-shot common-information comparison, the linked earlier ring TV theorem, and the [scalar-input KL profile](ring-lwe-fixed-odd-kl-profile.md). The increments here are the robust constant-error positive-rank consequence at criticality, the arbitrary-fixed-\(k\) prime-modulus calculation for the given ring ensemble, and the precision-bit evaluation of the resulting Gaussian profile. The argument is solely for the stated fully given forward law and reference, a fixed odd prime, fixed dimensions in ring rows, and same scalar wrapped heat time. It makes no claim about search, decoding, security assumptions, implementations, or any fixed real parameter set.
