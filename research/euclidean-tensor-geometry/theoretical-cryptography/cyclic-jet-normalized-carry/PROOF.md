# Recovering normalized carries from cyclic polynomial jets

## 1. A one-input statement

Let \(N\ge2\) have binary length \(n\). Fix a constant \(a\ge2\). A base can be any integer \(3\le b\le n^a\) or \(b=2^j\) for \(2\le j\le n\). Let \(1\le m,s\le n^a\), and put
\[
                         \Gamma(X)=(X^m-1)^{2s}.
\]
These values are not supplied with \(N\); they run through a polynomially large menu. Let \(Y=\Gamma(b)N\), and let \(R(X)\) be its balanced base-\(b\) digit polynomial, using the \(b\) consecutive residues in \([-b/2,b/2)\). Here and below zero coefficients are permitted in a digit polynomial.

For a prospective genuine split \(N=uv\), \(u,v>1\), write \(F,G\) for the ordinary base-\(b\) digit polynomials of \(u,v\), respectively, and write \(P=FG\), \(W=\Gamma P\). Define the integer carry polynomial \(C\) by
\[
                         W-R=(b-X)C.                                         \tag{1}
\]
These are precisely the outgoing carries of the normalized, signed raw word \(W\); see Section 2. Say that it is *\(s\)-sparse per residue* if there are at most \(s\) nonzero coefficients with exponent in any given class modulo \(m\). This does not bound the number of carry positions by a constant, does not give their locations, and does not bound their amplitudes by a polynomial in \(n\).

**Theorem A.** There is a deterministic polynomial-bit-time algorithm with sole input \(N\) that returns a proper divisor whenever some split and some \((b,m,s)\) in the menu give an \(s\)-sparse-per-residue carry polynomial \(C\). For bases outside the moderate range \(b\le n^a\), require that \(\max(u,v)\ge b\). The algorithm never returns an incorrect divisor. In the guaranteed semiprime case it provides the full factorization. In general it guarantees one split, with no hereditary promise. Both \(m\) and \(s\), and hence the number of nonzero carries, may grow with the input.

**Theorem B (actual interlaced source).** There are families of \(N\) with \(b,m\) growing, using \(s=1\), with exactly \(m=\Theta(\sqrt{n/\log n})\) genuine nonzero normalized carries, occupying consecutive positions with one in every residue. The structures do not require sparse digit words, and the two factors and \(N\) are coprime to \(b^m-1\). Infinitely many sizes have exponentially many choices in the common factor digit length. In particular the global carry support is not enumerated by a constant-size bound. These are integer families; no abundance of primes in them is asserted.

The new mechanism is to derive *all* the sparse-recovery measurements from the same observed integer, then use arithmetic sparsity to distinguish the true lift from other lifts with the same value. The Prony step itself is classical.

## 2. An entirely integral syndrome

The signed balanced radix algorithm uses the unique residue \(r_j\in[-b/2,b/2)\cap\mathbb Z\) of the current quotient and then divides its difference from \(r_j\) by \(b\). For \(b\ge3\) this terminates: the magnitude of the next quotient is at most \(|u|/b+1/2\), which is strictly below the positive integer \(|u|\) for \(|u|\ge1\). Equivalently, if \(w_j=[X^j]W\) and \(c_{-1}=0\), the streaming relation is
\[
                         w_j+c_{j-1}=r_j+b c_j.                              \tag{2}
\]
After the last raw coefficient one continues with zeros until the carry vanishes; there may be a final nonzero digit after the raw leading index. Summing (2) gives (1). The residue at each step is forced because higher terms are divisible by \(b\), so this indeed yields the canonical \(R\) computed from \(Y\). The polynomial \(C\) exists integrally also directly because the difference \(W-R\) vanishes at \(b\).

Write
\[
               D(X)=\frac{R(X)-N\Gamma(X)}{X-b}\in\mathbb Z[X].
\]
This is an exact monic-linear division, since \(R(b)=Y\), and it is computable from \(N,b,m,s\). Substituting (1) gives
\[
 D=C+\Gamma\,\frac{P-N}{X-b},
 \qquad\text{so in particular}\qquad C\equiv D\pmod{\Gamma}.                  \tag{3}
\]
There is no inverse modulo a composite integer, no rational rounding, and no other evaluation of \(P\). For example \(D\) can be formed by ordinary synthetic division. Its coefficients before reduction modulo \(\Gamma\) need not be small, but have polynomial bit length.

Now put \(Z=X^m\). Write a polynomial in \(X\) uniquely as \(\sum_{r=0}^{m-1}X^r G_r(X^m)\). Congruence modulo \((X^m-1)^{2s}\) holds exactly when the corresponding \(G_r\)'s are congruent modulo \((Z-1)^{2s}\) independently. This is just division of every exponent by \(m\), or freeness over \(\mathbb Z[Z]\) with basis \(1,X,\ldots,X^{m-1}\). Thus (3) gives the first \(2s\) Taylor coefficients at \(Z=1\) of the carry polynomial in each residue:
\[
   C_r(Z)=\sum_q c_{r+mq} Z^q,\qquad
   t_{r,k}=\sum_q c_{r+mq}{q\choose k},\qquad 0\le k<2s.                     \tag{4}
\]
The Taylor coefficients may be computed directly from \(D\), without first finding its remainder.

## 3. Reconstruction and bit bounds

For a particular residue, (4) gives the first \(2s\) ordinary power moments
\[
                            \mu_j=\sum_q c_{r+mq}q^j,\quad 0\le j<2s          \tag{5}
\]
by a triangular change of polynomial basis from \(\binom{q}{k}\) to \(q^j\). For instance the integer coefficient of \(\binom{q}{k}\) in \(q^j\) is its \(k\)-th forward difference at zero. Use \(q^0=1\) also at \(q=0\).

For completeness, assume the nonzero weights in a residue are \(c_1',\ldots,c_\rho'\) at distinct integers \(q_1,\ldots,q_\rho\), with \(\rho\le s\). The \(s\)-square matrix \(H=(\mu_{i+j})_{0\le i,j<s}\) has factorization \(V\operatorname{diag}(c'_i)V^{\mathsf T}\), with \(V_{j,i}=q_i^j\). The matrix \(V\) is injective and \(V^{\mathsf T}\) surjective over the rationals; the weights are nonzero. Therefore its rank is exactly \(\rho\), even for signed weights or zero total mass. The leading \(\rho\)-square moment matrix is invertible by the square Vandermonde factorization. If \(\rho=0\), all moments must be zero. Otherwise solve the square system
\[
 \sum_{i=0}^{\rho-1} a_i \mu_{j+i}=-\mu_{j+\rho},
 \qquad 0\le j<\rho .
\]
Its monic polynomial \(T^\rho+\sum_i a_i T^i\) is \(\prod_i(T-q_i)\), since the latter satisfies the system. Find its distinct nonnegative integer roots within a known degree bound, then recover the integer weights from a Vandermonde system. Check that every weight is nonzero and that all the initial moments match. A failed check discards that menu choice. This is the usual one-variable Prony proof; the support labels here are polynomially bounded integer indices rather than arbitrary unknown algebraic numbers.

The \(2s\) initial jets give uniqueness for arbitrary signed \(s\)-sparse inputs. Indeed the difference of two candidates has at most \(2s\) terms, and its first moments being zero is an invertible square Vandermonde test on that union of exponents. The number of jets is sharp for this unrestricted local promise: split the positive and negative coefficients of \((Z-1)^{2s-1}\) into two \(s\)-term polynomials. They have identical first \(2s-1\) jets but different next jets. This is only a local measurement count, not a lower bound for all factoring algorithms.

For the bit size, \(F,G\) have degrees at most \(n-1\). The filter degree is \(2sm\), its binomial coefficients have \(O(s)\) bits, and \(Y\) has \(O(n+s+sm\log b)\) bits. Hence all true carry indices are at most a fixed polynomial in \(n\), from (1) and the degree of \(R\), and roots of the Prony polynomial can simply be tested by evaluation on that integer interval. The coefficients of synthetic division by \(X-b\) have bit length at most the largest input coefficient bit length plus \(O(\deg(R-N\Gamma)\log b)\). Sums against binomial coefficients and the triangular moment conversion preserve polynomial bit lengths, and all exact rational linear algebra uses polynomial bit complexity (e.g. by minor bounds). There are \(m\) independent reconstructions, \(m,s\le n^a\), and polynomially many menu choices. No support or amplitude search is used.

Combine the recovered residues to a candidate \(\widehat C\), form \(R+(b-X)\widehat C\), and exactly divide by \(\Gamma\) in \(\mathbb Z[X]\). Require the quotient \(P'\) to be nonnegative coefficientwise with \(P'(b)=N\). A true witness gives \(P'=FG\). A nonconstant such quotient has content strictly below \(N\), because its positive leading coefficient is a multiple of the content and occurs at degree at least one. So a content gcd either gives a proper divisor or is 1. In the latter case factor the primitive part over \(\mathbb Z[X]\) by deterministic rational polynomial factorization. At the true quotient choose any prime divisor of \(u\). It is not in the content, hence divides an evaluated primitive factor of \(F\); the evaluation divides \(u\), so its gcd with \(N\) is positive and strictly below \(N\) and greater than 1. Such gcds are tried for all primitive factors of the candidate. If both \(u,v<b\) the true quotient would be constant; this is only allowed at a moderate base, where one can trial divide in the polynomially small range \(N<b^2\). This proves Theorem A and accounts separately for integer content. The algorithm verifies its final divisor regardless of whether a menu choice is genuine.

## 4. A source with many actual carries and no normalizer gcd

Fix an integer \(k\ge4\), take \(m\) to infinity, and let \(t=1024km\), \(q=2t+1\). Put
\[
                b=1+2q+kt(t+1),\qquad A=2+2kt.
\]
A digit word consists of \(m\) interlaced streams indexed by \(r=0,\ldots,m-1\), with stream positions \(j=r+\ell m\), \(0\le\ell\le2t\). There are two templates:
\[
 \begin{split}
 U_\ell&=2+2k\max(0,\ell-t),\\
 V_\ell&=2+k\min(\ell,2t-\ell)+k\,\mathbf1_{\{1\le\ell\le t\}} .
 \end{split}
\]
Their sums both equal \(2q+kt(t+1)=b-1\): the increasing part of \(U\) has sum \(k t(t+1)\), and the tent and indicator parts of \(V\) have sums \(kt^2\) and \(kt\). The first and last digits of \(U\) are \(2,A\); for \(V\) they are \(2,2\). All adjacent differences are bounded by \(2k\).

For \(F\), take template \(U\) in residue zero and \(V\) in all other residues. For \(G\), take \(U\) in every residue. In both words add 1 at \(\ell=1,r=0\), and in all streams independently allow one of \((0,0),(1,-1)\) to be added at each disjoint pair of positions \((2,3),(4,5),\ldots,(2t-2,2t-1)\) in that stream. The pairs do not touch the endpoints or the \(+1\) site. Column sums do not change except for the specified one extra unit, and all digits are between 1 and \(b-1\). Finite differences along the streams have bound \(B_0=2k+2\), except for the high terminal \(U\)-pulse. The value at \(b\) of each of the two words is \(1\) modulo \(b^m-1\), because \(b^m\) is 1 there and the residue stream sums are \(b-1\) plus the extra 1 at residue zero. In particular no factor of \(N=F(b)G(b)\) is supplied by a gcd with the normalizer.

In this example \(s=1\), \(\Gamma=(1-X^m)^2\). The first difference \((1-X^m)F\) has exactly one designated large pulse, \(-A\) at \(qm\); \((1-X^m)G\) has \(-A\) at every \(qm+r\). Remove them from the two factors to obtain regular polynomials of height at most \(B_0\) and at most \((q+1)m\) coefficient positions each. Consequently \(W=\Gamma FG\) equals a background plus a pulse product, where the latter has coefficient \(A^2\) at every index in
\[
                                I=[2qm,2qm+m-1].
\]
Using the convolution estimate with the pulse \(\ell^1\) norms \(A\) and \(mA\), the background height is bounded by
\[
       (q+1)m B_0^2+(m+1)A B_0
        \le 54m t k^2\le (54/1024)b < b/16 .
\]
Here \(q+1\le4t\), \(B_0\le3k\), \(A\le3kt\), and \(b\ge kt^2\). Also \(2kb\le A^2\le 9kb\), since \(b\le2kt^2\) for these parameters. From (2) the bound \(|c_j|\le16k\) holds at every step by induction: \(|w_j|\le(9k+1)b\) and the previous carry contributes at most \(16k\), while centered rounding adds at most \(1/2\) to the quotient. At every ordinary coefficient \(|w_j+c_{j-1}|<b/2\), so \(c_j=0\). At every pulse position \(w_j+c_{j-1}>b/2\), so \(c_j>0\). These claims apply also at virtual zero positions after the raw degree; in the small \(m=1\) shape this includes the terminal digit after the pulse. Thus the support of the actual carry polynomial is exactly \(I\), not just an upper bound on its possible positions. Each residue appears exactly once.

All words have \(qm\) genuinely positive digits. It follows from \(b^{qm-1}\le u,v<b^{qm}\) that \(n=\Theta(m^2\log m)\) and \(b\le n^a\) for all sufficiently large \(m\). The support length is \(m=\Theta(\sqrt{n/\log n})\). The count of distinct words for \(F\), even with \(G\) fixed, is \(2^{m(t-1)}\), giving that many distinct products across the bounded range of bit lengths for that \(m\) (a polynomial number of lengths suffices for the same exponential statement along a subsequence). This verifies the assertion about actual inputs, not just formal jets. The construction makes no claim about prime frequencies.

## 5. Why the observable normalizer is not free information

If \(\Phi_N\) is the ordinary balanced digit polynomial of \(N\), write \(FG=\Phi_N+(b-X)C_0\). Then
\[
              C=\frac{\Gamma\Phi_N-R}{b-X}+\Gamma C_0.                       \tag{6}
\]
Thus the syndrome in (3) is independent of the unknown unfiltered carry word \(C_0\). The extra inference comes entirely from the asserted sparsity of the *actual* \(C\). Choosing a longer delay cannot by itself make it sparse. For example, if the normalized digit extraction happens to give \(R=\Gamma\Phi_N\) (which is possible when separated scaled copies fit their centered digits), then each residue of \(C\) is divisible by \((Z-1)^{2s}\). A nonzero polynomial with at most \(s\) terms cannot have this multiplicity at 1: its first as many binomial moments as terms form an invertible Vandermonde system after the same triangular conversion. Hence in this case the promise forces \(C=0\) and also \(C_0=0\). No gain follows just by choosing a large delay whose blocks do not interact.

The earlier finite-difference lift with finitely many guessed impulses or guarded slots uses a different source of decodability. Here a cyclic residue can carry a pulse of unknown position within its progression, and the number of active residues grows. There is no assumption of symmetry and no bound on the number of normalized carries by a constant. Ordinary integer factoring outside the stated structure, finding a typical arithmetic source, and lower bounds for alternative methods remain open in this discussion.
