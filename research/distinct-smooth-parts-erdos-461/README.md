# Mean and concentration of distinct smooth parts in a length-$t$ window

Research note with a written proof and exact finite checks. This version has not received independent whole-proof review or external peer review.

For integers $n\ge0$, $t\ge1$, let
$$
s_t(m)=\prod_{p<t}p^{v_p(m)},\qquad
f(n,t)=\big|\{s_t(n+1),\ldots,s_t(n+t)\}\big|.
$$
The convention is that a prime equal to $t$ is **not** included. Take $n$ uniformly over a full period of $f(n,t)$, or equivalently interpret probabilities and expectations as natural densities and means over the starting positions, with $t$ fixed. Write $\gamma$ for Euler's constant and use natural logarithms.

**Theorem.** As $t\to\infty$ through integers,
$$
\mathbb E_n f(n,t)
=(1-e^{-\gamma})t+
\frac{e^{-\gamma}t}{\log t}\big(\log\log t+1-\gamma\big)
+o(t/\log t).                                                    \tag{1}
$$
There is an absolute $c>0$ such that, for every fixed $0<\varepsilon<1/10$ and all sufficiently large $t$ depending on $\varepsilon$,
$$
\Pr_n\left(\left|\frac{f(n,t)}t-(1-e^{-\gamma})\right|>\varepsilon\right)
\le 2\exp\!\left(-c\varepsilon^2 t^{\varepsilon^2/256}\right).
                                                                    \tag{2}
$$
This is an average and concentration statement, not a lower bound for the infimum over starts in Erdős–Graham's [Problem #461](https://www.erdosproblems.com/461).

## 1. An exact identity with unweighted reduced-residue gaps

Put
$$
P=P_t=\prod_{p<t}p,\qquad W=W_t=\frac{\varphi(P)}P,\qquad R=tW.
$$
Let $G$ be one cyclic gap between consecutive reduced residues modulo $P$, chosen uniformly among the $\varphi(P)$ gaps, **not** weighted by its length. In particular $\mathbb E_G G=1/W$. If $P=1$ use the single gap of length $1$. Let $H_j=\sum_{d=1}^j1/d$, with $H_0=0$. We show the exact finite identity
$$
\mathbb E_n f(n,t)
=t-R\,\mathbb E_G\left[H_{\lfloor t/G\rfloor}
                         -\frac Gt\lfloor t/G\rfloor\right].        \tag{3}
$$

For periodicity take any integers $e_p$ with $p^{e_p}>t$ and set $M=\prod_{p<t}p^{e_p}$. Two different positions in a length-$t$ window cannot both be multiples of the same $p^{e_p}$. Consequently equality of smooth parts of different positions is unchanged if every exponent is capped at $e_p$: if both capped vectors are equal, no coordinate can attain a cap in either vector. Thus $M$ is a period of $f$ and its uniform residues are independent prime-power phases by CRT. Below, when counting threshold events up to $t^2$, use the refinement $p^{e_p}>t^2$. These events are also determined by the capped exponents because an attained cap alone already exceeds the threshold. A refinement of the period does not change the law of $f$.

For a fixed positive $d$ supported on the primes $p<t$, let $N_d$ be the number of its occurrences as a smooth part in the window. Any two positions with smooth part $d$ are multiples of $d$, so only $d<t$ can repeat. Thus $t-f$ is the sum of $(N_d-1)_+$ over the finitely many $d\le t$ that are supported on these primes. For such $d$, $dP\mid M$. The exact one-site probability of smooth part $d$ is $W/d$: after requiring divisibility by $d$, the quotient is uniform modulo $P$ and must be coprime to $P$. In particular $\mathbb E N_d=R/d$.

Condition on the starting residue modulo $d$. The multiples of $d$ inside the window yield $L=\lfloor t/d\rfloor$ or $\lceil t/d\rceil$ consecutive quotient positions. Their initial phase is uniform modulo $P$ under this conditioning, since $dP\mid M$. Also $\mathbb E L=t/d$ by uniformity modulo $d$. For $L$ consecutive positions at a uniformly random start modulo $P$, the probability of hitting at least one reduced residue is
$$
\frac1P\sum_{j=1}^{\varphi(P)}\min(L,g_j)=W\mathbb E_G\min(L,G).
                                                                    \tag{4}
$$
Indeed, the $g_j$ possible starts in a cyclic gap are distinguished by the distance $1,\ldots,g_j$ to the next reduced residue. The formula also holds when $L\ge P$, since every gap is at most $P$. Each $g_j$ is an integer, so $L\mapsto\min(L,g_j)$ is affine between the two possible consecutive lengths. Averaging (4) over the starting residue modulo $d$ gives $\Pr(N_d>0)=W\mathbb E_G\min(t/d,G)$. Therefore
$$
\mathbb E(t-f)=W\,\mathbb E_G\sum_{d\le t}(t/d-G)_+.
$$
All $d<t$ are supported on the included primes; the $d=t$ term vanishes even if $t$ is prime. Evaluating the inner sum at $d\le t/G$ proves (3).

## 2. The logarithmic mean of normalized gaps

Let $Z=WG$, so $\mathbb E Z=1$. We derive
$$
Z\ \xrightarrow{\ d\ }\ {\rm Exp}(1),\qquad
\mathbb E\log Z=-\gamma+o(1).                                      \tag{5}
$$
The reduced-residue gap limit is classical. For clarity, the derivation here uses the unconditional singular-series mean of Gallagher rather than any prime-tuple conjecture or a theorem on primes in individual short intervals.

Let $X_L$ count reduced residues in $L$ consecutive positions at uniform phase modulo $P$. For each fixed $k\ge1$, its factorial moment is
$$
\mathbb E(X_L)_k
 =W^k\sum_{\substack{1\le h_1,\ldots,h_k\le L\\ h_i\ {\rm distinct}}}
 \prod_{p<t}
 \frac{1-\nu_p(\mathbf h)/p}{(1-1/p)^k},                            \tag{6}
$$
where $\nu_p(\mathbf h)$ counts the distinct positions modulo $p$. This is an exact CRT probability; $(X_L)_k=X_L(X_L-1)\cdots(X_L-k+1)$, and tuples are ordered. If $LW\to u>0$, then by Mertens $L\asymp_u\log t<t$. For $p\ge t$ all the positions of a tuple are distinct modulo $p$, and the missing product factor is
$$
\prod_{p\ge t}\frac{1-k/p}{(1-1/p)^k}=1+O_k(1/t)
$$
for large $t$. Thus (6) can use the full singular series, up to a common factor $1+O_k(1/t)$; if a term is zero, it is zero in both products. Gallagher's mean over ordered distinct positions says that the full series sums to $(1+o(1))L^k$ for fixed $k$. Hence $\mathbb E(X_L)_k\to u^k$. In particular $\Pr(X_L=0)\to e^{-u}$ by the finite upper and lower Bonferroni sums and then passage to the full exponential series.

By (4), $\Pr(X_L=0)=\mathbb E(Z-LW)_+$. For fixed $u>0$ use $L=\lfloor u/W\rfloor$; replacing $LW$ by $u$ changes the expectation by at most $W$. It follows that $\Phi_t(u)=\mathbb E(Z-u)_+\to e^{-u}$. For $0<h<u$,
$$
\frac{\Phi_t(u)-\Phi_t(u+h)}h
\le \Pr(Z>u)
\le\frac{\Phi_t(u-h)-\Phi_t(u)}h.
$$
Letting $t\to\infty$ and then $h\downarrow0$ proves the distributional statement in (5).

The logarithm requires separate tail control. The upper tail satisfies $\Pr(Z>v)\le1/v$ by $\mathbb E Z=1$. For the lower tail take a uniform reduced residue $a\bmod P$. If $Z\le v$, at least one of the first $\lfloor v/W\rfloor$ forward shifts of $a$ is again reduced. For each $h\ge1$ the exact conditional probability of $a+h$ being reduced is $\prod_{p<t}(1-\nu_p(0,h)/p)/W$, and the two-position factors give
$$
\Pr(a+h\ {\rm reduced}\mid a\ {\rm reduced})
\le 2W\prod_{\substack{p\mid h\\p>2}}\left(1+\frac1{p-2}\right).
$$
The product has bounded mean over $1\le h\le H$, uniformly in $H\ge1$. Expanding by odd squarefree divisors and summing the number of multiples divided by $H$ bounds the mean by the convergent product $\prod_{p>2}(1+1/(p(p-2)))$. A union bound yields $\Pr(Z\le v)\ll v$ (the event is empty if the floor is zero). The two bounds imply uniform integrability of $\log Z$: for example, for $A>0$, both tails $\Pr(\pm\log Z>A)\ll e^{-A}$ have absolute first moments above $A$ bounded by $O((A+1)e^{-A})$. Taking its expectation in the distributional limit gives $\int_0^\infty e^{-x}\log x\,dx=-\gamma$, completing (5).

## 3. From the exact identity to the mean expansion

For real $y>0$ put $B(y)=H_{\lfloor y\rfloor}-\lfloor y\rfloor/y$. For $y\ge1$, the harmonic asymptotic gives $B(y)=\log y+\gamma-1+O(1/y)$ uniformly; for $y<1$ it is zero. Equation (3) is
$$
\mathbb E_n f(n,t)=t-R\mathbb E_G B(R/Z).
$$
On $Z\le R$ the error of replacing $B(R/Z)$ by $\log R-\log Z+\gamma-1$ has expectation $O(\mathbb E Z/R)=O(1/R)$. The omitted approximation for $Z>R$ has expected absolute value $O(1/R)$ as well: use $\Pr(Z>R)\le1/R$ and $\mathbb E[1_{\{Z>R\}}\log(Z/R)]\le\int_R^\infty v^{-2}\,dv$. By (5),
$$
\mathbb E_n f(n,t)=t-R\log R+(1-2\gamma)R+o(R).                    \tag{7}
$$
For the last conversion it is important to know $W=e^{-\gamma}/\log t+o(1/\log^2 t)$, not just the first-order Mertens equivalence. This precision follows by partial summation of the classical prime number theorem with error $\sum_{p\le x}\log p=x+O(xe^{-c'\sqrt{\log x}})$ in the sum of $1/p$. In detail, integrating the error against the derivative of $1/(x\log x)$ gives a finite constant and a tail $O(e^{-c''\sqrt{\log t}})$; the contribution from $\sum_{p<t}(\log(1-1/p)+1/p)$ has a convergent constant and $O(1/t)$ tail. Mertens' product theorem determines the combined constant to be $-\gamma$ in $\log W+\log\log t$. Hence $R=e^{-\gamma}t/\log t+o(t/\log^2t)$ and $\log R=\log t-\log\log t-\gamma+o(1)$. Substitution into (7) proves (1).

## 4. Concentration after discarding a small-prime log budget

Fix $\varepsilon$ as in (2), and put
$$
\eta=\varepsilon/16,\qquad \delta=\varepsilon^2/256,\qquad z=t^\delta .
$$
Write $s_{>z}(m)=\prod_{z<p<t}p^{v_p(m)}$, and let $C_b$ and $J_b$, respectively, count the positions with $s_t(m)>t^{1+b}$ and $s_{>z}(m)>t^{1+b}$. The total number of distinct small values at most $t^{1-\eta}$ is at most $t^{1-\eta}$, and values greater than $t$ never repeat. Thus
$$
C_0\le f(n,t)\le C_{-\eta}+t^{1-\eta}.                              \tag{8}
$$

For each $p\le z$ there is at most one position in the window divisible by the first power $p^a>t$. Omit all such positions, at most $\pi(z)$. Among the remaining positions, the sum of $\log(s_t(m)/s_{>z}(m))$ is at most
$$
\sum_{p\le z}\sum_{\substack{a\ge1\\p^a\le t}}
                   \log p\,(t/p^a+1)
\le t\sum_{p\le z}\frac{\log p}{p-1}+\pi(z)\log t
=t\log z+O(t)+\pi(z)\log t.
$$
Here $\sum_{p\le z}\log p/(p-1)=\log z+O(1)$ follows by partial summation from the same prime number theorem. Consequently at most $D_t=(\delta/\eta+o_\varepsilon(1))t$ positions (use an upper bound with the indicated asymptotic) have small-prime log contribution exceeding $\eta\log t$, uniformly in the start. It follows that
$$
J_0\le f(n,t)\le J_{-2\eta}+D_t+t^{1-\eta},\qquad
C_{\eta}\le J_0+D_t,\qquad J_{-2\eta}\le C_{-2\eta}.                \tag{9}
$$

By the exact one-site law and the harmonic sum, $\mathbb E C_{-2\eta}/t=1-e^{-\gamma}+2\eta e^{-\gamma}+o_\varepsilon(1)$ and $\mathbb E C_0/t=1-e^{-\gamma}+o(1)$. The latter is also valid at prime $t$, when the $d=t$ term is absent. Moreover
$$
\mathbb E(C_0-C_\eta)/t
\le W\sum_{t<d\le t^{1+\eta}}\frac1d
=\eta e^{-\gamma}+o_\varepsilon(1),
$$
since omitting the support restriction can only enlarge the sum. The refined period ensures exact one-site probabilities for every $d\le t^{1+\eta}$ involved here. By (9), for all sufficiently large $t$ in terms of $\varepsilon$,
$$
\frac{\mathbb E J_0}{t}\ge1-e^{-\gamma}-\varepsilon/4,\qquad
\frac{\mathbb E J_{-2\eta}+D_t+t^{1-\eta}}t
\le1-e^{-\gamma}+\varepsilon/4 .
$$
Both inequalities use $\delta/\eta=\varepsilon/16$.

The counts $J_b$ depend only on the independent phases modulo $p^{e_p}$ for $z<p<t$. Changing one phase can affect at most $2(t/p+1)$ positions, namely those divisible by $p$ either before or after the change. The sum of squares of these bounds is $\ll t^2\sum_{m>z}m^{-2}\ll t^2/z$. The bounded-differences inequality applied to each of the two one-sided deviations from (9) of size at least $\varepsilon t/2$ proves (2).

## Sources, scope, and finite checks

- Erdős and Graham, *Old and New Problems and Results in Combinatorial Number Theory*, 1980, p. 92, ask for a uniform linear lower bound and give a lower bound of order $t/\log t$. In the [problem discussion](https://www.erdosproblems.com/forum/thread/461), Pr_Huang uses an average truncation to obtain $\inf_n f(n,t)\le(1-e^{-\gamma}+o(1))t$. Arhan Canli [computes finite minima and a witness at $t=2560$](https://github.com/arhancanli/quantavane-erdos-results/tree/main/461), explicitly crediting the finite CRT reduction to the Plasma AI problem page. Neither the leading upper bound nor the periodic reduction is claimed here. The additions are the exact gap identity (3), the full mean through scale $t/\log t$, and concentration at fixed distance from the leading constant. No earlier direct result of these forms was located in the checked sources.
- P. X. Gallagher, [*On the distribution of primes in short intervals*](https://doi.org/10.1112/S0025579300016442), *Mathematika* 23 (1976), pp. 4–9, p. 5 (3), gives the required **unconditional average of the singular series**. His prime-count deduction uses increasing tuples and thus the factor $1/k!$; the ordered-tuple form of the mean is also stated in [Goldston–Pintz–Yıldırım, §3, Theorem 4](https://personal.science.psu.edu/rcv4/GPY01.pdf#page=12). The classical reduced-residue gap law is due to Hooley, [*On the difference between consecutive numbers prime to $n$. II*](https://publi.math.unideb.hu/paper/2953), *Publ. Math. Debrecen* 12 (1965), 39–49; the scanned original is linked there and the exponential-limit attribution is recorded by [Cobeli, Vâjâitu and Zaharescu, §1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4330285113612F6EE4107230F7846BFA/S0013091501000724a.pdf/distribution_of_gaps_between_the_inverses_mathrmmod_q.pdf#page=3). Equation (5) is derived here so no reliance on the hypotheses of the general Hooley theorem is necessary. [Banks–Ford–Tao, §1.3](https://doi.org/10.1007/s00222-023-01199-0) is a modern primary source for the related independent residue sieve model. The bounded-differences inequality is from [McDiarmid](https://doi.org/10.1017/CBO9781107359949.008).
- Direct finite verification stripped the primes from every integer in each window over one complete period for all $1\le t\le11$ and independently evaluated (3) by listing the cyclic gaps modulo $P$ and summing rational numbers. These agreed in all eleven cases. For example $t=5,8,11$ gave exact means $17/4,\ 731/105,\ 1073/120$ over periods of lengths $72,\ 176400,\ 529200$. The check includes the wraparound gap and prime cutoff endpoints. These calculations test the finite transfer, not the asymptotic formula.

The exponential bound counts a fraction of an entire period whose size itself grows rapidly with $t$. It does not exclude exceptional starts or prove the Erdős–Graham uniform lower bound.
