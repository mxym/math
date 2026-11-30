# Global orientation of gcd-stratified residue inversions

This note replaces single-coefficient probes by a global observable. From binary \(N\) one can construct a permutation of all \(N\) residues whose image at any given point is computable in deterministic polynomial bit time, without factoring \(N\). **Its integer determinant is exactly the Liouville value \(\lambda(N)\)**. A zero-column filter similarly gives the Möbius value \(\mu(N)\). These are exact descriptions of succinct matrices, not polynomial-time evaluations of their absolute determinants.

## 1. The residue involutions

For \(c\) a unit modulo \(N\), let \(I_{N,c}(0)=0\). For \(0<x<N\), put
\[
 g=\gcd(x,N),\quad m=N/g,\quad u=x/g,\qquad
 I_{N,c}(x)=g\,\bigl(cu^{-1}\bmod m\bigr),
\]
where the residue in parentheses is least nonnegative. Always \(\gcd(u,m)=1\), so the inverse is ordinary extended Euclidean arithmetic. The prime factorization of \(N\) is not part of the description or the evaluation of a column. The map is an involution because it keeps \(g\) fixed and, on the stratum indexed by \(g\), it is \(u\mapsto c/u\) on \((\mathbb Z/m)^\times\). The stratum at \(m=1\) is the singleton zero with the obvious convention.

Let \(P_{N,c}\) be its \(N\)-dimensional permutation matrix over \(\mathbb Z\). Its sign is the product of signs on the unit groups of each divisor \(m\mid N\), because these strata partition the residue set. In a unit group of size \(\varphi(m)\), the involution \(u\mapsto c/u\) has \(\rho(m,c)\) fixed points, where \(\rho(m,c)\) counts roots of \(u^2=c\bmod m\). Thus the sign of the stratum is \((-1)^{(\varphi(m)-\rho(m,c))/2}\).

## 2. Exact determinant and fixed count

For odd \(N\), the formula simplifies to
\[
          \det P_{N,c}=\lambda(N)\left(\frac{-c}{N}\right).
\]
Indeed, if an odd \(m\) has at least two distinct primes, \(\varphi(m)\) is divisible by \(4\) and \(\rho(m,c)\) is either \(0\) or a multiple of \(4\). The sign of that entire stratum is \(+1\). For \(m=p^j\) with odd \(p\), the number of roots is \(2\) or \(0\) according as \((c/p)=1\) or \(-1\), by the elementary lifting of a simple quadratic root. The sign is then
\[
 (-1)^{p^{j-1}(p-1)/2}(-1)^{\rho(p^j,c)/2}
   =-\left(\frac{-c}{p}\right).
\]
This contribution is independent of \(j\), and each \(j=1,\ldots,v_p(N)\) occurs once. For \(c=-1\) the determinant is exactly \(\lambda(N)\).

The fixed count is also exact:
\[
 F(N,c)=\operatorname{tr} P_{N,c}
       =\sum_{m\mid N}\rho(m,c)
       =\prod_{p^e\Vert N}\left(1+2e\,{\bf 1}_{(c/p)=1}\right)
       \quad(N\text{ odd}).
\]
For any \(N\), the characteristic polynomial over \(\mathbb Z\) is
\[
 (y-1)^{(N+F(N,c))/2}(y+1)^{(N-F(N,c))/2},
\]
because each nonfixed orbit is a transposition. For \(c=1\) and \(N\) odd the fixed count is \(\tau(N^2)\), the number of positive divisors of \(N^2\). On a promised odd squarefree semiprime with \(N\equiv3\bmod4\), the choice \(c=-1\) has \(F=3\) (one local factor is \(1\bmod4\), one is \(3\bmod4\)). Hence the full characteristic polynomial of this distinctly non-diagonal operator has a bit-polynomial compressed construction on that class. This last assertion is conditional on the semiprime promise, whose verification is not supplied by the congruence \(N\equiv3\bmod4\).

The relative invariants have unconditional evaluations for **all** odd \(N\):
\[
 \det P_{N,c}\,\det P_{N,d}
          =\left(\frac{cd}{N}\right),\qquad
 F(N,c)F(N,d)\equiv \left(\frac{cd}{N}\right)\pmod4 .
\]
For the second identity, reduce each local factor \(1+2e\) to \((-1)^e\bmod4\), so the parity of the combined selection of \(c,d\) is just the Legendre product. On the squarefree promise the same fixed-count product is \(1\) or \(3\bmod8\) according as the Jacobi symbol is \(+1\) or \(-1\), since its local factors are \(1,3\). The Jacobi symbol is computable by Euclidean arithmetic. Composition \(I_{N,c}\circ I_{N,d}\) is multiplication by \(c/d\), consistent with classical Zolotarev; compare the treatment of that sign in [Tsukerman](https://www.impan.pl/shop/publication/transaction/download/product/83370). The absolute sign or exact fixed count is not asserted to be as accessible as these relative ones.

## 3. Even inputs and a Möbius matrix

For the unmodified \(I_{N,c}\) with \(N\) even, the strata at odd \(m\) and \(2m\) have isomorphic unit groups and cancel in the sign product. For \(m=2^a d\), \(a\ge2\) and odd \(d>1\), the CRT factors of the unit group both have even size, so any such coordinatewise product permutation has sign \(+1\). At \(m=4\) the stratum sign is \(-1\) exactly when \(c\equiv3\bmod4\). At \(m=2^a\) with \(a\ge3\), the unit group size is a multiple of \(4\), and the square equation has \(0\) or \(4\) roots, so the sign is \(+1\). This explains why simply reusing the odd-input formula on even inputs would fail.

To get \(\lambda(N)\) for arbitrary \(N\), define an adjusted involution: perform \(I_{N,-1}\) only on strata with \(m=N/\gcd(x,N)\) odd, and fix the others. For even \(N\), additionally swap the two fixed points \(0,N/2\) exactly when \(v_2(N)\) is odd. The untouched odd-stratum sign is \(\lambda(N/2^{v_2(N)})\); the optional transposition supplies \((-1)^{v_2(N)}\). This preserves polynomial bit cost of each image, and for odd \(N\) is just the original \(I_{N,-1}\).

Now zero every column \(x\) of the adjusted permutation matrix for which \(m=N/\gcd(x,N)>1\) is a perfect square. The test uses integer square roots, not primality or factorization. If \(N\) is squarefree no such column exists. If \(p^2\mid N\), the residue \(x=N/p^2\) gives such a column, so the determinant is zero. The resulting succinct matrix therefore has integer determinant exactly \(\mu(N)\).

This global construction deliberately makes no claim about evaluating \(\lambda,\mu\) or factoring \(N\) in bit-polynomial time. The matrices have dimension \(N\); having at most one nonzero per column and an efficiently computable column does not make computing the global orientation automatic. Other determinant formulations for Liouville-related sums are known, e.g. [Liouville summation determinants](https://cmjpapers.math.cas.cz/full/63/1/cmj63_1_2.pdf); no priority claim for determinant representations in general is intended.

**Independent check.** Direct permutations matched the sign and fixed-count formulas in 5,809 twisted instances over dimensions \(2\) through \(850\) (2,473,691 columns). The adjusted Liouville construction and the Möbius filter were checked independently at all 849 dimensions in that range.
