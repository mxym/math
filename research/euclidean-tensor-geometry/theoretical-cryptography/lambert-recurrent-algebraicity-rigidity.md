# Algebraicity rigidity for Lambert transforms of rational series

Let \(K\) be a field and let \(\gamma=(\gamma_n)_{n\ge1}\) be a sequence in \(K\). Define the ordinary series and its Lambert transform by
\[
G_\gamma(X)=\sum_{n\ge1}\gamma_nX^n,\qquad
L_\gamma(X)=\sum_{n\ge1}\gamma_n\frac{X^n}{1-X^n}
            =\sum_{n\ge1}\left(\sum_{d\mid n}\gamma_d\right)X^n .
\]
All sums are formal. No value at a nonzero point is in question.

**Theorem.** If \(G_\gamma\) is rational over \(K\), then \(L_\gamma\) is algebraic over \(K(X)\) if and only if \(\gamma\) is finitely supported. In that case \(L_\gamma\) is rational. More explicitly, over a finite field, the divisor-sum sequence of any eventually periodic sequence with a nonzero periodic tail is not automatic in *any* integer base \(k\ge2\).

The theorem strengthens the rational-output conclusion in Igor Rivin's [Linear recurrences and rational Lambert series, Theorem 1.1 and Corollary 1.2](https://arxiv.org/abs/2604.25151). Earlier nonautomaticity results already cover individual arithmetic functions such as the divisor-count function and power sums of divisors; see [Coons, (Non)Automaticity of number theoretic functions, Theorem 1.2](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.718.pdf), summarizing work of Allouche and Yazdani. The argument below handles arbitrary rational input, without assuming that the weights or their divisor sums are multiplicative. It makes no literature-priority claim.

## 1. Finite-field proof

Let \(F\) be a finite field of characteristic \(\ell\). A finite perturbation of the input \(\gamma\) changes its divisor-sum sequence by a periodic sequence: a change \(c\) at an index \(d\) contributes \(c\,\mathbf 1_{d\mid n}\). Thus it suffices to take \(\gamma\) periodic of period \(T\ge1\), not identically zero. Write \(B(n)=\sum_{d\mid n}\gamma_d\) and suppose it is \(k\)-automatic. Values at the single index \(n=0\) may be set arbitrarily.

We use three closure properties of automatic sequences: linear combinations over a finite coefficient field, masking by periodic sequences, and dilation \(B(n)\mapsto B(rn)\) for a fixed positive integer \(r\). The first two follow by taking products of automata. For the third, the finite \(k\)-kernel criterion suffices: writing \(rc=k^e s+b\) with \(0\le b<k^e\) and \(0\le c<k^e\), the section \(B(r(k^e n+c))\) is \(B(k^e(rn+s)+b)\). Here \(0\le s<r\), so the new kernel has finitely many elements.

**Recovering unit-group translates.** Choose \(h\ge1\) so that \(\gamma_h\ne0\). Let \(U=(\mathbb Z/T\mathbb Z)^\times\) and choose a positive representative \(t_u\) for each \(u\in U\), taking \(t_1=1\). At \(T=1\) this is the trivial group. Put \(r_u=h t_u\) and choose a fixed positive integer \(R\) divisible by \(T\) and every \(r_u\). For \(\gcd(n,R)=1\), Möbius inversion in the fixed index \(r_u\) gives
\[
 \sum_{s\mid r_u}\mu(s)\,B((r_u/s)n)
       =\sum_{e\mid n}\gamma_{r_u e}.                   \tag{1}
\]
Indeed, \(\gcd(r_u,n)=1\) makes each divisor of \((r_u/s)n\) a unique product of a divisor of \(r_u/s\) and a divisor of \(n\). On grouping by the former divisor \(a\mid r_u\), its multiplier is \(\sum_{s\mid r_u/a}\mu(s)\), which is 1 only for \(a=r_u\). Formula (1) and the closure properties show that the sequence on its right, extended by zero to \(\gcd(n,R)>1\), is automatic for every \(u\).

Define \(g:U\to F\) by \(g(v)=\gamma_{h v}\), where a congruence class may be represented by any positive integer. It is well defined by periodicity, and \(g(1)\ne 0\). The sequences just obtained are the divisor convolutions of the translates \(v\mapsto g(uv)\), masked to \(\gcd(n,R)=1\).

**A multiplicative component without dividing by \(|U|\).** In the span of these translates over an algebraic closure of \(F\), translations are commuting invertible linear operators preserving a nonzero finite-dimensional space. They have a common eigenvector \(w\ne0\): take an eigenspace for one generator and successively restrict the others to it. This argument needs no semisimplicity and allows \(\ell\mid |U|\). The eigenvalues give a homomorphism \(\chi:U\to\overline F^\times\). In fact \(w(uv)=\chi(u)w(v)\) implies \(w(v)=w(1)\chi(v)\); \(w(1)\ne0\) or \(w\) would vanish. The eigenvector and the finitely many linear-combination coefficients lie in a finite extension \(F'/F\). By (1), after dividing out \(w(1)\), the sequence
\[
 A(n)=
 \begin{cases}
   \displaystyle\sum_{d\mid n}\chi(d\bmod T),&\gcd(n,R)=1,\\
   0,&\gcd(n,R)>1
 \end{cases}                                               \tag{2}
\]
is automatic with values in \(F'\). It is multiplicative in \(F'\) because \(\chi\) is a group character on residue classes and the coprimality mask is multiplicative.

Identify the finite cyclic group \(F'^\times\) with the corresponding complex roots of unity and map 0 to 0. This is a multiplicative map, not an additive one; it is applied *after* formation of the divisor sum (2). The resulting complex sequence is both multiplicative and automatic. Apply [Konieczny, On multiplicative automatic sequences, Theorem A](https://arxiv.org/pdf/1905.11981v3), which says that such a sequence, away from a finite set of primes, must agree either with a Dirichlet character or with zero. This form is also Theorem 5 of [Konieczny–Lemańczyk–Müllner, Multiplicative automatic sequences](https://doi.org/10.1007/s00209-021-02834-3).

Take a prime \(q\equiv1\pmod T\) outside the finite exceptional set and not dividing \(R\) or the modulus of the putative Dirichlet character. Such primes exist by Dirichlet's theorem; when \(T=1\), take any suitably large prime. Then
\[
 A(q^e)=(e+1)\cdot 1_{F'}.
\]
It vanishes at \(e=\ell-1\) and is nonzero at \(e=\ell\), so it cannot agree with either of the two possibilities at both indices. This is the contradiction. By Christol's theorem, \(L_\gamma\) is therefore transcendental over \(F(X)\). A coefficient sequence of a rational series over a finite field is eventually periodic, since the finite vectors of consecutive values in its linear recurrence evolve deterministically. This proves the theorem over finite fields.

## 2. Reduction from an arbitrary field

If \(\gamma\) is finitely supported, the displayed finite sum of \(X^d/(1-X^d)\) is rational. Conversely suppose \(\gamma\) is not finitely supported and \(G_\gamma\) is rational. Write its eventual recurrence as
\[
 \gamma_{n+r}=c_1\gamma_{n+r-1}+\cdots+c_r\gamma_n
       \quad(n\ge n_0),\qquad c_r\ne0,\ r\ge1 .
\]
For example, take the recurrence from a denominator whose constant term is 1 and whose degree is \(r\); a polynomial denominator of degree zero would give finite support. The initial state \((\gamma_{n_0},\ldots,\gamma_{n_0+r-1})\) is not the zero vector, since otherwise the whole tail would vanish.

Suppose a nonzero polynomial \(P(X,Y)\in K[X,Y]\) satisfies \(P(X,L_\gamma(X))=0\). Take the subring of \(K\) generated over the image of \(\mathbb Z\) by the coefficients of \(P\), the recurrence data and enough initial coefficients to determine all \(\gamma_n\). Localize it by inverting \(c_r\), one nonzero initial-state coordinate, and one nonzero coefficient of \(P\). This is a nonzero finitely generated integral domain over \(\mathbb Z\). As in [Rivin, Lemma 4.1](https://arxiv.org/pdf/2604.25151), its quotient by a maximal ideal is a finite field. For completeness, a field finitely generated as a ring over \(\mathbb Z\) cannot have characteristic zero: Zariski's lemma would make it a finite extension of \(\mathbb Q\), and its finitely many ring generators would all be integral over one ring \(\mathbb Z[1/D]\). It could then not contain the rational number \(1/q\) for a prime \(q\nmid D\), a contradiction. In positive characteristic, Zariski's lemma over the prime field gives a finite extension.

The reduced recurrence has invertible companion matrix and a nonzero state at \(n_0\). Its tail remains periodic and is not zero, since an invertible recurrence cannot reach the zero state. The reduced polynomial \(P\) is nonzero. Coefficientwise reduction commutes with the Lambert transform and with the polynomial relation because each coefficient uses only finite sums and products. This gives an algebraic Lambert series over the residue field with a nonzero periodic input tail, contradicting §1.

## 3. Boundaries and the coefficient-computation question

Rationality of the **input** cannot be replaced by mere algebraicity. Over \(\mathbb F_\ell\) take \(\gamma_n=\mathbf 1_{n=\ell^j,\ j\ge0}\). The input satisfies \(G_\gamma^\ell-G_\gamma=-X\), and the output satisfies \(L_\gamma^\ell-L_\gamma=-X/(1-X)\), although the input has infinite support. The latter identity comes from \(L_\gamma(X)=X/(1-X)+L_\gamma(X^\ell)\). The input in this example is not rational, because its nonzero coefficients occur at unbounded gaps and it has infinitely many of them.

The computational premise for considering this encoding is real. Given explicit polynomials \(P,Q\) in a fixed number of variables over \(\mathbb F_\ell\), with \(Q(0)\ne0\), a section of \(P/Q\) at a base-\(\ell\) digit vector \(\mathbf e\) is
\[
 \Lambda_{\mathbf e}(P/Q)
 =\Lambda_{\mathbf e}(P Q^{\ell-1})/Q .
\]
Here \(\Lambda_{\mathbf e}\) takes a monomial of exponent vector \(\ell\mathbf j+\mathbf e\) to the monomial of exponent vector \(\mathbf j\) and kills the rest. The identity uses \(Q^\ell=Q(\mathbf X^\ell)\) and the section rule for multiplication by a series in \(\mathbf X^\ell\). The component degrees of the new numerator are at most the corresponding maxima for \(P,Q\); the temporary products have component degrees at most \(\ell\) times those bounds. This gives deterministic bit cost polynomial in the numerical value \(\ell\), the explicit coefficients and degrees, and the bit lengths of the desired exponents, for a fixed number of variables. It is the standard Cartier coefficient method; see [Bostan–Caruso–Christol–Dumas](https://antsmath.org/ANTSXIII/paper-bostan.html) and [Rowland–Yassawi](https://arxiv.org/abs/1310.8635) for the broader theory. In particular a fixed rational diagonal over \(\mathbb F_\ell\) produces an automatic sequence, with coefficients queried directly by their binary indices.

Our result rules out that fixed universal rational-diagonal shortcut for the Lambert series of nonzero periodic weights. It gives no lower bound on representations adapted to the entire input integer, a family of growing dimensions or degrees, or algorithms outside this formal-series model. It does not construct a factor witness. In the finite-support case an explicitly given list of binary indices \(d\) allows coefficient evaluation by exact divisibility tests, polynomial in the total list bit length and the query bit length. The theorem gives no way to choose a small useful support from a general integer alone.

Proof self-checks included 9,861 exact instances of the fixed-index Möbius transform and 6,110 periodic prime-multiplication checks over small fields. The proof does not depend on those tests.
