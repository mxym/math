# Sharp degree threshold for full-rank column-pair identities over finite rings

Let \(R=\mathbb Z/N\mathbb Z\), \(N\ge2\), and \(k\ge2\). On the space \(R^{k\times 2}\), total degree of a polynomial function is the least total degree of a polynomial representing it. A nonzero formal polynomial need not define a nonzero function.

**Theorem.** Let \(p_*\) be the least prime divisor of \(N\). The least total degree of a polynomial function on \(R^{k\times2}\) that is nonzero somewhere but zero on every left-invertible matrix is exactly \(k(p_*-1)\). More precisely, the corresponding local threshold at each prime power \(p^e\) is \(k(p-1)\), independent of \(e\).

Thus below the threshold, restriction to the left-invertible set introduces no new universal polynomial identities. This is a statement about total degree and a specified test space. It assumes no access to the set of its identities as an oracle, and gives no integer factorization algorithm or lower bound for general computation.

## 1. A sharp finite-field lemma

For every finite field \(\mathbb F_Q\), the least degree of a nonzero polynomial function on \(\mathbb F_Q^{k\times2}\) supported on the rank-at-most-one locus is \(T=k(Q-1)\).

Identify both columns with elements \(a,b\) of \(K=\mathbb F_{Q^k}\) in a fixed \(\mathbb F_Q\)-basis. Put \(L=Q^k-1\), \(M=Q-1\), and \(B=L/M\). Write \(w(i)\) for the sum of the \(k\) base-\(Q\) digits of \(0\le i\le L\), and \([x]_u\) for the representative of \(x\) modulo \(u\) in \(\{0,\ldots,u-1\}\). In particular \(w(L)=T\). On the torus \((K^\times)^2\), the rank-at-most-one condition is \(a/b\in\mathbb F_Q^\times\).

Allowing \(K\) as the coefficient field during the proof does not change the degree of the original base-field representation. A \(K\)-basis of the polynomial functions of degree at most \(d\) in the \(2k\) base-field coordinates is
\[
\{\, a^i b^j:\ 0\le i,j\le L,\ w(i)+w(j)\le d\,\}.
\tag{1}
\]
For one inclusion, use that \(a^{Q^h}\) is \(\mathbb F_Q\)-linear in those coordinates, and similarly for \(b\). For the reverse inclusion, the trace-dual basis expresses each coordinate of \(a\) as \(\operatorname{Tr}_{K/\mathbb F_Q}(ca)\), a linear combination over \(K\) of the \(a^{Q^h}\). When expanding a product of these powers, replace \(Q\) copies of \(a^{Q^h}\) by \(a^{Q^{h+1}}\), using \(a^{Q^k}=a\) at the last position. Each step decreases the number of factors. The resulting multiplicities, all less than \(Q\), are the digits of an exponent in \([0,L]\) of weight no more than the original number of factors. Treat \(b\) in the same way. The indicated monomials are independent by separate univariate interpolation on \(K^2\).

Suppose now \(d<T\). No exponent \(L\) can occur in (1), so restriction of this filtered space to the torus is injective. The torus monomials \(a^i b^j\) with \(0\le i,j<L\) are a basis of functions on it, again by separate interpolation. If \(f\) is supported on the required locus, then \((a/b)^M f=f\) on the torus. Thus a nonzero coefficient must remain nonzero on its full orbit
\[
(i,j)\longmapsto(i+M,j-M)\pmod L.
\tag{2}
\]
We will show that every orbit contains a monomial of weight at least \(T\), contradicting (1) for any nonzero \(f\).

Multiplication by \(Q\) modulo \(L\) rotates the \(k\) base-\(Q\) digits of the representatives in \([0,L-1]\), so
\[
B\,w([x]_L)=\sum_{h=0}^{k-1}[Q^h x]_L.
\tag{3}
\]
The \(B\) values of \(i+tM\) modulo \(L\) are exactly the progression with residue \([i]_M\) and spacing \(M\) in that interval. Multiplication by \(Q^h\) preserves this progression as a set, since \(Q\equiv1\pmod M\) and \(Q\) is a unit modulo \(L\). The same holds for the second coordinate and the negative step. Thus, if \(s=[i]_M+[j]_M\), (3) gives the average orbit weight
\[
\frac{k}{B}\bigl(s+(B-1)M\bigr)=T+\frac{k}{B}(s-M).
\tag{4}
\]
Every orbit weight is congruent to \(s\) modulo \(M\), since a base-\(Q\) digit sum is congruent to its number modulo \(Q-1\). If \(s\ge M\), (4) already gives a weight at least \(T\). If \(s<M\) and every weight were less than \(T\), all weights would be at most \(T-(M-s)\). This is strictly less than the average (4), as \(B>k\). The argument includes \(Q=2\), when \(M=1\) and \(s=0\).

This proves the lower bound. The function indicating that the first column is zero is nonzero and supported on the rank-at-most-one locus. In the coordinates \(x_i\) of that column it is represented by \(\prod_{i=1}^k(1-x_i^{Q-1})\), of degree \(T\). This proves sharpness.

## 2. Arbitrary-support lifting at prime powers

For any nonempty \(S\subseteq\mathbb F_p^\nu\), let \(\delta_p(S)\) be the least degree of a nonzero function over \(\mathbb F_p\) supported on \(S\). For every \(e\ge1\), the least degree of a nonzero polynomial function over \(\mathbb Z/p^e\mathbb Z\) supported on the inverse image of \(S\) is still \(\delta_p(S)\).

For the lower bound, take an integral polynomial representative \(F\) of degree \(d\) giving a function of the stated support. The smallest \(p\)-adic valuation \(j\) of its values on residue representatives is finite and less than \(e\). Congruence invariance shows that all its integer values are divisible by \(p^j\). Thus \(G=p^{-j} F\) is an integer-valued rational polynomial of degree \(d\), and its values modulo \(p\) are nonzero somewhere but vanish at every representative whose low digits are outside \(S\).

The multivariate Newton expansion of \(G\) is an integer combination of the products \(\prod_i\binom{x_i}{a_i}\), with \(\sum_i a_i\le d\). These are a triangular rational basis by degree, and their coefficients are the iterated forward differences at zero, which are integers. For \(0\le x_i<p^e\), fix all digits but the lowest in each coordinate. Lucas' congruence replaces each binomial modulo \(p\) by the product of the binomials of its digits, including padded zeros if \(a_i\ge p^e\). The low-digit binomial is a polynomial over \(\mathbb F_p\) of degree \(a_i\bmod p\), since its denominator is prime to \(p\). On this slice the total degree is at most \(\sum_i(a_i\bmod p)\le d\). Choose the high digits from a point where \(G\) is nonzero modulo \(p\). The resulting nonzero low-digit function is supported on \(S\), proving \(d\ge\delta_p(S)\).

For the upper bound, lift an extremal polynomial over \(\mathbb F_p\) to an integral polynomial and multiply it by \(p^{e-1}\). Its nonzero values modulo \(p^e\) occur exactly over the original support. This completes the lifting proof.

## 3. Passage to \(\mathbb Z/N\mathbb Z\)

A \(k\times2\) matrix over \(\mathbb Z/p^e\mathbb Z\) is left-invertible exactly when its reduction modulo \(p\) has rank two. A unit \(2\times2\) minor gives a left inverse, and the converse follows by reduction. The Chinese remainder theorem identifies the left-invertible set over \(\mathbb Z/N\mathbb Z\) with the product of the corresponding local sets, because left inverses can be combined componentwise. Coefficients and values of polynomial functions reduce componentwise as well. Thus a global vanishing identity on the left-invertible set gives a local identity on each left-invertible set (complete the other components with any left-invertible matrices), and conversely. The sharp local thresholds from sections 1 and 2 are \(k(p-1)\). The global threshold is their minimum: componentwise polynomial functions combine via the Chinese remainder theorem, and the other components can be zero. This proves the finite-ring theorem.

## Prior work

The base-field degree filtration is the classical generalized Reed–Muller filtration ([Delsarte, Goethals and MacWilliams, 1970](https://doi.org/10.1016/S0019-9958(70)90214-7)); the basis and the needed torus restriction are proved above.

[Huajun Huang, *Linear rank-\(k\) nonincreasing and preserving maps*, arXiv:2611.31807v1](https://arxiv.org/abs/2611.31807v1), Lemmas 3.2–3.3, uses digit weights on a two-term linearized-matrix slice to prove a cutoff \(r(Q-2)+2\) for rank-\(r\) vanishing on rectangular matrices. For \(r=2\) this already gives the sharp \(2\times2\) threshold \(2(Q-1)\); the bound does not depend on the number of rows. The argument above instead uses the subfield-ratio condition directly on the whole two-column space, producing the sharp \(k(Q-1)\) cutoff for every number \(k\) of rows. No corresponding sharp general rank-\(r\) result is asserted.

The prime-power step uses the classical Newton basis and Lucas congruence; the latter follows by comparing coefficients in \((1+z)^{\sum_s x_s p^s}\equiv\prod_s(1+z^{p^s})^{x_s}\pmod p\). For comparison, [Shujun Li, *Null Polynomials modulo \(m\)*](https://arxiv.org/abs/math/0510217) studies polynomials vanishing on the entire residue grid; the lifting step here compares nonzero functions with a prescribed support.
