# Six counting regimes for prime-exponent Romanoff sums in arithmetic progressions

Research note with a written proof and exact finite checks of the congruence classification. This version has not received independent whole-proof review or external peer review.

Define
$$
 R_{a,m}(X)=\#\{1\le n\le X:n\equiv a\pmod m,\ n=2^e+pq
       \text{ for primes }e,p,q\}.
$$
Here the two primes in the semiprime are allowed to coincide, and $n$ is counted only once. Li and Pan proved positive lower density for this sumset without a restriction on $n\bmod m$. The following theorem classifies every fixed progression: below positive lower density there are four different infinite growth scales, each with an explicit leading constant, and an exactly described finite case.

## 1. The classification

Fix $m\ge1$ and $a\bmod m$. Write $m=2^v d$ with $d$ odd, and put $T=\operatorname{ord}_d(2)$, with $T=1$ if $d=1$. For every integer $e\ge v$ the class of $2^e\bmod m$ depends only on $e\bmod T$. Put
$$
 U=(\mathbb Z/T\mathbb Z)^\times,\qquad
 F=\{e\text{ prime}: e<v\ \text{or}\ \gcd(e,T)>1\}.
$$
Use the one-element residue system $U=\{0\}$ if $T=1$. The elements of $F$ are the exceptional **prime exponents**, not residue classes. The set is finite: besides the primes below $v$, it has only prime divisors of $T$. Every prime exponent outside $F$ belongs to a class in $U$.

For each $u\in U$ define $b_u=a-2^e\bmod m$ using any integer $e\ge v$ in that class. For each $f\in F$ define $b_f=a-2^f\bmod m$ directly. Treat the two index sets as disjoint, even if numerical representatives coincide. In either case put $g_i=\gcd(b_i,m)$, and define the three tests
$$
 \begin{aligned}
  D_0(i)&:\ g_i=1,\\
  D_1(i)&:\ g_i\text{ is prime},\\
  D_2(i)&:\ \Omega(g_i)=2\ \text{and}\ b_i\equiv g_i\pmod m.
 \end{aligned}
$$
The order of the following cases is part of the theorem: use the first whose condition holds. All logarithms are natural unless a base is specified.

| Case | First applicable condition | Result as $X\to\infty$ |
|:--|:--|:--|
| 1 | Some $u\in U$ satisfies $D_0$ | $R_{a,m}(X)\asymp_{a,m}X$, in particular positive lower density in the progression |
| 2 | Some $u\in U$ satisfies $D_1$ | $\displaystyle R_{a,m}(X)\sim \frac{1}{\phi(T)\log 2}\sum_{\substack{u\in U\\D_1(u)}}\frac{1}{g_u\phi(m/g_u)}\,\frac{X}{\log\log X}$ |
| 3 | Some $f\in F$ satisfies $D_0$ | $\displaystyle R_{a,m}(X)\sim \frac{\#\{f\in F:D_0(f)\}}{\phi(m)}\frac{X\log\log X}{\log X}$ |
| 4 | Some $f\in F$ satisfies $D_1$ | $\displaystyle R_{a,m}(X)\sim \sum_{\substack{f\in F\\D_1(f)}}\frac{1}{g_f\phi(m/g_f)}\,\frac{X}{\log X}$ |
| 5 | Some $u\in U$ satisfies $D_2$ | $\displaystyle R_{a,m}(X)\sim\frac{\#\{u\in U:D_2(u)\}}{\phi(T)\log 2}\frac{\log X}{\log\log X}$ |
| 6 | None of the preceding conditions | The entire set of represented integers in the progression is $\{2^f+g_f:f\in F,\ D_2(f)\}$ |

For example, the first six cases occur respectively at $(a,m)=(1,2),(0,2),(23,63),(149,315),(4,8),(0,8)$. In the last example the represented set is exactly $\{8\}$, and $(a,m)=(16,48)$ gives an empty one. In case 2 the even-integer count $R_{0,2}(X)$ is asymptotic to $X/(2\log 2\log\log X)$. The theorem does not give a natural-density limit in case 1 or claim uniformity as $m$ grows with $X$.

## 2. Single-exponent counts and the positive-density case

For a given exponent $e$, the possible $y=n-2^e$ are the semiprimes in $b=a-2^e\bmod m$. Every such $y$ is divisible by $g=\gcd(b,m)$. If $\Omega(g)>2$ there is no possibility. If $\Omega(g)=2$, the only possibility is $y=g$, and it occurs exactly when $b\equiv g\pmod m$. This last condition is essential: for $a=0,m=12,e=2$, one has $b\equiv8$ and $g=4$, so the apparent candidate $2^2+4=8$ is not in the progression.

If $g=p$ is prime, write $y=pq$ with $q$ prime. The quotient obeys
$$
 q\equiv (a-2^e)/p\pmod {m/p}.
$$
This is a reduced class: dividing both arguments of the gcd by $p$ gives $1$. Hence the fixed-modulus prime number theorem gives, for fixed $e$,
$$
 \#\{n\le X \text{ from this }e\}\sim\frac{X}{p\phi(m/p)\log X}.      \tag{1}
$$
Write $H=\log_2 X$. The same asymptotic holds uniformly for all admissible $e\le H-\sqrt H$, since $2^e=o(X)$ uniformly and only fixed moduli and finitely many reduced classes occur. For every $e\le H$ there is also the uniform upper bound $O_m(X/\log X)$, by majorizing the quotient count by $\pi(X/p)$. Thus the at most $1+\sqrt H$ exponents in the remaining strip contribute $O_m(\sqrt H X/\log X)=o(X/\log\log X)$.

For a reduced class $b\bmod m$, the usual semiprime count is
$$
 \#\{y\le Y:\Omega(y)=2,\ y\equiv b\pmod m\}
 \sim \frac{Y\log\log Y}{\phi(m)\log Y}.                           \tag{2}
$$
For completeness, choose the least prime factor $p\le\sqrt Y$. The range $Y^{1/3}<p\le\sqrt Y$ contributes $O(Y/\log Y)$ by the prime number theorem and $\sum_{Y^{1/3}<p\le\sqrt Y}1/p=O(1)$. When $p\le Y^{1/3}$ and $p\nmid m$, the second prime is in the reduced class $bp^{-1}\bmod m$. Subtracting primes below $p$ costs in total at most $\sum_{p\le Y^{1/3}}p=O(Y^{2/3})$. The prime number theorem in this fixed modulus applies uniformly to the upper endpoints $Y/p\ge Y^{2/3}$. Replacing $1/\log(Y/p)$ by $1/\log Y$ in the resulting sum costs $O(Y/\log Y)$, by $\sum_{p\le Y^{1/3}}(\log p)/p=O(\log Y)$. Mertens's theorem for primes now gives (2). The unrestricted upper bound $O(Y\log\log Y/\log Y)$ also follows (take $m=1$).

Suppose some $u\in U$ satisfies $D_0$. The prime number theorem in the progression $u\bmod T$ gives $\gg_m H/\log H$ prime exponents $e\notin F$ in that class with $e\le H/2$. For each such $e$, take $p\le X^{1/4}$ prime with $p\nmid m$, and restrict the second prime $q$ to $[X/(3p),X/(2p)]$ in the reduced class $b_u p^{-1}\bmod m$. Uniformly in $p$ and $e$ there are $\gg_m X/(p\log X)$ choices of $q$. These choices give distinct semiprimes for each fixed $e$ because $p<q$, and their least prime factors obey $p<(pq)^{1/3}$ for sufficiently large $X$. Also $2^e+pq\le X$ and lies in the desired progression. Summing over $p$ and $e$ gives $\gg_m X$ representations. Write $r_*(n)$ for the number of prime exponents representing $n$ with least semiprime factor less than the cube root of the semiprime. Li–Pan (2008), pp. 138–142, equation (1), proves $\sum_{n\le X}r_*(n)^2=O(X)$. The second moment in our progression and exponent subclass is bounded by this unrestricted second moment. Cauchy–Schwarz gives $R_{a,m}(X)\gg_m X$, proving case 1.

## 3. Removing repeated representations at the sparse scales

Write $\mathfrak S(t)=\prod_{\rho\mid |t|}(1+1/\rho)$ for nonzero integers $t$, with the product over primes. For different prime exponents $e,f$, suppose the two forced divisors are primes $p=g_e,\ q=g_f$ (possibly equal). Parameterize the progression by $n=a+mt$. The two quotient primes must be
$$
 L_e(t)=(m/p)t+(a-2^e)/p,\qquad
 L_f(t)=(m/q)t+(a-2^f)/q .                                      \tag{3}
$$
The coefficients of each linear form are primitive by the gcd test. The absolute determinant is
$$
 \frac{m}{pq}|2^e-2^f| .
$$
It is a nonzero even integer: integrality follows from (3), and $v_2(m)+\min(e,f)-v_2(pq)\ge1$. All its prime factors outside $2m$ divide $2^{|e-f|}-1$. Restrict $t$ to the interval where both forms are positive and $1\le n\le X$. Translate the parameter so the forms have positive intercepts, discarding at most one endpoint if necessary, and extend to an interval of length $\lfloor X/m\rfloor+O(1)$ if it was shorter. The uniform two-linear-form Selberg upper bound of Li–Pan, p. 139, equation (3), then gives
$$
 \#\{n\le X:\text{both representations (3) occur}\}
 \ll_m \frac{X}{(\log X)^2}\mathfrak S(2^{|e-f|}-1),              \tag{4}
$$
absorbing any endpoint into the bound. This use of the sieve does not require the two quotient primes to be unequal and also covers $p=q$. The determinant is nonzero because the exponents differ.

Here is the weighted prime-exponent bound used in summing (4), as already obtained in the proof of Li–Pan:
$$
 \sum_{\substack{e,f\le H\text{ prime}\\e<f}}
       \mathfrak S(2^{f-e}-1) \ll \frac{H^2}{(\log H)^2}.         \tag{5}
$$
One way to verify it is to apply the same upper-bound sieve at size $H$ to the pair of prime exponents of even gap $h$, giving at most $O(H\mathfrak S(h)/(\log H)^2)$ pairs for each $h>0$. An odd gap gives at most one pair, since one exponent then equals $2$, which satisfies the same upper bound. Now
$$
 \sum_{1\le h\le H}\mathfrak S(h)\mathfrak S(2^h-1)\ll H.
$$
Indeed, both factors have bounded average square. For the first, $(1+1/\rho)^2\le1+3/\rho$, giving a convergent squarefree-divisor sum $\sum_{d\ {\rm squarefree}}3^{\omega(d)}/d^2$. For the second, expand with the same inequality and use that an odd squarefree $d$ divides $2^h-1$ if and only if $\operatorname{ord}_d(2)\mid h$. The series $\sum_{d\ {\rm odd\ squarefree}}3^{\omega(d)}/(d\,\operatorname{ord}_d(2))$ converges: for order at most $y\ge2$, every such $d$ divides $\prod_{1\le j\le y}(2^j-1)$, so the sum of $3^{\omega(d)}/d$ over those $d$ is $O((\log(2y))^3)$. To see this, the logarithm of the displayed product is $O(y^2)$; primes up to $y^2$ give $O((\log(2y))^3)$ by Mertens, and its prime factors above $y^2$ number $O(y^2/\log y)$ and give a bounded product. Dyadic summation over the orders proves convergence. Apply Cauchy–Schwarz to the two average squares to obtain (5).

In case 2 the prime number theorem modulo $T$ gives $H/(\phi(T)\log H)(1+o(1))$ prime exponents in each admissible class before the strip $H-\sqrt H<e\le H$, after removing $F$. Summing (1) therefore gives the case-2 main term. The number by which this representation count can overcount distinct $n$ is bounded by the sum of the pair intersections. By (4) and (5), this is $O_m(X/(\log\log X)^2)$. The exponents in $F$ contribute at most $O_m(X\log\log X/\log X)$, by (1), (2) and the literal singleton test. All remaining nonexceptional classes have at most one representation per exponent and therefore contribute $O(H)$ in total. These errors are lower order, proving case 2.

In case 3 there are no nonexceptional unit or prime gcds. For each exceptional exponent with $D_0$, (2) counts its represented integers with the constant $1/\phi(m)$. To control overlaps, let
$$
 \mathcal P_2^*=\{y:\Omega(y)=2,\ \text{its least prime factor is less than }y^{1/3}\}.
$$
The difference of two distinct fixed shifts $2^e,2^f$ is nonzero and even. The fixed-gap estimate on $\mathcal P_2^*$ of Li–Pan, p. 139, equation (2), bounds their overlap by $O_{e,f}(X(\log\log X)^2/(\log X)^2)$, even without the progression requirement. The semiprimes outside $\mathcal P_2^*$ up to $X$ number $O(X/\log X)$: if their least prime is at most $X^{1/4}$ then $y\le X^{3/4}$, and otherwise use the bounded prime harmonic sum over $[X^{1/4},\sqrt X]$ as in (2). Thus the full pairwise overlap is $o(X\log\log X/\log X)$. Since there are only finitely many exceptional exponents, their unit-gcd contributions add at leading order. Exceptional prime gcds and nonexceptional singletons contribute only $O_m(X/\log X+H)$, proving case 3.

In case 4, use (1) for the finitely many exceptional exponents with prime gcds and (4) with their fixed gaps. Their pairwise overlaps are $O_m(X/\log^2 X)$, and all singleton contributions are $O(H)$. This proves the stated constant there as well.

## 4. The two literal-singleton cases

In cases 5 and 6 all possible semiprimes are forced exactly, as described in Section 2. For a fixed nonexceptional exponent class satisfying $D_2$, every prime $e$ in the class outside $F$ gives $n=2^e+g_u$. The sequence of these values is strictly increasing across all sufficiently large participating exponents, even when their classes differ: if $e>f$ and $2^f>m$, then $2^e-2^f>m$, whereas the singleton offsets differ by at most $m$. Removing the bounded number of initial coincidences and the bounded number of exponents near $\log_2 X$ that fail the endpoint condition does not affect the leading term. The prime number theorem in each of these reduced classes gives case 5. If no class satisfies $D_2$, only the finite exceptional list, with duplicate integers removed, remains. This proves case 6.

## Prior work and finite checks

- H. Li and H. Pan, [The Romanoff theorem revisited](https://doi.org/10.4064/aa135-2-3), *Acta Arith.* **135** (2008), 137–142 ([open journal PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/82975)), establish the unrestricted positive lower density. Their proof already uses genuine semiprimes in $\mathcal P_2^*$ and supplies the analytic estimates used here, including (5). The additional statements here are the criterion in a fixed progression, the leading constants after counting distinct integers in the four sparser infinite regimes, and the exact finite alternative.
- Z.-W. Sun and S.-M. Yang, [A note on integers of the form $2^n+cp$](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B66E89FBB6C0DA52E33E7438EBF106F2/S0013091500000924a.pdf/div-class-title-a-note-on-integers-of-the-form-2-span-class-sup-span-class-italic-n-span-span-class-italic-cp-span-div.pdf), *Proc. Edinburgh Math. Soc.* **45** (2002), 155–160, consider representability in a particular residue class for variable fixed multiplier $c$ and unrestricted exponent. This overlaps the forced-one-prime form but does not count sparse unions over prime exponents. D. R. Johnston and S. N. Thomas, [The sum of a prime power and an almost prime](https://doi.org/10.1515/forum-2025-0172), *Forum Math.* **38** (2026), 447–466, treat congruence obstructions for a different prime-power family $p^k$ with fixed $k$, and a different almost-prime bound.
- Exact finite checks used the six prime exponents with $2^e<65{,}000$ and enumerated 15,540 semiprimes up to that cutoff, including squares. For every class of every modulus $1\le m\le210$, the checks compared the finite-period table with literal residues (132,930 comparisons), and for nonunit gcds compared the predicted sets with the directly enumerated integer sets (52,446 comparisons). In 9,666 of the nonunit comparisons, an apparent $\Omega(g)=2$ singleton failed the full congruence and was correctly absent. These checks verify finite congruence bookkeeping, not the analytic asymptotics.
