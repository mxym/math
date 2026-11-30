# Displacement ideals and periods of modular triangular polynomial maps

Let $R=\mathbb Z/N\mathbb Z$, with $N\ge2$, and let the coordinates of a supplied polynomial map have the form
$$
F_i(X)=X_i+f_i(X_1,\ldots,X_{i-1}),\qquad 1\le i\le d.
$$
Here $f_1$ is constant, and all $f_i$ have total degree at most a numerical bound $D\ge1$. Define $w_1=1$, $w_i=1+D w_{i-1}$ for $i\ge2$, and $B=w_d$. Recursive inversion in coordinate order makes $F$ a permutation for every $N$. The order of $F$ below means its order as a permutation of $R^d$; an individual period is the length of the orbit of a specified point.

**Theorem.** If the least prime divisor $P$ of $N$ satisfies $P>B$, then for every integer $t\ge0$ there is an exact equality of polynomial ideals in $R[X]$:
$$
((F^t)_1(X)-X_1,\ldots,(F^t)_d(X)-X_d)
=t\,(f_1(X),\ldots,f_d(X)).
$$
Here the superscript denotes composition. In particular, without knowing any prime divisor of $N$,
$$
\operatorname{per}_F(x)=\frac{N}{\gcd(N,f_1(x),\ldots,f_d(x))},
\qquad
\operatorname{ord}(F)=\frac{N}{\gcd(N,\text{all coefficients of all }f_i)}.
$$
Gcds are on any integral representatives. The ideal identity in fact holds for any polynomial map over a commutative ring with $B!$ invertible and $\Delta^{B+1}X_i=0$ for every coordinate, where $\Delta(h)=h\circ F-h$.

For arbitrary $N$, with no roughness hypothesis, both period and order are computable in polynomial bit complexity for fixed $d$ and $D$ treated as a numerical size parameter. Only the primes at most $B$ need to be enumerated in this extension; the remaining part of $N$ uses the preceding gcd formula. No full prime decomposition is assumed.

## 1. The general displacement identity

Write $F^*$ for the pullback on polynomials and $I_t=(F_1^t(X)-X_1,\ldots,F_d^t(X)-X_d)$. The difference $h(F^t(X))-h(X)$ lies in $I_t$ for any polynomial $h$: telescope one substituted coordinate at a time.

On the $\Delta$-stable module spanned by $X_i,\Delta X_i,\ldots,\Delta^B X_i$, the binomial identity gives
$$
(F^*)^t-I=t\,\Delta H_t(\Delta),\qquad
H_t(Z)=\sum_{j=1}^B
\frac{(t-1)\cdots(t-j+1)}{j!}\,Z^{j-1}.
$$
For $j=1$ the product is empty. For $t=0$ the operator identity also holds. This calculation divides by units $j!$ only, never by $t$. The constant term of $H_t$ is one, so $H_t(\Delta)$ is invertible on this module by the finite geometric series in the nilpotent operator $H_t(\Delta)-I$.

For the first inclusion, each $\Delta^j X_i$ with $j\ge1$ is itself a difference of a polynomial after applying $F$. It therefore belongs to $I_1$. The displayed formula gives $I_t\subseteq t I_1$. Conversely,
$$
t\,\Delta X_i=\big((F^*)^t-I\big)\,H_t(\Delta)^{-1}X_i,
$$
which belongs to $I_t$ by the same telescoping property. This proves $I_t=t I_1$ as polynomial ideals, not just after evaluating at a point.

For the triangular map, give $X_i$ weight $w_i$. Every $f_i$ then has weighted degree at most $w_i-1$. In a monomial of $h(F(X))-h(X)$ at least one coordinate has been replaced by its strictly smaller-weight displacement. Thus $\Delta$ lowers weighted degree by at least one, giving $\Delta^{w_i+1}X_i=0$. The roughness condition makes all the required factorials units.

## 2. Exact point period and permutation order in the rough case

After evaluating the ideal identity at $x$, the return condition is $t f_i(x)=0$ in $R$ for every $i$. Its least positive solution is precisely the displayed gcd period. For the permutation order, the corresponding condition must hold at every $x$. Each $t f_i$ is a polynomial of degree at most $D$ in the preceding variables. When there are preceding variables, $D<B<P$, so the evaluation Vandermonde matrices on the grid $0,\ldots,D$ have unit determinant. Iterated interpolation shows that vanishing on all points forces all coefficients of $t f_i$ to vanish. The constant-coordinate case is immediate. This gives the coefficient gcd formula. Both formulas use the explicit coefficients or their values, not a list of the primes of $N$.

The restriction on $P$ is substantive. For an odd prime $p$, the map $(x,y)\mapsto(x+1,y+x^{p-1})$ on $\mathbb F_p^2$ has $B=p$, and its $p$-th iterate is $(x,y-1)$, since $\sum_{a\in\mathbb F_p}a^{p-1}=-1$. Its order is $p^2$, not $p$. If the same polynomial is used modulo $pq$ with $q>p$ prime, its order is $p^2q$ by CRT, again larger than the modulus.

## 3. Arbitrary moduli and the finite Newton grid

The unnormalized binomial formula
$$
F_i^{\,t}(x)=\sum_{j=0}^{B}\binom tj\,(\Delta^j X_i)(x)
$$
still holds for every $N$, with the binomial coefficients taken as integers before reducing. To evaluate it one can obtain the forward differences from the first $B+1$ iterates of the point. The integers $\binom tj$ have $O(B\log(t+1)+1)$ bits, so the cost is polynomial in the input, $B$, and the bit length of $t$.

At a prime power $p^e$, put $s=\lfloor\log_p B\rfloor$. The integer identity $j\binom tj=t\binom{t-1}{j-1}$ implies $v_p(\binom tj)\ge v_p(t)-v_p(j)$ whenever the coefficient is nonzero. Hence $F^{p^{e+s}}$ is the identity modulo $p^e$. Only for $p\le B$, determine the exponent in $N$ by ordinary small-integer divisions. The local point period is a power of $p$ bounded by $p^{e+s}$, so the first exponent $k\in\{0,\ldots,e+s\}$ for which the binomial evaluation of $F^{p^k}(x)$ fixes the point gives the period $p^k$. On the residual modulus with no prime at most $B$ use Section 2 directly, taking the period on modulus one to be one. CRT combines periods by their least common multiple. This argument never requires the factors of the residual modulus.

To get the entire permutation order, it suffices to take the least common multiple of the point periods on the $(B+1)^d$-point integer grid $\{0,\ldots,B\}^d$ reduced modulo $N$. Indeed every coordinate of $F^t-X$ has weighted degree at most $B$ and thus ordinary degree at most $B$ in each variable. A polynomial with these separate-degree bounds that is zero on the grid is zero as a **function** on $R^d$, even when some grid residues coincide. To see this, lift its coefficients to integers: the multivariate Newton expansion uses forward differences on the grid as coefficients and products of integer binomial polynomials as functions. If all grid values vanish modulo $N$, their differences do as well, so evaluation on any nonnegative integer representatives gives zero. No inverse denominators are required for this test. The grid periods therefore account for every orbit length, without enumerating all $N^d$ points.

For fixed $d$, $B$ and the grid size are polynomial in the numerical degree bound $D$. The arbitrary-modulus conclusion is not polynomial in $\log D$ for a potentially enormous sparse-encoded degree, nor is the grid bound asserted to be polynomial for variable dimension. The rough-case gcd formulas do not use this grid as an algorithm.

## Prior work and boundary

[Maubach, Lemma 2.2 and Theorem 2.5](https://arxiv.org/abs/1106.5800) studies strictly triangular permutations and maximal orbits over a prime field. [Adamus and Hajto, Lemmas 3–4](https://arxiv.org/abs/2607.09340v1) give the Pascal-finite binomial formula over fields and a prime-characteristic order bound. Those are prior ingredients. The additional statements here are the precise equality of displacement ideals with its gcd consequences over composite rings and the resulting calculation of finite-ring periods at the stated degree budget.

The map and point, if any, are explicit inputs. This is a structured finite-dynamics observation, not a method to produce maps or points with prescribed periods, and it makes no general factorization claim.

Small finite checks compared 840 point periods and iteration values with direct orbits, including 526 rough-case gcd ideal checks. In 88 further complete enumeration cases, the finite grid gave the same total order as the full domain.
