# Cyclotomic trace images give an exact finite radix catalogue

## 1. Positive theorem for fixed radix and filter

Fix an integer b≥2 and a nonconstant polynomial \(P\in\mathbb Z[X]\). For a prime p≥b let \(G_p\) be its canonical base-b digit polynomial (units digit is the constant coefficient; there are no leading zeros). Call p eligible if \(G_p\) is monic and every complex root \(\alpha\) of \(G_p\) satisfies \(P(\alpha)\in[-2,2]\), where this is the real segment. Every prime below b is eligible by convention.

Given only N≥2, there is a deterministic algorithm using time polynomial in its binary length that lists all its eligible prime divisors with their exact multiplicities and gives the remaining cofactor. Thus the class composed entirely of eligible prime divisors is decidable, with complete factorization on membership. The constants may depend on the two fixed public objects b and P.

## 2. Bounded trace order and its converse

Let \(G_p\) be as in the main promise, of degree d≥1. It is irreducible over \(\mathbb Q\) by the arbitrary-base Cohn criterion, so the roots of \(G_p\) are all conjugates of any root \(\alpha\). Put \(\beta=P(\alpha)\). This is an algebraic integer because \(\alpha\) is an algebraic integer. Every embedding of \(\mathbb Q(\beta)\) into \(\mathbb C\) extends to an embedding of \(\mathbb Q(\alpha)\); the condition on every root therefore puts all conjugates of \(\beta\) in the specified real interval.

Let \(\zeta\) be a root of \(T^2-\beta T+1\). It is integral over the algebraic integers and hence an algebraic integer. Every conjugate of \(\zeta\) solves the same equation for a conjugate \(\beta'\in[-2,2]\), including possible repeated endpoints; these two roots have absolute value 1. By Kronecker, \(\zeta\) is a root of unity, and \(\beta=\zeta+\zeta^{-1}\). Here the classical Kronecker result can be seen directly: all positive powers of \(\zeta\) have degree at most \([\mathbb Q(\zeta):\mathbb Q]\), all conjugates on the unit circle, and bounded coefficients of their monic minimal polynomials by elementary symmetric functions. The powers thus belong to a finite set, so two coincide.

If m is the order of \(\zeta\), then
$$
 \varphi(m)=[\mathbb Q(\zeta):\mathbb Q]
 \le2[\mathbb Q(\beta):\mathbb Q]\le2d,\qquad
 m\le2\varphi(m)^2\le8d^2.
$$
The inequality \(m\le2\varphi(m)^2\) follows from multiplicativity and the prime-power factor \(q^{e-2}(q-1)^2\) of \(\varphi(m)^2/m\). Each factor is at least 1 except for q=2,e=1, which gives 1/2.

Define \(C_m\) to be the monic minimal polynomial of the trace of a primitive m-th root of unity, with \(C_1(Y)=Y-2\) and \(C_2(Y)=Y+2\). Since \(C_m(P(\alpha))=0\), irreducibility gives \(G_p\mid C_m(P(X))\) over \(\mathbb Z[X]\). Conversely, if a monic digit polynomial G that evaluates to a prime divides some \(C_m(P(X))\), every root \(\alpha\) of G maps to one of the trace conjugates, all of which are real and in [−2,2]. The endpoint orders 1 and 2 are explicitly included. Thus the finite divisibility condition is exact; no numerical root test is required.

## 3. Effective list and bit bound

Let \(L\) be the binary length of N. For p≤N one has \(\deg G_p\le L\). Generate \(C_m\) for each \(1\le m\le 8L^2\). For m≥3 compute \(\Phi_m(Z)\) by exact monic divisions of \(Z^m-1\) by the previously computed cyclotomic polynomials whose indices are proper divisors of m. With \(h=\varphi(m)/2\), the Laurent polynomial \(Z^{-h}\Phi_m(Z)\) is symmetric under \(Z\mapsto Z^{-1}\). Express it in \(Y=Z+Z^{-1}\) by replacing the terms \(Z^j+Z^{-j}\) with the polynomials \(T_0=2,\ T_1=Y,\ T_{j+1}=YT_j-T_{j-1}\). The result is \(C_m\): it is monic of degree h, annihilates the primitive trace, and for m≥3 the trace field has index two in the cyclotomic field (complex conjugation is nontrivial and fixes it, while the displayed quadratic has degree at most two). This construction is exact also for repeated coefficients or when m is composite.

All degrees in the construction are \(O(L^2)\) before composition with fixed P. Each intermediate monic quotient of \(Z^m-1\) has roots on the unit circle, hence coefficients of \(O(m)\) bits; the recurrence has coefficient bit lengths \(O(m)\) as well, for example \(\lVert T_j\rVert_1\le 2^{j+1}\) by its recurrence. The trace polynomial has \(\lVert C_m\rVert_1\le3^{\deg C_m}\) by its root bound. In particular \(\lVert C_m(P)\rVert_1\le3^{\deg C_m}\max(1,\lVert P\rVert_1)^{\deg C_m}\), and the degree and coefficient bit lengths are polynomial in L. All proper divisors of these small m are found by trial enumeration in polynomial time.

For each m factor \(C_m(P)\) over \(\mathbb Q\) by deterministic polynomial-time rational polynomial factorization. Discard its integer content rather than factoring it. Use primitive positive-leading factors, retain only those that are monic with every coefficient in [0,b−1], and evaluate at b. Retain the positive prime values dividing N, using deterministic primality testing. This includes all eligible primes ≥b by §2, and the converse shows no ineligible prime is retained. Handle primes below b directly, deduplicate the resulting primes and remove all powers of each of them by exact division. The number of factors produced by each step is bounded by its polynomial degree, and coefficient and evaluation lengths are polynomial. This proves the bit bound and residual test. Nothing requires asking for factors, parameter assignments, an oracle or adaptive tests on any separate input.

## 4. Appendix: a separate nonmonic promise

For the same fixed b and P, allow a digit polynomial G of degree d with leading digit \(1\le a<b\), but now require \(P(a\alpha)\in[-2,2]\) for every root \(\alpha\) of G. The normalizing transform \(H(X)=a^{d-1}G(X/a)\) is monic integral: the leading coefficient is 1 and coefficients of degrees \(j<d\) are multiplied by the integers \(a^{d-1-j}\). Its roots are \(a\alpha\) and irreducibility is unchanged over \(\mathbb Q\). Thus \(H\mid C_m(P)\) with the same degree bound. Given a monic candidate H and a between 1 and b−1, take the primitive positive-leading part of \(H(aX)\). If it is a digit polynomial with leading coefficient exactly a and evaluates to a prime dividing N, this gives a certificate for the scaled promise. To see exact recovery, for a genuine G one has \(H(aX)=a^{d-1}G(X)\) and G is primitive (it has positive degree and prime value at b). Conversely, the candidate G is a scalar multiple of \(H(aX)\) and its roots map by \(a\alpha\) to those of H. Enumerating a has fixed cost as a function of the input length because b is fixed; no claim is made with unrestricted growing radix. The residual test and handling of small primes are unchanged.

## 5. Fixed arithmetic examples

Take \(b=125\) and \(P(X)=(X+3)^2-3\). The inverse image over the real line of [−2,2] consists of two separate intervals. The degree-two and degree-four monic digit polynomials
$$
 C_4(P)=X^2+6X+6,\qquad
 C_5(P)=X^4+12X^3+49X^2+78X+41
$$
evaluate to the primes 16381 and 268353541, respectively. Thus (N=4395899355121) is a complete monic fixture. A second monic fixture (N=576073818689896808) also includes repeated factors and the small prime 2. The appendix admits in the same radix \(G=2X^2+6X+3\), whose normalization is \(C_4(P)\) and whose prime value is 32003. The combined appendix fixture is (N=140681967061937363). These fixtures are far from assuming close factors, and rely on exact small arithmetic rather than a conjecture about primes in polynomial sequences.

For an independent complex-root boundary, take b=2, \(G=X^2+1\), \(P=X^2\). Its roots are ±i but their images −1 are allowed via order 3, and \(G(2)=5\). Thus the promise concerns the image and does not assume that the original digit polynomial has only real roots.

This is a limited corollary of classical Kronecker, Cohn and rational polynomial factorization, not a new theorem about all small-house polynomials or the hardness of any cryptographic scheme.
