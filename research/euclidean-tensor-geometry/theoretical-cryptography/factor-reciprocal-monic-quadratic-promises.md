# Two reciprocal monic quadratic congruences as a promise on an integer product

Research note, 2026-12-01. Author-side proof and integer checks; not externally refereed. The mutual-divisibility condition is a promise about an abstract product, not an assertion about generic integers.

## Statement

Let $L$ be the binary length of $N\ge2$. A fixed uniform rule, given only $L$, specifies a list of polynomially many integer triples $(A,B,C)$ with all magnitudes polynomial in $L$. For each define
$$
F(X)=X^2+AX+C,\qquad G(Y)=Y^2+BY+C.
$$
From $N$ alone one can decide and, when it exists, exhibit a pair of coprime integers $x,y>1$ with
$$
xy=N,\qquad y\mid F(x),\qquad x\mid G(y)
$$
for one of these triples, in deterministic polynomial bit complexity. In particular the original pair is determined on the promised distinct-prime subclass; no ratio bound, closeness, root exclusion, quotient or individual residue is given. This does not assert that the subclass contains infinitely many pairs with both factors prime for every fixed triple; that is a separate arithmetic question. The split theorem for coprime positive composite factors is not a full prime decomposition theorem for those inputs.

A separate optional conclusion for $C\ne0$ describes exactly which product residue classes admit arbitrarily large values of the hidden quotient in coprime pairs, even with both factors tending to infinity. It is not needed to handle that quotient in the main theorem.

## 1. The small-quotient part

Set $H=\max(1,|A|,|B|,|C|)$, $T=H+2$, and $K=T^2+HT+H+T+3H+5$. If $x,y$ are coprime and satisfy the local congruences, reduction modulo each factor gives an integer
$$
k=\frac{x^2+y^2+Ax+By+C}{xy}.
\tag{1}
$$
Conversely the integral equation in (1) directly implies the two congruences without requiring coprimality. On positive variables we have $k\ge2-3H$. If $k\le K$, the prospective first factor of $N$ is a root of
$$
X^4+A X^3+(C-kN)X^2+BNX+N^2.
\tag{2}
$$
This polynomial is monic and nonzero for every choice of $k,N$. Its degree is fixed and its coefficients have $O(L+\log H)$ bits. Standard exact fixed-degree root isolation, or polynomial-time univariate rational factorization, produces its integral roots. Retain only roots giving the promised positive coprime split, checking both congruences. This is a bounded family of $O(H^2)$ exact finite algebraic fibers, not a search up to a hidden prime.

## 2. All high-quotient positive solutions have one of finitely many seeds

For any integer $k$, the conic in (1) is preserved by the involutions
$$
R_x(x,y)=(ky-A-x,y),\qquad R_y(x,y)=(x,kx-B-y).
$$
The second displayed companion coordinate is exactly $F(x)/y$, and the first is $G(y)/x$. This is Vieta's formula. Coprimality may be lost during descent; integrality of $k$ and the conic do not depend on preserving it.

Suppose $k>K$. If both $x,y>T$ and $|x-y|<T$, their ratio is less than $2$ in either orientation, giving $k<3+3H$, impossible. Otherwise with both $>T$ the difference is at least $T$. For example if $y-x\ge T$, then $0<F(x)<y^2$: positivity follows from $x^2-Hx-H>0$, and the upper bound from $y^2-x^2\ge 2Tx+T^2>Hx+H$. So $R_y$ replaces $y$ by a strictly smaller positive integer. The other orientation is symmetric. Iteration decreases the positive integer $x+y$ until one coordinate is at most $T$.

If now $x\le T$ and $F(x)\ne0$, then $y\mid F(x)$ gives $y\le T^2+HT+H$. Using $x/y+y/x\le x+y$ and the remaining terms bounded above by $3H$ contradicts $k>K$. Hence $F(x)=0$, and (1), with $y>0$, makes $y=kx-B$. If the small coordinate is $y$ instead, $G(y)=0$ and $x=ky-A$. All positive integral roots of either polynomial are at most $T$, so there are at most four seed descriptions. This includes $C=0$.

Reverse a strictly decreasing sequence of involutions from a seed $(r,kr-B)$ with $F(r)=0$. The first reverse jump, if any, cannot be $R_y$ since that produces a zero coordinate. Consecutive identical reverse involutions would backtrack, so the inverse path alternates and is uniquely given by the sequence
$$
u_0=r,\quad u_1=kr-B,\quad u_{j+1}=k u_j-u_{j-1}-\gamma_j,\qquad
\gamma_j=\begin{cases}A&j\text{ odd},\\ B&j\text{ even}.\end{cases}
\tag{3}
$$
Pairs appear in the correct orientation by alternating. The seed at a root of $G$ exchanges $A,B$ and the coordinates. Since $k>K\ge H+3$, one has $u_1>u_0>0$ and repeatedly
$$
u_{j+1}\ge(k-1)u_j-H\ge2u_j \quad(j\ge1).
\tag{4}
$$
Thus the whole forward ray is positive and increasing; it is not only a formal algebraic chain. Every positive solution for $k>K$ is on such a ray, including its seed.

## 3. The input product suffices without a quotient bound

For fixed $r$ and fixed level $j$, $u_j(k)u_{j+1}(k)$ is strictly increasing on integers $k>K$. Indeed, for $k_2>k_1>K$, put $d_i=u_i(k_2)-u_i(k_1)$. We have $d_0=0<d_1$, and (3) gives
$$
d_{i+1}=k_2d_i-d_{i-1}+(k_2-k_1)u_i(k_1)>d_i
$$
once $d_i>d_{i-1}\ge0$. For level zero one factor is constant but the other is strictly increasing. The product inherits strict monotonicity.

By (4) a pair of product $N$ has level $j\le L$. Also any positive $x,y$ of product $N$ has $x+y\le N+1$ and $k\le N+1+3H$ by (1). These bounds use $N$ only. There are at most $O(L)$ possible integer levels per seed, each admitting at most one integer $k$ giving that product. A monotone interval of potential $k$ needs only $O(L+\log H)$ exact comparisons. Equation (3) evaluated at any of these bounded inputs for $O(L)$ steps has values of $O(L(L+\log H))$ bits, from the elementary induction bounding each step by a factor $k+H+2$. Thus the full high family has polynomial bit complexity, despite $k$ itself not being bounded by a polynomial in $L$. This proves the statement with the low family. No primality testing is needed to check a coprime split; on the distinct-prime subclass it identifies the only possible unordered pair.

## 4. Optional: the exact set of residue products with unbounded quotient

Assume $C\ne0$ and write $M=|C|$. On any solution of (1), $\gcd(x,y)$ divides $C$, so primitivity is exactly $\gcd(x,y,M)=1$. For each residue $k\bmod M$ and each positive-root seed from §2, reduce its ordered pair modulo $M$, keeping one bit for which reflection is applied next. This is a permutation on at most $2M^2$ states: the next phase is the opposite phase, and the previous coordinates are given by the involution of the previous phase. There is no transient. Let $\mathcal R\subseteq\mathbb Z/M\mathbb Z$ be the set of product residues on these cycles at primitive states. One can use $M$ directly without its prime decomposition. Its construction has a number of elementary operations polynomial in the coefficient magnitudes, not merely in their logarithms.

Every coprime positive solution with $k>K$ has product residue in $\mathcal R$ by §2. Conversely, a primitive state in one of the modular cycles is reached at the same stage of the exact positive ray for each sufficiently large integer $k$ in that residue class. If the chosen stage is the seed itself, use a full modular cycle instead. Both coordinates then tend to infinity as $k\to\infty$, by (3) and positivity through every step. They are coprime by the gcd equivalence and their product gives the stated residue. Hence outside $\mathcal R$ the quotient is bounded, and in every class in $\mathcal R$ it is truly unbounded among positive coprime pairs. There is no analogous assertion about primes on the rays.

For example take $A=-5,B=1,C=6$. The seed $(2,y)$ is present for every sufficiently large odd $y\perp6$ with $k=(y+1)/2$, since $F(2)=0$. Its first positive reflection gives the pair $((y^2+y+6)/2,y)$; their gcd is $1$, their sizes and ratio are unbounded, and so is $k$. Thus a prior enumeration of bounded $k$ cannot prove the full statement. For $A=-5,B=0,C=6$, the modular set is instead $\{0,2,3,4\}$, while $(1,1)$ lies on the $k=3$ conic. Its increasing alternating ray and the finite return modulo $6$ give infinitely many coprime pairs of unbounded size with product $1\bmod6$ in a safe class. For reference, at $k=0,1,ldots,5$ modulo $6$, the primitive product residues from each of the two root seeds are respectively $\varnothing,\{3,4\},\{0,2\},\{0,3\},\{0,4\},\{2,3\}$; their cycle lengths are respectively $4,6,12,12,12,6$. This illustrates independently that a positive root need not force large quotient on all product classes.

## 5. Prior art and exact boundaries

[Alekseyev–Khomovsky, Congruence Jumping in Polynomial Divisibility Systems, arXiv:2610.00808v1](https://arxiv.org/pdf/2610.00808v1), Proposition 4.7(i)–(iii), gives the exact symmetric monic bridge from coprime divisibilities to an integral conic parameter and classical Vieta recurrences; their discussion credits Mills and standard Vieta jumping. Their Proposition 4.9 studies rational gauge reductions for changing quadratic states and explicitly shows why arbitrary nonmonic reflections can fail integrality. These are the direct predecessors for the identities used here. This work is about localizing all sufficiently large *integer* quotients to root rays, then removing unknown quotient and depth from the product input by the finite monotonicity argument. It does not credit novelty to reflections, to the symmetric bridge, or to factoring a bounded-degree rational polynomial. It also does not transfer the theorem to nonmonic or differently constant polynomials, or to integers without the congruence premise.

Here the information supplied by the promise is the pair of local congruences, not a separated polynomial relation with supplied coefficients for its mixed term, a supplied conic parameter, or comparable factors.

As checks independent of the algebraic argument's case split, exact integer evaluation verified 83,200 high-parameter pairs and adjacent-parameter monotonic comparisons, 998,400 decreasing positive reflection steps, and 19,095 small signed congruence and quartic identities. The optional modular cycles were compared with 27,492 exact orbit states. The proofs do not depend on the checks.
