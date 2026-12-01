# Counting square quotients of two consecutive-integer blocks at lengths two and four

**Research note, 1 December 2026.** This gives unconditional counting results for two specified lengths in [Erdős Problem 686](https://www.erdosproblems.com/686). It does not settle representability when the length is unrestricted. The proof is written out below; it has not received external refereeing or formal verification. The displayed witness and the polynomial identities in the first several index layers were also checked using exact arithmetic; these finite checks are not used in the proof.

For integers \(n\ge0\) and \(k\ge2\), put
\[
P_k(n)=\prod_{j=1}^k(n+j).
\]
For real \(X\ge2\), let \(B_k(X)\) count the distinct integers \(a\in[2,X]\) for which \(P_k(m)=a^2P_k(n)\) with \(0\le n\) and \(m\ge n+k\). Let \(R_k(X)\) count the corresponding triples \((a,n,m)\), so distinct representations of the same \(a^2\) count separately.

**Theorem.** As \(X\to\infty\),
\[
B_2(X)=\frac{X+X^{1/2}+X^{1/3}+X^{1/4}+X^{1/6}+X^{1/7}}4
       +O(X^{1/8}).
\tag{1}
\]
Every quotient of two positive nonoverlapping length-four blocks is also a quotient at length two, even without the square hypothesis. Nevertheless, the length-four square quotients are much sparser:
\[
 B_4(X)\le R_4(X)\ll \exp\!\big(C(\log X)^{2/3}\big)
 \tag{2}
\]
for an absolute effective constant \(C\). The subcount in which the Pell index in §3 is odd is \(\ll\exp(C\sqrt{\log X})\). In particular the positive lower-density family at length two has no counterpart at length four. The length-four set is nonempty: \(a=2378,\ n=32,\ m=1679\) is one representation. The theorem neither asserts nor rules out infinitely many length-four square quotients.

## 1. Pell notation and prior classification

For real \(u>1\), write \(\alpha=u+\sqrt{u^2-1}\) and
\[
 T_r(u)=\frac{\alpha^r+\alpha^{-r}}2,\qquad
 A_r(u)=\frac{\alpha^r-\alpha^{-r}}{2\sqrt{u^2-1}}=U_{r-1}(u)
 \quad(r\ge1).
\]
Here \(T_r\) and \(U_{r-1}\) are Chebyshev polynomials with integer coefficients. In particular, \(A_r\) is the sum of the \(r\) terms with powers \(\alpha^{r-1},\alpha^{r-3},\ldots,\alpha^{-(r-1)}\); pairing terms shows it is strictly increasing for \(u>1\) when \(r\ge2\). We will use
\[
 A_r(u)\ge u^{r-1},\qquad A_{2r}(u)=2T_r(u)A_r(u).
 \tag{3}
\]
The first bound comes from the largest term alone, and the second is the difference-of-squares factorization of the numerator.

For any integer \(u\ge2\), all integer solutions \(v,b>0\) of
\[
 v^2-(u^2-1)b^2=1
\]
are \(v=T_r(u),\,b=A_r(u)\) for one \(r\ge1\). Indeed \(u^2-1\) is between the two consecutive squares \((u-1)^2,u^2\), and \(\alpha\) is the smallest positive norm-one unit greater than one in \(\mathbb Z[\sqrt{u^2-1}]\): an element \(v+b\sqrt{u^2-1}>1\) of norm one has \(b\ge1,v\ge u\). Divide any such element by a power of \(\alpha\) to move its positive real value into \([1,\alpha)\); integrality and norm one persist and minimality forces the value to be one.

Since \(4P_2(n)=(2n+3)^2-1\), the length-two classification is: \(a=A_r(u)\) with odd \(u\ge3,\ r\ge2\). This is the Pell parametrization reported by Nat Sothanaphan in the [March 2026 problem discussion](https://www.erdosproblems.com/forum/thread/686), with a [public summary of the parametrization and attribution](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0686/claims/2026_03_08_sothanaphan). For completeness, the argument above gives necessity on taking \(u=2n+3,v=2m+3\). For sufficiency \(T_r(u)\) is odd by its recurrence for odd \(u\); also \(T_r(u)\ge T_2(u)=2u^2-1\ge u+4\). Thus \(m=(T_r(u)-3)/2\ge n+2\), and \(r=1\), which gives \(a=1\), is correctly excluded.

## 2. Six terms and why there is no \(X^{1/5}\) term

For each fixed \(r\ge2\), the degree of \(A_r\) is \(r-1\), with leading coefficient \(2^{r-1}\). Its odd inputs \(u\ge3\) therefore give
\[
 \#\{A_r(u)\le X:u\ge3\text{ odd}\}
  =\tfrac14 X^{1/(r-1)}+O_r(1).
 \tag{4}
\]
For instance the polynomial is \((2u)^{r-1}+O_r(u^{r-2})\), so the largest possible \(u\) is \(X^{1/(r-1)}/2+O_r(1)\), and monotonicity and the odd spacing account for (4).

We claim the layers \(r=2,3,4,5,7,8\) are pairwise disjoint, while \(r=6\) is already included in \(r=2\). For odd \(u\), every \(T_s(u)\) is odd. The even layers are distinguished by their exact \(2\)-adic valuations: \(A_2=2u\) has valuation one, \(A_4=2T_2A_2\) has valuation two and \(A_8=2T_4A_4\) has valuation three. Also \(A_6=2T_3A_3\) is \(2\) modulo \(4\), is at least \(6\), and so lies in the \(A_2\) layer.

In the odd layers under consideration,
\[
 A_3(u)=4u^2-1,\quad
 A_5(u)=16u^4-12u^2+1,\quad
 A_7(u)=64u^6-80u^4+24u^2-1.
\]
The middle polynomial is \(1\) modulo \(4\) and the others are \(3\) modulo \(4\). If \(A_7(u)=A_3(v)\), then \(v^2=u^2(16u^4-20u^2+6)\). Hence \(u\mid v\) and the integer in parentheses must be a square. But for \(u\ge1\),
\[
 (4u^2-3)^2<16u^4-20u^2+6<(4u^2-2)^2.
\]
This proves the disjointness. Finally (3) implies \(r-1\le\log X/\log3\), and the number of all pairs \((r,u)\) left at \(r\ge9\) is at most \(X^{1/8}+O(X^{1/9}\log X)=O(X^{1/8})\). Adding (4) for the six disjoint layers establishes (1), with all possible coincidences with the tail absorbed in the error.

## 3. The exact length-four restriction

The classical identity \(P_4(t)=q(t)^2-1\) with \(q(t)=t^2+5t+5\) follows from \(P_4(t)=(t^2+5t+4)(t^2+5t+6)\). For integers \(t\ge0\), \(q(t)\) is odd, and \(h(t)=(q(t)-3)/2\) is a nonnegative integer. We have \(P_4(t)=4P_2(h(t))\). Also \(h(t+1)-h(t)=t+3\ge3\), so \(m\ge n+4\) implies \(h(m)\ge h(n)+2\). This proves the quotient containment, preserving the required nonoverlap.

For square quotients of length four the same Pell argument gives \(q(m)=T_r(q(n))\), \(a=A_r(q(n))\), \(r\ge2\). Since \(4q(m)+5=(2m+5)^2\), the remaining restriction is the integral-square condition
\[
 f_r(n)=w^2,\qquad f_r(t)=4T_r(q(t))+5.
 \tag{5}
\]
Conversely, for \(n\ge0\) and \(r\ge2\), if \(w>0\) is the square root in (5), then \(w\) is odd and \(m=(w-5)/2\) is an integer. The polynomial \(q(t)\) increases on \(t\ge0\); \(T_r(q(n))\ge T_2(q(n))>q(n+4)\), as the difference at \(r=2\) is \(2n^4+20n^3+69n^2+87n+8\). Thus \(m\ge n+4\) and we recover a valid representation. In particular, for fixed \(n,r\) there is at most one positive \(a\) and one \(m\).

As a check, \(q(32)=1189\), \(q(1679)=2827441=T_2(1189)\), and \(a=A_2(1189)=2378\). The two length-four products are \(1413720\) and \(7994422608480=2378^2\cdot1413720\). The compressed length-two pair is \(h(32)=593,\ h(1679)=1413719\).

## 4. Even Pell indices: counting points in a small root field

We prove that for every even \(r\ge2\) the number of nonnegative integers \(n\) satisfying (5) is at most \(\exp(C_0r^2)\) for an absolute effective \(C_0\). The input is [Evertse–Silverman, Theorem 1(b), p. 238](https://ir.cwi.nl/pub/1788/1788D.pdf): for \(F\in\mathbb Z[S^{-1}][t]\) of degree at least three and discriminant an \(S\)-unit, its \(S\)-integral arguments taking a nonzero square value in \(\mathbb Q\) number at most
\[
 7^{M(4+9s)}4^{\kappa_2(L)},
 \tag{6}
\]
where \(s\) includes the real place, \(L/\mathbb Q\) has degree \(M\) and contains at least three distinct roots of \(F\), and \(2^{\kappa_2(L)}\) is the size of the ideal class group's \(2\)-torsion.

**The possible bad primes.** Write \(\eta=(-1)^r\) and
\[
 D_r=(2^{r-1}+\eta)(2^{r+1}+\eta),\qquad
 S_r=\{\infty\}\cup\{p:p\text{ prime},\ p\mid 6rD_r\}.
\]
For \(p\notin S_r\), the leading coefficient \(2^{r+1}\) of \(f_r\) is nonzero modulo \(p\). If \(f_r(t)=0\) modulo \(p\) (in an algebraic closure), then \(T_r(q(t))=-5/4\). The identities \(T_r'=rU_{r-1}\) and \(T_r(z)^2-1=(z^2-1)U_{r-1}(z)^2\) give \(U_{r-1}(q(t))\ne0\) because \(9/16\ne0\bmod p\). So a repeated root would force \(q'(t)=0\), giving \(t=-5/2\) and \(q(t)=-5/4\). But \(2^{r-1}f_r(-5/2)=\eta D_r\), using
\[
 T_r(-5/4)=\eta(2^r+2^{-r})/2.
\]
This excludes repeated roots. In particular \(f_r\) has nonzero discriminant over \(\mathbb Q\) and its discriminant is an \(S_r\)-unit. We have \(\sum_{p\mid 6rD_r}\log p\ll r\) and \(s_r=\#S_r\ll r/\log(2r)\). For the latter, \(j\) distinct primes have product at least \((j+1)!\), so a prime product with logarithm \(O(r)\) can have only \(O(r/\log(2r))\) factors.

**A field of degree at most \(4r\).** Choose a complex \(\beta\) with \(\beta^r=-2\), and put \(t_0=(\beta+\beta^{-1})/2\), \(t_1=-t_0\). We have \(T_r(t_0)=-5/4\) by the identity \(T_r((z+z^{-1})/2)=(z^r+z^{-r})/2\). The same holds at \(t_1\) because \(r\) is even; this is where the parity of \(r\) reduces the required field degree. The two values are distinct because \(|\beta|>1\) precludes \(\beta+\beta^{-1}=0\). Neither value is \(-5/4\), by the same nonzero value \(\eta D_r\) above. Each \(t_j\) lifts to two distinct roots of \(f_r\) of the form \((-5\pm\sqrt{5+4t_j})/2\). The field
\[
 L=\mathbb Q(\beta,\sqrt{5+4t_0},\sqrt{5+4t_1})
\]
contains four distinct roots and has degree at most \(4r\). Take \(L_0\subseteq L\) generated by any three of these four lifts, so \(M_0=[L_0:\mathbb Q]\le4r\). At any finite \(p\notin S_r\), the roots of \(f_r\), after making it monic over \(\mathbb Z_p\), lift from distinct roots over a finite residue extension into an unramified extension of \(\mathbb Q_p\). Hence the splitting field of \(f_r\), and therefore its subfield \(L_0\), is unramified at every such \(p\).

**Discriminant and class number.** For a degree-\(M_0\) number field the local different bound gives
\[
 v_p(\Delta_{L_0})\le M_0(1+\lfloor\log M_0/\log p\rfloor).
\]
Indeed, for a place of local ramification index \(e\), the different exponent is at most \(e-1+e v_p(e)\); multiply by the residue degree, sum over places above \(p\), and use \(v_p(e)\le\log M_0/\log p\). See also [Bérczes–Evertse–Győry, Lemma 3.2](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf#page=6). Consequently
\[
 \log|\Delta_{L_0}|
 \ll M_0\left(r+s_r\log(2M_0)\right)\ll r^2.
\]
Minkowski's bound represents every ideal class by an integral ideal of norm at most \(B=\max(1,(4/\pi)^{M_0}|\Delta_{L_0}|^{1/2})\), an upper bound looser than the usual Minkowski constant. The number of such ideals is at most \(B^2\zeta_{L_0}(2)\le B^2\zeta(2)^{M_0}\) by the Euler factors. Hence \(\log h_{L_0}\ll M_0+\log|\Delta_{L_0}|\ll r^2\). The logarithm of (6), applied to \(L_0\), is now \(O(M_0s_r+\log h_{L_0})=O(r^2)\). The count in (5) is a subcount because \(f_r(n)>0\) for \(n\ge0\).

## 5. Odd Pell indices: an elementary Runge bound

For odd \(r\ge3\), the denominator in the leading square can be cleared without introducing a nonsquare constant. Let \(v=2n+5\) and put
\[
 F_r(v)=2^{r-1} f_r((v-5)/2)
        =2^{r+1}T_r((v^2-5)/4)+5\cdot2^{r-1}.
\]
This is a monic polynomial in \(v\) of degree \(2r\) with integer coefficients. In fact \(J_j(U)=2^{j+1}T_j(U/4)\) obeys \(J_0=2,\ J_1=U,\ J_j=U J_{j-1}-4J_{j-2}\) and is monic for \(j\ge1\). By (5), any relevant \(v\) gives the integer square \(F_r(v)=(2^{(r-1)/2}w)^2\). The proof of squarefreeness in §4 used no parity assumption; it gives squarefreeness for \(F_r\) by the affine change of variable.

All complex roots of \(F_r\) have absolute value less than \(4\), uniformly in \(r\). Indeed, the \(r\) roots of \(T_r(t)=-5/4\) are \((z+z^{-1})/2\) with \(z^r=-2\). They are distinct: two corresponding \(z\)'s would otherwise be equal or reciprocal, and their equal \(r\)-th power \(-2\) rules out the second possibility. Since \(1<|z|=2^{1/r}\le\sqrt2\), the \(t\)'s have \(|t|\le(\sqrt2+1)/2\); their \(v\)-lifts have \(v^2=4t+5\) and therefore \(|v|<4\).

Here is the short uniform square comparison for this family. Write \(F_r(V)=\prod_{j=1}^{2r}(V-z_j)\), and let \(G(Z)=\sqrt{\prod_j(1-z_j Z)}\) be the power series with \(G(0)=1\), analytic for \(|Z|<1/4\). Its coefficients \(g_j\) have denominators dividing \(4^j\), because the product is an integer polynomial of constant term one and the binomial coefficient \(\binom{1/2}{\ell}\) has denominator dividing \(4^\ell\). On \(|Z|=1/8\), \(|G(Z)|\le(3/2)^r\), so \(|g_j|\le(3/2)^r8^j\). Define \(Q_r(V)=\sum_{j=0}^{r} g_j V^{r-j}\). For real \(v\ge16\), \(v^rG(1/v)\) is the positive square root of \(F_r(v)\), and
\[
 \left|v^rG(1/v)-Q_r(v)\right|
   \le \frac{16\cdot 12^r}{v}.
\]
Thus if \(v\) is an integer and \(F_r(v)\) a square, then for \(v>16\cdot 48^r\) the difference is strictly less than \(4^{-r}\), which forces it to be zero. In that case \(v\) is a root of the nonzero integer polynomial \(4^{2r}(F_r-Q_r^2)\). This polynomial is nonzero since \(F_r\) is squarefree. Its coefficients have size \(\exp(O(r))\): those of \(F_r\) are bounded by \(5^{2r}\) from its roots, and those of \(Q_r\) by \(12^r\) from the displayed coefficient estimate. Cauchy's root bound now gives \(v\le\exp(C_1 r)\) for an absolute effective \(C_1\), enlarging it to absorb the cases below the threshold. In particular the number of possible \(n\)'s for an odd \(r\) is at most \(\exp(C_1r)\). This direct Laurent-series proof uses the classical [Runge principle](https://matwbn.icm.edu.pl/ksiazki/aa/aa62/aa6225.pdf) and the uniform root radius above.

## 6. The length-four cutoff and scope

For any representation counted by \(R_4(X)\), (3) and \(q(n)\ge5,\ q(n)\ge n^2\) give
\[
 (r-1)\log5\le \log X,\qquad n\le X^{1/(2(r-1))}.
\]
Among even indices \(2\le r\le H\) use §4, giving at most \(H\exp(C_0H^2)\) triples. For \(r>H\), use the crude \(n\)-bound and the \(O(\log X)\) possible indices, giving \(O((1+X^{1/(2H)})\log X)\). Thus \(H=\max(2,\lfloor(\log X)^{1/3}\rfloor)\) gives the stated \(\exp(O((\log X)^{2/3}))\) bound for the even contribution. Repeating the split for the odd contribution with the bound \(\exp(C_1r)\) from §5 and \(H=\max(2,\lfloor(\log X)^{1/2}\rfloor)\) gives \(\exp(O(\sqrt{\log X}))\). These bounds count by square-root cutoff, not by a cutoff on either block endpoint; even multiple representations of one square are included.

The original question is in [Erdős, 1979, p. 78, §3](https://www.renyi.hu/~p_erdos/1979-23.pdf#page=8). The quartic identity is already explicit in [Erdős–Selfridge, p. 300](https://combinatorica.hu/~p_erdos/1975-46.pdf#page=9); [Cohn's quotient-two theorem](https://msp.org/pjm/1971/37-2/pjm-v37-n2-p05-s.pdf) applies the corresponding Pell change to a different, fixed quotient. [Rakaczki, Theorems B and 2, Proposition 2 and §7](https://www.impan.pl/shop/en/publication/transaction/download/product/83210) records the length-two/length-four relation in the separated-variable setting and fixed-quotient finiteness when both lengths equal four and the quotient exceeds one. The [Saradha–Shorey paper](https://doi.org/10.1007/BF02880956) studies finiteness for an equation with fixed coefficients under specified hypotheses. Those fixed-quotient questions and the known length-two Pell classification differ from (1) and (2), which count across a growing family of square quotients. We found no direct source for these counting statements in the sources checked, but make no priority claim. Neither a lower bound growing with \(X\) at length four nor any result for all allowed lengths follows from this note.
