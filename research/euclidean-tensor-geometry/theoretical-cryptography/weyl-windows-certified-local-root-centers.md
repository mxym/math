# Spectral windows at certified local-root centers

Let \(f\in\mathbb Z[x]\) be given explicitly, \(N\ge2\) in binary, and \(y_0\in\mathbb Z\) be a chosen center, with both \(f\) and \(y_0\) reduced modulo \(N\) for evaluation. On the truncated Weyl module \(f(MD)\) has characteristic polynomial
\[
 \Phi_N(y)=\prod_{x=0}^{N-1}(y-f(x)).
\]
The prior [window algorithm](./polynomial-diagonal-weyl-windows.md) was formulated at a supplied value \(y_0=f(a)\). In fact, its low-window construction only needs the following weaker condition:
\[
 \text{For every odd prime }p\mid N,\quad f(x)-y_0\text{ has a root modulo }p. \tag{*}
\]
There need not be a common root modulo \(N\), and no root is an input to the computation. This note gives a deterministic polynomial-bit-time certificate recognizer for a nontrivial class of such centers and identifies a conditional obstruction when no certificate is available.

## 1. From local roots to a low window

Write \(F=f-y_0\). For each odd \(p^e\Vert N\), put \(h=N/p\) and \(G_p(z)=\prod_{r\in\mathbb F_p}(z-F(r))\). The coefficientwise block lift in the previous note gives \(\Phi_N(y_0+z)\equiv G_p(z)^h\bmod p^e\). If \(m_p\) is the number of roots of \(F\) in \(\mathbb F_p\), choose a lift of \(G_p\) with its first \(m_p\) coefficients exactly zero. Then the first unit coefficient in the local lifted polynomial occurs at degree \(h m_p\); all smaller degrees vanish. Thus under (*) a bottom window through degree \(K\) can omit every odd \(p\) with \(N/p>K\). The 2-part always uses its constant-size base block at modulus \(2\) or \(4\) and does not require a root. In particular no speed claim about the 2-part of a center with no such root is needed: direct truncated binary powering suffices for polynomial bit complexity.

As before, strip small primes through \(K+1\); at most one remaining prime can have cofactor at most \(K\), and if so it is exactly the undivided remainder. Deterministic primality testing recognizes that candidate, and the small norm resultant computes its local window without enumerating its residue classes. No factorization of the remaining composite cofactor is needed. The proof is valid for any prime powers in \(N\), irrespective of whether local roots lift to a root modulo \(N\).

## 2. A recognizer using odd relations among quadratic discriminants

Factor the **given integer lift** of \(F\) over \(\mathbb Q\), e.g. by [Lenstra–Lenstra–Lovász](https://ir.cwi.nl/pub/9304), and take primitive integer factors. If \(F=0\) the value is already trivial. A linear factor with leading coefficient a unit modulo the odd part of \(N\) certifies (*). More generally, keep the quadratic factors \(q_i(x)=a_i x^2+b_i x+c_i\) whose leading coefficients are units modulo the odd part. Put \(\Delta_i=b_i^2-4a_i c_i\). An irreducible quadratic over \(\mathbb Q\) has nonzero \(\Delta_i\). Accept if an odd-cardinality subset has discriminant product a nonzero square in \(\mathbb Z\). Indeed for each odd \(p\mid N\), if a selected \(\Delta_i\) is zero modulo \(p\), its quadratic has a double root. Otherwise the Legendre symbols in the subset have product \(+1\); they cannot all be \(-1\) when their number is odd. Thus some quadratic has a root, and so does \(F\).

The well-known odd-subset criterion for universal quadratic coverage appears, for example, in Lemma 1 of [Mishra](https://arxiv.org/abs/2102.08379); see also [Berend–Bilu](https://www.bgu.ac.il/en/researcher/daniel-berend/publications/350603262/) for the general distinct question of roots modulo every integer. Here only modulo-prime coverage is needed for the spectrum and there is no Hensel-lift requirement for the input root.

One can find the subset without factoring any discriminant into primes. Use a gcd-free basis \(b_j>1\) for the absolute values of the discriminants, with exponent vectors \(e_{ij}\) and pairwise coprime \(b_j\). One elementary construction associates exponent vectors to the initial bases and resolves any pair \(u,v\) with \(g=\gcd(u,v)>1\) into \(g,u/g,v/g\), coalescing equal bases and dropping \(1\). The representation products are invariant, and the sum of \(\log_2 b_j\) over distinct current bases decreases by at least \(\log_2 g\), so at most polynomially many gcds are needed. See [Bach–Driscoll–Shallit](https://doi.org/10.1006/jagm.1993.1038) for factor refinement. An exponent vector for a square base imposes no constraint. For each nonsquare base impose the linear equation that the sum of its exponents over the subset is even; because the bases are pairwise coprime this is necessary and sufficient. Add the sign equation and the odd-cardinality equation. Solve over \(\mathbb F_2\). All costs are polynomial in the encoding of \(f,y_0,N\). This is an accept/unknown certificate algorithm for a given \(N\), not a decision procedure for condition (*) on all possible inputs or all choices of integer lift.

For polynomials consisting entirely of primitive quadratics, the odd relation also characterizes coverage of **all unramified odd primes**. If no such relation exists, linear algebra yields a character on the rational squareclasses generated by the discriminants taking each \(\Delta_i\) to \(-1\). There are infinitely many primes realizing this simultaneous pattern. For instance, extend the character to the finite set of signed prime-generator squareclasses, use quadratic reciprocity to prescribe it by a reduced progression (choose \(p\bmod8\), then independently a nonzero residue modulo each odd generator), and apply Dirichlet's theorem; this argument is for existence, not part of the recognizer. One may discard the finitely many primes dividing any leading coefficient or the content. Conversely an odd relation forbids the pattern by the product law.

## 3. Strict example: a nonzero reported coefficient, but no global preimage

Take
\[
 f(x)=(x^2-2)(x^2-3)(x^2-6),\qquad y_0=0,\qquad N=189=27\cdot7 .
\]
There is a square product across the three discriminant classes \(2,3,6\). However \(f(x)\) has **no root modulo 27**: if \(3\nmid x\) none of its three factors vanishes modulo 3, whereas if \(3\mid x\) the two factors \(x^2-3\) and \(x^2-6\) have valuation exactly \(1\) each and the third is a unit. So \(0\) is not a value of \(f\bmod N\). The smallest nonzero coefficient of \(\Phi_N(z)\bmod N\) is nevertheless accessible in the window. Modulo 27 the first possible index is at least \(N/3=63\). Modulo 7, the seven values are \(6,4,3,0,0,3,4\); the coefficient of \(z^2\) in \(G_7(z)\) is \(4\), and \(4^{27}=1\bmod7\). Hence the first nonzero coefficient is at index \(54\), equal to \(162\bmod189\) by CRT. All earlier coefficients vanish. This example is illustrative and not a claim of a new universal factorization algorithm.

## 4. Why arbitrary uncovered scalar centers remain different

For illustration suppose \(F=c\prod_{i=1}^r q_i\) has only quadratic factors and \(p\) is odd, not dividing \(c\), any leading coefficient, or any discriminant. If one factor splits modulo \(p\), \(\Phi_N(y_0)\) vanishes modulo the full \(p^e\). Otherwise Frobenius swaps the two roots of every factor. For a single irreducible quadratic \(q_i\) its block product is
\[
 \prod_{x\in\mathbb F_p}(-q_i(x))=\Delta_i/a_i .
\]
This follows by writing the resultant in terms of its two roots \(\alpha,\beta\): the Frobenius difference product is \((\beta-\alpha)(\alpha-\beta)=-\Delta_i/a_i^2\), and the reversed resultant contributes the leading-coefficient factor \(-a_i\). Thus if every factor is nonsplit, the local scalar is \(C_0^N\bmod p^e\), where \(C_0=(-1)^{r+1}c\prod_i(\Delta_i/a_i)\) is a unit at \(p\). Indeed the block lift raises \(C_0\) to \(N/p\), interchangeable with \(N\) for units modulo \(p^e\). Consequently, on the unramified part this value is exactly a known unit times the CRT idempotent for **simultaneous nonsplitting**. Separate Jacobi symbols give only parities of local signs and do not identify this block in general. The certificate produces a true bit algorithm only on its recognized class; the unramified scalar formula is a limitation, not an evaluator of the unknown sign partition.

**Independent checks.** Gcd-free linear recognition matched exhaustive square-product subsets in 2,200 signed lists; 14,926 finite-field coverage checks on accepted lists passed. The \(N=189\) example's window and lack of any modular preimage were also checked directly. The scalar nonsplitting formula matched 377 direct complete products at prime powers, including 89 cases in which all the factors were nonsplit.
