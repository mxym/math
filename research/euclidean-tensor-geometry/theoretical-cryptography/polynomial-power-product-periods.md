# Least eventual periods of products with polynomial bases and exponents

Hampel [determined the least eventual period of \(n^n\)](https://doi.org/10.4064/ap-1-2-360-366) modulo an arbitrary integer. Shapiro and Shapiro, [*Iterated exponents in number theory*](https://math.colgate.edu/~integers/h23/h23.pdf), Theorem 3.5, extend this to fixed-height towers. Their Lemmas 3.7–3.8 and Corollary 3.10 already separate the prime-power part of a period from the exponent period modulo \(p-1\). For an ordinary binomial coefficient as the exponent sequence, its own exact modular period is classical; see [Kwong, Corollary 3.5](https://www.fq.math.ca/Scanned/27-5/kwong.pdf). The result here concerns products in which the bases and the polynomial exponents can vary independently. Neither the two-part method nor the self-power case is claimed as new.

Let \(P_1,\ldots,P_m\in\mathbb Z[X]\) be nonconstant and let \(f_1,\ldots,f_m\in\mathbb Q[X]\) take integer values on \(\mathbb Z\) and be eventually positive. We study
\[
 F(n)=\prod_{j=1}^mP_j(n)^{f_j(n)}
\]
on its positive-exponent tail. For a positive modulus \(M\), write \(\operatorname{per}_M(f)\) for the least positive period of the integer-valued polynomial \(f(n)\) modulo \(M\). Let \(B=\sum_j\deg P_j\), \(d=\max_j\deg f_j\), and \(J=d!\). The integer-valued polynomial basis \(\binom{X}{i}\) shows that \(J f_j\) has integer coefficients.

**Theorem.** Suppose \(p\) is odd, \(p>B^2\), \(p>d\), and the reduction of \(P=\prod_jP_j\) modulo \(p\) is squarefree and has degree \(B\). Let \(s\) be the minimum \(p\)-adic valuation of all the coefficients of all \(f_j\), including the constant coefficients, and put \(g_j=p^{-s}f_j\). Thus \(s\ge0\), \(s<\infty\), and \(g_j\) has \(p\)-integral coefficients. Assume the normalized logarithmic derivative
\[
 R_p(a)=\sum_j \overline{g_j}(a)\,
               \frac{\overline{P_j'}(a)}{\overline{P_j}(a)}
\]
is nonzero at some \(a\in U=\{a\in\mathbb F_p:\overline P(a)\ne0\}\). Put \(L=\operatorname{lcm}_j\operatorname{per}_{p-1}(f_j)\). For \(e\ge1\), the least eventual period modulo \(p^e\) is
\[
 T_{p^e}=
 \begin{cases}
 1, & U=\mathbb F_p,\ \ f_j(n)\equiv0\bmod p-1\ \text{for all }j,n,\quad e-s\le1,\\
 p^{\max(1,e-s)}L, &\text{otherwise}.
 \end{cases}
\]
For a modulus made up of such prime powers, the least eventual period is the least common multiple of the local periods. This identifies the period in terms of the prime-power components; it is not a method for evaluating the product's least period from an unfactored modulus.

## 1. The exponent periods modulo \(p-1\)

We first establish a rigidity fact about the bases: if \(\prod_j P_j(a)^{E_j}\) is constant for \(a\in U\), where \(E_j\) is taken modulo \(p-1\), then all \(E_j\) are zero modulo \(p-1\). Choose representatives \(1\le E_j\le p-1\) so that the polynomial product \(Q=\prod_j P_j^{E_j}\) vanishes at every root of \(P\) in \(\mathbb F_p\). If some \(E_j\) is nonzero modulo \(p-1\), at a geometric root of that \(P_j\) the multiplicity in \(Q\) is not divisible by \(p-1\), by squarefreeness and disjointness. Thus \(Q\) is not a scalar times a \((p-1)\)-st power. Apply the [Weil bound for multiplicative character sums](https://doi.org/10.1073/pnas.34.5.204) to \(Q\) with a character of order \(p-1\), extended by zero. The sum would have absolute value \(|U|\ge p-B>(B-1)\sqrt p\), while \(Q\) has only \(B\) distinct roots over the algebraic closure. This is a contradiction. The positive representatives ensure that residues outside \(U\) do not contribute at all.

The sequence of values of each \(f_j\) modulo \(p-1\) has period \(J(p-1)\): evaluate the integer polynomial \(J f_j\) at arguments differing by \(J(p-1)\), then divide the resulting divisibility by \(J\). This period is coprime to \(p\).

If \(T\) is an eventual period and \(U\ne\mathbb F_p\), the mod-\(p\) zero set of \(F\) is a nonempty proper set of residue classes, so \(p\mid T\). If \(U=\mathbb F_p\) and some \(f_j(b)\not\equiv0\bmod p-1\), the same conclusion follows differently. If \(p\nmid T\), then \(J(p-1)T\) is another eventual period and is coprime to \(p\). Choose a sufficiently large \(n\equiv b\bmod J(p-1)\) and vary along this step. It keeps all \(f_j\) fixed modulo \(p-1\) and visits every residue modulo \(p\), contradicting the rigidity fact.

Whenever \(p\mid T\), the condition that \(T\) be an eventual period modulo \(p\) is exactly \(L\mid T\). To see necessity, fix \(n\bmod J(p-1)\) and vary \(n\bmod p\) arbitrarily in \(U\), taking \(n\) large enough. Then the reductions of the bases at \(n+T\) equal those at \(n\); the exponent-difference vector \(f_j(n+T)-f_j(n)\) is fixed modulo \(p-1\). Rigidity forces every component of that vector to vanish. Sufficiency follows from the same reductions, including the zero set.

## 2. The principal \(p\)-power part

For \(t=v_p(T)\ge1\) and \(n\bmod p\in U\), the quotient \(F(n+T)/F(n)\) is a \(p\)-adic unit. Raise it to \(p-1\) and write it as the product of the factors
\[
 \left(\frac{P_j(n+T)}{P_j(n)}\right)^{(p-1)f_j(n+T)}
 \quad\text{and}\quad
 \left(P_j(n)^{p-1}\right)^{f_j(n+T)-f_j(n)} .
\]
The second factors are \(1\bmod p^{t+s+1}\) because \(P_j(n)^{p-1}\equiv1\bmod p\) and \(f_j(n+T)-f_j(n)\) is divisible by \(p^{t+s}\). In the first factors, Taylor expansion gives the base ratio \(1+TP_j'(n)/P_j(n)\bmod p^{t+1}\), and \(p^{-s}f_j(n+T)\equiv g_j(n)\bmod p\). For odd \(p\) and \(t\ge1\), raising \(1+p^t c\) to \(p^s z\) gives \(1+p^{t+s}cz\bmod p^{t+s+1}\); this follows by induction on \(s\) from the binomial expansion and holds also for negative integer \(z\) by inversion. Hence
\[
 \left(\frac{F(n+T)}{F(n)}\right)^{p-1}
  \equiv
  1+(p-1)p^sT\sum_j g_j(n)\frac{P_j'(n)}{P_j(n)}
       \pmod{p^{t+s+1}}.
\]
Once \(L\mid T\), the original quotient is already \(1\bmod p\), and raising it to \(p-1\) preserves the valuation of its difference from 1. Therefore \(t+s\ge e\) suffices at all unit residues and is necessary by the nonvanishing hypothesis. The estimate giving sufficiency applies to each unit factor separately.

At a nonunit base, if its exponent is nonconstant, eventually that factor and its shift both vanish modulo \(p^e\), because its exponent grows and the shifted base is still a nonunit. If its exponent is the positive integer constant \(c\), changing its base by a multiple of \(p^t\) changes its power by a multiple of \(p^{t+v_p(c)}\), even at a nonunit base. Indeed the binomial expansion uses \(v_p\binom c\ell\ge v_p(c)-v_p(\ell)\), and \(t\ell-v_p(\ell)\ge t\) for \(\ell\ge1\). This proves sufficiency on the tail at every residue.

It remains to check the case \(U=\mathbb F_p\) and all exponents are zero modulo \(p-1\) on \(\mathbb Z\). Then \(L=1\). If \(e-s\le1\), every exponent is divisible by \((p-1)p^{e-1}\), so \(F\equiv1\). If \(e-s\ge2\), an eventual period prime to \(p\) would yield the eventual period \(pT\) of valuation 1, ruled out by the preceding necessary condition. This completes the local result. The least eventual period divides any eventual period, by taking positive differences of periods on a sufficiently far tail; this and CRT give the stated global least common multiple.

## 3. Cofinite scope and failure examples

For a fixed family with \(P\) squarefree over \(\mathbb Q\), the formula \(T_{p^e}=p^eL\) holds at all sufficiently large primes. Indeed over \(\mathbb Q\) the rational function \(\sum_j f_jP_j'/P_j\) is nonzero: its leading term at infinity has coefficient \(\sum_{\deg f_j=d}\deg P_j\,\operatorname{lc}(f_j)>0\). After clearing denominators, exclude the prime divisors of the leading coefficient and discriminant of \(P\), and of one nonzero coefficient of the numerator \(P\sum_j f_jP_j'/P_j\). For \(p>d\) all denominators from the exponent polynomials are already invertible. The numerator has degree at most \(B+d-1\), so \(p>2B+d-1\) ensures a witness outside the roots of \(P\); also \(s=0\). Finally at a fixed positive value of an exponent, \(p-1\) eventually exceeds that value, ruling out the constant exception. This argument does not require the base polynomials to split modulo \(p\).

There are two distinct ways the local derivative hypothesis can fail.

- For \(p=3\), \(P_1(n)=n,\ f_1(n)=n^2-1\), the normalized derivative vanishes at both unit residues without being the zero rational function modulo 3. Modulo 9 the principal part on units is trivial since \(3\mid n^2-1\) there. The torsion value at \(n\equiv-1\bmod3\) still detects the parity of \(n\), and the nonunit class eventually gives zero. Thus the least eventual period is 6 rather than 18.
- For \(p=5\), take \(P_1(n)=n,\ P_2(n)=n+1,\ f_1(n)=n,\ f_2(n)=5(n+1)^2-(n+1)\). Here \(s=0\), but the normalized derivative is identically \(1-1=0\) modulo 5 as a rational function. The same expansion shows 20 is a period modulo 25, while the mod-5 torsion calculation forces every period to be a multiple of 20. So the least period is 20 rather than 100.

## 4. The separate polynomial-period calculation

For an explicitly given integer-valued polynomial \(f\) of numerical degree \(d>0\) and binary modulus \(m\), \(\operatorname{per}_m(f)\) admits a direct calculation without a full prime factorization of \(m\). Let \(J=d!\), let \(C\) be the gcd of the nonconstant coefficients of \(Jf\), and extract the prime powers \(q^a\parallel m\) with \(q\le d\) by division by these small primes. Let \(m_0\) be the remaining cofactor.

At a prime \(q>d\), subtract the constant coefficient and normalize by the common \(q\)-adic content. The reduced normalized polynomial is nonconstant of degree less than \(q\), so no shift prime to \(q\) preserves all its values modulo \(q\). Its derivative is a nonzero polynomial which is nonzero at some point modulo \(q\). For a shift of positive valuation \(t\), the normalized difference has valuation at least \(t\) everywhere and exactly \(t\) at such a point, by Taylor expansion. This gives local period \(q^{\max(0,a-v_q(C))}\). Its aggregate contribution on \(m_0\) is \(m_0/\gcd(m_0,C)\).

At each extracted \(q^a\), denominator clearing gives a period \(q^{a+v_q(J)}\); the least period is a power of \(q\) dividing it. Testing a candidate shift \(h\) needs only the \(d\) values of \(f(n+h)-f(n)\) at \(n=0,\ldots,d-1\). Its degree is at most \(d-1\), and the integer binomial basis shows that divisibility of these \(d\) values by \(q^a\) is equivalent to divisibility at all integer \(n\). Thus ordinary binary search on the exponent finds the local period. Taking the least common multiple of these contributions gives the answer. The bit bounds are polynomial in the explicit coefficient size, \(\log m\), and the numerical degree \(d\), not in \(\log d\) for a sparse high-degree encoding. Constant \(f\) has period 1. In particular the polynomial exponent periods in the local theorem need no factorization of the large-prime portion of \(p-1\); this subproblem is distinct from finding the local components of \(N\).

## Finite checks

Full-period arithmetic comparisons checked 103 local examples (742,474 entries), including no-root cases, constant exponents and differing \(p\)-contents. Another 260 checks compared the separate polynomial-period calculation with complete residue periods. Both derivative counterexamples were verified directly. These checks supplement, rather than supply, the arguments above.
