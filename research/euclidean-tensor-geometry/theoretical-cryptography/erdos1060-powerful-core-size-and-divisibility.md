# Size and divisibility bounds for powerful cores in Erdős problem 1060

Author-checked research note, 2026-12-01. This improves a fixed exponent constant in a uniform upper bound; it does not prove the conjectured little-o exponent for the actual number of representations.

For the complementary counting question, see the [multiplicity distribution note](https://github.com/mxym/math/blob/dfb6712ec1e6dc654e2f32cfe61a126a8d2ece53/research/erdos1060-multiplicity-distribution/README.md): it gives an effective square-root-scale law for how many outputs have each multiplicity, not a bound for the largest individual fiber.

Let $h(k)=k\sigma(k)$, and let $f(n)=\#\{k\ge1:h(k)=n\}$. An integer is powerful if each of its prime exponents is at least two, with 1 allowed. Set
$
A(n)=\#\{P:\ P\text{ powerful},\ P\mid n,\ P\le \sqrt n\},\qquad
B(n)=\#\{P:\ P\text{ powerful},\ h(P)\mid n\}.
$
Let $z_*\in(0,1)$ be the root of $z^2+3z^3=3$, and put
$
\kappa=\frac{\log(1+z_*^2+z_*^3)}{3}-\frac{\log z_*}{2}
=0.363270322648\ldots<\frac{\log 3}{3}.
$
Here are the three different conclusions:
1. The size-screened majorant satisfies
$
\max_{1\le n\le x}\log A(n)=(\kappa+o(1))\frac{\log x}{\log\log x}.
$
The same sharp constant holds if the size condition in $A(n)$ is replaced by $h(P)\le n$.
2. For all $n\to\infty$,
$
f(n)\le B(n)\le
\exp\!\left[\left(\kappa-\frac1{130000}+o(1)\right)
\frac{\log n}{\log\log n}\right].
\tag{1}
$
In particular one can take a constant below 0.363263 before an $o(1)$ term.
3. On an explicit infinite sequence of odd n that are themselves in the image of h,
$
B(n)\ \ge\ \exp\!\left[\left(\frac{\log 2}{4}+o(1)\right)
\frac{\log n}{\log\log n}\right].
\tag{2}
$
This disproves the potential sufficient lemma that $B(n)$ has a uniform little-o exponent. It is not a lower bound on $f(n)$.

## 1. Known core reduction

Write a candidate k uniquely as $k=P S$ with P its powerful core and S squarefree and coprime to P. For fixed P, a solution has $h(S)=n/h(P)$; there is at most one such S since h is injective on squarefree integers. For a short proof of injectivity cancel the common squarefree factor between two putative preimages to reduce to coprime squarefree a and b. If both are greater than 1, the largest prime p of $ab$, say dividing a, must divide a factor $q+1$ from $h(b)=\prod_{q\mid b}q(q+1)$ with $q<p$. This forces $p=q+1$, hence $p=3,q=2$. But after cancellation the only nontrivial coprime pair at such primes is 2 and 3, with $h(2)=6\ne12=h(3)$. The case where one is 1 is immediate. Since $h(P)\mid n$ at any actual solution and $h(P)\ge P^2$, this proves
$
f(n)\le B(n)\le A(n).
\tag{3}
$
This is the same injection as Kominers's coloring, retaining $P\le\sqrt n$ for the size-screened result and the stronger $h(P)\mid n$ for the arithmetic improvement.

## 2. The sharp size-screened constant

Put $L=\log n,\ \ell=\log L,\ T=L/\ell,\ \theta=-\log z_*>0$, and define
$
G_a(z)=1+\sum_{e=2}^{a}z^e,\qquad
g=\frac{\log G_3(z_*)}{3}.
$
For each $p\mid n$ write $a_p=v_p(n)$ and $\lambda_p=\log p/\ell$. The full partition function for all powerful divisors is
$
Z=\prod_{p\mid n}G_{a_p}(z_*^{\lambda_p}).
$
The contribution from a divisor P is $e^{-\theta\log P/\ell}$, at least $e^{-\theta T/2}$ if $P\le\sqrt n$. In particular $A(n)\le e^{\theta T/2}Z$ when n is large enough that $\ell>0$.

A fixed gap holds in the single-coordinate partition ratios:
$
a^{-1}\log G_a(z_*)\le g,\qquad
a^{-1}\log G_a(z_*)\le g-\frac1{200}\quad(a\ne3).
\tag{4}
$
Here are rational certificates for the comparisons. We have $z_0=9/10< z_*< z_1=901/1000$ by signs in the cubic. For $a=2,4,5$ set $R=G_3(z_0)^a/G_a(z_1)^3$. Direct rational substitution gives $(R-1)/R>3a/200$ in each case. Then $\log R\ge(R-1)/R$ proves the strict gap. In addition, for $R=G_3(z_0)^2/6$ one has $(R-1)/R>6/200$ by the same rational test. That last bound treats all $a\ge6$, since $G_a(z_*)\le a$ and $(\log a)/a$ decreases for $a\ge3$. For $a=1$ the log ratio is zero, and $g>1/100$ follows already from $G_3(z_0)>2$ and $\log 2\ge1/2$.

Split primes at $U=L/\ell^3$. The sum of $\log G_{a_p}(z_*^{\lambda_p})$ over $p\le U$ is at most $U\log(L/\log 2)=O(L/\ell^2)=o(T)$, by counting all integers up to U. For larger primes $\lambda_p\ge1-o(1)$ uniformly. Differentiating $\log G_a(z_*^\lambda)$ with respect to $\lambda$ gives minus $\theta$ times a weighted average of exponents e in $[0,a]$, so its absolute value is at most $\theta a$; the function is also nonincreasing. By (4), $\log G_{a_p}(z_*^{\lambda_p})\le (g+o(1)) a_p\lambda_p$ for these primes, with uniform error over all $p,a_p$. Since $\sum_p a_p\lambda_p=T$, this gives
$
\log Z\le (g+o(1))T.
\tag{5}
$
The upper bound follows from $\kappa=g+\theta/2$. The same upper bound applies to $h(P)\le n$ because $h(P)\ge P^2$.

For sharpness of the screened majorant, take $n_y=\prod_{p\le y}p^3$, let $m=\pi(y)$, and use the alphabet $\{0,2,3\}$. At $z=z_*$ its weights $w_e=z^e/G_3(z)$ have mean $3/2$, precisely the defining cubic equation. For any fixed $z<z_*$ sufficiently close to it, the mean is strictly below $3/2$, since differentiation with respect to $\log z$ gives the positive variance. Choose integer composition counts for the m primes within $O(1)$ of each $m w_e$, summing to m. By the prime number theorem, $\sum_{p\le y}\log p\sim m\log y$; all words of this composition then have
$
\log P\le (3/2-\eta)m\log y
$
for fixed $\eta>0$ depending on z and all large y. There is slack of a fixed positive fraction of $\log n_y$ relative to $(\log n_y)/2$. The elementary inequality $\sigma(P)/P=\sum_{d\mid P}1/d\le 1+\log P$ shows that even $h(P)\le n_y$ holds for these words for all large y. Their multinomial number is $\exp(m(-\sum_e w_e\log w_e+o(1)))$ by Stirling. Let z increase to $z_*$: the entropy tends to $\log G_3(z_*)-\tfrac32\log z_*=3\kappa$. Since $3m\sim\log n_y/\log\log n_y$, we get the lower bound along $n_y$. To obtain the maximum up to every large x, fix any ε in $(0,1)$, take $y=(1-\epsilon)(\log x)/3$, so $n_y\le x$ eventually, and let ε decrease to zero following the limit in x. The upper bound up to x follows from monotonicity of $L/\log L$ for large L. Finally $\kappa<\log 3/3$ since the mean-$3/2$ tilt is nonuniform and has entropy strictly below $\log 3$.

## 3. A strict improvement from prime-divisor constraints

The following uses actual divisibility, not just a sharper count of the preceding words. Call p active if $p\mid n$, $U<p\le L^2$, and $a_p=3$. Write V for this set and W for the total log weight of other primes:
$
W=\sum_{p\mid n,\ p\notin V}a_p\log p.
$
The proof of (5) with the gap in (4) yields the uniform refinement
$
\log Z\le gT-\frac1{200}\frac{W}{\ell}+o(T).
\tag{6}
$
For the primes at most U, the partition contribution is $o(T)$, although their log weight is not assumed small. Their coefficient can therefore be discounted from g to $g-1/200$. For $p>U$ with $a_p\ne3$, use the gap of (4) and the same derivative bound to obtain $(g-1/200+o(1))a_p\lambda_p$. For $p>L^2$, use $\lambda_p>2$ and $G_{a_p}(z_*^{\lambda_p})\le G_{a_p}(z_*)$ to bound the coefficient by $g/2<g-1/200$. Active primes have the coefficient $g+o(1)$, proving (6) as claimed.

If $W\ge L/100$, already $B(n)\le A(n)\le e^{\theta T/2}Z$ gives an exponent gap of at least $1/20000$ up to $o(1)$. Suppose instead $W<L/100$. There are more than $T/7$ active primes, since their total log weight is $L-W$ and each active prime weighs $3\log p\le6\ell$.

Define a product probability on all powerful divisors by assigning a divisor P the mass $Z^{-1}e^{-\theta\log P/\ell}$. Write $\mathcal B=\{P: P\text{ powerful},\ h(P)\mid n\}$; these P are all divisors of n. The size condition gives
$
B(n)\le e^{\theta T/2}Z\,\Pr(\mathcal B).
\tag{7}
$
For $p\in V$, the independent selection indicators $X_p=1_{\{v_p(P)=3\}}$ have probabilities at least $z_*^6/3>1/6$: $\lambda_p\le2$, and each of the three partition terms is at most 1. We will bound $\Pr(\mathcal B)$.

For every $p\in V$ having some prime factor $q\in V$ of $\sigma(p^3)$, choose one such q and draw a directed edge $p\to q$. Choices depend on n, not on the selected divisor P. There is no loop since $\sigma(p^3)\equiv1\bmod p$, and each vertex has at most one outgoing edge. If p has no such edge and $X_p=1$, then its entire $\sigma(p^3)$ contributes to the prime exponents outside V in $\sigma(P)$. For $P\in\mathcal B$ the log total of these selected factors is at most W because $\sigma(P)\mid n$ and $\sigma$ is multiplicative on the distinct prime powers. As $\log\sigma(p^3)\ge3\log p\ge 3(0.99)\ell$ for all large n, there can be at most $T/250$ such selections.

- If at least half the active vertices have no edge, there are at least $T/14$ of them. For a sum S of s of the independent indicators with individual probabilities at least $1/6$, $\mathbb{E}e^{-S}\le e^{-(1-e^{-1})s/6}$. With $s\ge T/14$ and $1-e^{-1}>3/5$, Markov's inequality gives
$
\Pr(S\le T/250)\le e^{T/250-(1-e^{-1})T/84}
\le e^{-T/400}.
$
- Otherwise there are at least $T/14$ edges. For $P\in\mathcal B$, any active target q can have at most three selected incoming sources, since each contributes a q factor to $\sigma(P)$ and $v_q(n)=3$. Also if q is itself selected, none of its incoming sources may be selected because $q^3\mid P$ already uses all capacity of q in $h(P)$.
  If at least half the edges go to targets of indegree at least 60, group the source vertices by their targets. The groups are disjoint because each source chose one edge. For a group of size $d\ge60$, the probability of at most three selected sources is at most $e^{3-d/10}\le e^{-d/20}$, by the same Markov estimate. Independence across groups gives at most $e^{-T/560}$.
  If at least half go to targets of indegree less than 60, keep only these edges. In this graph every in-degree is at most 59 and every out-degree at most 1. Greedy selection of edges with pairwise disjoint endpoints keeps at least a $1/120$ fraction of the directed edges (an edge can remove at most 120 edges meeting its endpoints, even with reverse pairs). There are thus at least $T/3360$ independent selected-edge constraints. Each forbids both endpoints being selected, so the probability is at most $(1-1/36)^{T/3360}\le e^{-T/120960}$.

In all cases with $W<L/100$, (7) and (5) give the exponent gap at least $1/120960$ up to $o(1)$. Combining with the other range, weakening the constant to $1/130000$, proves (1). Independence is used only for the reference product probability, not for factors or cores distributed conditional on divisibility.

## 4. A counterexample to a little-o bound for $B(n)$

For $y\to\infty$, take $Q_y=\prod_{3\le p\le y}p^2$ and $n_y=h(Q_y)$. This n is odd and $f(n_y)\ge1$. For every subset of the primes in that product, its subproduct $P=\prod p^2$ is powerful and $h(P)\mid n_y$ by multiplicativity. The map from subsets to P is injective; no coprimality between the values $h(p^2)$ is needed for their selected product to divide the whole product. Thus $B(n_y)\ge 2^{\pi(y)-1}$. Also
$
\log n_y
=\sum_{3\le p\le y}\log\bigl[p^2(p^2+p+1)\bigr]
=4\vartheta(y)+O(\log y)\sim4y
$
using $\log(1+1/p+1/p^2)=O(1/p)$ and the crude harmonic bound. This proves (2). The failure of that reduction is specific: $h(P)\mid n$ does not guarantee that $n/h(P)$ comes from a squarefree tail coprime to P. The displayed lower bound does not count any such unidentified tails.

## 5. Sources and checks

The original estimate is [Erdős problem 1060](https://www.erdosproblems.com/1060), cited to Guy's *Unsolved Problems in Number Theory*, B11. [Noppakaew–Pongsriiam, *Product of Some Polynomials and Arithmetic Functions*, J. Integer Seq. 26 (2023), Theorem 12](https://cs.uwaterloo.ca/journals/JIS/VOL26/Pongsriiam/pong43.pdf#page=10) prove the squarefree input in a more general form; their discussion cites Erdős, whose [1959 sum-of-divisors paper](https://doi.org/10.4064/aa-5-2-171-177) proves a related fixed-abundancy property. Their Questions 27–28 address $x\sigma(x)$. [Scott Duke Kominers, *On the Number of Solutions of $k\sigma(k)=n$*, Theorem 1.2, Corollary 1.3, Proposition 3.2 and Remark 4.3](https://scottkom.com/assets/articles/Kominers_ksigmak.pdf) gives $\prod v_p(n)$, its sharp exponent $(\log3)/3$, and the coloring, as well as the elementary size inequality used in computational cutoffs. The present comparison is an asymptotic refinement using that size bound and then genuinely using prime-exponent capacity. It does not re-evaluate the prior census. The [Erdős Problem a Day research report for #1060, §§2–3 and §6](https://www.erdosproblemaday.com/report/1060) formulates the powerful-core bijection, gives a separate better bound in the odd-target case, and identifies a little-o bound on $B(n)$ in equation (6.2) as one possible sufficient missing lemma. Section 4 above proves that exact sufficient candidate false, not the conjecture for $f(n)$. No priority is claimed beyond the source scope just stated.

Finite checks, separate from proof: exact rational arithmetic verifies every certificate in (4), the numerical Markov margins, and $z_0^6/3>1/6$. A direct divisor-sum table for $k\le\lfloor\sqrt{20000}\rfloor$ gives all actual fibers for $n\le20000$; an independent enumeration of powerful numbers in that same range of k checks the nested counts in (3) for all 20,000 targets and distinct powerful cores within every fiber. For the first ten odd primes and all prefix lengths 1 through 10, the subset-product divisibilities in §4 were checked in all 2,046 instances. Finally, 1,000 finite directed sets from Python Random(1060), with 2 through 229 vertices, each vertex independently mapping to one other vertex or to no vertex uniformly, checked the greedy matching bound after discarding edges into targets of indegree at least 60. These are finite consistency checks, not evidence for optimal constants for B or f.
