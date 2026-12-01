# Rational squared amplitudes of complete exponential sums at square moduli

Research note with proof. For a fixed polynomial whose critical scheme is finite étale, the theorem characterizes rational squared amplitudes at every odd modulus outside a fixed finite set of primes. It distinguishes equal critical values from individually rational critical points.

## Statement

Let $F\in\mathbb Z[X_1,\dots,X_d]$, and suppose that its critical scheme $\mathcal C=\{\nabla F=0\}$ over $\mathbb Q$ is finite étale and nonempty. Write $D=\#\mathcal C(\overline{\mathbb Q})$, and let $L/\mathbb Q$ be a finite Galois extension containing all critical points. Use $e_m(t)=\exp(2\pi i t/m)$, and put
$$
A_F(N)=N^{-d}\sum_{\mathbf x\in(\mathbb Z/N^2\mathbb Z)^d}e_{N^2}(F(\mathbf x)).
$$
There is a finite exceptional set of primes, depending only on $F$, which includes $2$, the bad primes for the critical scheme, and the primes at which two distinct algebraic critical values collide upon reduction. For an integer $N>1$ with all prime divisors outside this set, let $\mathcal C_p$ be the fixed-point set on $\mathcal C(\overline{\mathbb Q})$ of a Frobenius at $p\mid N$. The conclusions below do not depend on the choice of conjugate Frobenius.

1. $A_F(N)=0$ if and only if $\mathcal C_p$ is empty for some $p\mid N$.
2. If $A_F(N)\ne0$, then $|A_F(N)|^2\in\mathbb Q$ if and only if $F$ takes a single value on $\mathcal C_p$ for every $p\mid N$. The value need not agree between different primes. In that case $|A_F(N)|=\prod_{p\mid N}|\mathcal C_p|$.
3. The squared amplitude is rational on **all** products of two distinct sufficiently large primes if and only if all the algebraic critical points have one common critical value. That common value is rational. The amplitude is one **fixed positive constant on all** such products if and only if, in addition, all the critical points are individually rational. In the latter case the amplitude is $D^2$.

If the condition in the second assertion of part 3 holds and $c\in\mathbb Q$ is the common value, there is the exact formula $A_F(N)=D^r e_{N^2}(c)$ whenever $N$ has $r$ distinct prime divisors and avoids the finite exceptional set, enlarged to include the denominator primes of $c$. Here $c$ in the phase is interpreted in $\mathbb Z/N^2\mathbb Z$. This is a compact expression in the complete input $N$ when $r$ is fixed, not a claim about the general complexity of evaluating $A_F(N)$.

## 1. A weighted cyclotomic lemma

Let $p$ be odd, $k\ge2$, and $S\subseteq\mathbb Z/p^k\mathbb Z$ project injectively to $\mathbb Z/p\mathbb Z$. For positive rational weights $w_s$ put $U=\sum_{s\in S}w_s\zeta_{p^k}^s$. If $S\ne\varnothing$, then $U\ne0$ and
$$
|U|^2\in\mathbb Q\quad\Longleftrightarrow\quad |S|=1.
\tag{1}
$$

To see this, choose representatives from $0$ through $p^k-1$. A rational polynomial of degree less than $p^k$ vanishing at $\zeta_{p^k}$ is divisible by $\Phi_{p^k}(T)=\sum_{j=0}^{p-1}T^{j p^{k-1}}$. Its coefficients are therefore constant on each block of exponents with the same residue modulo $p^{k-1}$: the quotient has degree strictly less than $p^{k-1}$. For $U$ each block contains at most one nonzero coefficient, so $U$ does not vanish.

For $B=|U|^2$, the coefficient at $a$ of the polynomial evaluating to $B$ is $\sum_{s-t=a}w_s w_t$, with differences taken modulo $p^k$. If $B$ is rational, subtract that rational number from the constant coefficient. In every block of nonzero residue modulo $p$, the coefficients must now be constant, so any occupied block is full. If $|S|>1$, pick a nonzero difference residue $b\bmod p$. For such a $b$, each $s$ has at most one partner $t$ with $s-t\equiv b\bmod p$, so there are at most $|S|\le p$ ordered pairs in the whole residue $b$. A full block therefore requires $|S|=p$ and all $p$ ordered pairs to occupy its $p$ distinct exponents exactly once. The sum of the $p$ differences then vanishes modulo $p^k$, since matching by $b$ permutes the elements of $S$. But the sum of the exponents in a full block based at a unit $a$ is
$$
\sum_{j=0}^{p-1}(a+j p^{k-1})\equiv p a\not\equiv 0\pmod{p^k}.
$$
Here $p$ is odd and $k\ge2$. This contradiction proves (1). Oddness cannot simply be dropped: $S=\{0,1\}$ in $\mathbb Z/4\mathbb Z$ gives $|1+i|^2=2$. Nor can the injection assumption be dropped: the set $7\{0,1,3\}$ in $\mathbb Z/49\mathbb Z$ has squared amplitude $2$ with unit weights, since the six ordered differences of $\{0,1,3\}$ are precisely the nonzero residues modulo $7$.

## 2. Stationary phase and the good-prime comparison

Write an input as $\mathbf a+N\mathbf b$ with $\mathbf a,\mathbf b\bmod N$. Taylor expansion modulo $N^2$ and elementary additive-character orthogonality give the exact identity
$$
A_F(N)=
\sum_{\substack{\mathbf a\bmod N\\\nabla F(\mathbf a)=0\bmod N}}
e_{N^2}(F(\mathbf a)).
\tag{2}
$$
The phase in (2) is independent of the lift of $\mathbf a$ to modulus $N^2$. By the Chinese remainder theorem the right side is the product, over $p^e\parallel N$, of local sums
$$
U_p=\sum_{\mathbf a\bmod p^e:\nabla F(\mathbf a)=0\bmod p^e}
e_{p^{2e}}(\lambda_p F(\mathbf a)),
\qquad
\lambda_p(N/p^e)^2=1\bmod p^{2e}.
\tag{3}
$$

Outside finitely many primes the critical scheme spreads out as finite étale of degree $D$. For example, invert common denominators of monic relations for the coordinate generators in its finite rational coordinate algebra. The resulting algebra is finite after localization; exclude the remaining finitely many primes needed for flatness and étaleness. Enlarge the exceptional set by ramification primes of $L$, denominator primes of the critical coordinates and values, and primes of possible collisions of distinct points or distinct values. To exclude a collision it suffices to exclude primes dividing the norm of one nonzero coordinate difference, or of the nonzero value difference, after clearing denominators.

Fix a prime of $L$ above a good $p$. Reduction now identifies the geometric critical points with their distinct reductions, compatibly with Frobenius, so the $\mathbb F_p$-points correspond to $\mathcal C_p$. Moreover, the fixed critical points lie in $\mathbb Z_p^d$ under the chosen embedding: the unramified local decomposition group is generated by Frobenius, and the coordinates are integral. These points give the unique lifts of the $\mathbb F_p$-points to every power of $p$, by étaleness (equivalently, the gradient system has invertible Jacobian at each such point). Thus equality of algebraic critical values gives equality of the corresponding phases in (3), and distinct values are already distinct modulo $p$. Since $\lambda_p$ is a unit, the distinct local phase exponents project injectively modulo $p$. If several critical points share a value they give a positive integer weight at its exponent.

The local sum is zero exactly for an empty critical fibre by (1), proving part 1. For a nonzero global sum, let $B_p=|U_p|^2$. If $\prod_{p\mid N}B_p$ is rational, each $B_p$ belongs both to $\mathbb Q(\zeta_{p^{2e}})$ and to the field generated by the others. These fields have intersection $\mathbb Q$: their conductors are coprime and the degree of the compositum is the product of their degrees, by multiplicativity of Euler's totient. Thus every $B_p$ is rational. Conversely, if each one is rational then so is their product. Applying (1) to (3) proves the rationality criterion and the amplitude formula in part 2.

## 3. The two uniform conclusions

If all critical values agree, part 2 gives rational squared amplitude at every good input, including the zero case by part 1. Conversely, choose two arbitrarily large primes split completely in $L$, which exist by Chebotarev. Each fixes all $D$ critical points, so if there were distinct critical values then part 2 would give an irrational squared amplitude at their product. The common value, when it exists, is fixed by the global Galois group, hence rational.

Suppose now that the amplitude is the same positive constant for every product of two distinct sufficiently large primes. Taking a pair of split primes shows that the constant has to be $D^2$, even without first assuming that it is rational. Comparing each large prime with a distinct split prime and using part 2 gives $|\mathcal C_p|=D$ at every large prime. Every Galois conjugacy class occurs at arbitrarily large primes by Chebotarev, so every critical point is fixed by the full group, hence individually rational. Conversely, if all points are rational and all their values agree, (2) is a sum of $D^r$ copies of the phase of their common value, which gives the asserted formula.

The positivity and all-input quantifier are both essential to the constant-amplitude assertion. Requiring constancy only among the nonzero amplitudes would not suffice. For instance, $F(X,Y)=Y(X^2-2)$ has two nonrational critical points of value $0$. At odd good primes its fixed-point counts are $0$ or $2$, so the nonzero amplitudes on products of two distinct good primes are all $4$.

## Sources and scope

- The local stationary-phase mechanism is classical. See T. Cochrane and Z. Zheng, [*Pure and mixed exponential sums*](https://doi.org/10.4064/aa-91-3-249-278). The square-modulus identity (2) is proved above directly by orthogonality.
- The cyclotomic kernel is classical as well; see T. Y. Lam and K. H. Leung, [*On vanishing sums of roots of unity*](https://arxiv.org/abs/math/9511209). In the full unweighted $p^2$ transversal, complete difference coverage would be a cyclic relative $(p,p,p,1)$ difference set, a known excluded case for odd $p$; see Theorem 2.3 of A. Blokhuis, D. Jungnickel, and B. Schmidt, [*Proof of the prime power conjecture for projective planes of order n with abelian collineation groups of order n²*](https://doi.org/10.1090/S0002-9939-01-06388-2). The elementary argument in §1 records the precise weighted partial-transversal obstruction used here and also handles higher prime-power order.
- For the distribution of Frobenius classes see N. Tschebotareff, [*Die Bestimmung der Dichtigkeit einer Menge von Primzahlen, welche zu einer gegebenen Substitutionsklasse gehören*](https://doi.org/10.1007/BF01206606).

The result is a structural classification for finite étale critical schemes, with good odd primes and no collisions of distinct critical values. It does not assert that general complete sums have compact expressions.
