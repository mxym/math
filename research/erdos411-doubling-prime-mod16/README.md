# A complete prime residue branch of the Erdős–Graham doubling problem

**Research note.** This is a partial, unconditional result for [Erdős problem #411](https://www.erdosproblems.com/411), not a classification of all doubling orbits. The proof uses the classical Rosser–Schoenfeld totient estimate. The small finite check at the end is separate from the proof. This note is not externally refereed.

Let $g(n)=n+\varphi(n)$, where $\varphi$ is Euler's totient, and let $g^r$ denote iteration. All logarithms are natural. Write $v_q$ for the $q$-adic valuation.

**Theorem.** Let $p\equiv 7\pmod 8$ be prime, and let $t,r\geq 1$ be integers satisfying
$$
g^r(2p^t)=4p^t.
\tag{1}
$$
Then:

1. If $p\equiv 7\pmod {16}$, the only solution is $(p,t,r)=(7,1,2)$.
2. Always $t\leq r-1$. For $p\geq 71$ one has $r-1<\log\log p+2$. As $p\to\infty$ along solutions, uniformly in $t,r$,
   $$
   r-1\leq \big(e^\gamma\log(4/3)+o(1)\big)\log\log p,
   \tag{2}
   $$
   where $\gamma$ is Euler's constant.
3. For a fixed integer $k\geq 3$, let $C_{k-1}$ be the product of $(1-1/\ell)$ over the $k-1$ smallest odd primes $\ell$. Along solutions with $v_2(p+1)=k+1$, the coefficient on the right of (2) can be replaced by
   $$
   e^\gamma\left[\log(4/3)-\log(1+C_{k-1}/2)\right]+o(1).
   \tag{3}
   $$
   For $k=3$ one can use the smaller coefficient $e^\gamma\log(28/27)+o(1)$. These are necessary bounds, not existence results.

Part 1 exhausts the $p\equiv 7\pmod {16}$ branch of the known prime-power reduction, with no bound on the iterate or the prime-power exponent. The proof does not exhaust $p\equiv 15\pmod {16}$, nor does it classify initial values whose orbits enter a doubling cycle only later.

## 1. Reduction to the increasing odd-part segment

For an odd positive integer $m$ and $a\geq 1$, multiplicativity gives
$$
g(2^a m)=2^{a-1}(2m+\varphi(m)).
$$
Here $\operatorname{oddpart}(u)=u/2^{v_2(u)}$, so the normalized map is $H(m)=\operatorname{oddpart}(2m+\varphi(m))$. The change in the exponent of 2 on this edge is $v_2(2m+\varphi(m))-1$.

For context, suppose an orbit has $g^{j+r}(n)=2g^j(n)$ for all sufficiently large $j$. Once a state is above 2, parity is preserved, so this tail is even. For every even $x$, $g(2x)=2g(x)$, and a single exact within-tail doubling equality propagates to later starting states. If the normalized tail contains 1 or 3, it lies on the cycle $1\leftrightarrow3$ from that entry onward. For powers of 2 at least 4 the resulting two-step scale is 2, and strict increase of the actual orbit implies $r=2$ there.

Otherwise, for every odd part $m>1$ the exponent change is nonnegative. It is zero if $4\mid\varphi(m)$, in which case $H(m)=m+\varphi(m)/2$. The other possibility is $v_2(\varphi(m))=1$, which by the totient product formula means $m=p^t$ with prime $p\equiv3\pmod4$. Its exponent change is $v_2(3p-1)-1\geq 1$. Summing the exponent changes over the return gives 1. Thus there is exactly one positive change, and it equals 1. It occurs at a prime power $p^t$ with $p\equiv7\pmod8$. Starting there and dividing out the common even scaling gives (1). This normalization is the known reduction; the proof below concerns what (1) forces.

Conversely, in (1) the odd part cannot visit 1 or 3 during the return, since $\{1,3\}$ is closed under $H$ and the final odd part is $p^t\geq7$. Hence the first edge is the only positive exponent change, and the others have change zero. Put $M=p^t$, $R=r-1$ and write
$$
x_0=p^{t-1}(3p-1)/4,\qquad
x_{i+1}=x_i+\varphi(x_i)/2\quad(0\leq i<R),\qquad
x_R=M.
\tag{4}
$$
Here $R\geq1$, $4\mid\varphi(x_i)$ for $i<R$, and $M/2<x_0<M$. Also $3\nmid x_0$. The sum of increments and the product of growth factors give two exact identities:
$$
\sum_{i=0}^{R-1}\varphi(x_i)=p^{t-1}(p+1)/2,\qquad
\prod_{i=0}^{R-1}\left(1+\frac{\varphi(x_i)}{2x_i}\right)
=\frac{4p}{3p-1}.
\tag{5}
$$

## 2. Exponent and length bounds

For any odd prime $q$ dividing a state $n$, both $n$ and $\varphi(n)$ are divisible by $q^{v_q(n)-1}$. Thus $v_q$ decreases by at most one in a single $g$ step. This remains true on odd parts since removing factors of 2 does not change $v_q$. If $t\geq r$, then each of the $r$ pre-return states of the actual orbit in (1) is divisible by $p$. Each of their totients is divisible by $p-1$. Telescoping (1) would give $p-1\mid 2p^t$, impossible since $p\geq 7$. This proves $t\leq R$. Also, because $x_R=p^t$, every non-$p$ prime divisor of any $x_i$ has exponent at most $R$.

For $p\geq71$ put $L=\log\log p>\log4$. For $0\leq i<R$ we have
$$
L\leq\log\log(2x_i)\leq L+\log(t+1)\leq L+\log(R+1).
$$
The middle bound follows from $2x_i\leq 2p^t\leq p^{t+1}$. [Rosser–Schoenfeld, Theorem 15, (3.41)–(3.42)](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-6/issue-1/Approximate-formulas-for-some-functions-of-prime-numbers/10.1215/ijm/1255631807.pdf#page=9) gives $n/\varphi(n)<e^\gamma\log\log n+2.51/\log\log n$ for $n\geq3$, including its exceptional primorial. Since $\varphi(2x_i)=\varphi(x_i)$, $e^\gamma<2$ and $2.51/\log4<2$, this gives
$$
\frac{2x_i}{\varphi(x_i)}<G:=2\big(L+\log(R+1)\big)+2 .
\tag{6}
$$
The logarithm of the product in (5) is less than $3/10$: indeed $4p/(3p-1)\leq 71/53<1+0.3+(0.3)^2/2<e^{0.3}$. Since $\log(1+1/G)>1/(G+1)$, we obtain
$$
R<0.6\big(L+\log(R+1)\big)+0.9 .
$$
It follows that $R<L+2$. Otherwise, the function $y-0.6\log(y+1)$ is increasing for $y\geq 0$, and the inequality would imply $0.4L+1.1<0.6\log(L+3)$. This is false for $L\geq1$, by the value at 1 and the derivative.

For (2), return to the original Rosser–Schoenfeld bound. From $t\leq R<L+2$, one has $\log\log(2x_i)=L+O(\log(L+3))$ uniformly in $t,r,i$. Hence uniformly each logarithm of a growth factor in (5) is at least $(e^{-\gamma}+o(1))/L$. Their sum is $\log(4/3)+O(1/p)$, which yields (2).

## 3. The class $p\equiv 7\pmod {16}$

Assume first $p\geq71$. The right-hand sum in (5) has 2-adic valuation exactly 2. All summands have valuation at least 2, so at least one has valuation exactly 2; fix its index $i$. Then $x_i$ has at most two distinct odd prime factors, because each contributes at least one to $v_2(\varphi(x_i))$.

If $3\nmid x_i$, its totient ratio is at least $(1-1/5)(1-1/7)=24/35$. This step alone overshoots: using (4),
$$
\frac{x_{i+1}}{M}
\geq \frac{x_0}{M}\frac{47}{35}
=\frac{(3-1/p)47}{140}>1
$$
for $p>47$.

If $3\mid x_i$, the valuation 2 forces $x_i=3^a q^b$ with $a,b\geq1$ and a prime $q\geq7$ congruent to 3 modulo 4. In fact, a power of 3 alone would give valuation 1, and $v_2(q-1)=1$ is needed for the second prime. Because $3\nmid x_0$, $i\geq1$ and there is at least one other growth step. The distinguished growth factor is $(4-1/q)/3$. If $q\ne p$, both $a,b\leq R$ by §2. Then $M/2<x_i\leq (3q)^R$, so
$$
q>\frac{1}{3}\exp\!\left(\frac{\log p-\log2}{R}\right).
\tag{7}
$$
There is no need to bound $b$ if $q=p$.

From (6) and the extra step, a contradiction follows if
$$
\frac{x_R}{M}>
\left(1-\frac{1}{3p}\right)
\left(1-\frac{1}{4q}\right)\left(1+\frac{1}{G}\right)>1 .
\tag{8}
$$
The first inequality follows by multiplying the initial ratio $x_0/M=(3-1/p)/4$, the distinguished factor and the strict lower bound for another factor. For the second inequality, it suffices to show
$$
(G+1)\left(\frac{1}{3p}+\frac{1}{4q}\right)<1 .
\tag{9}
$$
Indeed $(1-u)(1-v)\geq1-u-v$. If $L\leq4$, then $G+1<15$ by $R<L+2$ and $\log7<2$, whereas $1/(3p)+1/(4q)<1/20$ by $p\geq71$ and $q\geq7$. If $L\geq4$, then
$$
\frac{e^L-\log2}{L+2}\geq 2L,
$$
because $e^L-\log2-2L(L+2)$ is positive at $L=4$ and has positive derivative $e^L-4L-4$ thereafter. Equation (7) now implies $q\geq e^{2L}/3$, also true if $q=p=\exp(e^L)$. We have $p\geq e^{2L}$ and $G+1\leq5L$ by $R<L+2$, $\log(L+3)\leq L$, and $L\geq4$. The left-hand side of (9) is thus at most $6Le^{-2L}\leq24e^{-8}<1$. This proves the contradiction for every $p\geq71$ in this class.

The remaining primes in the class below 71 are 7 and 23. If $p=23$, then $x_0=17\cdot23^{t-1}$, so its first growth step is at least $(567/529)M>M$, using $\varphi(x_0)/x_0\geq(16/17)(22/23)$. If $p=7$ and $t=1$, the segment is $5\to7$ and the unnormalized orbit is $14\to20\to28$. If $p=7$ and $t\geq2$, the first growing step gives $x_1=47\cdot7^{t-2}<49\cdot7^{t-2}=M$. Another growing step must overshoot: $\varphi(x_1)\geq(276/7)7^{t-2}>4\cdot7^{t-2}$. This finishes part 1.

## 4. Reserving one growth factor for fixed valuation

If $v_2(p+1)=k+1$, (5) forces at least one $\varphi(x_i)$ with $v_2(\varphi(x_i))\leq k$. Its index may vary with the solution. It has at most $k$ distinct prime divisors. Write $P$ for the largest prime divisor of this $x_i$. If $p\mid x_i$, then $P\geq p$. If not, all its prime exponents are at most $R$, so $p/2<x_i\leq P^{kR}$ and $P>(p/2)^{1/(kR)}$. In either case $P\to\infty$ uniformly over these solutions for fixed $k$, by §2. The totient product formula therefore gives
$$
\frac{\varphi(x_i)}{x_i}\geq (1-1/P)C_{k-1}.
$$
When $k=3$ and $x_i$ has three distinct prime factors, every one is $3\bmod4$ because each must contribute exactly one to the valuation. The remaining two factors after discarding $P$ consequently give at least $(1-1/3)(1-1/7)=4/7$. If there are fewer than three distinct primes, the product after discarding $P$ is at least $2/3$. Thus one can take $4/7$ in place of $C_2$.

Subtract the logarithm of this distinguished growth factor from the total budget in (5), and use the uniform lower bound from §2 on the other $R-1$ factors. This proves (3), with $4/7$ giving the stated $\log(28/27)$ in the case $k=3$. The difference between $R$ and $R-1$ is absorbed into $o(1)\log\log p$.

## Relation to prior work and a check

- The question is in Erdős and Graham, [*Old and New Problems and Results in Combinatorial Number Theory*](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf), 1980, printed p. 81. The normalized drift-one reduction described in §1 is attributed to Stijn Cambie in the [working report on #411, §3](https://erdosproblemaday.com/report/411). That report also gives an exact finite search for prime-power candidates and treats transient earlier states. Neither that reduction nor the example $14\to20\to28$ is claimed here as new.
- For $r=2$, [Steinerberger's theorem](https://arxiv.org/html/2504.08023v1) gives six explicit odd parts and reduces any residual case to $\varphi((3p-1)/4)=(p+1)/2$. [Hercher's Theorem 10](https://arxiv.org/html/2504.19915v1) classifies the associated equation $\varphi(u)=2(u+1)/3$ for at most four distinct prime factors. In particular, the $r=2$ subcase of part 1 already follows from these results: the residual $u=(3p-1)/4$ would have $v_2(\varphi(u))=2$, but of Hercher's four possibilities only $u=5$ has that valuation. The increment of part 1 is its uniform exclusion for arbitrary $r,t$. The broader multiplier catalogues are not classifications of the precise multiplier 2 at arbitrary heights or lengths. The checked sources did not supply this all-length residue branch or the uniform bounds above; this is a limited literature check, not a priority claim.
- Separately from the proof, a finite consistency check used all primes $p\equiv7\bmod8$ up to 2000, with $t=1,2$, and additionally $t=3$ for $p\leq400$. The 176 pairs comprised 90 in residue 7 modulo 16 and 86 in residue 15 modulo 16. For each pair, iterating the full positive-integer map from $2p^t$ until hitting or exceeding $4p^t$ agreed with the normalized test (4) up to equality, overshoot or a second positive drift. The only equalities were $(p,t,r)=(7,1,2),(47,1,2)$. No inference above uses this check.
