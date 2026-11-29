# An infinite joint failure family for the banded spectral screens

We use the existing [banded determinant](./well-conditioned-integer-determinant-presentation.md) and its [two arithmetic screens](./banded-determinant-arithmetic-spectral-screens.md), without changing the matrix or the screens.

**Theorem.** Put $N_n=(4^n+11)/3$. For every even $n\ge4$, the only nonunit absolute constant term of an irreducible rational factor of the characteristic polynomial is $N_n$ itself. If $n\not\equiv2\pmod3$, the derivative screen is exactly $\gcd(N_n,11n+32)$. For every fixed cutoff $A$, there are infinitely many such $N_n$ with at least two distinct prime divisors, all larger than $A$, for which the derivative gcd is $1$. In particular, a fixed small-prime presieve does not give the two screens full coverage.

## 1. Reduction to a path polynomial

The digits of $N_n-1$ are $(4,1,\ldots,1)$, with $n$ levels. Write $C_n(Y)$ for the characteristic polynomial of the real zero-diagonal path matrix with first edge weight $2$ and all other edge weights $1$. The first four coordinates of $M-I$ have block $vv^{\mathsf T}$ with $v=(1,-1,-1,-1)^{\mathsf T}$, and their sole link to a later coordinate is the column $-2v$ at the next level. Thus the three orthogonal directions to $v$ have eigenvalue $1$ in $M$. On the remaining block, use $v/2$ as the first basis vector. Its diagonal entries are $5$, its first off-diagonal entry is $-4$, and its later off-diagonal entries are $-2$. Alternating basis signs converts this block to $5I+2J_n$, where $J_n$ is the path matrix defining $C_n$. Hence
$$
\chi_{N_n}(X)=(X-1)^3,2^n C_n((X-5)/2).
$$
The affine change of variable does not affect rational irreducibility.

Let $A_0(Y)=1$, $A_1(Y)=Y$ and $A_j(Y)=YA_{j-1}(Y)-A_{j-2}(Y)$ be the standard unit-edge path polynomials. Expansion at the first row gives $C_n=A_n-3A_{n-2}$. The substitution $Y=z+z^{-1}$ then gives
$$
z^n C_n(z+z^{-1})
=\frac{z^{2n+2}-3z^{2n}+3z^2-1}{z^2-1}
=R_n(z^2),
\qquad R_n(s)=s^n+1-2\sum_{j=1}^{n-1}s^j.
\tag{1}
$$
For example, this follows by applying the recursion to $z^j A_j(z+z^{-1})=\sum_{h=0}^j z^{2h}$.

## 2. Irreducibility at every even length at least four

Delete the first vertex of $J_n$. The remaining unit-edge path has spectrum in $(-2,2)$: its eigenvalues are $2\cos(j\pi/n)$ for $1\le j<n$, as seen from the sine eigenvectors. By interlacing, at most one root of $C_n$ is above $2$ and at most one below $-2$. There is one above $2$ since $C_n(2)=4-2n<0$ and $C_n$ is monic. Negating alternating coordinates negates the matrix, so there is one below $-2$ as well. Neither endpoint is a root. Under (1), the two outside roots are opposite and map to the same reciprocal pair of positive real $s=z^2$, exactly one above $1$ and one below $1$. All other $s$ roots have modulus $1$.

If a root of $R_n$ were a root of unity $s$, it would satisfy $s^{n+1}-1=3(s^n-s)$. Every complex conjugate of the algebraic integer $s^n-s$ would have modulus at most $2/3$. Its norm forces it to be zero. Consequently $s^{n+1}=1$ and $s^{n-1}=1$. For even $n$ this gives $s=1$, which is impossible because $R_n(1)=4-2n$. Therefore $R_n$ has no root of unity. In a monic integral factorization of $R_n$, the factor containing the root of modulus above $1$ must contain the root below $1$ as well, since every factor has constant term of modulus $1$. Any remaining factor would have all roots on the unit circle and hence be cyclotomic by Kronecker's theorem. Thus $R_n$ is irreducible.

Irreducibility of $R_n$ alone does not suffice for (1). For any root $z$ of $R_n(z^2)$, $[\mathbb Q(z):\mathbb Q]$ is $n$ or $2n$, because $z^2$ has degree $n$. A nontrivial factorization would therefore have two monic degree-$n$ factors and be $E(z)E(-z)$: if a degree-$n$ factor and its reflection were equal, it would be even and give a factor of degree $n/2$ for $R_n$. Modulo $2$, the asserted factorization gives $\overline E(z)^2=(z^n+1)^2$, so $E(z)=z^n+1+2H(z)$ with integral $H$. Since $n$ is even and $H(z)+H(-z)$ has even coefficients,
$$
E(z)E(-z)\equiv(z^n+1)^2\pmod4 .
$$
This is false at the coefficient of $z^2$, which is $-2$ in $R_n(z^2)$ and $0$ in $(z^n+1)^2$ for $n\ge4$. Thus $R_n(z^2)$ is irreducible. Any rational factorization of $C_n$ would lift to one of $z^n C_n(z+z^{-1})$ by multiplying each Laurent factor by $z$ raised to its degree. Hence $C_n$ is irreducible. The three factors $X-1$ have unit constant terms, so the single remaining block has absolute constant term $N_n$.

## 3. The derivative and avoidance of any fixed small-prime cutoff

In the reverse-scan formula for the derivative, $U_0=N_n-1$, and for $1\le i<n$ we have $U_i=(4^n-4^i)/(3\cdot2^i)$. The only duplicate contribution is $3$. Summing the two geometric series after squaring gives
$$
9K(N_n)=12N_n^2-(6n+37)N_n+22n+64.
\tag{2}
$$
Indeed, with $D=4^n$, the peripheral sum is
$\sum_{i=1}^{n-1}(D^2 4^{-i}-2D+4^i)=(D^2-3D-4)/3-2D(n-1)$, and $D=3N_n-11$. Since $N_n$ is odd and $3\mid N_n$ exactly when $n\equiv2\pmod3$, (2) proves the derivative claim.

For the infinitude, assume $A\ge3$. Choose $L$ a multiple of $6$ and of $p-1$ for all primes $5\le p\le A$. If $n$ is a multiple of $L$, $N_n$ has no prime divisor at most $A$: it is odd, not divisible by $3$, and $4^n+11\equiv12\pmod p$ at every indicated $p$.

We use the following elementary observation in two progressions. If $11n+32=d\ell$ with $d$ fixed and $\ell>3$ prime, the simultaneous condition $\ell\mid N_n$ implies
$$
(-11)^{11}\equiv 4^{11n}\equiv 4^{d-32}\pmod\ell.
\tag{3}
$$
The first congruence comes from $4^n\equiv-11$ and the second from Fermat's theorem, permitting negative exponents of $4$ since $\ell$ is odd. Clearing the denominator in (3) gives a fixed nonzero integer divisible by $\ell$. Thus only finitely many such primes $\ell$ are excluded at each fixed $d$.

First take $n=Lt$ and $d=\gcd(11L,32)$, a power of two. The progression $(11Lt+32)/d$ is primitive, so [Dirichlet's theorem](https://arxiv.org/abs/0808.1408) gives arbitrarily large primes $\ell$ of that form. Choose one not excluded by (3), with resulting $n_0\ge4$. Then $\gcd(N_{n_0},11n_0+32)=1$. Select any prime divisor $q$ of $N_{n_0}$ and let $e=v_q(N_{n_0})$. This selection is existential, not an algorithm to extract a divisor without auxiliary information.

Now take $n=n_0+Mt$, where $M$ is a common multiple of $L$ and the orders of $4$ modulo $q^{e+1}$ and modulo $\ell$. These orders exist because both moduli are odd. Along this progression $q$ divides $N_n$ to exactly power $e$, and $\ell$ never divides $N_n$. Put $g=\gcd(11n_0+32,11M)$. All prime factors of $g$ are $2$ or $\ell$. The progression $(11n_0+32+11Mt)/g$ is again primitive and contains infinitely many primes. Applying (3) now with fixed $d=g$ gives infinitely many $t>0$ for which its prime value does not divide $N_n$. Thus $\gcd(N_n,11n+32)=1$. Since $N_n>N_{n_0}\ge q^e$ and $v_q(N_n)=e$, the integer $N_n$ has another prime divisor. This completes the claimed avoidance and infinitude.

## Scope and cross-checks

- This is a joint failure theorem for two fixed sufficient tests, not a lower bound for arbitrary algorithms. It makes no balance or squarefreeness claim for the infinite family, and the Dirichlet argument gives existence, not a polynomial-time family generator.
- An elementary numerical check in the family is $n=16$, where $N_n=23\cdot53\cdot1174451$, the nonunit characteristic constant block is $N_n$, and $\gcd(N_n,11n+32)=1$.
- Exact checks recomputed the full matrix characteristic polynomial and derivative gcd for $2\le n\le25$, identities (1) and (2) for $2\le n\le64$, and rational irreducibility of $C_n$ for each even $4\le n\le64$. These checks are not used for the unbounded proof.
- The location of the roots of $R_n$ also follows from [Akiyama and Kwon, Theorem 2.1 and Lemma 2.2](https://math.tsukuba.ac.jp/~akiyama/papers/pisot-salem_revised3.pdf), taking constant coefficient parameter $b=2$ in their flat interior. [Borwein and Hare, Theorem 5.3](https://www.cecm.sfu.ca/CAG/papers/P156.pdf) treats the related $x-2$ Salem construction. Neither root-location argument by itself settles irreducibility after $s=z^2$. The application here is to the specified determinant and its two arithmetic screens, not a priority claim about Salem polynomials.
