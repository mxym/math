# When all divisors form a Sidon set: density and the two-prime obstruction

Research note with proof. A set is Sidon here if all unordered two-term sums, **including a repeated summand**, are distinct. Write $D(n)$ for the set of positive divisors of $n$ and $P^+(n)$ for its largest prime factor, with $P^+(1)=1$. Call an integer $y$-rough if all its prime factors exceed $y$.

## Results

1. The integers for which $D(n)$ is Sidon have a natural density strictly between zero and one. In fact, the reciprocals of the divisibility-minimal failures have finite sum. If the avoidance condition is truncated to minimal failures of size at most $X$, then the density error is
   $$
      O\!\left((\log X)^8\exp(-\sqrt{\log X})\right).
   $$
2. Let $\Delta(y)$ be the relative natural density of failures among $y$-rough integers, taking the counting limit with $y$ fixed. Then, for $y\to\infty$,
   $$
   \Delta(y)=
      \sum_{\substack{p>y\\p,\;2p-1\ {\rm prime}}}\frac{1}{p(2p-1)}
      +\Theta\!\left(\frac{1}{y(\log y)^3}\right).
   \tag{1}
   $$
   The remainder in (1) is positive, bounded above and below by positive constants times the displayed scale. The two-prime sum is $O(1/(y(\log y)^2))$ by the upper-bound sieve. No asymptotic or lower bound for that prime-pair term is assumed.

The divisibility-minimal failures are tabulated in [OEIS A398433](https://oeis.org/A398433). This is not the distinct-divisor subset-sum problem: for example $D(15)$ fails the present test by $1+5=3+3$, while all its ordinary subset sums are distinct. Compare Erdős, [*Some extremal problems in combinatorial number theory*](https://www.renyi.hu/~p_erdos/1970-21.pdf), §3, for the largest-prime deletion method in the subset-sum setting, and the [earlier subset-sum note](../efficient-divisor-subset-sums-first-failure/README.md) for its logarithmic first-failure tail. Neither distinct-subset-sum criterion substitutes for (1).

## 1. Normalized witnesses and their reciprocal sum

Normalize a nontrivial equality $a+b=c+d$ of divisors by dividing all four terms by their common gcd. The new terms are still divisors of the original integer, have gcd one, and form distinct unordered pairs. Their least common multiple is a **witness** $m$; let $\mathcal W$ be the set of all such witnesses. Failure for $n$ is equivalent to containing a witness as a divisor. In particular every divisibility-minimal failure belongs to $\mathcal W$.

Write $m=p^eM$, where $p=P^+(m)$, $e\ge1$, and $p\nmid M$. The four terms in a witness relation have the form $T_i p^{e_i}$ with $T_i\mid M$, $0\le e_i\le e$, and maximal $e_i=e$. For fixed $M$, $T_i$ and $e_i$, the polynomial
$$
T_1 Z^{e_1}+T_2 Z^{e_2}-T_3 Z^{e_3}-T_4 Z^{e_4}
$$
is nonzero. If only one exponent group were used, that exponent would have to be positive, contrary to normalization. If the polynomial vanished identically and two or more groups were used, every occupied group would need a term from each side. There would therefore be exactly two groups, each with one term from each side, with identical coefficients. That is a trivial pair equality. The polynomial has degree at most $e$, so there are at most $e$ choices for $p$.

For $Y\ge3$ this proves
$$
\begin{aligned}
\sum_{\substack{m\in\mathcal W\\Y\le P^+(m)<2Y}}\frac1m
 &\le
 \sum_{P^+(M)<2Y}\frac{\tau(M)^4}{M}
      \sum_{e\ge1}\frac{e(e+1)^4}{Y^e}\\
 &\ll \frac{(\log Y)^{16}}Y .
\end{aligned}
\tag{2}
$$
The Euler product for the $M$-sum has factors $1+16/q+O(q^{-2})$. Dyadic summation proves convergence and the same order upper bound for the reciprocal sum over $P^+(m)\ge Y$.

For fixed finite witness sets their unions of multiples are periodic. The error in ignoring any witness family is at most the sum of its reciprocals, uniformly in the counting endpoint. This proves existence of the unconditional density and, for every fixed $y$, the relative density on $y$-rough integers. In fact, a finite set of divisibility conditions involving only primes greater than $y$ has the same probability under the latter relative density: it is independent of avoidance of the finitely many primes at most $y$. This follows by the Chinese remainder theorem. In particular, the relative probability of containing a given $y$-rough witness is $1/m$ and the joint probability for a pair of witnesses is the reciprocal of their least common multiple. Countable unions in this proof are justified by (2), or by the same uniform finite-tail argument.

For the size truncation, choose $Y=\exp(\sqrt{\log X})$ and use (2) for $P^+(m)\ge Y$. The reciprocal sum for all integers $m>X$ with $P^+(m)<Y$, even without the witness restriction, is bounded by
$$
X^{-1/\log Y}\prod_{q<Y}(1-q^{-1+1/\log Y})^{-1}
 \ll (\log Y)\exp(-\log X/\log Y).
$$
For this Euler estimate, $q^{1/\log Y}\le e$ and
$\sum_{q<Y}(q^{1/\log Y}-1)/q\ll (\log Y)^{-1}\sum_{q<Y}(\log q)/q\ll1$.
Together these bounds give the stated size error.

## 2. Rough witnesses with repeated factors or at least four distinct primes

Work with $y$ large. In the block $Y=2^j y$, $j\ge0$, restrict the cofactor $M$ in (2) to primes in $(y,2Y)$. Put
$$
w(q)=\sum_{a\ge1}(a+1)^4q^{-a},\qquad W_j=\sum_{y<q<2Y}w(q).
$$
Then $W_j\ll(j+1)/\log y$ by the dyadic prime upper bound, and the cofactor Euler product is at most $e^{W_j}$. If at least $k$ distinct primes must divide $M$, its weighted cofactor sum is at most $e^{W_j}W_j^k/k!$: mark a $k$-subset of those primes and sum the remaining Euler factors. Thus witnesses with at least four distinct prime factors cost at most
$$
\sum_{j\ge0}\frac{e^{W_j}W_j^3}{2^j y}\ll \frac1{y(\log y)^3}.
\tag{3}
$$
These geometric sums are uniform for $y$ large since $e^{W_j}\le \exp(C(j+1)/\log y)$.

If the largest prime has exponent at least two, the inner sum in (2) starts at $e=2$ and is $O(Y^{-2})$. Otherwise a repeated prime factor occurs in $M$; mark it and bound its contribution by $e^{W_j}\sum_{q>y}\sum_{a\ge2}(a+1)^4q^{-a}\ll e^{W_j}/y$. After summing over $j$, all nonsquarefree witnesses contribute $O(y^{-2})$. Finally, even without any restriction on support, witnesses with $P^+(m)>y(\log y)^5$ contribute $O(1/(y(\log y)^5))$: in (2) use the restricted Euler bound $e^{W_j}$ and sum the geometric tail from $2^j\asymp(\log y)^5$. The starting exponential factor is $O(1)$ because $j=O(\log\log y)$ there.

## 3. Squarefree witnesses on two or three primes

A prime power with prime at least three is Sidon, by base-prime digits for a sum of two powers. For primes $y<p<q$, the sums involving $pq$ in $D(pq)=\{1,p,q,pq\}$ are distinct and exceed all sums not involving $pq$. Among $\{1,p,q\}$ the only possible collision is $1+q=2p$. This is exactly the two-prime term $S_2(y)$ of (1).

For a squarefree witness on three primes $p,q,r$, it suffices by §2 to take all three in $(y,U]$, where $U=y(\log y)^5$. For $y$ large, a product of three primes dominates the sum of any two distinct terms of degree at most two (indeed it exceeds twice each two-prime divisor). It cannot occur in a nontrivial relation. A quadratic term is greater than $y^2>2U$, so when a quadratic term occurs some quadratic term must occur on the other side. Further, a prime cannot occur in all four normalized terms, nor in exactly three: reducing modulo that prime would leave one nonzero term. With occurrences counted with multiplicity, the resulting cases are as follows.

* **No quadratic term.** Using all three primes, the only possible patterns are $p+q=2r$ and $p+q=r+1$ up to relabeling.
* **Two quadratic terms.** They are on opposite sides; write them as $pq$ and $pr$, with $q>r$. Neither remaining term involves $p$, and their difference is positive and lies in $\{q-r,q-1,r-1\}$. The first alternative cannot equal $p(q-r)$, so $p(q-r)=q-1$ or $p(q-r)=r-1$. For fixed $p$ and $d=q-r\le U/y$, there are at most two possibilities. Even ignoring primality this makes $O(U^2/y)$ triples, contributing $O(U^2/y^4)=o(1/(y(\log y)^3))$ after reciprocal weighting.
* **Three quadratic terms.** They must be the three distinct pair-products. A repeated one would share a prime with the third term, creating at least three occurrences of that prime. Every prime already occurs twice, so the remaining term must be $1$. Relabeling gives $p(q+r)=qr+1$, equivalently $(q-p)(r-p)=p^2-1$. The divisor bound gives $O_\epsilon(U^{1+\epsilon})$ triples, also negligible after division by $y^3$, for example with fixed $\epsilon=1/4$.
* **Four quadratic terms** are impossible: eight prime occurrences on only three primes force at least three occurrences of one prime.

For the first case, sort the primes so the smallest is in a dyadic interval of size $X$ and the largest in one of size $Y$, with $X,Y\ge y$ and $X\ll Y$. The middle prime has size comparable to $Y$ in either family. Parameterizing by the smallest and middle primes gives the linear forms $u,v,2v-u$ or $u,v,u+v-1$. The rectangular Selberg bound of §5 gives $O(XY/(\log y)^3)$ solutions. The weight per solution is $O(1/(XY^2))$. For fixed $Y=2^j y$ there are $O(j+1)$ choices of the box for $X$, so the total reciprocal weight for both families is
$$
O\!\left(\sum_{j\ge0}\frac{j+1}{2^j y(\log y)^3}\right)
=O\!\left(\frac1{y(\log y)^3}\right).
\tag{4}
$$
Equations (3)–(4) and the other cases prove the upper bound in (1).

## 4. The positive residual term

Let $E_2$ be the union of the divisibility events for pairs $\{p,2p-1\}$. Each such pair has at most two other pairs sharing a prime, since the map $p\mapsto 2p-1$ is injective and strictly increasing in the range here. Overlapping pairs therefore contribute $O(\sum_{n>y} n^{-3})=O(y^{-2})$ to the sum of pairwise intersection probabilities. Disjoint pairs contribute at most the square of $S_2(y)=O(1/y)$, even without the sieve. Hence
$$
\Pr(E_2)=S_2(y)+O(y^{-2}).
\tag{5}
$$
All probabilities in this section mean relative natural density on $y$-rough integers.

There are $\gg y^2/(\log y)^3$ three-prime arithmetic progressions with all terms in $(5y/4,7y/4)$, and with positive common difference of fixed order $y$. This is the complexity-one case of the main theorem of Green and Tao, [*Linear equations in primes*](https://doi.org/10.4007/annals.2010.171.1753), applied to $(u,u+v,u+2v)$ on a fixed convex region scaled by $y$; the classical three-term result is due to van der Corput. One can take, for example, $u/y$ in $(1.30,1.35)$ and $v/y$ in $(0.10,0.15)$. The local factors are positive: $2$ at $2$, $3/4$ at $3$, and $1-1/(\ell-1)^2$ for $\ell>3$, so their product is positive. The von Mangoldt formulation gives the stated unweighted lower bound: proper prime powers affect at most $O(y^{3/2})$ parameter pairs, with weights $O((\log y)^3)$.

Each progression is a witness with three distinct primes. Its product determines the unordered progression uniquely, and the sum of their reciprocal products is $\gg1/(y(\log y)^3)$. Two different progressions can be disjoint, share one prime, or share two. The rough bounds for the numbers of ordered pairs in these types are respectively $O(y^4)$, $O(y^3)$, and $O(y^2)$: for one shared entry there are $O(y)$ choices of the shared entry and $O(y)$ possibilities for each progression containing it, and two prescribed entries occur together in only $O(1)$ progressions. Reciprocal least common multiples in the three cases are $O(y^{-6})$, $O(y^{-5})$, and $O(y^{-4})$. Therefore all pairwise intersections cost $O(y^{-2})$.

No progression in the chosen interval contains both primes of a two-prime witness, because the ratio across the interval is strictly smaller than $2$ and $q=2p-1$ cannot occur there for large $y$. A progression shares just one prime with at most six of the two-prime witnesses, whose remaining prime exceeds $y$. These shared-prime intersections cost at most $O(1/y)$ times the sum of reciprocal progression products, hence $O(y^{-2})$. The disjoint intersections are bounded by that sum times $S_2(y)$, also $O(y^{-2})$. Applying the first two terms of inclusion–exclusion to these events and using (5) gives
$$
\Delta(y)\ge S_2(y)+\frac{c}{y(\log y)^3}
$$
for an absolute $c>0$ and all sufficiently large $y$. This proves (1). In particular $\Delta(y)\to0$, so for any sufficiently large fixed $y$ a positive fraction of the positive-density set of $y$-rough integers is Sidon. The unconditional density is strictly less than one because every multiple of $6$ fails by $1+3=2+2$.

## 5. The sieve bounds used above

For completeness, consider a rectangle of side lengths $O(X)$ and $O(Y)$, with $X,Y\ge y$, and either triple of linear forms in §3. For a prime $\ell\ge5$, the product vanishes on $\rho(\ell)=3\ell+O(1)$ residue pairs modulo $\ell$. The lines have distinct directions, so their intersections affect only the $O(1)$ term. For squarefree $d$ supported on primes at least five, $\rho(d)$ is multiplicative by CRT, and the count in the rectangle with $d$ dividing the product is
$$
\frac{\rho(d)}{d^2}\operatorname{area}(\text{rectangle})
 +O\!\left(\rho(d)\left(\frac{X+Y}{d}+1\right)\right).
$$
Take $R=y^{1/20}$. Use the Selberg upper weight $(\sum_{d\mid\prod L_i}\lambda_d)^2$, with $\lambda_1=1$ and squarefree $d\le R$ supported on primes at least five. An actual prime triple with all entries greater than $y$ receives weight $1$. Write $g(d)=\rho(d)/d^2$ and $h(p)=g(p)/(1-g(p))$, extended multiplicatively on squarefree integers. The quadratic main form is
$$
\sum_{d,e}\lambda_d\lambda_e g([d,e])
=\sum_{l}\frac{z_l^2}{h(l)},\qquad
z_l=\sum_{d:\,l\mid d}\lambda_d g(d).
$$
This follows from $1/g((d,e))=\sum_{l\mid(d,e)}1/h(l)$. The constraint is $\sum_l\mu(l)z_l=1$. Set $z_l=\mu(l)h(l)/H(R)$ for allowed $l\le R$, with $H(R)=\sum_{l\le R}h(l)$ restricted to those $l$. Divisibility inversion gives the desired $\lambda$, with $|\lambda_d|\le \prod_{p\mid d}(1-g(p))^{-1}\le d$, and main form $1/H(R)$. Since $\rho([d,e])\le[d,e]^2$ and $[d,e]\le R^2$, the total rectangle error is $O(R^6(X+Y)+R^8)$.

Here $H(R)\gg(\log R)^3$. Indeed, the product over $5\le p\le R^\eta$ of $(1+h(p))$ is of that order for fixed $\eta>0$, since $h(p)=3/p+O(p^{-2})$. Under the independent measure that includes each such prime with probability $h(p)/(1+h(p))$, the expected log of the product of included primes is $O(\eta\log R)$. Choose a fixed sufficiently small $\eta$ so that the expected log is at most $\tfrac12\log R$. By Markov at least half of the product mass is on $l\le R$. This gives the claimed main bound, and the rectangle error is smaller, since $\min(X,Y)\ge y$.

The same one-variable calculation, with $\rho(\ell)=2$ for the forms $u,2u-1$, gives $O(Y/(\log Y)^2)$ prime pairs in $Y\le u<2Y$. In one variable the residue-count error is $O(\rho(d))$, and $H(R)\gg(\log R)^2$ by exactly the same argument. Dyadic summation after weighting by $1/[u(2u-1)]$ gives the asserted upper bound for $S_2(y)$. This is the classical Selberg upper-bound sieve; its main form and the error needed for the non-square rectangles have been included above to make the range explicit.
