# Exact coincidence for the two coefficient supports in ASS equation (4)

## 1. Source statement and sampling

Let p < q be primes, n = pq, and let r be a positive integer. For a prime ℓ write

\[
 A_\ell=\mathbb F_\ell[X]/(X^r-1).
\]

For an element of A_ℓ, its support is the set of indices in {0,…,r−1} having nonzero coefficients in the canonical representative of degree < r. This is a support in the power basis, not the set of nonzero entries in an irreducible-factor CRT decomposition.

The two versions of Agrawal–Saxena–Srivastava (ASS) in UPSTREAM.md both give in §4.3, equation (4), the two polynomials
\[
 a(X^p)^q\bmod (X^r-1,p),\qquad
 a(X^q)^p\bmod (X^r-1,q).
\]
Use U and V for these two reductions, respectively. Their Conjecture 2 assumes r > |q|_p and predicts different support with high probability for a random a in the full ring (ℤ/nℤ)[X]/(X^r−1); the paper's additional display of n among the modulus generators is redundant over ℤ/nℤ. We take “random” here to be uniform on this finite ring. The notation |q|_p is the product of the base-p digits of q each increased by one. The question is about the full random polynomial, not a shift X+a by a random scalar.

The ring CRT gives a bijection to A_p × A_q, equivalently the usual coefficientwise CRT in the canonical degree-<r representatives. Therefore the projections a_p and a_q of a are independent uniform ring elements, not just equal-marginal or conditionally independent samples.

## 2. A full-ring permutation criterion

Assume gcd(pq,r)=1. For ℓ in {p,q}, let D_ℓ be the multiset of degrees of the monic irreducible factors of X^r−1 over F_ℓ. If
\[
 q\nmid p^d-1\quad(d\in D_p),\qquad
 p\nmid q^d-1\quad(d\in D_q),
\tag{1}
\]
then U and V are independent and uniform in A_p and A_q, respectively.

To prove this, first note that in characteristic ℓ the derivative of X^r−1 is rX^{r−1}; it is coprime to X^r−1 because r is nonzero in the field and X=0 is not a root. Consequently
\[
 A_\ell\simeq\prod_{d\in D_\ell}\mathbb F_{\ell^d},
\]
with one field for each irreducible factor, including repeated entries of the same degree. The map a_ℓ(X) ↦ a_ℓ(X^ℓ) is a bijection: it permutes the coefficient positions by i ↦ ℓi modulo r. It is also the ℓ-th power Frobenius map on this ring. Second, on every field of size ℓ^d, raising elements to the complementary prime (q for ℓ=p, p for ℓ=q) fixes zero and is a permutation on the nonzero elements, because the exponent is coprime to ℓ^d−1 by (1). This statement does not restrict the input to units; a zero coordinate in a factor stays zero. It follows that the entire complementary power map, and hence its composition with the substitution, is a permutation of A_ℓ. Applying these two separate permutations to the independent uniform projections proves the criterion.

Under (1) the U and V vectors in the power bases of A_p and A_q are independent and uniform over F_p^r and F_q^r. In particular all coordinate pairs are independent, with the pair at each position uniform over F_p × F_q. The two indicators of nonzero coefficients agree if both coefficients are zero or both are nonzero, with probability
\[
 \frac{1}{pq}+(1-1/p)(1-1/q)=1-\frac1p-\frac1q+\frac{2}{pq}.
\]
Thus
\[
 \Pr(\operatorname{supp}U=\operatorname{supp}V)=
 \left(1-\frac1p-\frac1q+\frac{2}{pq}\right)^r. \tag{2}
\]
The argument does not assume that the support mask itself is uniform; the full coefficient vector is the uniform object.

## 3. Verification along bounded prime gaps

Suppose q=p+h, with h ≥ 2, and p > h^r+1. For any 1 ≤ d ≤ r,
\[
 p^d-1\equiv(-h)^d-1\pmod q,\qquad q^d-1\equiv h^d-1\pmod p.
\]
Each right-hand integer is nonzero and has absolute value at most h^r+1 < p < q, so neither congruence can be zero. All degrees in D_p or D_q are between 1 and r; hence (1) holds whenever gcd(pq,r)=1.

Now fix any integer r > 1202. Maynard's theorem gives infinitely many consecutive prime pairs with h ≤ 600. Indeed, the integer gaps could not have liminf ≤ 600 if all but finitely many were ≥ 601. Discard the finite set for which p ≤ max(r,600^r+1). On the remaining pairs, p and q are odd, gcd(pq,r)=1, 2 ≤ h ≤ 600 < p, and p > h^r+1. In base p the digits of q are 1,h, so |q|_p=2(h+1)≤1202<r as required by Conjecture 2. Equation (2) holds for every such pair. Because h is bounded and r is fixed,
\[
 \Pr(\operatorname{supp}U\ne\operatorname{supp}V)
 =1-\left(1-\frac1p-\frac1q+\frac{2}{pq}\right)^r
 =\frac{2r}{p}+O_r(p^{-2})\longrightarrow 0 ,
\]
with the gap bound 600 fixed in the constant. In particular one may choose a fixed prime r > 1202, even if primality of r is requested in addition to the written guard. No prescribed even gap is needed. If a single fixed h is desired, pigeonholing among the finitely many possible gap values gives a subsequence; it does not identify that h.

This contradicts the high-probability difference required by Conjecture 2 as printed. It does not assert failure of the paper's complete algorithms, or settle a version using specially chosen or sparse a.
