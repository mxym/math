# Fixed rational matrix powers cannot represent a composite-modulus point count

**Scope.** This is a restricted-model theorem in number theory, not a general bit-complexity lower bound or a method of factoring integers. It tests whether a specific, genuinely factor-sensitive point count has a finite rational-transfer representation. Both prime factors in the negative result tend to infinity and have ratio tending to one. No counterpart is asserted for arbitrary procedures using all bits of the input.

Let \(E\) be the smooth projective curve \(y^2=x^3-x\) over \(\mathbf Z[1/2]\), and write \(Z(n)=\#E(\mathbf Z/n\mathbf Z)\) for odd \(n\). For distinct odd primes \(p,q\), the ring product decomposition and the functor of points give
$$
 Z(pq)=(p+1-a_p)(q+1-a_q),\qquad
 a_p=p+1-\#E(\mathbf F_p).
$$
The projective count is essential: it is the number of points of the same scheme over the product ring, not the affine count plus just one point.

## The model and theorem

A *fixed rational-transfer expression* has a fixed finite list of matrices \(A_j(T)\) over \(\mathbf Q(T)\) of fixed finite sizes, each entry regular at \(T=0\). For every \(j\) choose a positive integer \(m_j\) and \(P_j(X)\in\mathbf Z[X]\) that is nonnegative at all sufficiently large positive integers. On input \(n\) the expression takes entries of
$$
 A_j(n)^{\,P_j((n-1)/m_j)}\pmod n
$$
and forms one fixed rational function of those entries and \(n\), using a polynomial numerator and a polynomial denominator with rational coefficients. It is defined only where the indices \((n-1)/m_j\) are integers, powers have nonnegative integer exponents, and the denominators needed modulo \(n\) are units. This includes fixed rational linear recurrences and polynomially reindexed observations of them. Evaluating any one defined expression takes \({\rm poly}(\log n)\) bit operations: the fixed-degree exponents have \(O(\log n)\) bits, matrix sizes are fixed, and repeated squaring and unit inverses are modular.

**Theorem.** Fix any finite list of such expressions (even allowing an arbitrary selector among them). There are constants \(H,\kappa\) depending on the list such that, for every sufficiently large \(X\), at least \(\gg X/(\log X)^\kappa\) distinct products \(n=pq\), with \(X\le p<q\le 2X+H\) and \(q-p\le H\), defeat every expression in the list: it is either undefined or differs from \(Z(n)\pmod n\). In particular this remains true when \(p\) and \(q\) are required to lie in one fixed complete-splitting prime class chosen for the list. The theorem is only about the prescribed expression class, not even all polynomial-time methods on that restricted family of integers.

## 1. Frobenius collapse at a fixed prime gap

There is a fixed finite Galois field \(K/\mathbf Q\), depending only on the expressions, such that the following holds. Suppose \(p,q\) both split completely in \(K\), and \(q=p+h\) for a fixed positive integer \(h\). For every expression, the two local outputs at \(p,q\) are reductions of a pair of fixed rationals \(r_h^+,r_h^-\) (independent of the primes), or that expression is undefined on all sufficiently large such pairs.

To see this, include \(i=\sqrt{-1}\), all \(m_j\)-th roots of unity, the roots of every characteristic polynomial of \(A_j(0)\), and the \(m_j\)-th roots of their nonzero roots in a finite normal closure \(K\). Discard finitely many primes at which the fixed algebraic numbers needed below do not reduce, a nonzero root reduces to zero, or two distinct roots coalesce. For a prime split completely in \(K\), these reductions lie in \(\mathbf F_p\); one can use any prime of \(K\) above \(p\). In particular \(p\equiv q\equiv1\bmod m_j\), so \(m_j\mid h\). The entries of \(A_j(n)\) reduce to \(A_j(0)\) modulo either prime.

Suppress the index \(j\), put \(m=m_j\), \(P=P_j\), and let \(e=P((pq-1)/m)\). We have
$$
 \frac{pq-1}{m}\equiv -1/m\pmod p,\qquad
 \frac{pq-1}{m}\equiv \frac{h}{m}\pmod{(p-1)/m}.
$$
The second relation follows by writing \(pq-1=(p-1)+p(q-1)\) and using \(q=p+h\). A nonzero root \(\alpha\) of the characteristic polynomial is an \(m\)-th power after reduction, hence has order dividing \((p-1)/m\). Thus the coefficient \(\binom{e}{k}\alpha^{e-k}\) of the \(k\)-th nilpotent power in the block at \(\alpha\) reduces to
$$
 \binom{P(-1/m)}{k}\alpha^{P(h/m)-k}.
$$
Negative powers of nonzero \(\alpha\) are allowed in this expression; those algebraic numbers are fixed for the given gap. If \(P\) is nonconstant, then \(e\) exceeds the size of the nilpotent zero block eventually, and this block contributes zero. If \(P\) is constant nonnegative the result is immediate, with the matrix power independent of the input modulo \(p\).

One can make the resulting matrix independent of choices of bases or of reductions as follows. Interpolate a polynomial of degree less than \(\deg \det(XI-A(0))\), prescribing its Taylor coefficients at each characteristic root to be the displayed fixed coefficients through its multiplicity, with zero coefficients at a zero root in the nonconstant case. Uniqueness of Hermite interpolation shows that the polynomial has rational coefficients, since conjugation permutes the data exactly. Evaluating it at \(A(0)\) and reducing at \(p\) gives \(A(0)^e\bmod p\): the two polynomials agree modulo the characteristic polynomial after reduction. The fixed rational interpolant works outside finitely many primes for this \(h\). At \(q\) exchange the roles of \(p,q\), using \(-h\). The same reasoning applies to every transfer matrix in the expression.

Finally the top rational function reduces at each prime to its value on the corresponding fixed matrices and \(T=0\). If either specialized denominator is zero as a rational number, it reduces to zero at that component for all sufficiently large pairs and the expression is undefined. Otherwise its local values are the two asserted constants. The finite exceptional primes may depend on the gap, which causes no uniformity problem when the set of gaps is fixed and finite.

## 2. Fixed pairs of local outputs cannot fit many CM point counts

Fix \(h\ge1\) and rational constants \(r^+,r^-\). Write \(a=a_p\) and \(b=a_q\) with \(q=p+h\). Let \(U,V,B\) be fixed integers with \(B>0\), \(r^+=U/B\), and \(r^-=V/B\). We show that there are only \(O_{h,U,V,B}(\sqrt X)\) split pairs \(p,q\le2X+O_h(1)\) for which
$$
 Z(pq)\equiv r^+\pmod p,\qquad Z(pq)\equiv r^-\pmod q.
$$
Discard the finite primes dividing \(B\). By the Chinese remainder identities, put
$$
 F=(1-a)(1+h-b),\qquad G=(1-b)(1-h-a).
$$
Then \(Z(pq)\equiv F\bmod p\), \(Z(pq)\equiv G\bmod q\), and \(F-G=h(2-a-b)\). Write the two congruences over the integers as
$$
 BF-U=k p,\qquad BG-V=\ell q.
$$
The Hasse bounds \(|a|\le2\sqrt p\), \(|b|\le2\sqrt q\) give \(F,G=O_h(p)\), hence \(k,\ell=O_{h,U,V,B}(1)\). On subtraction,
$$
 B h(2-a-b)-U+V=(k-\ell)p-\ell h.
$$
The left side is \(O_{h,U,V,B}(\sqrt p)\). For sufficiently large \(p\) this forces \(k=\ell\). Thus the integer \(s=a+b\) belongs to a fixed finite list, indexed by the finitely many possible \(k\).

For each of these choices, substitute \(b=s-a\) back into the first equation:
$$
 B\big((1+h-s)+(s-h)a-a^2\big)-U=k p .
$$
If \(k\ne0\), each \(a\) determines \(p\) uniquely, and there are only \(O(\sqrt X)\) possible integers \(a\). If \(k=0\), the displayed quadratic has nonzero leading term and gives at most two values of \(a\). At a split prime for \(\mathbf Q(i)\), the CM formula for this particular curve says that \(p=x^2+y^2\) with \(x\) odd and \(a_p^2=4x^2\). Hence for each fixed possible \(a\), \(p=(a/2)^2+y^2\) again gives \(O(\sqrt X)\) possibilities. (There are none when \(a\) is odd.) This proves the claim, including the cases where one or both local constants are zero.

The only special input about the curve in this argument is the bounded trace and the thin fixed-trace fibers on split primes. For this curve the CM formula can also be seen from Gauss's binomial congruence. At a prime \(p\equiv1\bmod4\) the Euler-criterion character sum for \(a_p\) is congruent to the coefficient of \(x^{p-1}\) in \((x^3-x)^{(p-1)/2}\). This follows since \(0\) contributes zero, \(\sum_{x\ne0}x^j\) vanishes except when \(p-1\mid j\), and only \(j=p-1\) occurs among the polynomial's positive multiples of \(p-1\). The coefficient is \((-1)^{(p-1)/4}\binom{(p-1)/2}{(p-1)/4}\). If \(p=x^2+y^2\), \(x\equiv1\bmod4\), Gauss's congruence is \(\binom{(p-1)/2}{(p-1)/4}\equiv2x\bmod p\); the Hasse bound makes the corresponding signed integer equality exact for \(p>16\). This is a prime-local identity only, not an evaluation of a large binomial coefficient at the composite index.

## 3. There are enough split bounded-gap pairs

Use the identity Frobenius class of the common field \(K\) in [Maynard, *Dense clusters of primes in subsets*, Theorem 3.5](https://arxiv.org/pdf/1405.2593). Its quantitative conclusion, rather than just infinitude of bounded gaps, is needed. Take the fixed admissible forms \(L_j(t)=t+j k!\), \(0\le j<k\), with \(k\) sufficiently large for two members in the class. They are admissible: for primes at most \(k\) their shifts are all zero modulo the prime, and for larger primes there are too few shifts to cover all classes. Their leading coefficients are all one. Thus for every sufficiently large \(X\) there are \(\gg X/(\log X)^\kappa\) starting integers in \([X,2X]\) that give a pair of split primes with positive gap at most \(H=(k-1)k!\). A fixed prime pair can account for at most \(k^2\) starts. Consequently the same order of lower bound holds for distinct pairs and for their products.

For each possible gap and each member of the finite list, §1 freezes the pair of rational outputs or excludes the expression as undefined once the primes are sufficiently large. Section 2 permits at most \(O(\sqrt X)\) matches over each such combination. Their finite union is negligible compared with \(X/(\log X)^\kappa\). This proves the theorem, without any assumption about which member an arbitrary selector chooses.

## Attribution and verification

- [Rosen (2020), *A finite analogue of the ring of algebraic numbers*](https://arxiv.org/abs/1810.02343v3) and [Rosen–Takeyama–Tasaka–Yamamoto (2024)](https://arxiv.org/abs/2208.11381v4) relate prime-index linear recurrent residues to Frobenius classes. The finite-algebraic behavior of recurrence residues is not new. The calculation here freezes *both* components of a composite index on bounded-gap split pairs, handles fixed rational matrix entries and polynomial reindexing, and uses the simultaneous integer constraints to rule out a composite point-count representation.
- [Thorner](https://arxiv.org/abs/1401.6677), Theorem 1.1, establishes bounded gaps in Chebotarev classes. The needed quantitative form is Maynard's Theorem 3.5 as cited above, whose constants are not asserted effective. For the exact Gauss congruence see [Cosgrave–Dilcher, §2, formula (2.1)](https://pu.edu.pk/images/journal/maths/PDF/Paper-1_50_4_2018.pdf). No new CM trace formula or prime-gap bound is claimed.
- Direct finite arithmetic controls used direct matrices and exact character sums: 1,458 rational-entry Jordan-block evaluations, 338 evaluations with quadratic eigenvalues, 238 directly counted CM traces, and 1,554 CRT pair identities. They supplement, but do not replace, the asymptotic proof.
- The value \(Z(n)\bmod n\) has \(O(\log n)\) bits; the obstruction concerns how one computes it, not output size. The theorem does not give a way to evaluate it from \(n\) in bit-polynomial time, and does not give a general factoring result or lower bound.
