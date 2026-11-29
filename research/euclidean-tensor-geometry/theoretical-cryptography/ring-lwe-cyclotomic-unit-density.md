# Uniform cyclotomic unit density for the one-pivot Ring-LWE normal form

The [Lyubashevsky–Peikert–Regev Toolkit, Lemma 2.24 and Claim 2.25](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf) use a single uniformly sampled public coefficient as an invertible pivot. Claim 2.25 proves that its success probability is at least inverse polynomial in the field degree and in the bit length of the modulus. We give a stronger bound **uniform in the conductor**, a constant success bound for polynomially sized moduli, and sharp limiting statements when either the conductor or the modulus is fixed.

These are results about the public ring algebra and the success factor of an existing conditional distribution comparison. They do not change the noise, construct a decision oracle, or infer anything about unknown inputs or any implementation.

## 1. The bounds

Let \(m\ge2\) be any integer, \(K=\mathbb Q(\zeta_m)\), \(R=\mathbb Z[\zeta_m]\), and \(n=\varphi(m)\). For the rational modulus \(q\ge2\), set
\[
  \rho_m(q)=\frac{|(R/qR)^\times|}{|R/qR|},\qquad
  s_m(q)=\#\{p:p\mid q,\ p\nmid m\}.
\]
All logarithms below are natural except where otherwise noted. Let \(\operatorname{rad}\) be the product of distinct prime divisors.

**Theorem.**

1. An absolute constant \(c>0\) satisfies
   \[
           \rho_m(q)\ \ge\
          \frac{c}{(1+\log(2+s_m(q)))^2}
          \qquad\text{for every }m,q.
          \tag{1}
   \]
   In particular \(s_m(q)\le\log_2q\), and the bound does not deteriorate with the degree at fixed \(s_m(q)\). The same proof gives exponent \(2/r\) (with an absolute prefactor) if all the primes not dividing \(m\) but dividing \(q\) have residue degree at least \(r\ge1\).

2. Independently,
   \[
         \rho_m(q)\ \ge\ \frac12
               \exp\!\left(-\frac{2\log\operatorname{rad}(q)}{\log m}\right).
          \tag{2}
   \]
   If \(\gcd(q,m)=1\), the factor \(1/2\) is unnecessary and the exponential can be replaced by \(\exp(-\log\operatorname{rad}(q)/\log(m+1))\). In particular, \(q\le m^D\) implies a success probability at least \(\tfrac12e^{-2D}\). When \(q=m^{o(1)}\) the unconditional lower limiting bound \(1/2\) is sharp; when also \(\gcd(q,m)=1\) the success probability tends to 1.

3. If \(q\) is fixed, then
   \[
     \liminf_{m\to\infty}\rho_m(q)
                      =\min_{p\mid q}(1-1/p)^{\varphi(p-1)} .
          \tag{3}
   \]
   In fact the full set of subsequential limits is
   \[
       \{1\}\ \cup\
       \left\{(1-p^{-f})^{\varphi(M)/f}:
          p\mid q,\ \gcd(p,M)=1,\ M\ge1,\ f=\operatorname{ord}_M(p)\right\},
          \tag{4}
   \]
   with \(\operatorname{ord}_1(p)=1\).

4. For a **fixed** \(m\), write \(\kappa_K=\operatorname{Res}_{z=1}\zeta_K(z)\) and \(\gamma\) for Euler's constant. Then both worst-case asymptotics have the same precise constant:
   \[
     \min_{\substack{q\ge2\\\omega(q)\le s}}\rho_m(q)
                 \ \sim\ \frac{e^{-\gamma}}{\kappa_K\log s},
     \qquad
     \min_{2\le q\le X}\rho_m(q)
                 \ \sim\ \frac{e^{-\gamma}}{\kappa_K\log\log X}.
          \tag{5}
   \]
   Here \(\omega\) counts distinct prime divisors, and \(s,X\to\infty\) in the respective assertions. This does not claim that the exponent 2 in the **conductor-uniform** lower bound (1) is sharp.

## 2. Local product and the elementary budgets

For \(p\mid q\), remove the full \(p\)-part of \(m\):
\[
   M_p=m/p^{v_p(m)},\quad f_p=\operatorname{ord}_{M_p}(p),
       \quad d_p=\varphi(M_p)/f_p .
\]
The cyclotomic decomposition law gives \(d_p\) prime ideals over \(p\), each with residue field cardinality \(p^{f_p}\). Reduction modulo the radical of a finite ring characterizes units. Hence the CRT gives the exact product already used in Claim 2.25,
\[
                    \rho_m(q)=\prod_{p\mid q}(1-p^{-f_p})^{d_p}.
           \tag{6}
\]
In particular neither repeated factors in \(q\) nor ramification multiplicities add extra losses. We refer to primes dividing \(m\) as conductor primes, including \(2\) if the chosen index is twice odd and hence nonminimal.

Write \(u_p=-\log (1-p^{-f_p})^{d_p}\). Since \(M_p\mid p^{f_p}-1\) and \(-\log(1-1/y)\le1/(y-1)\) for \(y>1\),
\[
      u_p\le \frac{\varphi(M_p)}{f_p(p^{f_p}-1)}\le 1/f_p
           \le\frac{\log p}{\log(M_p+1)}.                  \tag{7}
\]
For the last step use \(p^{f_p}\ge M_p+1\), also valid when \(M_p=1\).

The \textit{total} conductor-prime contribution is at most 2. To see this for any \(m\), put \(b_p=\log(p^{v_p(m)})/\log m\) for \(p\mid m\); the \(b_p\) sum to 1. By (7), use \(\min(1,b_p/(1-b_p))\), interpreted as 1 at \(b_p=1\), as an upper bound per prime. If all \(b_p\le1/2\), the sum is at most \(\sum2b_p=2\). If one \(b_p>1/2\), that contribution is at most 1 and the rest sum to at most \((1-b_p)/b_p<1\). Restricting to primes also dividing \(q\) cannot increase the loss.

There is also a sharp bound on one local factor for any fixed \(p\), regardless of \(m\):
\[
                  (1-p^{-f_p})^{d_p}
                         \ \ge\ (1-1/p)^{\varphi(p-1)} .
           \tag{8}
\]
If \(f_p=1\), this is because \(\varphi(M_p)\le\varphi(p-1)\) under divisibility. For \(f=f_p\ge2\), use \(\varphi(M_p)\le \varphi(p^f-1)\) and
\[
   u_p \le \frac{1}{f}\frac{\varphi(p^f-1)}{p^f-1}
         \le\frac12\frac{\varphi(p-1)}{p-1}
         < -\varphi(p-1)\log(1-1/p).
\]
The second inequality uses that \(\varphi(v)/v\) decreases under divisibility. The strict last inequality follows from \((p-1)\log(1+1/(p-1))\ge\log2>1/2\); monotonicity in \(p-1\) follows by differentiating. Thus equality in (8) holds precisely when \(f_p=1\) and \(\varphi(M_p)=\varphi(p-1)\). It is attained, for example, for \(m=p^a(p-1)\), \(a\ge1\). In particular every local factor is at least \(1/2\). For \(p=2\) this is (8) itself; for odd \(p\), use \(\varphi(p-1)\le(p-1)/2\) and \(u_p\le\varphi(p-1)/(p-1)\le1/2\) at the extremal factor.

To prove (2), all but at most one prime \(p\mid q\) satisfy \(M_p\ge\sqrt m\): failure requires \(p^{v_p(m)}>\sqrt m\). For all those primes sum (7) with \(\log(M_p+1)\ge\tfrac12\log m\). Charge the exceptional factor at most \(\log 2\) using (8). If \(p\nmid m\) there is no exception and \(M_p=m\), giving the improved coprime version. Taking an arbitrarily high power of 2 for \(m\) and \(q=2\) shows sharpness at \(q=m^{o(1)}\).

For (4), along any sequence \(m\to\infty\), pass to a subsequence on which for each of the finitely many \(p\mid q\), \(M_p\) is constant or tends to infinity. Two distinct prime-to-\(p\) parts cannot both stay constant: a constant prime-to-\(p'\) part fixes the \(p\)-valuation for \(p\ne p'\). Thus at most one factor has a bounded \(M_p\), and all others tend to 1 by (7). Every displayed nontrivial limit occurs along \(m=p^aM\) as \(a\to\infty\); the limit 1 occurs along powers of a prime not dividing \(q\). This gives (4). The minimum in (3) follows from (8) and its extremizer.

## 3. A sieve on the residue-prime-power index

The conductor-uniform improvement compares the \textit{indices} \(k_p\) of the residue-field sizes in the progression, not the original rational primes. For \(p\nmid m\) put
\[
     p^{f_p}=1+mk_p,\qquad k_p\ge1,\qquad
     A_m(y)=\#\{p\nmid m:k_p\le y\}.
\]
Unique factorization of rational integers makes these indices distinct for distinct rational primes. We prove the uniform estimate for \(y\ge3\)
\[
    A_m(y)\ \le\ \frac{m}{\varphi(m)}
           \left(\frac{2y}{\log y}
             +O\!\left(\frac{y(1+\log\log y)}{\log^2y}\right)\right)
           \tag{9}
\]
with absolute implied constant. Unlike a direct count of primes in a progression, this count also includes higher powers of prime bases. The essential fact is that we count **just one power per base**, namely its residue degree. When the prime base is at most the sieve cutoff, there is therefore at most one discarded index for that base.

Here are details of the standard one-dimensional upper-bound sieve for this sequence; see also [Montgomery–Vaughan, The large sieve](https://doi.org/10.1112/S0025579300004708) for the classical Brun–Titchmarsh comparison. For \(z\ge2\) write
\[
       {\cal D}=\{d\le z: \mu^2(d)=1,\ (d,m)=1\},\qquad
       G_m(z)=\sum_{d\in{\cal D}}1/\varphi(d).
\]
Let \(S\) count integers \(1\le k\le y\) for which \(1+mk\) has no prime divisor at most \(z\) coprime to \(m\). For real weights \(\lambda_d\) on \({\cal D}\) with \(\lambda_1=1\), the square \((\sum_{d\mid1+mk}\lambda_d)^2\) equals 1 on these integers and is nonnegative on all others. Since \(1+mk\equiv0\bmod [d,e]\) occupies a single residue class for every \(d,e\in{\cal D}\), this proves
\[
  S\le y\sum_{d,e\in{\cal D}}\frac{\lambda_d\lambda_e}{[d,e]}
                   +\left(\sum_{d\in{\cal D}}|\lambda_d|\right)^2.
           \tag{10}
\]
Use \(y_r=\sum_{r\mid d}\lambda_d/d\) for \(r\in{\cal D}\); the quadratic form in (10) equals \(\sum_r\varphi(r)y_r^2\), by \(\gcd(d,e)=\sum_{r\mid d,e}\varphi(r)\). Möbius inversion gives \(\lambda_1=\sum_r\mu(r)y_r\). Choosing \(y_r=\mu(r)/(\varphi(r)G_m(z))\) makes \(\lambda_1=1\) and the form \(1/G_m(z)\). More explicitly the inverted weights have
\[
       |\lambda_d|=\frac{d}{\varphi(d)G_m(z)}
            \sum_{\substack{u\le z/d\\(u,dm)=1}}
                                     \frac{\mu^2(u)}{\varphi(u)}\le1.
\]
For the inequality, multiply each \(u\) in the sum by every divisor \(e\mid d\); all resulting \(ue\in{\cal D}\) are distinct and their weighted sum is the numerator, because \(\sum_{e\mid d}1/\varphi(e)=d/\varphi(d)\). Therefore \(S\le y/G_m(z)+z^2\). Every \(p^{f_p}\) with \(p>z\) has its index counted in \(S\); the \(p\le z\) add at most \(z\). This proves the exact finite count bound
\[
                          A_m(y)\le y/G_m(z)+z^2+z.        \tag{11}
\]

For clarity, the needed uniform lower bound on \(G_m(z)\) does not use any prime distribution in arithmetic progressions. Factoring the part of a squarefree \(d\) supported on primes dividing \(m\) gives
\[
                        G_m(z)\frac{m}{\varphi(m)}\ \ge\ G_1(z).
\]
Also \(G_1(z)=\log z+O(1)\) with absolute constant. One elementary proof starts with \(\mu^2(v)/\varphi(v)=\sum_{d\mid v} h(d)/(v/d)\), where the multiplicative function \(h\) satisfies \(h(p)=1/(p(p-1))\), \(h(p^2)=-h(p)\), and \(h(p^e)=0\) for \(e\ge3\). This identity follows by checking prime powers. Its Euler product gives \(\sum_d h(d)=1\); for example \(\sum_d |h(d)|d^{1/4}<\infty\), since the prime series is bounded by a convergent ordinary integer series. Summing over \(v\le z\) gives \(\sum_{d\le z}h(d)H_{\lfloor z/d\rfloor}=\log z+O(1)\): use \(H_{\lfloor t\rfloor}=\log t+O(1)\) for \(t\ge1\), the bounded absolute log moment of \(h\), and the tail \(\sum_{d>z}|h(d)|=O(z^{-1/4})\).

Choose \(z=\lfloor\sqrt y/\log(2y)\rfloor\) at sufficiently large \(y\). Then
\(\log z=\tfrac12\log y-\log\log(2y)+O(1)\), while \(z^2+z=O(y/\log^2y)\). Inverting the lower bound on \(G_m(z)\) in (11) proves (9), absorbing the bounded range of \(y\) in its absolute constant.

For \(p\nmid m\), (7) in its first form gives \(u_p\le(\varphi(m)/m)/(f_p k_p)\). Let \(s=s_m(q)\ge3\). Among its \(s\) indices at most \(s\) have \(k_p>s\), contributing at most 1 to \(\sum 1/k_p\). For \(k_p\le s\) use all indices counted by \(A_m\). Partial summation in (9) yields
\[
   \frac{\varphi(m)}{m}\sum_{\substack{p\nmid m\\k_p\le s}}
            \frac1{k_p}
          \ \le\ 2\log\log s+O(1).
\]
The remainder integral \(\int_3^\infty(1+\log\log t)/(t\log^2t)\,dt\) converges, which is important for the square logarithmic bound with a uniform prefactor. Combining the absolute conductor-prime bound and treating \(s<3\) by (7) proves (1). If every selected unramified \(f_p\ge r\), divide the unramified bound by \(r\); the constants for \(r\ge1\) remain absolute.

## 4. The fixed-conductor constant

This part uses classical asymptotic prime distribution **at fixed \(m\)** and does not enter the uniform bound. The rational primes that do not split completely and do not divide \(m\) have \(f_p\ge2\), so their weights \(u_p\le n/(p^2-1)\) are summable at fixed \(m\). The set of primes dividing \(m\) is finite. Denote the product of all their factors in (6) by \(C_{\rm other}>0\). Write \(P_j\) for the \(j\)-th rational prime \(p\equiv1\bmod m\). Its factor is \((1-1/P_j)^n\), increasing with \(j\). Set \(B_j=\prod_{i\le j}(1-1/P_i)^n\). [The number-field Mertens product theorem, e.g. Garcia–Lee Theorem 1](https://arxiv.org/pdf/2007.10313) gives
\[
       C_{\rm other} B_j
                 \ \sim\ \frac{e^{-\gamma}}{\kappa_K\log P_j}.
           \tag{12}
\]
Indeed the product over prime ideals of norm at most \(P_j\) contains the full first \(j\) split factors, and the remaining factors tend to \(C_{\rm other}\) by absolute convergence. For \(\mathbb Q\) use the ordinary Mertens product; the degree-one case \(m=2\) satisfies (12) with \(\kappa_{\mathbb Q}=1\).

Any set of at most \(s\) rational prime factors gives a product at least \(C_{\rm other} B_s\). On the other hand, take the first \(s-\lfloor\sqrt s\rfloor\) split primes and include up to \(\lfloor\sqrt s\rfloor\) other primes in increasing order. The finite other-factor product tends to \(C_{\rm other}\). For the split primes, the prime number theorem in the **fixed** progression gives \(P_s\sim \varphi(m)s\log s\), hence \(\log P_{s-\lfloor\sqrt s\rfloor}\sim\log P_s\sim\log s\). This proves the first assertion of (5).

For the size budget, set \(Y=\log X\log\log X\) at large \(X\). The total cost of primes \(p>Y\) dividing any \(q\le X\) is at most \(n\log_2 X/(Y-1)=o(1)\). The product obtained by including \textit{all} \(p\le Y\) is \(e^{-\gamma}/(\kappa_K\log Y)\) times \(1+o(1)\), again by Mertens and the convergence of all nonsplit terms. This gives the matching lower bound since \(\log Y\sim\log\log X\). Conversely take \(q\) to be the product of all rational primes up to \(\tfrac12\log X\); the rational prime number theorem permits \(q\le X\) for large \(X\), and the same Mertens product gives the matching upper bound.

## 5. Exact scope of the Ring-LWE implication

In the Toolkit's Lemma 2.24, the accept-or-abort pivot test depends only on the uniformly sampled **public coefficient**. Its probability is \(\rho_m(q)\) under either of the compared laws. Upon success the theorem's conditional distribution is unchanged by the new bound, so with a fixed abort output the one-pivot distinguishing gap is multiplied by \(\rho_m(q)\). Equation (1) improves this loss without spending an extra sample; (2) bounds it below by a constant for every \(q\le m^D\) at fixed \(D\). If instead independent preliminary coefficients are available until a unit is observed, the expected count of preliminaries is \(1/\rho_m(q)\); this is a different sample-budget choice. Unit testing itself needs no factors of \(q\): the determinant of multiplication by the given coefficient is a unit modulo \(q\) exactly when that multiplication is an automorphism of the free \(\mathbb Z/q\mathbb Z\)-module, hence exactly when the coefficient is a unit. This is a polynomial-bit test with the usual explicit cyclotomic ring description.

The full cyclotomic hypothesis matters. For instance let \(m=2^a-1\), \(a\ge2\), and take the fixed field of the subgroup generated by \(2\bmod m\) in \(\operatorname{Gal}(\mathbb Q(\zeta_m)/\mathbb Q)\). This subgroup has order \(a\), and the rational prime 2 splits completely in the fixed field. Its degree \(\varphi(2^a-1)/a\) tends to infinity. Over that field the unit proportion modulo 2 is exactly \(2^{-[F:\mathbb Q]}\), so even a fixed modulus does not admit any analogous general constant in arbitrary subfields. This is a statement only about the public pivot; it is not a statement of the hardness or easiness of any learning problem.

The local formula, elementary per-prime conductor condition, and original normal-form argument are from the Toolkit. The sieve and fixed-field Mertens product are classical. The added conclusions are the above uniform index-sieve bound for the whole cyclotomic product, the conductor-budget and sharp local/fixed-modulus results, and the two exact fixed-conductor extremal constants. No assertion of a uniform exponent 1, or of a reduction over arbitrary number fields, is made.
