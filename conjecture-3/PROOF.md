# The Laurent specialization and the finite-window quantifier

## 1. The exact statement being tested

Let n=pq for distinct primes p<q. In Agrawal–Saxena–Srivastava (MFCS 2016), printed p. 6:3, nondegenerate means that a polynomial has a nonzero term X^iY^j with i≠j. The supplied dependency f(p,q)=0 in §5 is integral, has γ nonzero terms of total degree at most d, and coefficient magnitudes n^(O(d)). The printed hypotheses do not require irreducibility, minimality or a nonzero restriction to XY=n. The paper gives the same definition and Conjecture 3 in both checked versions.

For a prime r on which the log is defined, p is a unit and q is primitive modulo r. Write e for the representative of log_(q,r) p in {0,…,r−2}, and M_r=(q^(r−1)−1)/(q−1). The expression in Conjecture 3 at printed p. 6:10 is the sum of c_i p^β_i q^(e α_i+(1−e)β_i) for terms c_i X^α_i Y^β_i of f, asserted to be nonzero modulo M_r with positive constant probability as r varies in a range up to R>10γ. It equals the Laurent evaluation
```
f(q^e, p q^(1−e)) = f(q^e, n/q^e).
```
This identity holds in Z[1/q]. Reduction into Z/M_r Z makes sense because M_r=1+q+⋯+q^(r−2) is coprime to q. Negative powers in individual terms therefore cause no ambiguity for the congruence.

## 2. An identity for every window

For every odd semiprime n with distinct p,q choose
```
f(X,Y) = (XY−n)(X−Y) = X²Y−XY²−nX+nY.
```
This is a primitive integral polynomial (two coefficients are ±1), with total degree 3, four terms, coefficient magnitudes at most n, and off-diagonal monomials. It satisfies f(p,q)=0. But f(q^e,p q^(1−e))=0 in Z[1/q] for every integer e, since the input variables have product n. The residue is consequently zero at every eligible r, regardless of how r is sampled or which discrete logs occur. This refutes the printed Conjecture 3 even restricted to prime windows with eligible r. For example, p=3,q=5 gives eligible r=7 where q is primitive and p is a unit.

The same example shows that the off-diagonal condition is not sufficient to conclude that X^d f(X,n/X) is a nonzero univariate polynomial, as suggested in the explanation on p. 6:3. More precisely the map Q[X,Y]→Q[X,X^(−1)] sending Y to n/X has kernel (XY−n): the quotient by that ideal already has X invertible with inverse Y/n, and the two induced maps are inverse. One can also group terms by α_i−β_i; a Laurent coefficient is the sum of c_i n^β_i over the group. Off-diagonal monomials can cancel within a group just as the diagonal ones can. This kernel description explains the identity but is not a new integer factoring result.

## 3. A separate obstruction after imposing a nonzero restriction

The formal repair f(X,n/X) not identically zero does not, by itself, fix the claimed probability in **every finite window specified only by γ**. Fix any integer R>40 and any two distinct odd primes p<q. Let
```
S = ∑_(r=2)^R (r−1),       M = ∏_(r=2)^R (1+q+⋯+q^(r−2)),
d = S+2,
F(X,Y)=XY−n + M X^(d−1)(X−p).
```
The products include all integers r≥2 up to R, more than the actual prime candidates and avoiding any issue of undefined logs. For this fixed R, p, q the polynomial F is fixed before the draw of r.

The four monomials XY, 1, X^d and X^(d−1) are distinct because d≥3, and all their coefficients are nonzero. The degree is d, γ=4 and R>10γ. It is primitive as an integer polynomial since the coefficient of XY is 1. As a polynomial in Y over Q[X], its leading coefficient is X and its other coefficient is M X^d−Mp X^(d−1)−n, which evaluates to −n at X=0. Their gcd in Q[X] is 1. Thus it is primitive over that coefficient ring, and over Q(X) it is a nonconstant linear polynomial in Y; Gauss's lemma proves irreducibility in Q[X,Y]. Its monomial XY is diagonal but its high-degree terms are off-diagonal, so it is nondegenerate by the stated definition. Also F(p,q)=0. For each r, M_r<q^(r−1), so M<q^S and Mp<q^(S+1)<n^d. The other coefficients obey the same strict bound. In particular this family meets |c_i|≤n^d, and the coefficient bit length is O(d log n).

Its Laurent restriction is exactly M X^(d−1)(X−p), which is not zero as a polynomial, and does not vanish at X=q^e for any e≥0: e=0 gives X=1 and e≥1 gives X≥q>p. Even so, every corresponding residue is zero modulo M_r since M_r divides M. Thus adding primitivity, irreducibility and the nonzero-Laurent condition simultaneously still permits a counterexample to the literal universal finite-window assertion. This is a modular, not an identically-zero, obstruction.

This second construction chooses a degree and coefficients tailored to the predetermined finite R. It does not deny a statement that, for a given fixed admissible f, allows an eventually larger cutoff depending on d, heights or f. Neither construction makes any inference about whether the paper's algorithms can succeed on any particular integer, nor does it address other conjectures.
