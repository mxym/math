# Recognizing odd same-characteristic order spectra from the integer alone

This note concerns an explicit class of positive integers and an exact deterministic bit complexity result for that class. It does not assume an input group, an input field, any supplied factor, or an integer-factorization oracle.

Write \(a_{\mathrm{odd}}=a/2^{v_2(a)}\) for the odd part of a positive integer. Define a representation of an odd integer \(N>1\) to be
\[
 N=p^A\prod_{d\ge 2}\bigl((p^d-1)_{\mathrm{odd}}\bigr)^{c_d},
 \qquad
 p\ge5\text{ prime},\quad A\ge1,\quad c_d\in\mathbb Z_{\ge0},
 \qquad
 2\le S:=\sum_{d\ge2}d c_d\le 2A.                    \tag{1}
\]
All multiplicities, exponents and the prime base are initially unknown.

**Theorem.** For binary \(N\), all representations (1) can be computed deterministically in time polynomial in the bit length. For each accepted \(p\) the multiplicity profile is unique, the exact prime-power part \(p^{v_p(N)}\) is a proper divisor greater than \(N^{1/3}\), and there are at most two accepted primes. The only members of (1) that are products of two distinct primes are \(15\) and \(21\).

This class includes the odd parts of nonempty products of orders of split, simply connected semisimple groups over possibly different finite fields of one odd prime characteristic \(p\ge5\). It is an arithmetic superclass, not an exact recognition theorem for those group types. The output does not give complete prime factorizations of the cyclotomic values in (1).

## 1. Candidate bases from the full integer

First reject even \(N\) and \(N\le 1\). Let \(L\) be the binary length of \(N\). In a representation (1), the omitted power of two from the unstripped product has exponent
\[
 b=\sum_{d\ge2} c_d v_2(p^d-1) < S\log_2 p
 \le 2A\log_2 p \le 2\log_2 N .
\]
The strict inequality holds because the profile is nonzero. Let \(D=A+S\le3A\le3L\). Each individual factor \(p^d-1\) lies between \((p-1)^d\) and \(p^d\), with strict upper inequality. Hence
\[
 (p-1)^D\le 2^bN<p^D.
\]
In particular \(p=1+\lfloor(2^bN)^{1/D}\rfloor\). The finite panel consisting of all these integers for \(0\le b\le2L\) and \(1\le D\le3L\) contains every possible base. It has only \(O(L^2)\) entries; every radicand has \(O(L)\) bits. The floors are ordinary integer roots, computable by exact binary comparison, so the step uses no real logarithm oracle. Keep distinct primes \(p\ge5\) dividing \(N\), using deterministic primality testing. This alone is not a membership test: the next step reconstructs the profile and checks it exactly.

## 2. Unique descending profile for a fixed candidate

For each surviving prime put \(A=v_p(N)\) and \(R=N/p^A\). This is the only possible \(A\), since no \(p^d-1\) is divisible by \(p\). For \(1\le d\le 2A\) let \(F_d=(p^d-1)_{\mathrm{odd}}\). The upper limit \(2A\) includes every possible index, even if no representation exists.

For \(d\ge3\) use the divisor
\[
 U_d=F_d/\gcd\!\left(F_d,\left(\prod_{1\le j<d} F_j\right)^{\ell_d}\right),
 \qquad \ell_d=\operatorname{bitlength}(F_d).              \tag{2}
\]
The quotient keeps exactly the entire prime-power factors of \(F_d\) whose prime avoids all lower indices: a prime that occurs in the product has its exponent multiplied by at least the largest possible prime exponent in \(F_d\). This is a gcd computation, not a computation of those primes. The large formal power in (2) may be reduced modulo \(F_d\).

Zsigmondy's theorem guarantees \(U_d>1\): for base \(p\ge5\) and \(d\ge3\) there is a primitive prime divisor of \(p^d-1\), and it is odd because two already divides \(p-1\). For the final index \(d=2\), take \(U_2=F_2\) instead. Leaving out index one in (1) makes this legitimate. In fact \(F_2>1\): otherwise both \(p-1\) and \(p+1\) would be powers of two, and the only positive powers of two separated by two are \(2,4\), giving \(p=3\).

Process indices from \(2A\) down to \(2\). If (1) holds and larger indices have already been removed, the largest integer \(e\ge0\) such that \(U_d^e\mid R\) is exactly \(c_d\), since the factors left at all smaller indices are coprime to \(U_d\). Set \(c_d=e\) and divide \(R\) by \(F_d^e\), rejecting an inexact division. At the final index the same test works with \(U_2=F_2\) because there are no smaller terms. Accept only if the final remainder is one and \(2\le\sum d c_d\le2A\). Each acceptance reproduces (1) exactly; a true representation could not have been rejected. The profile for a fixed \(p\) is consequently unique.

For bit costs, \(A\log_2 p\le\log_2 N\) for every surviving candidate. Thus \(d\le2A=O(L)\), each \(p^d\) has \(O(L)\) bits, and the explicit prefix products in (2) have at most \(O(L^2)\) bits (or can be reduced during multiplication). The valuations against \(p\) and \(U_d>1\) require at most \(O(L)\) exact repeated divisions each. Powers needed for divisibility comparisons have polynomial bit size even on rejected inputs. Together with the root panel and deterministic primality testing, these are polynomially many bit operations, not a bound polynomial in the numeric value of \(p\).

## 3. Witness size, semiprimes and the order formula

Because the profile is nonzero and each \(F_d>1\) in the accepted range, \(p^A\) is proper. Also \(N\le2^bN<p^{A+S}\le p^{3A}\). Three distinct accepted prime parts would be coprime divisors whose product exceeds \(N\); there can be at most two.

If \(N\) is a product of distinct primes, (1) forces \(A=1\), \(S=2\), and \(c_2=1\). The remaining prime must be the odd part of \((p-1)(p+1)\). The odd parts of the two neighbors are coprime, so one neighbor is a power of two.

* If \(p-1=2^k\), primality of \(2^k+1\) forces \(k\) to be a power of two (otherwise the sum-of-odd-powers factorization applies). As \(p\ge5\), \(k\) is even. Then the other odd part \(2^{k-1}+1\) is a multiple of three, so it can be prime only for \(k=2\), giving \(N=15\).
* If \(p+1=2^k\), primality of \(2^k-1\) forces \(k\) to be prime. Here \(k\ge3\) is odd. The other odd part \(2^{k-1}-1\) factors as \((2^{(k-1)/2}-1)(2^{(k-1)/2}+1)\). It is prime only for \(k=3\), giving \(N=21\).

For the advertised application, a split simply connected semisimple group over a field of size \(q\) has order
\[
 q^{\sum_i (d_i-1)}\prod_i(q^{d_i}-1)
\]
in terms of its fundamental degrees \(d_i\ge2\). Substituting \(q=p^f\) contributes \(f(d_i-1)\) to \(A\) and \(fd_i\) to \(S\); \(d_i\le2(d_i-1)\) proves (1) after removing the common power of two. Taking products preserves the same inequality across all field degrees and group ranks. No bound on the number of groups or a catalog of ranks is needed. The integer procedure returns the aggregated indices \(fd_i\), not the original list of groups or field degrees.

## Checks, sources and scope

Small exact checks matched an independent direct profile enumeration on all 1,099 odd inputs from 3 through 2,199, including exact rejection and the distinct-semiprime list. A further 600 generated instances checked the exact candidate-base equation and descending profile.

* [Garge, *On the orders of finite semisimple groups*, §3 and Theorems 3.2–3.4](https://arxiv.org/abs/math/0409452) gives the order formula and common-field order coincidences. That is an antecedent for determination of the degree multiset, not a claim that group orders were previously unrecognizable.
* [Glasby, Lübeck, Niemeyer and Praeger, *Primitive prime divisors and the \(n\)th cyclotomic polynomial*, definition and Lemma 7](https://research-repository.uwa.edu.au/files/21535004/Glasby_et_al_2017_PRIMITIVE_PRIME_DIVISORS_AND_THE_nTH_CYCLOTOMIC_POLYNOMIAL.pdf) treats the primitive parts used here and records the Zsigmondy exception for \(n>2\).
* [Agrawal, Kayal and Saxena, *PRIMES is in P*](https://doi.org/10.4007/annals.2004.160.781) supplies the deterministic prime test in the finite panel.

The contribution here is the bounded exact root panel for the unknown characteristic even after all powers of two are suppressed, together with descending reconstruction and rejection without factoring a cyclotomic value. The theorem is restricted to (1); it is no guarantee for arbitrary odd composites or for the remaining prime divisors of their cofactors. No priority claim is made for the primitive-divisor construction itself.
