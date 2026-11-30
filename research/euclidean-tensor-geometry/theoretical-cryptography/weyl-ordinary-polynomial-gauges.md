# Exact polynomial-gauge obstruction on the truncated Weyl module

Let \(N\ge2\), \(R=\mathbb Z/N\mathbb Z\), \(V=R[X]/X^N\), \(M=X\cdot\), and \(D=d/dX\). A gauge here means an invertible \(R\)-linear change of basis of \(V\). The restricted gauges below have the form \(F(D)\) with \(F\in R[t]\) and ordinary powers (not divided powers). The distinction matters over a composite modulus.

1. For odd \(N\), \(M+D\) is always conjugate to \(M\) by a basis change commuting with \(D\). It is conjugate by a restricted gauge \(F(D)\) **if and only if \(N\) is squarefree**.
2. More generally, a finite sequence of integral cycle-indicator moments provides an exact criterion for \(M+g(D)\) to admit a restricted gauge. This is an algebraic classification, **not** an efficient test when the dimension is given in binary.
3. When a rational logarithmic derivative is already presented as such, an entire dense perturbation is removable by a compact gauge in genuinely polynomial bit time. No factorization or explicit expansion of the dense series is used.

## 1. Exact criterion for a polynomial in the ordinary derivative

Write \(g(t)=\sum_{k=0}^{N-1}b_k t^k\) (higher terms act as zero). Define \(a_0=1\) and
\[
 a_j=\sum_{k=0}^{j-1}b_k(j-1)_{\underline k}\,a_{j-1-k},\qquad 1\le j\le N.
\]
All values are taken modulo \(N\). These are the weighted permutation cycle indicators with weights \(b_0,b_1,\ldots\), by the same formal generating function as in the [sparse Appell note](./appell-weyl-spectral-content.md), but without its minus signs. In particular this recurrence is valid without dividing by any factorial.

Then an invertible \(F(D)\) satisfying \(F(D)MF(D)^{-1}=M+g(D)\) exists exactly if
\[
                     a_j\in (j!)R\qquad(1\le j\le N).
\]
The last condition is \(a_N=0\). The criterion is unchanged if terms of \(g\) acting as zero are represented differently.

**Proof.** Reduce \(F\) to degree \(<N\); \(F(D)\) is triangular with constant diagonal \(f_0\), so invertibility permits normalizing \(f_0=1\). The Weyl relation gives \([F(D),M]=F'(D)\) and makes the gauge equation \(F'(D)=g(D)F(D)\). For \(0\le k<N\), an operator \(cD^k\) vanishes exactly if \(k!c=0\): acting on \(X^k\) is necessary, and \(D^kX^i=k!\binom{i}{k}X^{i-k}\) proves sufficiency. Different \(k\) occupy different diagonals, so these tests apply separately. At the diagonal for \(D^{j-1}\) the gauge equation becomes
\[
 j!f_j = \sum_{k=0}^{j-1}b_k (j-1)_{\underline k}\,((j-1-k)!f_{j-1-k}),
 \qquad f_N=0.
\]
Induction forces \(j!f_j=a_j\); conversely choose any solutions to these scalar congruences and set \(f_N=0\). No inverse of \(j!\) was used.

## 2. Squarefree versus nonsquarefree moduli

For squarefree \(N\), restricted and unrestricted conjugacy to \(M\) coincide for **every** \(g\). Only one implication needs proof. Suppose \(M+g(D)\) is similar to \(M\). Over each \(\mathbb F_p\), \(p\mid N\), the filtration spanned by monomials of degrees at least \(ip\) is invariant, with identical size-\(p\) blocks. Thus the block characteristic polynomial has power \(N/p\) equal to \(y^N\), and must itself be \(y^p\) over the field. In the size-\(p\) cycle indicator, modulo \(p\) only the identity and \(p\)-cycles survive: the denominator in the cycle class size \(p!/\prod_j(j^{m_j}m_j!)\) is prime to \(p\) for every other cycle type. Wilson's theorem gives \(b_0-b_{p-1}\) for the positive moment \(a_p\), and \(b_{p-1}-b_0\) for the constant of the block characteristic polynomial. Therefore \(a_p=0\) in \(\mathbb F_p\). Solve \(f_j=a_j/j!\) for \(j<p\). The \(j=p\) gauge equation is exactly \(a_p=0\), and \(j>p\) imposes no equation on ordinary coefficients since \((j-1)!=0\bmod p\). The gauges combine coefficientwise by CRT.

For **any odd** \(N\), first put \(W=M+D\). Its cyclic vectors \(W^j1\) for \(0\le j<N\) are unit triangular. Their top relation is the monic Appell polynomial with coefficients \((-1)^m(N)_{\underline{2m}}/(2^m m!)\). For \(m>0\) these vanish modulo odd \(N\), because \(m!\mid (N-1)_{\underline{2m-1}}\). Thus \(W^N=0\), and the cyclic change of basis \(X^j\mapsto W^j1\) commutes with \(D\), as follows from \([D,W]=1\). This proves the asserted unrestricted conjugacy even when \(N\) has repeated prime factors.

If \(p^2\mid N\) with \(p\) odd, take \(j=2p<N\). For \(g=t\) the forced positive moment is \(a_{2p}=(2p)!/(2^p p!)\). It has \(p\)-valuation one, whereas \(j!\) has valuation two. The exact criterion rules out **every** ordinary polynomial gauge. Together with the squarefree result this proves the equivalence. Also, in the squarefree odd case any gauge normalized by \(f_0=1\) has at least \((p_{\max}+1)/2\) nonzero coefficients in its degree-\(<N\) ordinary representation: reduce at the greatest prime \(p_{\max}\mid N\), where \(f_{2m}=1/(2^m m!)\neq0\) for \(2m<p_{\max}\). This is a bound on an explicit coefficient list, **not** on arithmetic-circuit size.

## 3. A compact dense family for which the gauge is available

Suppose the input explicitly specifies sparse \(f,h\in R[t]\) with \(f(0)\) a unit, and requests the operator
\[
                 M+h(D)+f'(D)f(D)^{-1}.
\]
The rational expression can have \(\Theta(N)\) nonzero formal coefficients. Nonetheless
\[
     f(D)(M+h(D))f(D)^{-1}=M+h(D)+f'(D)f(D)^{-1}.
\]
This conclusion holds for arbitrary \(N\). In particular the characteristic polynomial is precisely that of \(M+h(D)\), with the bit-polynomial sparse Appell circuit from the linked note. One can also encode the gauge and its inverse without expanding: write \(f(D)=f(0)(I-U)\), where \(U\) is divisible by \(D\); \(U^N=0\). The inverse is \(f(0)^{-1}\sum_{j=0}^{N-1}U^j\), encoded by the doubling formula for geometric sums with \(O(\log N)\) operator-arithmetic gates. Ordinary binary powers encode the supplied sparse monomials. This is a statement about constructing a description, not materializing the \(N\)-dimensional matrix. By conjugating any noncommutative polynomial simultaneously, replacing \(M\) by \(M+f'(D)f(D)^{-1}\) and leaving \(D\) unchanged also preserves its characteristic polynomial.

The coefficient criterion does not recognize all such rational descriptions in polynomial bit time, and neither the classification nor the sparse-list obstruction gives an integer factorization algorithm. Characteristic-\(p\) Weyl shears and the associated differential identity are classical; see [Bavula](https://arxiv.org/abs/0708.1620). The point here is to distinguish change of basis, representability by ordinary polynomial powers, and compact supplied rational gauges on this specific finite module over \(\mathbb Z/N\).

**Finite checks.** Enumerating all normalized candidate polynomials directly in the diagonal gauge equations agreed with the recurrence criterion for 3,540 input polynomials in dimensions 2 through 6 (all polynomials through dimension 5, and 128 sampled at dimension 6). The same criterion for \(g=t\) agreed with trial squarefreeness in all 250 tested odd dimensions from 3 through 501. These checks are supplementary to the proof.
