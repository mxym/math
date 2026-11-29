# Conditional-variance derandomization of moment-bounded modular phase fibers

The following is an **instance-dependent** deterministic additive approximation scheme, not a pseudorandom generator. It replaces a short-seed search for a weighted phase mean by a path choosing one point of a smoothed test. A conditional high-moment martingale makes the lower-degree subproblems uniformly bounded even though individual entries of the test can be large.

**Phase theorem.** Fix finitely many primes, a bounded modulus power for each, a phase grade \(t\) as defined below and a bound on site size in digits. Draw the digits independently and uniformly in their respective prime fields; group the digits into disjoint sites. A test has scalar value
\[
       f(x)=e(P(x))\prod_i u_i(x_i)
\]
where \(P\) is a grade-\(t\) modular phase angle, the \(u_i\)'s are arbitrary complex site tables, and \(x_i\) is the site's block. Suppose a supplied integer \(B\ge1\) bounds \(\|f\|_{2^{t+1}}\) under this uniform law. For arbitrary additive site labels \(g_i(x_i)\) in an explicitly represented finite abelian group \(G\), form the fiber vector
\[
       F(g)=\mathbb E\left[f(X)\mathbf1_{\{\sum_i g_i(X_i)=g\}}\right] .
\]
There is a uniform deterministic algorithm producing a sparse vector \(\widetilde F\) with
\[
       \|\widetilde F-F\|_{\ell_2(G)}\le \varepsilon
\]
in bit time polynomial in the explicit input size, \(B\) and \(1/\varepsilon\); the exponents may depend on the fixed parameters. Absent entries count as zero. The tables may contain Gaussian rationals or algebraic numbers in one fixed effectively represented number field and embedding. A supplied \(B\) may be checked from the explicit product factors. In the bounded case \(|u_i|\le1\), \(B=1\) suffices. The full exponent grade uses the indicated prime-matched uniform digit domain; it is not a statement for arbitrary modulus on arbitrary binary-biased laws.

**Quantum consequence.** At **every fixed cyclic qudit dimension** \(d\), a phase-specified pure cyclic Weyl stabilizer state, including a nonfree label module, has a deterministic additive **FPTAS** for its complex overlap with any normalized product bra. This strengthens [the deterministic quasipolynomial estimate for arbitrary cyclic stabilizers](FactorWeightedPhaseDigitGauge.md) and [the earlier FPTAS restricted to free label modules](FactorRobustModularPairFPTAS.md). It still concerns one normalized stabilizer state and one product bra, not a general Clifford circuit with product input and product output, or \(\mathsf P\) versus \(\mathsf{BQP}\) itself.

## 1. A phase grade closed under shifted conjugate products

Use ordinary representatives \(0,\ldots,p-1\) for digits of prime \(p\). With fixed \(a_p\), define the grade-\(t\) phases by
\[
     e(P(x))=\prod_p \prod_{b=1}^{a_p}
                e_{p^b}(P_{p,b}(x^{(p)})),
     \qquad \deg P_{p,b}\le\left\lfloor t/p^{b-1}\right\rfloor .
\tag{1}
\]
The polynomials \(P_{p,b}\) have integer coefficients, and \(x^{(p)}\) denotes **only** digits of that prime. Constants are allowed at grade zero. Site magnitudes and phases in the \(u_i\) may depend on all the primes in the site. A restriction of digits preserves the grade.

For coordinatewise group shifts \(a,b\), the phase of \(f(x+a)\overline{f(x+b)}\) has grade at most \(t-1\) for \(t\ge1\). For a monomial of degree \(D\ge1\) at modulus \(p^j\), the difference of the two ordinary integer shifts has degree at most \(D-1\). The difference between cyclic and ordinary shifts is a sum of wrap terms divisible by \(p\), each depending on at most \(D\) distinct coordinates. After dividing by \(p\), view these as arbitrary small tables at modulus \(p^{j-1}\) and interpolate on \([p]\) in at most \(p-1\) degrees per coordinate. The Vandermonde differences \(1,\ldots,p-1\) are units. The ordinary terms' grade is at most \(p^{j-1}(D-1)<p^{j-1}D\); for \(j>1\) the wrapped terms' grade is at most \(p^{j-2}(p-1)D<p^{j-1}D\). For \(j=1\) the wrap terms vanish. Contributions may be collected in explicit polynomials because all considered degrees and local tables are fixed-size. This is a weighted form of the modular derivative step in [Lee–Lovett–Nareddy–Viola](https://eccc.weizmann.ac.il/report/2026/251/), Lemma 2.5. The transformed weight is again a product of site tables, and a difference of labels under the two shifts is again site-additive. These facts hold even if we fix part of a site to different values in the two shifted copies: make those values components of the two shifts before restricting the common input.

## 2. Small-bias smoothing and accessible conditional moments

Write \(\mathcal H=\mathbb C^G\) and \(\mathbf f(x)=f(x)\mathbf e_{g(x)}\), \(g(x)=\sum_i g_i(x_i)\). The one-hot vectors \(\mathbf e_g\) are orthonormal, so \(\|\mathbf f\|_{L^s(\mathcal H)}=\|f\|_s\). We never allocate a full vector of size \(|G|\). For any \(\delta\in(0,1)\), construct an explicit list of translations \(L\) on the product digit group whose uniform law has nontrivial character magnitudes at most \(\delta\); its length is polynomial in the digit count and \(1/\delta\). For a prime digit group of dimension \(n'\), take all \(a,b\in\mathbb F_{p^h}\) and output
\[
 \big(\mathrm{Tr}_{\mathbb F_{p^h}/\mathbb F_p}(ba^{i-1})\big)_{1\le i\le n'}
\]
with \(p^h\ge(n'+1)/\delta\) and minimal positive \(h\). Nontrivial character expectation is the probability that a nonzero polynomial of degree at most \(n'-1\) vanishes at \(a\), using nondegeneracy of trace duality in \(b\). Enumerating monic polynomials and testing for divisors of degree at most \(h/2\) already builds the required field in polynomial time at fixed \(p\). Take the independent product of these lists across the fixed number of primes; for an empty group use the singleton zero list. Multiplicities are allowed.

For any Hilbert-valued input \(h\) on a uniform finite group, write \(T_L h(x)=\mathbb E_{a\in L}h(x+a)\). Fourier Parseval (coordinatewise, or directly in the Hilbert space) gives
\[
     0\le \mathbb E\|T_Lh\|^2-\|\mathbb E h\|^2
        \le\delta^2\,\mathbb E\|h\|^2 .
\tag{2}
\]
In particular the shift average \(\mathbf q=T_L\mathbf f\) has the **same** mean as \(\mathbf f\). Its conditional second moments are computable through a lower-grade estimator: the inner product of one shifted vector term and another is, with the convention linear in the first argument,
\[
 f(x+a)\overline{f(x+b)}
     \,\mathbf1_{\{g(x+a)-g(x+b)=0\}} .
\tag{3}
\]
This is the zero fiber of a grade-\((t-1)\) scalar test with an additive label. One may restrict the common \(x\) to a prefix and then use the lower-grade estimator on the remaining digits. Translations which fix different child digits are realized by adding the child difference to one of the offsets in (3). This does not mix two independent copies of the suffix and hence does not lose the modular degree drop.

## 3. The greedy path and its numerical budget

Induct on \(t\). Section 4 gives the base. Assume \(t\ge1\), let \(n\) be the number of not-yet-fixed digits of the current instance, \(s=2^{t+1}\), and ignore the trivial empty input. For clarity use \(0<\varepsilon<1\) and the rational parameters
\[
  \delta=\frac{\varepsilon}{16B(n+1)},\quad
  c_0=\frac{\varepsilon^2}{256(n+1)},\quad
  \tau=\frac{c_0}{4(n+1)},\quad
  Q=|L|B^s,\quad \lambda=\frac{c_0}{1+Q}.
\tag{4}
\]
Use \(L\) of bias at most \(\delta\) and \(\mathbf q=T_L\mathbf f\). For a prefix \(w\), let \(\mu_w=\mathbb E_{\rm tail}\mathbf q(w,X_{\rm tail})\), and \(V_w=\mathbb E_{\rm tail}\|\mathbf q(w,X_{\rm tail})-\mu_w\|^2\). All expectations here are uniform on the remaining digits. Also set the nonnegative scalar
\[
 M_w=\sum_{a\in L} \mathbb E_{\rm tail}
                                |f(w+a_{\rm pref},X_{\rm tail})|^s .
\tag{5}
\]
The suffix shift of \(a\) need not appear in (5) since it preserves the uniform tail. The values \(M_w\) are exact products of local conditional moments, summed over the polynomial list. This works when a prefix partially fixes a site, since its remaining part is still a fixed-size table. In particular \(M_{\varnothing}\le Q\). If the next digit domain has size \(r\), each \(M_{wc}\le r M_w\) and their average is \(M_w\).

For every candidate child \(c\), define the real score
\[
       V_{wc}+\|\mu_{wc}-\mu_w\|^2+\lambda M_{wc}.
\tag{6}
\]
The average of (6) is \(V_w+\lambda M_w\) by conditional variance and the martingale identity for \(M\). If all scores are estimated to error at most \(\tau\), choose a minimum estimated score, breaking ties in the fixed digit order. The true chosen score is at most the parent potential plus \(2\tau\). At the root, \(V_{\varnothing}+\lambda M_\varnothing\le 2c_0\) by (2) and \(\|f\|_2\le B\). Induction along the path bounds each accepted prefix potential by \(2c_0+2n\tau<3c_0\). In particular \(M_w\le3(1+Q)\). We use this bound only on accepted prefixes; every tested child of such a prefix has \(M_{wc}\le 3r(1+Q)\).

We now justify the score estimates without knowing \(\mu_w\). Put \(r_0=\max p\) and \(\Theta=4r_0(1+Q)\). For any tested child \(wc\) and \(a\in L\), each term \(f(wc+a_{\rm pref},X_{\rm tail}+a_{\rm tail})\), and any further tail shift of that term, has conditional \(L^s\) norm at most \(\Theta\) by (5) and the child bound. Hölder gives \(L^{s/2}\) norm at most \(\Theta^2\) for every product in (3) involving any two such terms. Thus every recursive query can use the **integer** moment bound \(\Theta^2\) at grade \(t-1\), whose required exponent is exactly \(s/2=2^t\).

Let \(\mathbf q_c(x)=\mathbf q(wc,x)\) on the common tail and \(\mathbf d_c(x)=\mathbf q_c(x)-r^{-1}\sum_b\mathbf q_b(x)\). Their means differ by \(\mu_{wc}-\mu_w=\mathbb E\mathbf d_c\). The \(L^2\) norms of \(\mathbf q_c,\mathbf d_c\) are at most \(\Theta,2\Theta\). Take an explicit independent shift list \(L'\) on this tail at bias \(\delta'=\tau/(100\Theta)\), and estimate the three second moments
\[
       \mathbb E\|\mathbf q_c\|^2,\qquad
       \mathbb E\|T_{L'}\mathbf q_c\|^2,\qquad
       \mathbb E\|T_{L'}\mathbf d_c\|^2 .
\]
By (2), subtracting the second from the first and adding the third approximates \(V_{wc}+\|\mu_{wc}-\mu_w\|^2\) with smoothing error at most
\(5\Theta^2(\delta')^2<\tau/4\). Expand these second moments into lower-grade queries (3). The absolute sum of the coefficients is at most \(1,1,4\), respectively, since the coefficient absolute sum of \(\mathbf d_c\) is at most two. Query the induction scheme at error \(\tau/32\) and read its zero entries; the total query error in the score is at most \(6\tau/32\). Use real parts and add \(\lambda M_{wc}\) exactly. In particular the score error is less than \(\tau\). This analysis is not circular: the moment input for the scores of **all** the current children is certified by the already accepted parent, independently of which child will be accepted.

Summing the greedy inequalities telescopes \(V_w+\lambda M_w\), giving on the chosen path \(w_0=\varnothing,\ldots,w_n\)
\[
        \sum_{j=1}^n\|\mu_{w_j}-\mu_{w_{j-1}}\|^2
                  \le 2c_0+2n\tau<3c_0 .
\]
Cauchy–Schwarz now gives \(\|\mu_{w_n}-\mu_\varnothing\|\le\sqrt{3nc_0}<\varepsilon/2\). Output \(\mu_{w_n}=\mathbf q(w_n)\) explicitly as a sum over the short list \(L\); its support size before cancellations is at most \(|L|\). Its target \(\mu_\varnothing\) is exactly \(F\). The small gap in constants allows final rounding. The path is not claimed to be a universal sample for other functions, and summing absolute errors over exponentially many output labels was never required.

## 4. Base case, representation and bit time

At grade zero the phase is constant, and the fiber vector is a product of one-site signed convolution steps. Compute a positive rational upper bound \(L_i\) on \(\mathbb E|u_i|\), within multiplicative \(1+1/(n+1)\) of its true value, or return the zero vector when that table is identically zero. Fixed size and a fixed number field give an inverse-exponential lower bound on any nonzero magnitude in terms of input bits, so these bounds take polynomial precision. With \(A=\prod_i L_i\), one has \(A\le e\|f\|_1\le eB\). Divide the weights of each step by \(L_i\); the normalized signed translation mixture contracts \(\ell_1\) and \(\ell_2\), since its coefficients have total absolute sum at most one. After each step drop entries of modulus less than \(h=(\varepsilon/(2(1+A)(n+1)))^2\). The table \(\ell_1\) norm does not exceed one, so each trimming has \(\ell_2\) error at most \(\sqrt h\), and retains at most \(1/h\) entries. Restore \(A\) and the constant phase. All shifts, merges and trims act on sparse dictionaries with the explicit group operation. The claim also covers a trivial \(G\), where grade-zero estimation is just the exact product of local means.

For higher grades the number of digits and each branch alphabet are polynomially bounded and fixed-size, respectively. The two shift lists and the expansion over their pairs have sizes polynomial in \(n,B,1/\varepsilon\). The new moment bound \(\Theta^2\) and reciprocal requested error \(32/\tau\) are likewise polynomial in those quantities. The recursion depth is exactly at most the fixed grade \(t\), so composing these polynomials still gives polynomial time. Coefficients of the shifted modular polynomials can be reduced in their fixed moduli; the product weights in any derivative query have at most \(2^t\) original table factors per site. Restrictions of fully fixed sites can either retain them as constant size-one sites or multiply them into a single scalar. Even integer powers \(s\), group translations, base trimming comparisons, and recursive scalar estimates are computable with polynomial-bit arithmetic in a fixed algebraic field (where needed compare squared moduli). Exact sum denominators have polynomial bit lengths by multiplying over the polynomial number of input coefficient occurrences and over the polynomial-sized lists for the fixed depth arithmetic; one can also round scalar totals with the displayed error slack. For product bras, a common fixed field may be enlarged by \(\sqrt d\) and the relevant roots. No matrix of dimension \(|G|\) or exponentially precise original mean is requested.

## 5. Normalized product bras supply the moment hypothesis

Use the [radix Fourier gauge and bounded-degree digit reconstruction](FactorWeightedPhaseDigitGauge.md), Sections 4–6. This takes a phase-specified pure cyclic stabilizer of fixed local dimension \(d\), with no freeness assumption, to amplitudes
\[
     \alpha d^{-n_s/2}\prod_{p^a\Vert d} e_{p^{b_p}}\big(P_p(x^{(p)})\big),
\]
where \(n_s\) is the number of physical sites, \(b_p=a+\mathbf1_{p=2}\), \(P_p\) has bounded degree depending only on \(d\), and \(\alpha\) is the original specified unit phase at its old support reference. Use the primary digits themselves as phase inputs, before any Boolean encodings. Each phase in the gauge uses **only its own primary digits**, because the original Weyl stabilizer projectors factor across primary components. Its radix digit Fourier transform is local at each physical site, so the transformed bra is still a product across the sites, even if each site's vector mixes the primary factors. Under uniform independent digits the site labels are uniform in their \(d\)-element alphabet. The degree and fixed prime powers imply a fixed common grade as in (1).

Let the transformed local bra coefficients be \(z_i(x)\). They may first be rounded to Gaussian rationals inside the unit ball with total tensor error at most \(\varepsilon/8\), by local norm error \(O(\varepsilon/(n_s+1))\) and telescoping products of norm at most one. Let \(u_i(x)=\sqrt d\,z_i(x)\), so the complex overlap is \(\alpha\mathbb E[e(P(X))\prod_i u_i(X_i)]\). For \(A_i=|u_i(X_i)|\) under the **uniform** site law, \(0\le A_i\le\sqrt d\), \(\mathbb E A_i^2\le1\), and \(C_i=\mathbb E A_i\le1\). If \(C=\prod_i C_i\le\varepsilon/4\), the absolute overlap is at most \(\varepsilon/4\). In implementation compute a rational upper bound \(\widehat C\ge C\) with gap at most \(\varepsilon/8\) using per-site upper approximations clipped at one, and return zero if \(\widehat C\le\varepsilon/4\). Otherwise \(C>\varepsilon/8\) and
\[
        \sum_i(1-C_i)\le \log(8/\varepsilon), \qquad
        \mathbb E(A_i-1)^2\le2(1-C_i).
\tag{7}
\]
Take the fixed even \(s=2^{t+1}\). Taylor's formula on \([0,\sqrt d]\), with \(K=\tfrac12 s(s-1)\max(1,d^{(s-2)/2})\), gives \(u^s\le1+s(u-1)+K(u-1)^2\) on that interval. After averaging,
\(\mathbb E A_i^s\le1+2K(1-C_i)\). Hence
\[
      \|f\|_s^s=\prod_i\mathbb E A_i^s
              \le (8/\varepsilon)^{2K}.
\tag{8}
\]
Use the integer \(B=\lceil(8/\varepsilon)^{2K}\rceil\), a polynomial in \(1/\varepsilon\) for fixed \(d\). This controls high moments without requiring every coefficient to be close to one or pointwise bounded by one. Invoke the theorem with error \(\varepsilon/2\), and multiply the output by the specified phase to adequate precision. The state overlap is normalized and bounded by one, so final scalar rounding and the initial rounding fit the remaining error budget. This is the asserted deterministic FPTAS. The same argument also covers additive labels of the gauged digit coordinates if the target is the corresponding fiber vector: the fibers are orthogonal basis projections, so the vector of partial overlaps changes by at most the bra's Hilbert norm error, by Cauchy–Schwarz on each fiber.

## Context and limitations

[Viola's sum-of-small-bias proof](https://doi.org/10.1007/S00037-009-0273-5), [modular derivative grading](https://eccc.weizmann.ac.il/report/2026/251/) and the classical method of conditional expectations are prior ingredients. The additional algorithmic steps here are recursively estimating **conditional variances and conditional mean increments without their phases**, adding the computable conditional-moment term so no recursive input grows exponentially, and preserving additive-label constraints by Hilbert inner products. The resulting estimates are instance-specific: unlike the earlier weighted PRG this does not produce a shared generator, handle arbitrary heterogeneous input laws without an appropriate moment bound, or imply a general derandomization of Fourier shapes. [Van den Nest's](https://arxiv.org/abs/0911.1624) randomized overlap estimates for computationally tractable states use a different mechanism and are not claimed as new. A normalized stabilizer-product overlap is not a general amplitude after an exponentially large Choi conversion, postselection, or a long quantum path-sum normalization. Nothing here addresses such a rescaling or settles \(\mathsf P\) versus \(\mathsf{BQP}\).


## Reproduction

Run normal Python 3 (not optimized mode):

~~~sh
python3 verify_moment_guarded_phase_fibers.py
~~~

The exact checker tests 40 Hilbert-valued smoothing/greedy paths with 240 candidate scores and 240 label-difference identities, explicit modular carry interpolation for 144 graded derivatives at 4,872 argument tuples, 20 pruned signed convolution chains, and 96 high-moment product inequalities. It uses small full-domain mixtures and independent exact enumeration to check the finite identities, not the asymptotic small-bias construction or empirical timing of the full recursive algorithm.
