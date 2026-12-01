# Bounded prime support for the Erdős–Ko self-power equation

Research note, 1 December 2026. This is a proof about restricted families of an integer Diophantine equation. It does not classify all solutions or claim a new solution outside Ko's family.

## 1. Results

Consider positive integers $x,y,z>1$ satisfying
$$
x^x y^y=z^z. \tag{1}
$$
Let $\omega(z)$ count the distinct prime divisors of $z$.

**Theorem.**

1. For every prescribed finite set $S$ of primes there are only finitely many ordered solutions of (1) whose $z$ is supported on $S$. In particular the largest prime divisor of $z$ tends to infinity along every sequence of distinct nontrivial solutions. This conclusion uses Evertse's theorem on nondegenerate sums of $S$-units; no effective height bound for general fixed $S$ is asserted here.
2. With no restriction on which two primes occur, the number of ordered solutions with $z\le X$ and $\omega(z)=2$ is
   $$
   \ll (\log\log X)^7
      \exp\!\left(\sqrt{(\log 2)\log\log X}\right)
   \qquad (X\to\infty). \tag{2}
   $$
   This part is elementary and the implied constant is absolute. No assumption on the ratio $x/y$ is used.

A two-prime solution satisfies a stronger pair of pointwise constraints. Set $d=\gcd(x,y,z)$ and $(a,b,c)=(x/d,y/d,z/d)$. Write $a=p^\alpha$, $b=q^\beta$, $c=p^\gamma q^\delta$, where $p\ne q$ are primes and all four exponents are positive. After exchanging $x,y$ so that $a\le b$, one has
$$
\log z\ \ge\ \frac{c\log p\,\log q}{\log b}
\ \ge\ (\log 2)(\log 3)\,\frac{c}{\log c},
\qquad
\min(\log p,\log q)^2\ \le\ (\log 2)\log c. \tag{3}
$$
Thus (2) is a quantitative statement for varying prime pairs, not just a rephrasing of fixed-support finiteness. It is an upper bound, not a sharp asymptotic.

## 2. Normalization and a defect divisor

The function $t\log t$ is strictly increasing for $t\ge1$, and $(x+y)\log(x+y)>x\log x+y\log y$ for positive $x,y$. Hence $z>\max(x,y)$ and $z<x+y$. In the primitive triple $(a,b,c)$ put
$$
h=a+b-c>0 .
$$
Both $a$ and $b$ exceed 1: if $a=1$, then the integer $c$ would lie strictly between $b$ and $b+1$. After substituting $x=da$, $y=db$, $z=dc$ into (1) and taking the $d$-th root of the positive quantities,
$$
d^h a^a b^b=c^c. \tag{4}
$$
All prime factors of $d,a,b$ divide $c$. Since $\gcd(a,b,c)=1$, the integers $a,b$ are coprime. In particular $\operatorname{rad}(z)=\operatorname{rad}(c)$, and there are at least two different primes in this support. Also, for a fixed $(a,b,c)$ the positive scale $d$, if it exists, is unique by (4). These observations do not require the stronger classical equality of the three original prime supports.

Let $g=\gcd(h,c)$ and $h_0=h/g$. We prove
$$
h_0\le 2(\log_2 c)^2. \tag{5}
$$
For a prime $s\mid c$ not dividing $ab$, taking the $s$-valuation of (4) gives $h\mid c\,v_s(c)$. Thus $h_0$ divides $v_s(c)$, which is positive and at most $\log_2 c$. If no such prime exists, choose any $p\mid a$ and $q\mid b$ and write
$$
\alpha=v_p(a),\quad\beta=v_q(b),\quad
\gamma=v_p(c),\quad\delta=v_q(c).
$$
By coprimality and (4) one has
$$
h\mid c\gamma-a\alpha,\qquad h\mid c\delta-b\beta.
$$
Multiplying these by $\beta$ and $\alpha$ and using $a+b\equiv c\pmod h$ gives
$$
h_0\ \mid\ \gamma\beta+\delta\alpha-\alpha\beta. \tag{6}
$$
Not all of the integers on the right of (6) can vanish as $p\mid a$ and $q\mid b$ vary. Otherwise the ratios $v_p(c)/v_p(a)$ would all be a constant $\lambda>0$ and the ratios $v_q(c)/v_q(b)$ would all be $1-\lambda>0$. Because in this case $c$ has no other prime factors, this would give $c=a^\lambda b^{1-\lambda}\le\max(a,b)$, a contradiction. A nonzero right side of (6) has absolute value at most $2(\log_2 c)^2$. This proves (5). No claim that $h$ itself is bounded by this quantity is made when $g$ is not 1.

## 3. Fixed-support finiteness

Fix $S$, and take the places consisting of $S$ and the real place. We use [Evertse, *On sums of S-units and linear recurrences*, Theorem 2, (13)–(14), printed p. 228](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=5). For the specific vector $(a,b,-c)$, the product of the coordinate absolute values over these places is 1, since all three coordinates are $S$-units. At every finite place the maximum of the three absolute values is 1 by primitiveness; at the real place the maximum is $c$. No nonempty subsum vanishes: the two positive one-term quantities are nonzero, $a+b>0$, both $a-c$ and $b-c$ are negative, and the full sum is $h>0$.

Using all these places as the set of sum factors in (14), for any fixed $\epsilon>0$ it follows that
$$
h\,\prod_{p\in S}|h|_p\ \gg_{S,\epsilon}\ c^{1-\epsilon},
\qquad |h|_p=p^{-v_p(h)}. \tag{7}
$$
Every prime of $g$ belongs to $S$ and each such $p$ has $v_p(h)\ge v_p(g)$. The left side of (7) is consequently at most $h/g$, which is $O((\log c)^2)$ by (5). Taking $\epsilon=1/2$ bounds $c$ in terms of $S$. There are then only finitely many primitive triples, each yielding at most one positive scale by (4). Since there are finitely many primes below any fixed bound, the assertion about the largest prime divisor follows.

## 4. With two primes, a height bound and a small base

When $\omega(z)=2$, the nonempty and disjoint supports of $a,b$ are the two singletons, so their forms and that of $c$ are as in (3). Since $h\equiv b\not\equiv0\bmod p$ and $h\equiv a\not\equiv0\bmod q$, one has $g=1$. Thus (6) is a divisibility by $h$ itself. Assume $a\le b$ and write
$$
A=\frac ac,\qquad B=\frac bc,\qquad
\lambda=\frac\gamma\alpha,\qquad \mu=\frac\delta\beta,\qquad
u=\log(c/a),\qquad v=\log(c/b).
$$
Here $u\ge v>0$. The two identities of valuations in (4), with $v_p(d),v_q(d)\ge0$, give $\lambda\ge A$ and $\mu\ge B$. Also $\lambda\log a+\mu\log b=\log c$. Define
$$
E=A u+B v,\qquad Q=\lambda u+\mu v.
$$
The last logarithmic identity gives $\lambda+\mu=1+Q/\log c$. Since $A+B=1+h/c$, this yields
$$
0\le(\lambda-A)+(\mu-B)=\frac{Q}{\log c}-\frac hc
\le\frac{Q}{\log c}.
$$
Consequently
$$
Q-E=(\lambda-A)u+(\mu-B)v\le \frac{Q}{\log c}\,u,
\qquad Q\le \frac{\log c}{\log a}E. \tag{8}
$$
The positivity of $Q$ shows that the integer
$$
D=\gamma\beta+\delta\alpha-\alpha\beta
  =\alpha\beta\,\frac{Q}{\log c}
$$
is positive. Since $h$ divides $D$,
$$
1\le h\le D\le \frac{\alpha\beta E}{\log a}. \tag{9}
$$
Taking the logarithm of (4), then adding $h\log c$, gives the exact identity
$$
h\log z=a\log(c/a)+b\log(c/b)=cE. \tag{10}
$$
Use (9) in (10) and substitute $\log a=\alpha\log p$, $\log b=\beta\log q$. This gives the first bound of (3), including the lower estimate using the two smallest distinct primes.

For the small-base bound, $D\ge1$ and (9) also give $1/(\alpha\beta)\le E/\log a$. Therefore
$$
\min(\log p,\log q)^2
\le \log p\log q
=\frac{\log a\log b}{\alpha\beta}
\le E\log b.
$$
To bound $E$, set $s=A+B>1$ and $\theta=A/s\in(0,1)$. Then
$$
E=s[-\theta\log\theta-(1-\theta)\log(1-\theta)-\log s]
 \le s\log(2/s)\le\log 2.
$$
The first inequality is the elementary maximum at $\theta=1/2$. The function $s\log(2/s)$ decreases for $s\ge1$ since its derivative is $\log(2/s)-1<0$. This proves the second bound of (3).

## 5. Counting with the small base

By (3) and monotonicity of $c/\log c$ for $c>e$, all solutions with $z\le X$ considered here have
$$
c\le T=C_1\log X\log\log X
$$
for a sufficiently large absolute $C_1$ and all sufficiently large $X$. For instance, for $T$ of this form, $T/\log T$ is asymptotic to $C_1\log X$. We can relabel the two primitive coordinates for counting so that $q$ is the smaller of the two primes, whether or not its power is the larger primitive coordinate. Then
$$
q\le \exp\!\left(\sqrt{(\log 2)\log T}\right).
$$
Each of the four positive exponents is at most $\log_2 T$, and $h\le 2(\log_2 T)^2$ by (5) and $g=1$. For fixed $q,\alpha,\beta,\gamma,\delta,h$, the possible values of the other prime $p$ are roots of
$$
U^\alpha - q^\delta U^\gamma + q^\beta-h=0.
$$
This is not the zero polynomial: if $\alpha=\gamma$, the leading coefficient is $1-q^\delta\ne0$, and otherwise its two nonconstant terms have different degrees and nonzero coefficients. Its degree is at most $\log_2 T$. Each root gives at most one $(a,b,c)$ in this labeling and then at most one $d$, and the original ordering costs at most a factor of two. Allowing all positive integers up to the displayed bound on $q$ instead of just primes, the total is
$$
\ll (\log T)^7\exp\!\left(\sqrt{(\log 2)\log T}\right).
$$
Since $\log T=\log\log X+O(\log\log\log X)$ and the difference of the square roots is bounded, this implies (2).

## 6. Scope, precedent, and checks

* [Erdős Problem 674](https://www.erdosproblems.com/674) records the existence question and the stronger question about classification. [Erdős's historical survey, Problem 62 on printed p. 127](https://static.renyi.hu/~p_erdos/1963-14.pdf#page=47) records Ko's construction and earlier work. In the standard primitive description Ko has $\{a,b\}=\{(2^m-1)^2,2^{2m}\}$ and $c=2^{m+1}(2^m-1)$ for $m\ge2$. Here $h=1$. This family has two primes in its support exactly when $2^m-1$ is prime: an odd prime power $q^j=2^m-1$ with even $j$ is excluded by reduction modulo 4, and odd $j>1$ makes $(q^j+1)/(q+1)>1$ odd, impossible for a power of 2.
* [Uchiyama, 1984, pp. 237–243](https://www.mathnet.ru/tm2337) explains the known Mills classification at $4xy\ge z^2$ and proves finiteness when the numerical ratio $xy/z^2<1/4$ is fixed. Here the ratio is not fixed. [Dem'yanenko, 1975, pp. 39–45](https://www.mathnet.ru/ivm6426) proved Schinzel's conjecture that the original $x,y,z$ have the same prime support. The elementary normalization above only uses that the support of $z$ contains that of $x,y$ and equals that of the normalized $c$. The new statements concern finiteness on a prescribed support and a uniform-in-primes height/count bound when the support contains two primes. We did not find these statements in the directly related references checked; Mills's original proceedings were not directly available for comparison, and we use Uchiyama's account of those results.
* As finite consistency checks, exact valuations were verified for Ko's first 14 parameters $2\le m\le15$. Independently, among the 701 normalized two-prime triangles with both primes $<120$ and $c\le100{,}000$, the divisibility and nonnegativity tests from (4) accepted just the three ordered-by-size primitive triples $(9,16,24)$, $(49,64,112)$, and $(961,1024,1984)$, all in Ko's family. These tests are not used in the proof and are not a global exhaustion.

Neither theorem proves that all two-prime solutions belong to Ko's family, that there are infinitely many two-prime solutions, or that solutions with arbitrary prime support and $4xy<z^2$ exist or do not exist. The note has not been externally refereed or formally verified.
