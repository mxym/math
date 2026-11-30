# Random logarithmic divisor nets and one-query balancing

This is a mathematical preconditioner, not a factoring algorithm. Its unanswered step is still the search for a near-equal divisor pair. It concerns abstract positive integers only.

## 1. Statement

Write \(n=\operatorname{bit}(N)\), with bit length in base two. Fix rational \(0<\alpha<1/2\). There is a fixed positive rational \(c_\alpha\) and a randomized polynomial-bit-time transformation on a composite integer \(N\) with the following properties:

* It either returns a verified proper divisor of \(N\), or returns an odd square \(M\) with known integer square root, \(\gcd(M,N)=1\), \(N/144<M\le N/16\), and \(T=MN\) of at most \(2n\) bits.
* If there exists a split \(N=pq\) with \(2^{\alpha n}\le p\le q\), then, except on a set of random tapes of probability at most \(2^{-c_\alpha n^{3/5}}\), the transformation returns a verified divisor or \(T\) admits a split \(U V=T\) with
  \[
     \frac{\max(U,V)}{\min(U,V)}
     \ \le\ 1+2^{-\left\lfloor c_\alpha\operatorname{bit}(T)^{3/5}\right\rfloor}.
     \tag{1}
  \]
  On one good tape this holds simultaneously by lifting each split of \(N\) in the stipulated range; the output need not designate a lift.
* On **every** tape that produces \(T\), **any** valid answer to (1) yields a proper divisor \(\gcd(U,N)\). This soundness does not depend on whether the random net was good. A particular query can lack a valid answer on a bad tape.

There is no supplied factor, approximate factor, or hidden side information. The large-split hypothesis is a range on inputs, not information about a split sent to the transformation. It includes all positive-integer splits in that range, not just prime or coprime blocks. Random choices in the preconditioner are unconditioned, independent samples; it does not resample until the net is good, and it does not test the net. Nor does it require prime factorization of the multiplier.

The predecessor [One-query balancing by a known square](https://github.com/mxym/math/blob/06df90aff7b82e2dd9651f24915928ba5e86f264/research/euclidean-tensor-geometry/theoretical-cryptography/one-query-odd-square-balancing/PROOF.md) is the repository proof with Git blob `d6107959c4d33d2385d8bb7d13f5b973d53426ea`. Its Theorem 3 gives a deterministic \(2^{-\Theta_\alpha(n^{1/2})}\) relative window in this range. The new ingredient is a Fourier-certified random divisor net, allowing exponent \(3/5\) rather than \(1/2\), at the cost of randomization and a small chance of missing the promise. It does not remove the remaining search.

## 2. A uniform Fourier gap

For integer \(K\) let \(J\) be uniform on the \(K\) consecutive integers \(K+1,\ldots,2K\), and put \(A=2J+1\). On \(\mathbb R/\mathbb Z\) use phases \(\log_3 A\). For all sufficiently large \(K\), we have
\[
 \left|{\mathbb E}\exp(2\pi i k\log_3 A)\right|\le 3/4
 \quad\left(
 k\in\mathbb Z_{>0},\quad
 t=\frac{2\pi k}{\ln3}\le
     \exp\!\left(\frac{(\ln K)^{3/2}}{100}\right)\right).
 \tag{2}
\]
All thresholds below are effective; there is no analytic number theory conjecture.

After removing a unit complex factor, the left side is
\[
 \left|\frac1K \sum_{j=K+1}^{2K}(j+1/2)^{it}\right|.
\]
For \(t\le \sqrt K\), scaling by \(K\) makes a shifted Riemann sum for \(\int_1^2 x^{it}\,dx\), up to a unit scalar. It has error \(O(t/K)\): on \([ (j-1)/K,j/K]\) the sample \((j+1/2)/K\) is at distance at most \(3/(2K)\) and the absolute derivative on \([1,3]\) is at most \(t\). The integral has magnitude at most \(3/\sqrt{1+t^2}\), which is less than \(0.53\) for \(t\ge 2\pi/\ln3\) (use \(t>5.7\)). This is below \(3/4\) for large \(K\), uniformly in the low band.

For \(\sqrt K<t<K\), write \(z_j=\exp(it\ln(j+1/2))\) and let \(\Delta_j=t\ln(1+(j+1/2)^{-1})\). This increment decreases with \(j\), lies in \([t/(2K+2),1]\), and is strictly positive, by the elementary bounds \(x/(1+x)\le\ln(1+x)\le x\). Set \(v_j=1/(1-\exp(i\Delta_j))\). Then \(z_j=v_j(z_j-z_{j+1})\). Moreover \(\Re v_j=1/2\) and \(\Im v_j=\frac12\cot(\Delta_j/2)\) increases with \(j\). The sum telescopes by parts, and the variation of \(v_j\) and the two endpoint terms have total size \(O(K/t)\), since \(\Delta_j\ge t/(2K+2)\). On division by \(K\) the magnitude is \(O(K^{-1/2})\).

For \(t\ge K\), apply [Ford, *Vinogradov's integral and bounds for the Riemann zeta function*, Theorem 2](https://arxiv.org/abs/1910.08209), with \(u=1/2\), upper endpoint \(2K\), and exponent sign changed by conjugation. The bound after division by \(K\) is \(9.463\exp(-(\ln K)^3/(133.66(\ln t)^2))\), which is at most \(9.463\exp(-10000/133.66)<3/4\) in the asserted band. All three ranges together prove (2). We use the sum bound itself; no use of \(\zeta\)-zeros or extra assumption is necessary.

## 3. The divisor net

Take \(m\) independent copies \(a_1,\ldots,a_m\) of \(A\), and write \(H=\prod_i a_i\). Let \(\mu\) be the law on the circle of \(\sum_i \epsilon_i\log_3 a_i\) with independent fair \(\epsilon_i\in\{0,1\}\), conditional on the fixed copies \(a_i\). Its support consists of the log phases of the indexed subset products. The same arithmetic value may occur multiple times; the proof uses the probability measure with multiplicity, not the uniform distribution on the set of distinct divisors. In particular, each support element is the phase of a divisor of \(H\) with no primality or pairwise coprimality requirement on the \(a_i\).

Set \(B=2^{\lfloor m/32\rfloor}\) and suppose (2) holds through \(k=B\). For \(1\le k\le B\), factoring the Fourier coefficient of \(\mu\) and using independence of the \(a_i\) gives
\[
 {\mathbb E}_{a}|\widehat\mu(k)|^2
 = \prod_{i=1}^m {\mathbb E}_{a_i}\frac{1+\cos(2\pi k\log_3 a_i)}2
 \ \le\ (7/8)^m.
\]
Cauchy–Schwarz and Markov then imply
\[
 {\mathbb P}_{a}\!\left(\sum_{k=1}^{B}|\widehat\mu(k)|>1/4\right)
 \le 4B(7/8)^{m/2}\le 4\cdot 2^{-m/16}.
 \tag{3}
\]
For the last inequality, \(7^{16}<2^{45}\) implies \((7/8)^{1/2}2^{3/32}<1\).

On the complementary event the support of \(\mu\) is a \(B^{-1/2}\)-net **for every point** of the circle simultaneously. Indeed the Fejér kernel
\[
 F_B(x)=\frac1B\left|\sum_{j=0}^{B-1} e^{2\pi i jx}\right|^2
\]
has mean 1 and Fourier coefficients in \([0,1]\) supported on \(|k|<B\), by expanding the squared magnitude. Thus \((F_B*\mu)(y)\ge1/2\) for every \(y\). If every support point had circle distance \(>B^{-1/2}\) from \(y\), the estimate
\[
 F_B(x)\le \frac1{4B\|x\|_{\mathbb R/\mathbb Z}^{\,2}}
\]
at nonzero distances, obtained from the geometric sum and \(|\sin\pi x|\ge2\|x\|_{\mathbb R/\mathbb Z}\), would give \((F_B*\mu)(y)\le1/4\), a contradiction. If \(B^{-1/2}\ge1/2\) the assertion is automatic. No enumeration of the support or the frequencies is needed by the transformation.

## 4. Height, lifting, and bit cost

For each sufficiently large \(n\), use the exact integer parameters
\[
 \ell=\lfloor n^{2/5}\rfloor,\quad K=2^\ell,\quad
 m=\left\lfloor \frac{\alpha n}{16(\ell+3)}\right\rfloor .
 \tag{4}
\]
They satisfy \(m\asymp_\alpha n^{3/5}\). In (2), \(\ln t_B\) is at most \(\ln(2\pi/\ln3)+(m/32)\ln2\). The ratio of this upper bound to \((\ln K)^{3/2}\) tends to \(\alpha/(512\sqrt{\ln2})<1/100\). Thus (2) holds through \(B\) for the required sufficiently large lengths. This analytic argument involves only constants and elementary asymptotics; it is not a numerical test used on inputs.

First check \(\gcd(N,2)\), \(\gcd(N,3)\), and each \(\gcd(N,a_i)\) separately after sampling the \(a_i\). Each of these bases is less than \(N\) for sufficiently large \(n\); a nonunit gcd is proper. Otherwise \(N\) is odd and coprime to \(3H\). Notice that the failure probability (3) is for the original independent samples. No conditional expectation given a successful gcd test is needed: if a gcd test already splits \(N\) we count a success irrespective of the net.

Since \(a_i<2^{\ell+3}\), \(\log_2 H\le \alpha n/16\). Choose \(s\) largest with \(16(3^sH)^2\le N\) and set \(Q=3^s H\), \(M=Q^2\). Existence for large \(n\) follows from the bound on \(H\). Maximality gives \(N/144<M\le N/16\). We also have \(3^s> \sqrt N/(12H)\), so that \(s\ge 1+\log_3 H\) for large \(n\), again by the height bound.

For a split \(p,q\) in the promised range, put \(Z=p Q/\sqrt N\). Then \(p/12<Z\le p/4\) and \(Z\le Q\). By the net property, some indexed product \(h\mid H\) and some integer \(j\) obey
\[
 \left|\log_3 Z-\log_3 h-j\right|\le B^{-1/2}.
 \tag{5}
\]
The target \(\log_3 Z\) may depend on the entire sample and on the chosen \(s\): the net is simultaneous, so there is no independence issue at this step. Since \(h\le H\), the unrounded difference in (5) is at least \(\log_3(p/(12H))\), which exceeds 1 for large \(n\) in the stipulated range. It is at most \(\log_3 Q=s+\log_3 H\le2s-1\). For large \(n\), (5) therefore has \(0\le j\le2s\), and \(b=3^j h\) divides \(3^{2s}H^2=M\). These assertions do not require that \(h\) be coprime to 3.

Now \(((M/b)p,bq)\) has product \(T\), and its larger-to-smaller ratio is \(\exp(2|\ln Z-\ln b|)\). For \(2(\ln3) B^{-1/2}\le1\), (5) and \(e^x\le1+2x\) on \([0,1]\) bound that ratio by \(1+8 B^{-1/2}\le1+2^{4-m/64}\). Since \(\operatorname{bit}(T)\le2n\) and \(m\ge\alpha n^{3/5}/64\) for sufficiently large \(n\), \(c_\alpha=\alpha/100000\) suffices for both (1) and probability (3), after a fixed lower cutoff on \(n\).

For any received answer satisfying (1), first check the integer product and the ratio by cross multiplication. If \(\gcd(U,N)=1\) then \(U\mid M\) and \(V\ge N\); if \(\gcd(U,N)=N\) then \(V\mid M\) and \(U\ge N\). Either extreme has ratio at least \(N/M\ge16\), inconsistent with (1), which is at most 2. This handles multiplicities as well and proves all-answer soundness. It does not assert that an arbitrary proper factor of \(T\) suffices.

All the executed steps use ordinary integer arithmetic. The floor defining \(\ell\) is an integer fifth-root comparison with \(n^2\). Each sample \(J\) uses exactly \(\ell\) fair bits, since \(K=2^\ell\); the total count is \(m\ell=O_\alpha(n)\). Each multiplication, gcd and comparison works with \(O(n)\)-bit values and their number is polynomial in \(n\), even using ordinary arithmetic and repeated multiplication by 3 to find \(s\). The integer exponent in the ratio test can be computed for rational \(c_\alpha=a/d\) by comparing \((jd)^5\) with \(a^5\operatorname{bit}(T)^3\). The finitely many smaller lengths may use trial division; the cutoff is a fixed, effective constant for fixed \(\alpha\), not a claimed useful practical size. The proof never evaluates an exponentially long sum as a step on \(N\), and does not compute \(Z,h,b,U\), or \(V\) when preparing the query.

## 5. Scope and comparison

* The analytic-to-discrete part is independently a logarithmic divisor-net statement: a product of \(m\) sampled odd integers of \(O(m^{2/3})\) bits has indexed subset-divisor phases forming a net of radius \(2^{-\Omega(m)}\) with probability \(1-2^{-\Omega(m)}\), if the implicit size constant is large enough. The arithmetic normalization above uses their combined size \(O(m^{5/3})\), yielding the exponent \(3/5\). More generally the same proof would give the exponent \(a/(a+1)\) from a uniform Fourier-gap band of height \(\exp(c(\ln K)^a)\) with \(a>0\); it is the form of the band, not a tuned numerical constant in Ford's bound, that matters here.
* [Hall, *The divisors of integers II*](https://matwbn.icm.edu.pl/ksiazki/aa/aa28/aa2823.pdf) puts log phases of ordinary divisors modulo one in a classical spacing setting. Here the probability law instead comes from individually sampled bounded integers, indexed subsets and a total height constraint, and the conclusion is a simultaneous covering guarantee. [Ford, Green and Koukoulopoulos](https://doi.org/10.1007/s00222-022-01177-y) study concentrations and equal sums, which are not a covering guarantee of this ensemble. This limited comparison is not a claim of historical priority.
* [Hittmeir's subset-sum work](https://arxiv.org/abs/2205.10074) treats search and modular constraints on sums of divisors. Here the subset products are **only used to prove existence of a near-balanced split** on an explicitly constructed integer, and the genuine output condition is verified if an answer is supplied. No polynomial-time search for that answer is derived. Even though the relative window is substantially narrower than the previous one, for \(L=\operatorname{bit}(T)\) a guaranteed margin \(2^{-\Omega(L^{3/5})}\) is not a guarantee of the \(2^{-\Theta(L)}\) type needed to make the usual near-square search polynomial. In the elementary integer-sum search, the identity \(U+V-2\sqrt T=(U-V)^2/(U+V+2\sqrt T)\) would give a still-exponential candidate upper bound in this window. No improved general factoring time follows. No deterministic matching \(3/5\) reduction, full-input \(3/5\) window regardless of size of a split, or optimality claim is made.
