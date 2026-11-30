# End windows for polynomial diagonals on the truncated Weyl module

Let \(N\ge2\) be given in binary, let \(R=\mathbb Z/N\mathbb Z\), and let \(M,D\) act on \(R[X]/X^N\) by multiplication by \(X\) and ordinary differentiation. For an explicit polynomial \(f\in R[x]\) of degree at most \(d\), \(f(MD)\) is diagonal in the monomial basis. Its characteristic polynomial is
\[
 \Phi_N(y)=\prod_{j=0}^{N-1}(y-f(j)).
\]
The following algorithms work for **arbitrary \(N\), including even and nonsquarefree \(N\)**. Their time is polynomial in \(d,K,\log N\), or in the full coefficient input length if longer. The numeric precision \(K\) satisfies \(1\le K\le N\).

- The leading window \(([y^{N-k}]\Phi_N)_{k=0}^K\) is computable without factoring \(N\) or testing any large unstripped cofactor for primality.
- Given \(a\in R\), the window \(([z^j]\Phi_N(f(a)+z))_{j=0}^K\) at the explicitly attained value \(f(a)\) is computable without factoring \(N\), with at most one extra deterministic primality test. Even for that potentially enormous prime, no enumeration of its residue classes is required.

This is a spectral window algorithm, not an algorithm for arbitrary binary-index coefficients, arbitrary scalar evaluation of \(\Phi_N\), or general integer factorization. It extends the earlier [quadratic window construction](./quadratic-weyl-coefficient-windows.md) in a distinct class; it does not claim the same quasi-linear bound for all \(f\). The formulas also apply to any triangular Weyl operator with diagonal \(f(j)\), for example sums of \(M^iD^j\) with \(i\ge j\) when the diagonal polynomial is of the specified degree.

## 1. Prime-power lifting of a complete interval

Work with integer lifts of \(f\). Write \(G_m(y)=\prod_{r=0}^{m-1}(y-f(r))\). For each \(q=p^e\Vert N\), the factors in an interval of length \(N\) repeat in blocks of length \(q\) modulo \(q\). Coefficientwise,
\[
 \Phi_N(y)\equiv
 \begin{cases}
   G_p(y)^{N/p}\pmod{p^e}, & p\text{ odd},\\
   G_2(y)^{N/2}\pmod2, &p=2,\ e=1,\\
   G_4(y)^{N/4}\pmod{2^e}, &p=2,\ e\ge2.
 \end{cases}
\]
For odd \(p\), group \(r+jp^{s-1}\) for \(0\le j<p\) and \(s\ge2\). Taylor expansion of the integer polynomial modulo \(p^s\) is exact to first order. The summed linear correction contains \(p^{s-1}\sum_{j=0}^{p-1}j\), which vanishes modulo \(p^s\); all higher corrections contain \(p^{2(s-1)}\). Thus \(G_{p^s}\equiv G_{p^{s-1}}^p\bmod p^s\).

For \(p=2,\ s\ge3\), group pairs \(r,r+2^{s-1}\) instead. After division by \(2^{s-1}\), the possible correction modulo \(2\) is the sum over \(r\) of
\[
 f'(r)(y-f(r)) \prod_{u\ne r}(y-f(u))^2,
 \qquad 0\le r,u<2^{s-1}.
\]
The terms agree within each parity of \(r\): \(f\) and \(f'\) depend only on the parity modulo \(2\), and deleting one squared factor of the same type gives the same product. Each parity occurs \(2^{s-2}\) times, an even number. Therefore \(G_{2^s}\equiv G_{2^{s-1}}^2\bmod 2^s\) for \(s\ge3\); the base at \(4\) is retained. In either case taking a \(p\)-th power increases coefficientwise congruence precision by at least one factor of \(p\). Induction and grouping the identical \(q\)-blocks give the displayed formulas. It suffices to know \(G_p\) modulo \(p\) for odd \(p\), and \(G_4\) modulo \(4\) for \(p=2,e\ge2\).

## 2. Leading window

Reverse the monic factors using \(\prod_r(1-f(r)z)\) and retain only powers through \(z^K\). For \(d\ge1\), if \(p>dK+1\), then for \(1\le j\le K\) the degree of \(f(x)^j\) is less than \(p-1\). The sum of this polynomial over \(\mathbb F_p\) is zero in \(\mathbb F_p\), including for its constant monomial. Newton's identities have invertible integers \(1,\ldots,K\) in this field and show the local reversed polynomial is \(1\bmod(p,z^{K+1})\). The prime-power lift preserves \(1\) in the truncated ring modulo \(p^e\). All such primes therefore have the same zero nonleading window.

Sieve through \(dK+1\) (or the smaller obvious bound \(N\)), strip exactly the powers of these primes that divide \(N\), and treat \(2\) explicitly if needed. For each small prime the base block can be multiplied directly in the truncated ring; the power is computed by binary exponentiation there modulo \(p^e\). Recombine each nonleading coefficient by CRT idempotents for these prime powers; the entire unstripped cofactor has zero residues there. The leading coefficient is \(1\). If \(d=0\), use \(\Phi_N=(y-f(0))^N\) and the first \(K+1\) binomial coefficients, which require only polynomial-size integer arithmetic at this precision.

## 3. Window at a known attained value

Set \(F(x)=f(x)-f(a)\). Each odd \(G_p(z)\) for the shifted problem has a factor \(z\) modulo \(p\), since \(a\bmod p\) occurs in the block. Hence its contribution to the window is identically zero when \(N/p>K\). The 2-part is known and computed directly from its base block, separately. Strip primes up to \(K+1\) from \(N\). An unstripped prime \(p>K+1\) with \(N/p\le K\) cannot share the unstripped cofactor \(U\) with any other prime, including a second occurrence of itself; that other prime would exceed \(K\) and divide \(N/p\). Thus \(U=p\). Only if \(U>1\) and \(N/U\le K\) is an additional primality test needed. If \(U\) is not prime all unstripped contributions vanish on the window.

For the optional large prime \(p=U\), compute \(G_p(z)\) directly in \(S=\mathbb F_p[z]/z^{K+1}\) as a **small norm determinant**. If \(F\bmod p\) is constant then \(G_p(z)=(z-F(0))^p=z^p-F(0)\) there. Otherwise use its actual degree \(d'\le d\) and leading coefficient \(c\ne0\bmod p\), and set \(H(x)=c^{-1}(F(x)-z)\) in \(S[x]\). It is monic. Calculate the residue \(x^p-x\bmod H\) in \(S[x]/H\) by binary powering, and form its multiplication matrix in the free \(S\)-module of rank \(d'\). Its determinant is \(\operatorname{Res}_x(H,x^p-x)\). Since \(x^p-x\) is monic with all residue classes as its simple roots,
\[
 G_p(z)=\operatorname{Res}_x(x^p-x,z-F(x))
        =(-1)^{d'+1}c\,\operatorname{Res}_x(H,x^p-x)
 \quad\text{in }S
\]
for odd \(p\), by switching the arguments and \(c^p=c\). The resultant identities are polynomial identities, so the nilpotents in \(S\) are harmless; use a division-free determinant algorithm, for example [Berkowitz](https://doi.org/10.1016/0020-0190(84)90018-8).

The exact \(p\)-power, truncated polynomial arithmetic, lifting, binary exponentiation and CRT all have bit cost polynomial in \(d,K,\log N\); at most polynomially many small primes or residue classes are enumerated. The potentially large \(p\) enters the norm calculation only through its binary size. The two-ended algorithm never enumerates prime factors of a remaining composite cofactor. In particular, the restriction “around a known attained value” is material: at an arbitrary \(z=0\) with no known preimage, the base block can have nonzero constant term at unexamined large primes, and the bottom-window vanishing argument is unavailable.

**Independent checks.** A direct interval expansion matched 300 independently calculated finite-field norm determinants in truncated coefficient rings (including 120 instances at primes greater than 31) and 35,384 coefficients in 5,922 end-window comparisons modulo actual prime powers at dimensions 2 through 180. This included 1,620 windows at powers of two and cases of degree drop in reduction. The finite checks are not the proof.

## 4. An almost output-linear bound for the leading window at fixed degree

Put \(L=\lceil\log_2(N+1)\rceil\) and assume the input coefficients are reduced modulo \(N\). The leading-window algorithm above can be implemented in \(\widetilde O((d+1)^2 KL)\) bit operations (logarithms in \(d,K,L\) suppressed). In particular it is nearly linear in the explicit output length for fixed \(d\). This section does not change the bit-polynomial bound for the optional large-prime norm calculation at the other end.

The main issue is raising a normalized truncated polynomial to a potentially large exponent without charging a full factor of \(L\) to every coefficient. Let \(A(z)\) be a polynomial modulo \(p^e\) with \(A(0)=1\), retained through degree \(K\), and set \(s=\lfloor\log_p K\rfloor\). Then:
1. In \((\mathbb Z/p^e\mathbb Z)[z]/z^{K+1}\) one may replace the exponent \(n\) by its residue modulo \(p^{e+s}\). Indeed for \(1\le j\le K\), \(p^e\mid\binom{p^{e+s}}j\) by \(j\binom{p^{e+s}}j=p^{e+s}\binom{p^{e+s}-1}{j-1}\) (with zero coefficients beyond the exponent). Expand at \(A=1+(A-1)\).
2. In the applications \(v_p(n)\ge e-2\). If \(e\ge2s+5\), then
\[
                       A^n=1+n\log A \pmod{p^e,z^{K+1}} .
\]
To justify this high-precision computation choose an integer lift with constant \(1\) and use formal power series over \(\mathbb Q_p\). The coefficient of \(z^j\) in \(\log A\) is \([z^{j-1}](A'/A)/j\). Thus every retained coefficient of \(n\log A\) is divisible by \(p^{e-2-s}\). For \(j\ge2\), the \(j\)-th exponential term has coefficient valuations at least \(j(e-2-s)-v_p(j!)\ge j(e-3-s)+1\ge e\). This proves the identity without treating \(j\) or \(j!\) as an unrestricted unit modulo \(p^e\).

For the high-exponent branch compute \(A'/A\) by Newton inversion of the series with constant \(1\), and multiply coefficient \(j-1\) by \(n/j\) after stripping \(p^{v_p(j)}\) out of \(n\) and \(j\); only the remaining unit is inverted. It suffices to reduce \(n\bmod p^{e+s}\) once. For the other branch, \(e<2s+5\) means the reduced exponent has \(O(\log p+\log(K+1))\) bits, so binary exponentiation is enough. All leading-window candidate primes are at most \(dK+1\) (with the handled \(d=0\) trivial case), making this extra factor logarithmic. The ordinary odd-prime exponent \(N/p\) satisfies the asserted valuation condition, as does \(N/4\) at powers of two; normalized reversed bases always have constant term \(1\).

Here are the remaining bit counts. Multiplication of truncated polynomials with \(B\)-bit coefficient residues costs \(\widetilde O(K(B+\log(K+1)))\), by packing coefficients into integer slots wide enough for an unreduced convolution and reducing afterwards. Newton inversion uses the standard error-squaring update \(J\mapsto J(2-AJ)\) at doubling precision. Initial candidate prime generation and exact-power stripping cost \(\widetilde O((d+1)KL)\) via sieving and binary lifting of scalar powers. To form each base polynomial, evaluate \(f\) at the \(p\) residue classes (only \(2\) or \(4\) at the even prime), then multiply linear factors in a product tree. The cost for all such odd primes dividing \(N\) is within \(\widetilde O((d+1)\sum_p (p+K)\log p)\) plus \(\widetilde O((d+1)\omega(N)L)\) for the relevant initial coefficient/exponent reductions; these terms are \(\widetilde O((d+1)^2KL)\) since \(p\le dK+1\), \(\sum_{p\mid N}\log p\le L\), and at most \(dK+1\) candidate primes are involved. For the lifted powers sum \(\log(p^e)\) over the stripped parts, which is at most \(L\), and use the two branches above. Use a product-tree CRT, not one full-width multiplication per local modulus and coefficient: each level has total bit length \(O(L)\) per coefficient, and inverse constants can be precomputed. The undivided part carries zero nonleading entries. For \(d=0\), the leading-window cutoff at odd primes is automatic for \(p>K\), by the same Newton calculation with degree zero. Use primes \(\le K+1\) and the known 2-part in the identical powering argument for the stated bit bound.

An independent check of the two exponent branches compared 1,064 truncated powers against full binary powering, including 735 uses of the log formula, 74 of them at \(p=2\).

## 5. Faster low window at a potentially large prime

In the attained-value setup the low window can be computed in \(\widetilde O(\operatorname{poly}(d)(KL+L^2))\) bits plus the one optional primality test. The additive \(L^2\) term comes from the base-field Frobenius computation below, not from enumerating a large prime's residue classes.

All contributing odd primes satisfy \(h=N/p\le K\), so the local final exponentiation has only \(O(\log(K+1))\) squarings. At \(2\) the adjusted condition is \(N/2\le K\) if \(e=1\), and \(N/4\le K\) if \(e\ge2\): the base block at \(2\) or \(4\) has a factor \(z\) at the attained value. Thus the same short powering argument applies. All \(p\le d(K+1)\) can be handled by direct local products, with the same product-tree bit bound as before. The case \(d=0\) is monic \(z^N\) at the attained value.

For the optional prime \(p>d(K+1)\), separate the dependence on \(\log p\) from that on \(K\). Use the monic polynomial \(H(x)=c^{-1}(F(x)-z)\) from the norm construction, and the ring \(U=(\mathbb F_p[z]/z^{K+1})[x]/H(x)\). A constant \(F\bmod p\) was handled earlier. Let \(J\) be the monic squarefree radical of the actual nonconstant \(F\bmod p\). It is obtained by dividing \(F\) by \(\gcd(F,F')\) and normalizing, since \(p>d\). Then \(F\mid J^d\) in \(\mathbb F_p[x]\). In \(U\) one has \(F(x)=z\), so \(J(x)^d\) lies in \((z)\) and \(J(x)^{d(K+1)}=0\). In particular
\[
                          J(x^p)=J(x)^p=0\quad\text{in }U.
\]
This handles even the case where \(F\) has repeated roots.

Compute \(h_0=x^p\bmod F\) first in \(\mathbb F_p[x]/F\) by binary powering, without a formal variable \(z\). The derivative \(J'(h_0)\) is a unit there: evaluate a Bézout identity for \(J,J'\) at \(h_0\), using \(J(h_0)=0\). It remains a unit after lifting to the ring \(U\) because \((z)\) is nilpotent. The root \(h_0\) of \(J\) therefore lifts uniquely to a root of \(J\) in \(U\) by Newton iteration to doubling \(z\)-precision. For uniqueness, if two roots agree modulo \(z\), their difference multiplies a unit in the polynomial difference identity for \(J\). Since \(x^p\) is already known to be one lift, the lifted result is precisely the needed \(x^p\bmod H\).

The one base-field powering uses \(O(L)\) operations on degree-\(d\) polynomials having \(O(L)\)-bit coefficients, for \(\widetilde O(\operatorname{poly}(d)L^2)\) bits. Polynomial evaluation, inversion of the derivative with known inverse at \(z=0\), forming the small norm determinant, and final short powering use only polylogarithmically many stages of \(K\)-term coefficient arithmetic, for \(\widetilde O(\operatorname{poly}(d)KL)\) bits. The preliminaries that locate the possible prime and the product-tree CRT are as in the previous sections. One thereby avoids doing \(O(\log p)\) separate products of \(K\)-term coefficient polynomials.

**Check.** For 136 truncated rings with \(p>d(K+1)\), Newton lifting from the base-field Frobenius exactly matched direct full-precision binary exponentiation; 31 had repeated roots in \(F\).
