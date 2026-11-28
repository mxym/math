# The mean number of factoring bases through the square root

## 1. Exact question and answer

Write the ordinary base-\(b\) expansion of \(n\) as a polynomial \(\Phi(n,b)(Z)\) in which the coefficient of \(Z^i\) is the digit in position \(i\). For an integer \(n\ge2\) let \(F(n)\) count the integer bases \(2\le b\le\lfloor\sqrt n\rfloor\) for which the digits have a common factor greater than one, or the digit polynomial splits into two polynomials of positive degree over \(\mathbb Q\). This is precisely Mackall's \((\tau_{\ge2}\beta)(n)\) in Definition 3.4: it is a count of bases, NOT a Dirichlet convolution or a divisor weight. The alternatives form a union; a primitive polynomial is reducible over \(\mathbb Q\) exactly when it has a positive-degree factorization over \(\mathbb Z\) (Gauss' lemma). Assign \(F(1)=0\).

**Theorem.** For real \(x\to\infty\),
\[
 \sum_{n\le x}F(n)=c\,x^{3/2}+O(x^{4/3}),\qquad
 c=\frac23\sum_{a=1}^{\infty}\rho(a)
       \left(\frac1{\sqrt a}-\frac1{\sqrt{a+1}}\right),\qquad
 \rho(a)=1-\prod_{\ell\mid a,\ \ell\ {\rm prime}}(1-\ell^{-2}).
\]
The empty product for \(a=1\) is one. The constant is finite by telescoping and strictly positive already at \(a=2\). In particular Conjecture 3.5 holds with \(\varepsilon=1/2\). The \(O\)-constant is absolute. The conclusion concerns summed base counts over all integers. It does not bound the first useful base for individual inputs, give an algorithmic complexity improvement, or yield an asymptotic specifically for semiprimes.

## 2. Discard the smaller bases, not the truncated rows

Let \(X=\lfloor x\rfloor\), \(y=X^{1/3}\). Sum over pairs \((n,b)\) with \(b^2\le n\le X\), \(b\ge2\). All bases \(b\le y\) together account for at most \(Xy\) pairs, regardless of their degrees. For \(y<b\le\sqrt X\) the digit polynomial is exactly
\[
 a Z^2+u Z+v,\qquad 1\le a=\lfloor n/b^2\rfloor<b,\quad 0\le u,v<b .
\]
The strict cutoff absorbs a possible perfect cube \(X=b^3\); an exact square \(n=b^2\) remains included. Fix \(a,b\). Ordering the lower digits by \(ub+v\), the admissible pairs form the first
\[
 T=T_{a,b}=\min(b^2,\max(0,X-ab^2+1))
\]
cells, so \(0\le ub+v<T\). The last row may be incomplete. No restriction that \(u\) or \(v\) be nonzero is imposed.

For \(m\mid a\) the number of these cells with both lower digits divisible by \(m\) is \(T/m^2+O(b/m+1)\), uniformly in \(m,a,b,T\). Indeed, put \(T=hb+r,\ 0\le r<b\). Among the first \(h\) rows, exactly \(\lceil h/m\rceil\) have index divisible by \(m\); each contributes \(\lceil b/m\rceil\) columns. The partial row contributes \({\bf1}_{m\mid h}\lceil r/m\rceil\). Subtract \((hb+r)/m^2\) and use \(0\le h,r\le b\). This also works for \(T=0,b^2\). With \(\mu\) the Möbius function, inclusion-exclusion therefore gives
\[
 \#\{\gcd(a,u,v)>1\}=\rho(a)T+O(b\,d(a)),
\]
where \(d(a)\) counts the positive divisors of \(a\). Replacing \(T\) by \(f_a(b)=\min(b^2,(X-ab^2)_+)\), with \(z_+=\max(z,0)\), changes each main summand by at most one. We use the elementary bound \(\sum_{a\le A}d(a)=\sum_{h\le A}\lfloor A/h\rfloor\le A(1+\log A)\) for \(A\ge1\). The total error in these replacements at \(b>y\) is
\[
 \ll\sum_{y<b\le\sqrt X} b \sum_{a\le X/b^2}d(a)
 \ll X(1+\log X)^2 .
\]

## 3. Primitive reducible quadratics do not contribute to the leading term

The part not yet counted consists of primitive reducible quadratics. We upper-bound this by counting all reducible quadratics in the whole \(b\)-by-\(b\) square for every \(a,b\) in section 2. Terms with \(v=0\) cost at most \(b\) per square. For \(v>0\), reducibility means that \(u^2-4av=s^2\) for an integer \(s\ge0\). This follows by the quadratic formula, since a rational square which is an integer is an integer square. Then
\[
 (u-s)(u+s)=4av,\qquad u\ge s,\quad u-s>0.
\]
For fixed \(a,v\), the positive divisor \(u-s\) determines \(u+s\), and hence \(u\). Thus there are at most \(d(4av)\le 3d(a)d(v)\) choices, including a repeated root. The divisor inequality follows prime by prime from \(i+j+1\le(i+1)(j+1)\). Summing over \(v<b\) gives \(O(b\,d(a)(1+\log b))\) per square. By the same divisor sum as in section 2, the total over \(a,b\) is \(O(X(1+\log X)^3)=O(X^{4/3})\). No irreducibility-density assumption or independence of digit events was used.

## 4. Sum the continuous density over leading digits

Sections 2 and 3 reduce the original count to
\(\sum_{y<b\le\sqrt X}\sum_{a\ge1}\rho(a) f_a(b)\), up to \(O(X^{4/3})\). We may extend to all integer \(b\ge1\) at that error: \(\rho(a)\le1\), and \(\sum_{a\ge1} f_a(b)\le X\), since as \(a\) increases each term is a consecutive slice of length \(b^2\) from a total interval of length at most \(X\). Terms at \(b>\sqrt X\) vanish. Calling \(b=1\) a slice in this numerical extension does not assert that 1 is a valid base.

For \(a\le X\) the function \(t\mapsto f_a(t)=\min(t^2,(X-at^2)_+)\) rises and then falls, peaking at height \(X/(a+1)\). Hence its sum over positive integers differs from its integral over \(t\ge0\) by \(O(X/(a+1))\); explicitly the error from replacing each rectangle over \([j-1,j]\) by its right-endpoint height is at most the variation there, and the total variation is twice the peak. Summing errors over \(a\le X\) costs \(O(X(1+\log X))\). Terms \(a>X\) have zero discrete sum. Adding their integrals below costs only \(O(X)\) by telescoping.

Put \(s_0=\sqrt{X/(a+1)}\), \(s_1=\sqrt{X/a}\). The two pieces (the full square and the truncated square) give exactly
\[
 \int_0^\infty f_a(t)\,dt
 =\int_0^{s_0}t^2\,dt+\int_{s_0}^{s_1}(X-at^2)\,dt
 =\frac23 X^{3/2}\bigl(a^{-1/2}-(a+1)^{-1/2}\bigr).
\]
The tail from \(a>A\) in the coefficient \(c\) is at most \(2/(3\sqrt{A+1})\); this justifies the extension and gives a convergent enclosure for the constant. Finally replacing \(X\) by \(x\) in the displayed main term costs \(O(\sqrt x)\). This proves the theorem. The finite checks in the accompanying files are not inputs to the proof.
