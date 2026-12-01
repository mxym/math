# Lower obstructions for a semiprime plus a small square

Research draft. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

Write $\Omega(m)$ for the number of prime factors counted with multiplicity, and $\log_j$ for the $j$-fold iterated logarithm. Squares of primes are included among semiprimes. We consider $n=m+z^2$, with $m>0$, $\Omega(m)=2$, and a nonnegative integer $z$.

**Theorem.**
1. For every $\epsilon>0$, there is $c_\epsilon>0$ such that, for every sufficiently large $X$, at least $X^{1-\epsilon}$ odd integers $n\in[X,2X]$ have no such representation for
$$
 0\le z\le c_\epsilon\frac{\log X\log_2 X}{\log_3 X}.
 \tag{1}
$$
In fact these integers are supplied by one explicitly constrained residue class of modulus at most $X^{\epsilon/2}$ (for $0<\epsilon<1$). The construction excludes all $\Omega(m)\le2$, not just semiprimes.
2. For every fixed $C>0$, there is $\delta_C>0$ such that at least $\delta_C X$ odd integers $n\in[X,2X]$ have no semiprime representation for
$$
 0\le z\le C\frac{\log X}{\log_2 X}.
 \tag{2}
$$
The constant $C$ can be arbitrarily large, with $\delta_C$ depending on it. This is stronger than the global first-moment obstruction at a sufficiently small fixed $C$.

These are obstruction results, not a matching upper bound for the first usable square and not an assertion that most integers have no representation in (1). For fixed $C$, the global additive first moment at (2) is on the order of $X$, by Landau's semiprime asymptotic; the theorem shows that no fixed multiple of this scale can cover a density-one set.

## 1. Uniform two-form upper bound

For $Y\ge3$, any odd prime $q$ or $q=1$, and either sign, the number of positive integers $u\le Y$ with $u$ and $q u\pm2$ both prime is
$$
 \ll Y/(\log Y)^2
 \tag{3}
$$
with an absolute constant. Details of uniformity are included because $q$ will grow. For the sequence of products $u(qu\pm2)$, the number $\nu(\ell)$ of roots modulo a prime $\ell$ is two except at 2 and, if $q>1$, at $q$, where there is one. For squarefree $d$, CRT gives $\nu(d)$ roots, with interval count $Y\nu(d)/d+O(\nu(d))$. In [Koukoulopoulos, The Distribution of Prime Numbers, Theorem 21.1](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf) use the Selberg upper bound with $D=Y^{1/4}$, primes up to $t=\sqrt D$, and denominator
$$
 G=\sum_{\substack{d\le t\\d\mid\prod_{\ell\le t}\ell}}\ \prod_{\ell\mid d}\frac{\nu(\ell)}{\ell-\nu(\ell)}.
$$
The error is $O(\sum_{d\le D}6^{\omega(d)}\mu^2(d))\ll D(1+\log D)^5=o(Y/(\log Y)^2)$. Restrict the product underlying $G$ to primes $\ell\le t^\eta$ for a sufficiently small fixed $\eta>0$. The total product weight is $\prod_{\ell\le t^\eta}(1-\nu(\ell)/\ell)^{-1}\asymp(\log t)^2$ uniformly, by prime Mertens, absolute convergence of the $O(\ell^{-2})$ normalized factors, and the one exceptional odd prime factor ratio at most 2. Under the normalized weight the subset uses independent prime probabilities $\nu(\ell)/\ell$, and its expected $\log d$ is at most $2\sum_{\ell\le t^\eta}\log\ell/\ell\ll \eta\log t$. Choose $\eta$ so that Markov leaves at least half the mass with $d\le t$. This gives $G\gg(\log Y)^2$. Prime pairs with a value at most $t$ and hence not surviving this sieve contribute $O(t+1)$: positivity and $q\ge1$ imply $u\le t+2$. This proves (3), including for unbounded $q$; we do not invoke a fixed-coefficient asymptotic or a prime-pair conjecture.

## 2. Two forced factors from a square identity

Take an integer target width $H$ large, and $w=H^{2/3}$. Impose
$$
 n\equiv1\pmod8,\qquad n\equiv1\pmod{\ell^2}\quad(3\le\ell\le w,\ \ell\ {\rm prime}).
 \tag{4}
$$
For odd $z$, the shift $n-z^2$ is divisible by 8. For positive even $z$, use the exact split $z^2-1=(z-1)(z+1)$. These two factors are odd and coprime. If their product contains two prime factors counted with multiplicity from primes at most $w$, the congruences (4) force $n-z^2$ to be divisible by their product: two distinct factors are coprime, and a repeated factor $p$ forces divisibility by $p^2$, since (4) imposed the square. For $n>H^2+w^2$, the quotient is greater than 1, so such a shift has $\Omega\ge3$.

Let $\mathcal R_H$ consist of $z=0,2$ if in range, and the even $4\le z\le H$ with at most one small prime factor in $(z-1)(z+1)$, counted with multiplicity. Its size satisfies
$$
 |\mathcal R_H|\ll \frac{H\log_2 H}{(\log H)^2}.
 \tag{5}
$$
Indeed $w^2>H+1$ for all large $H$. Each of $z-1,z+1$ is between 3 and $H+1$, and has at most one factor greater than $w$. If their combined number of factors at most $w$ is zero or one, either both sides are prime, or one side is a prime and the other is $q u$ with a prime $q\le (H+1)/w$ and a prime $u>w$. The first case is bounded by (3) at $q=1$. In the second case the two simultaneous primes are $u$ and $q u\pm2$, so use (3) with $Y=(H+1)/q\ge w$. This gives $O(H/(q(\log H)^2))$ uniformly. Sum over prime $q\le(H+1)/w$ with $\sum 1/q\ll\log_2 H$, and add the two exceptional endpoints. This proves (5).

For each $z\in\mathcal R_H$, choose two primes in $(2H,4H]$, both new and used for no other $z$, and impose $n\equiv z^2$ modulo each. There are enough primes by the prime number theorem, since $H\log_2 H/(\log H)^2=o(H/\log H)$. All the patch congruences are coprime to those in (4), so CRT produces one nonempty residue class of modulus $M_H$. The modulus size is bounded by
$$
 \log M_H\ll w+|\mathcal R_H|\log H
        \ll H\frac{\log_2 H}{\log H}.
 \tag{6}
$$
For $n>H^2+16H^2$, a shift for a patched $z$ is divisible by two different patch primes and exceeds their product. The other cases have already been handled by 8 or the small prime-square conditions. Thus every $n$ in the residue class and above $17H^2$ has $\Omega(n-z^2)\ge3$ for all $0\le z\le H$.

In (6) set $H=\lfloor c\,\log X\,\log_2 X/\log_3 X\rfloor$. Then $H^2=o(X)$, $\log H\sim\log_2 X$, and $\log_2 H\sim\log_3 X$; the bound on $\log M_H$ is $O(c\log X)$ with an absolute implied constant. Given fixed $0<\epsilon<1$, choose $c$ small enough so $M_H\le X^{\epsilon/2}$; if desired decrease the final $c_\epsilon$ to absorb flooring. Interval $[X,2X]$ contains $X/M_H+O(1)\ge X^{1-\epsilon}$ integers in the class for sufficiently large $X$. For $\epsilon\ge1$, use the result for any smaller parameter. This proves (1).

## 3. Positive density at every fixed critical multiple

Here the modulus $W$ is fixed as $X\to\infty$. For $y\ge3$ choose $W=8\prod_{3\le p\le y}p$ and restrict to $n\equiv1\pmod W$. Put $H=\lfloor C\log X/\log_2 X\rfloor$. For each $0\le z\le H$, the semiprime values $m=n-z^2$ have residue $1-z^2\pmod W$. Replacing $[X-z^2,2X-z^2]$ by $[X,2X]$ costs $O(z^2+1)$ integers, hence $O(H^3+1)=o(X/W)$ after summing over $z$.

For a reduced residue $a\bmod W$, the number of all semiprimes in $[X,2X]$ in that residue is
$$
 (1+o(1))\frac{X\log_2 X}{\varphi(W)\log X}.
 \tag{7}
$$
The error is uniform over the finite set of residues for fixed $W$. For completeness, count $p\le\sqrt{2X}$ as the smaller prime, with $q\ge p$ in the residue $a p^{-1}$, omitting $p\mid W$. For $p\le X^{1/3}$ the condition $q\ge p$ is automatic in $[X/p,2X/p]$; the fixed-modulus prime number theorem gives $(1+o(1))X/(\varphi(W)p\log(X/p))$, uniformly in these $p$ and residues. Replacing $1/\log(X/p)$ by $1/\log X$ contributes $O(X/\log X)$ by $\sum_{p\le X^{1/3}}(\log p)/p\ll\log X$. Then prime Mertens gives the main term. For $X^{1/3}<p\le\sqrt{2X}$ the same contribution, ignoring residue and lower restriction, is $O(X/\log X)$ because $\sum 1/p=O(1)$ on this range. Prime squares are covered by the exact smaller-factor enumeration. In a nonreduced residue, some prime factor of $W$ divides every $m$, and summing over those finitely many primes gives $O_W(X/\log X)$, even if some cases are counted twice.

The proportion of $z$ in a full period of $W$ with $(1-z^2,W)=1$ is exactly
$$
 f_W=\tfrac12\prod_{3\le p\le y}(1-2/p).
$$
The first factor requires even $z$; the two roots at every odd prime are $\pm1$. The count for $0\le z\le H$ is $Hf_W+O(W+1)$. Bound the number of $n\equiv1\pmod W$ with at least one representation by the sum of the counts for all $z$. From (7), it is at most
$$
 \frac{X}{W}\left(C\,\prod_{3\le p\le y}\frac{p-2}{p-1}+o(1)\right);
 \tag{8}
$$
the nonreduced bound contributes only $O_W(X/\log_2 X)=o(X/W)$. The parity factor $1/2$ canceled the factor 2 in $W/\varphi(W)$. The product in (8) tends to zero as $y\to\infty$ since $\sum_p1/p$ diverges. Fix $y=y(C)$ making the coefficient $<1/4$, and then send $X\to\infty$. At least $X/(2W)$ numbers of this odd residue class are eventually exceptional, yielding (2). In contrast to (1), no growing-modulus prime theorem is needed here.

## 4. Scope and preceding works

- The analogy is with the least square in Linnik's three-square problem. [Sun–Zhao, *The optimal scale in Linnik's microsquare problem for almost all integers*, Theorem 1.3 and §5](https://arxiv.org/pdf/2609.13894) prove positive-density exceptional classes for every fixed multiple of $\sqrt{\log X}$ when the other summand is a sum of two squares; their fixed-modulus local-factor first-moment reasoning is close to §3 here. Their §6 concerns an unrelated squarefree plus power-of-two covering criterion (and was checked before setting it aside).
- The proof in §2 instead exploits the exact splitting of $z^2-1$, reducing the unsolved offset list to a prime pair or a prime/semiprime pair at distance two before CRT patching. It does not require lower bounds for such pairs, and it is not a statement on consecutive half-primes. Remote analogues include squarefree and almost-prime additive representation results of [Blomer–Grimmelt–Li–Rydin Myerson](https://link.springer.com/article/10.1007/s00039-023-00635-w), which put almost-prime restrictions on square roots in a different three-summand problem, and [Languasco–Zaccagnini](https://arxiv.org/abs/1504.02271) on prime-plus-square asymptotics over intervals. Directed searches for the polylogarithmic least square in the semiprime-plus-square problem did not locate (1)–(2); this is not an exhaustive priority claim.
- The exponent in (1) is an attained lower obstruction, not declared optimal. No positive-density assertion is made at the larger scale (1), and no pointwise or almost-all matching upper bound is given. The bounds concern the nonnegative square root $z$, not the square magnitude $z^2$.
Independent finite check (not used in the proof): for eight widths 25 through 1000, CRT-combined conditions gave 6,939 exact divisibility and strictly positive quotient checks over all offsets of three representatives per width.
