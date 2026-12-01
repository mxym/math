# An exact Beurling generator maximum in the golden quadratic strip

**Scope.** This note concerns a fixed algebraic model related to [Erdős Problem 951](https://www.erdosproblems.com/951). It gives an exact extremum in that model, not a statement about arbitrary real generators. The extremal argument is elementary; the asymptotic uses the classical Rademacher–Mitsui angular prime number theorem.

## 1. Statement

Write $\phi=(1+\sqrt5)/2$, $u=\phi^2=(3+\sqrt5)/2$, and $\mathcal O=\mathbb Z[\phi]$, the ring of integers of $\mathbb Q(\sqrt5)$. A prime denotes the other real embedding when attached to an element. Our generator set is constrained to
$$
\mathcal C=\{a\in\mathcal O:a>1,\ 0<a'\le1\}.
$$
Call $G\subseteq\mathcal C$ **free** if distinct finitely supported vectors of nonnegative integer exponents give distinct products, including the empty product $1$.

For each nonzero prime ideal $\mathfrak p$ of $\mathcal O$, let $\alpha_{\mathfrak p}$ denote its unique totally positive generator with $u^{-1}<\alpha_{\mathfrak p}'\le1$. The set
$$
G_*=\{u\}\cup\{\alpha_{\mathfrak p}:\mathfrak p\text{ a nonzero prime ideal}\}
$$
is free. For **every real** $X$,
$$
\max_{\substack{G\subseteq\mathcal C\\G\ {\rm free}}}\#(G\cap(1,X])
=\#(G_*\cap(1,X])
=\mathbf1_{u\le X}+\#\{\mathfrak p:\alpha_{\mathfrak p}\le X\}.
\tag{1}
$$
In particular, a single set gives the maximum at every cutoff. As $X\to\infty$,
$$
\#(G_*\cap(1,X])\sim
\frac{1-u^{-1}}{\log u}\frac{X}{\log X},
\qquad
\frac{1-u^{-1}}{\log u}=0.6421641744\ldots .
\tag{2}
$$
All generators are irrational. For every free $G\subseteq\mathcal C$, its distinct products are at least $\phi$ apart; for $G_*$ this minimum gap is attained even between two products greater than $1$.

## 2. The arithmetic of the strip

**Principal ideals.** The norm of $A+B\phi$ is $A^2+AB-B^2$. Given any element of the field, subtract an element of $\mathcal O$ by rounding its two rational coefficients in the basis $1,\phi$. The resulting coefficients satisfy $|A|,|B|\le1/2$, whence $|A^2+AB-B^2|\le1/2<1$. Applying this to a quotient gives the norm-Euclidean property, so every ideal is principal.

**Units.** There is no positive unit $v$ with $1<v<\phi$. Its norm is $\pm1$. If it is $+1$, its trace is $v+v^{-1}\in(2,\sqrt5)$; if it is $-1$, its trace is $v-v^{-1}\in(0,1)$. Neither interval contains an integer. Since $N(\phi)=-1$, any unit positive at the first embedding can be multiplied by a power of $\phi$ to land in $[1,\phi)$ and must then be $1$. Thus the full unit group is $\{\pm\phi^j:j\in\mathbb Z\}$, and its totally positive subgroup is $u^{\mathbb Z}$. The signs of $-1$ and $\phi$ generate all four sign patterns, so every nonzero ideal has a totally positive generator.

**Smallest proper ideal norm.** Every proper nonzero ideal has norm at least $4$. Indeed its norm is the positive norm of a totally positive generator; if this were $2$ or $3$, then
$$
4N(A+B\phi)=(2A+B)^2-5B^2
$$
would force a square to be $3$ or $2$ modulo $5$. Also $(2)$ has norm $4$ and is prime, since a decomposition into two proper ideals would have norm at least $16$. The bound $4>u$ is what makes the comparison in the next section work.

The totally positive generators of a fixed ideal differ by $u^j$ and their conjugates by $u^{-j}$. Thus there is exactly one with conjugate in $(u^{-1},1]$. For a prime ideal this gives
$$
N\mathfrak p\le \alpha_{\mathfrak p}<uN\mathfrak p .
\tag{3}
$$

## 3. Why a composite cannot increase the maximum

Fix $a\in\mathcal C$, and take a prime ideal divisor $\mathfrak p$ of $(a)$.

* If $(a)=\mathfrak p$, then $a=\alpha_{\mathfrak p}u^j$ for an integer $j$. A negative $j$ would make $a'>1$, hence $j\ge0$ and $\alpha_{\mathfrak p}\le a$.
* Otherwise $(a)=\mathfrak p\mathfrak b$ with $\mathfrak b$ proper. Since $0<a'\le1$,
  $$
  a\ge N((a))=N\mathfrak p\,N\mathfrak b\ge4N\mathfrak p>
  uN\mathfrak p>\alpha_{\mathfrak p}.
  $$

Consequently every prime ideal in the support of an element $a\le X$ of the strip has already appeared through its canonical generator at that same cutoff. In particular the possibly many composite elements of the strip introduce no extra prime ideal coordinate at $X$.

There is a unique group decomposition, for every totally positive $a\in K^\times$,
$$
a=u^{j(a)}\prod_{\mathfrak p}\alpha_{\mathfrak p}^{v_{\mathfrak p}((a))},
\qquad j(a)\in\mathbb Z.
$$
Unique ideal factorization first determines the exponents at the prime ideals. The remaining quotient is a totally positive unit, determining $j(a)$. This is a group decomposition; $j(a)$ **can be negative** even when $a$ is in the strip. It is not a claim that the whole strip is the free monoid on $G_*$.

For $X\ge u$, the elements of $G\cap(1,X]$ now give integer vectors in dimension $1+\#\{\mathfrak p:\alpha_{\mathfrak p}\le X\}$: one unit coordinate and those prime ideal coordinates. Freeness makes the vectors linearly independent over $\mathbb Q$. A nonzero rational relation would give an integer relation after clearing denominators, and splitting positive from negative coefficients would give two distinct nonnegative exponent products of equal value. The count is therefore at most this dimension. For $X<u$, there is no element of $\mathcal C$ at all below the cutoff: a unit in the strip is at least $u$, and a nonunit is at least its norm, which is at least $4$. Finally the prime ideal decomposition and the unit exponent show that $G_*$ itself is free. This proves (1).

A rational element of $\mathcal O$ is an integer and equals its conjugate, so none can be in $\mathcal C$. For the gap, take two distinct products $b_1>b_2$, including $1$ if desired. Both conjugates belong to $(0,1]$. For $\delta=b_1-b_2$ we have $|\delta'|<1$ and $|N(\delta)|$ is a nonzero integer. Therefore $\delta>1$. If $\delta<\phi<2$, the integer norm would have absolute value $1$, making $\delta$ a unit with $1<\delta<\phi$, which is impossible. Finally $\alpha_{(2)}=2u$ because $(2)$ is prime and $u^{-1}<2/u<1$. The two products $u^2$ and $2u$ satisfy $u^2-2u=\phi$, proving sharpness.

## 4. The asymptotic and the moving angle

Set $L=\log u$. The conventional logarithmic argument of a totally positive generator $\alpha$ of an ideal, modulo the totally positive units, is
$$
W=\frac{\log(\alpha/\alpha')}{2L}\pmod1.
$$
Changing $\alpha$ by $u^j$ changes this argument by $j$. We use the classical angular prime number theorem in real quadratic fields: for any fixed arc $I\subseteq\mathbb R/\mathbb Z$, the prime ideals of norm at most $Y$ with argument in $I$ have count $(|I|+o(1))Y/\log Y$ in the present narrow-class-number-one field. Specifically, apply [Rademacher's angular theorem](https://doi.org/10.1007/BF01472215) in the form stated in [Mitsui, *Generalized Prime Number Theorem*, p. 2 and §3](https://www.jstage.jst.go.jp/article/jjm1924/26/0/26_0_1/_pdf#page=2) with the unit ideal as finite modulus and $u$ as the totally positive fundamental unit. The half-open argument interval $[0,1)$ counts one totally positive generator for each ideal; normalizing to this whole interval and using the prime ideal theorem gives the displayed normalization. Arc differences give arbitrary fixed arcs. Omitting prime ideals of degree two, if counting only degree one, changes the count by $O(\sqrt Y)$.

The strip does **not** select a fixed interval of $W$: the norm contributes a twist. For the canonical generator put $\theta=-\log\alpha_{\mathfrak p}'\in[0,L)$, so
$$
\alpha_{\mathfrak p}=N\mathfrak p\,e^\theta,\qquad
W\equiv\frac{\theta}{L}+\frac{\log N\mathfrak p}{2L}\pmod1.
$$
For each fixed nonzero integer $m$, the angular prime theorem yields
$$
S_m(Y)=\sum_{N\mathfrak p\le Y}e^{2\pi i m W(\mathfrak p)}
=o(Y/\log Y).
$$
Multiplying each summand by $(N\mathfrak p)^{-i\pi m/L}$ gives $e^{2\pi i m\theta/L}$. Abel summation bounds the twisted sum in absolute value by
$$
|S_m(Y)|+\frac{\pi|m|}{L}\int_2^Y\frac{|S_m(t)|}{t}\,dt=o(Y/\log Y).
$$
For the integral, discard any fixed initial segment and bound the remainder by an arbitrarily small constant times $\int_2^Ydt/\log t$. Thus the canonical angle $\theta$ is uniformly distributed on $[0,L)$ under norm cutoffs by Weyl's criterion.

For a fixed partition $0=t_0<t_1<\cdots<t_J=L$, in the angular part $[t_i,t_{i+1})$ the condition $N\mathfrak p\le Xe^{-t_{i+1}}$ guarantees $\alpha_{\mathfrak p}\le X$, which in turn implies $N\mathfrak p\le Xe^{-t_i}$. At a fixed partition, dividing the lower and upper counts by $X/\log X$ and letting $X\to\infty$ bounds the lower and upper limits by the corresponding Riemann sums for $L^{-1}\int_0^L e^{-t}\,dt$. Refining the partition proves (2). Since $1-e^{-L}<L$, the constant is strictly below one; using the ordinary prime number theorem, every family in this particular strip has fewer generators than rational primes at all sufficiently large cutoffs, with one cutoff threshold valid for the whole strip.

## 5. Precedent and checks

Imre Z. Ruzsa's [*Beurling-integers with lacunarity*, Theorem 6 and §6](https://arxiv.org/html/2311.11127v1#S6) already gives a construction of irrational generators of order $X/\log X$ with separated products, using norms and units of $\mathbb Q(\sqrt2)$ for the quadratic example. We use the same algebraic source of separation. The point here is a **pointwise optimality** statement inside a specified different strip: allowing any composite or any permitted associate cannot beat its canonical prime ideal set. The prime counting input is classical, not a new distribution theorem. No bound outside this strip and no resolution of the unrestricted eventual form of #951 are claimed.

As a finite check, writing $a=A+B\phi$ with $B\ge1$ gives exactly one $A=\lfloor B/\phi\rfloor+1$ for each $B$ with $0<a'\le1$. Testing the norm and canonical conjugate across the 447,213 elements of $\mathcal C$ below $10^6$ gives these generator counts, including the unit:

| $X$ | $10$ | $100$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
|---:|---:|---:|---:|---:|---:|---:|
| $\#(G_*\cap(1,X])$ | 3 | 18 | 115 | 833 | 6,417 | 52,090 |

In that check a principal ideal of positive norm is prime exactly when the norm is a rational prime or is the square of an inert rational prime; inertness is $p\equiv2,3\pmod5$. The finite check is not part of either proof. This is a mathematical research note, not an externally refereed result.
