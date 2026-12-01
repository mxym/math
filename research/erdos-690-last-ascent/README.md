# The last ascent in the density of the kth smallest prime factor

Research note with a written proof and exact finite checks. This version has not received independent whole-proof review or external peer review.

For a prime $p$, let $d_k(p)$ be the natural density of positive integers whose $k$th smallest **distinct** prime divisor is $p$. Write $p^+$ for the next prime, $g(p)=p^+-p$, and
$$
L(k)=\max\{p:d_k(p^+)>d_k(p)\},\qquad k\ge2 .
$$
Thus $L(k)$ is the location of the last strict increase, **not** the location of the maximum of $d_k$. The set defining $L(k)$ is nonempty and finite, as shown below. We use natural logarithms.

**Theorem.** Let $G=\liminf_{p\to\infty}g(p)$ denote the least infinitely recurring consecutive-prime gap. Then
$$
\boxed{\displaystyle\limsup_{k\to\infty}\frac{\log\log L(k)}{k}
=\frac1{G+1}.}                                                    \tag{1}
$$
In particular the limsup is $1/3$ if and only if there are infinitely many twin primes. This does not determine $G$ or assert convergence in (1).

The proof gives two more detailed results. For each single gap $g(p)$, the earliest index $k$ for which the gap gives an ascent is within strictly less than 1 of
$$
2+(g(p)+1)\sum_{q<p}\frac1{q+g(p)}.                               \tag{2}
$$
Here and below $q$ denotes a prime. For a fixed positive gap threshold, an auxiliary cutoff has an asymptotic through its constant term on the $\log\log$ scale, with error $O(1/k)$.

## 1. The exact gap threshold as a mode

Put
$$
w_q=\frac1{q-1},\qquad E_j(p)=[z^j]\prod_{q<p}(1+w_qz),\qquad
R_r(p)=\frac{E_{r-1}(p)}{E_r(p)}
\quad(1\le r\le \pi(p)-1).
$$
Use $E_{-1}(p)=0$ and let coefficients past the degree be zero. By CRT,
$$
d_k(p)=\frac1p\prod_{q<p}(1-1/q)\,E_{k-1}(p).
$$
Equivalently let $\delta_r(p)$ be the probability that exactly $r$ of the primes below $p$ divide a uniform integer modulo their product. Revealing the next independent divisibility bit of probability $1/p$ gives
$$
\delta_r(p^+)=(1-1/p)\delta_r(p)+\delta_{r-1}(p)/p,\qquad
d_{r+1}(p)=\delta_r(p)/p .
$$
Thus for $1\le r\le m:=\pi(p)-1$, subtraction shows
$$
d_{r+1}(p^+)>d_{r+1}(p)\quad\Longleftrightarrow\quad
R_r(p)>a,\qquad a=g(p)+1.                                        \tag{3}
$$
The same subtraction gives equality when $R_r(p)=a$. This is Wang–Crapis's first-difference criterion, reproduced here for notation. At $r=0$ the step is decreasing; at $r=m+1$ the step is strictly increasing because $d_{m+2}(p)=0<d_{m+2}(p^+)$. At $r>m+1$ both densities vanish.

For any real $a>0$, let $S_{p,a}$ be a sum of independent Bernoulli variables indexed by $q<p$, with success probabilities $a/(q-1+a)$. Its mass at $j$ is proportional to $a^jE_j(p)$. In particular for $1\le r\le m$, the condition $R_r(p)>a$ is exactly $\Pr(S_{p,a}=r-1)>\Pr(S_{p,a}=r)$. The mass sequence is strictly log-concave at each interior index by Newton's inequalities for the real-rooted generating polynomial, and has every entry positive from 0 to $m$. Thus it has one mode, or two adjacent tied modes, and its strict decreases begin immediately after its **rightmost** mode $M_{p,a}$. For $m=0$ set $M_{p,a}=0$. Including the transition out of the supported ranks, the strict-increase indices at the actual gap are precisely the consecutive integers
$$
k=M_{p,g(p)+1}+2,\ M_{p,g(p)+1}+3,\ \ldots,\ \pi(p)+1.            \tag{4}
$$
This includes the case where there are no such indices inside the support of $d_k(p)$.

For completeness, the mode-within-one bound of Darroch used here has a short proof. Let $S$ be a sum of $m$ independent Bernoulli variables with parameters $b_i\in(0,1)$, mean $\mu$, mass $P_j$, and let $Q^{(i)}_j$ be the mass after deleting bit $i$ (use zero outside the support). Then
$$
(\mu-j)P_j=\sum_i b_i(1-b_i)(Q^{(i)}_j-Q^{(i)}_{j-1}),
$$
by conditioning and the identity $jP_j=\sum_i b_i Q^{(i)}_{j-1}$. If $M$ is a mode of $P$ and $M\ge1$, then $Q^{(i)}_{M-1}>Q^{(i)}_{M-2}$ for each $i$: otherwise its strict log-concavity or the zero boundary forces $Q^{(i)}_M<Q^{(i)}_{M-1}$, and convolution with bit $i$ would give $P_M<P_{M-1}$. Similarly, if $M<m$, then $Q^{(i)}_{M+1}<Q^{(i)}_M$, since the opposite would force $Q^{(i)}_M>Q^{(i)}_{M-1}$ and then $P_{M+1}>P_M$. Apply the identity at $M-1$ and $M+1$, respectively. The missing inequalities at $M=0,m$ are immediate from $0\le\mu\le m$. The empty sum is also immediate. Hence $|M-\mu|<1$.

Consequently, with $\mu_a(p)=a\sum_{q<p}(q+a-1)^{-1}$ and $B(p)$ the first rank in (4),
$$
|B(p)-2-\mu_{g(p)+1}(p)|<1 .                                      \tag{5}
$$
No bounded-gap restriction is needed. For example, when $g=g(p)\ge3$, by Bertrand $g<p$, and elementary prime-sum estimates give uniformly
$$
B(p)=(g+1)\log\!\left(\frac{\log p}{\log g}\right)
              +O\!\left(1+\frac g{\log g}\right).
$$
Indeed the sum of $(q+g)^{-1}$ for $q\le g$ is $O(1/\log g)$ by the prime-counting upper bound. Replacing $(q+g)^{-1}$ by $1/q$ for $q>g$ incurs $O(g\sum_{q>g}q^{-2})=O(1/\log g)$ by the same bound, and the reciprocal-prime sum over $g<q<p$ gives the displayed logarithmic difference. The error bound is valid without supposing the main term dominates it.

## 2. The fixed-threshold cutoff, with its constant

For a fixed real $a>0$, let
$$
T_a(k)=\max\{p\ge p_k:R_{k-1}(p)>a\},
\qquad
C_a=B_1+\sum_q\left(\frac1{q+a-1}-\frac1q\right),                 \tag{6}
$$
where $p_k$ is the $k$th prime and $B_1$ is the prime Mertens constant defined by $\sum_{q<x}1/q=\log\log x+B_1+o(1)$. The series for $C_a$ converges absolutely. We prove
$$
\log\log T_a(k)=\frac{k-1}{a}-C_a+O_a(1/k),\qquad k\to\infty .      \tag{7}
$$

For fixed $r=k-1\ge1$, $R_r(p)$ decreases strictly as $p$ advances in its support: appending any weight $w>0$ changes the quotient from $E_{r-1}/E_r$ to $(E_{r-1}+w E_{r-2})/(E_r+wE_{r-1})$, which is smaller since $E_{r-1}^2>E_{r-2}E_r$ (including $r=1$). Also, if $\lambda_p=\sum_{q<p}w_q$, then
$$
R_r(p)\le \frac r{\lambda_p-\sum_{i=1}^{r-1}w_{p_i}}.
$$
To see this, write $r E_r=\sum_{|S|=r-1}(\prod_{q\in S}w_q)(\lambda_p-\sum_{q\in S}w_q)$ and bound each subtracted sum by its largest possible value. Thus $R_r(p)\to0$ at fixed $r$, proving finiteness of the cutoff and of $L(k)$, since before $p_k$ only $p_{k-1}$ can have a strict increase. At $p=p_k$ the ratio is $\sum_{q<p_k}1/w_q\to\infty$ as $k\to\infty$, so (6) is nonempty for all sufficiently large $k$.

We use the coefficient approximation in precisely the range where $r-a\lambda_p=O_a(1)$. Factor
$$
\prod_{q<p}(1+w_q z)=e^{\lambda_p z}\mathcal G_p(z),
\qquad
\mathcal G_p(z)=\prod_{q<p}(1+w_qz)e^{-w_q z}.
$$
Since $\sum_q w_q^2<\infty$, these functions are uniformly bounded on every fixed complex disk (bound the finitely many large weights separately), as are their fixed derivatives on smaller disks. They are bounded below positively on every fixed compact subinterval of the positive real axis, by summing $\log(1+w_q u)-w_q u=O(w_q^2)$ there.

Write $\lambda=\lambda_p$, $u=r/\lambda$, and $H_r=r!\lambda^{-r}E_r(p)$. If $\mathcal G_p(z)=\sum_{j\ge0}g_j z^j$, then
$$
H_r=\sum_{j=0}^r g_j\frac{(r)_j}{\lambda^j}
    =\mathcal G_p(u)-\frac{u^2}{2r}\mathcal G_p''(u)+O_a(\lambda^{-2}).
                                                                    \tag{8}
$$
Here $(r)_j$ denotes the falling factorial. To verify the expansion, for $0\le j\le r$ write $(r)_j/\lambda^j=u^j\prod_{h=0}^{j-1}(1-h/r)$ and bound the product by $1-j(j-1)/(2r)+O(j^4/r^2)$ using the first two Bonferroni bounds on a product of probabilities. Cauchy's estimate on a fixed radius larger than $u$ makes $\sum |g_j|u^j j^4$ uniformly bounded and the tails beyond $r$ exponentially small. The same expansion works for $r-1$, replacing $u$ by $u-1/\lambda$. The terms containing the second derivative differ by $O_a(\lambda^{-2})$; the first terms differ by $-\mathcal G_p'(u)/\lambda+O_a(\lambda^{-2})$. Division is justified by the positive lower bound above, so
$$
R_r(p)=\frac r\lambda\left(1-\frac{\mathcal G_p'(u)}
                               {\lambda\mathcal G_p(u)}
                                  +O_a(\lambda^{-2})\right).
$$
The identity $\lambda+\mathcal G_p'(a)/\mathcal G_p(a)=\sum_{q<p}(q+a-1)^{-1}$ and $u=a+O_a(1/\lambda)$ give the sign estimate
$$
R_r(p)-a=\frac{r-\mu_a(p)}{\lambda_p}+O_a(\lambda_p^{-2})
\quad\text{when }r-a\lambda_p=O_a(1).                             \tag{9}
$$
For the special case $a=g(p)+1$ with fixed gap, (9) also sharpens (5): at any $r$ a fixed distance from $\mu_a(p)$ the sign agrees with $r-\mu_a(p)$, and the indeterminate strip is only $O_a(1/\log\log p)$ wide in $r$.

By the classical quantitative PNT and partial summation, the prime reciprocal sum has error $O(e^{-c\sqrt{\log p}})$ after its constant (for some $c>0$). The tail after replacing $1/q$ by $1/(q+a-1)$ is $O_a(1/p)$. Thus $\mu_a(p)=a(\log\log p+C_a)+o_a(1/\log\log p)$ and $\lambda_p=\log\log p+O(1)$. Set $r=k-1$ and choose primes in a factor-two interval above each of the two real points whose $\log\log$ coordinates are $r/a-C_a\pm D_a/r$, for a sufficiently large fixed $D_a$. Bertrand's postulate provides these primes, shifting either coordinate by at most $O(1/\log p)=o(1/r)$. At both primes $r-a\lambda_p=O_a(1)$; in this bounded regime the constant in (9) may be chosen before $D_a$, since the displacement $D_a/r$ tends to zero. The main term in (9) is then positive at the lower bracketing prime and negative at the upper one. Both primes exceed $p_k$ for large $k$. Strict monotonicity of $R_r(p)$ between them proves (7).

## 3. The outermost ascent

A bounded-gap theorem gives some finite recurring even gap, so $G$ is finite and is attained infinitely often. The definition of liminf for integer gaps also gives $g(p)\ge G$ for all but a finite set of primes. For large $k$, any ascent at $p\ge p_k$ therefore lies at or below $T_{G+1}(k)$ by (3). The sole other possibility $p_{k-1}$ is far below this cutoff. Equation (7) gives the upper bound in (1).

For the lower bound, take any sequence of primes $p\to\infty$ with $g(p)=G$ and set $k=B(p)$. Formula (5) gives
$$
k=(G+1)(\log\log p+C_{G+1})+O(1).
$$
It tends to infinity, and $p$ is an ascent for that $k$ by (4), so $L(k)\ge p$. This proves (1) without any density or regular-spacing assumption on the occurrences of $G$. For instance, Polymath8b's bound $G\le246$ gives the coarse unconditional lower bound $1/247$ for the limsup. The upper bound is $1/3$ since $G\ge2$; equality is equivalent to recurring gap 2.

One can distinguish the last ascent from its cutoff conditionally. **If** the Hardy–Littlewood twin-prime counting asymptotic $\#\{p\le x:p+2\ {\rm prime}\}\sim 2C_2^{\rm twin} x/(\log x)^2$ holds, then
$$
L(k)\sim T_3(k),\qquad
\#\{p:d_k(p^+)>d_k(p)\}
\sim \frac{2C_2^{\rm twin}T_3(k)}{(\log T_3(k))^2}.
$$
Here $C_2^{\rm twin}=\prod_{q>2}(1-(q-1)^{-2})$. All twins between $p_k$ and $T_3(k)$ are ascents, and other ascents after $p_k$ are at most $T_5(k)$ once $k$ is large. By (7), $T_5(k)=o(T_3(k)/(\log T_3(k))^2)$, while the omitted initial primes contribute at most $k$ to the twin count. The assumed counting asymptotic also puts a twin pair in every fixed relative terminal interval $((1-\epsilon)T_3(k),T_3(k)]$ eventually. The assumption here is strictly more than the infinitude statement used for the equivalence in (1).

## Sources and checks

- [Cambie, *Resolution of Erdős' problems about unimodularity*](https://arxiv.org/abs/2501.10333), Theorem 5, proves the three unimodal cases and non-unimodality for $4\le k\le20$. [Wang–Crapis, *A Complete Answer to Erdős Problem 690*](https://arxiv.org/html/2605.08542v1), Theorem 1.1 and Lemma 3.1, gives the first-difference criterion and a strict descent followed by a strict ascent for every $k\ge4$. The present note concerns the location of the outermost strict increase and the threshold as the rank varies, not that classification.
- [Erdős–Tenenbaum, *Sur les densités de certaines suites d'entiers*](https://users.renyi.hu/~p_erdos/1989-36.pdf#page=2), Proc. London Math. Soc. 59 (1989), 417–438, equations (1.5)–(1.8) already give the generating function and saddle equation equal to a tilted mean. Corollaries 2 and 5 give a ratio estimate over a wider parameter range and locate the **global peak** of $d_k$ on the much smaller scale $\log p\sim k/\log k$. Here (8)–(9) retain the next term only in the bounded-tilt regime, for a different threshold observable. [Darroch, *On the distribution of the number of successes in independent trials*](https://doi.org/10.1214/aoms/1177703287), Ann. Math. Statist. 35 (1964), 1317–1321, is the source of the mode-within-one theorem, re-proved for this application above. [Polymath8b, Theorem 1.4](https://arxiv.org/abs/1407.4897), is sufficient for finiteness and for the quoted coarse numerical bound. No new prime-gap bound is claimed.
- Exact arithmetic checked every $k$ in the support or one place beyond for 1,006 successive prime pairs with both endpoints below 8,000. It compared 507,527 CRT density differences, formed using the integer coefficient polynomial $\prod_{q<p}(q-1+z)$, with the right-mode prediction and checked the exact rational mean bound. The equality at $p=5$, $p^+=7$, $k=3$ is an example where the rightmost, rather than leftmost, mode is needed. This finite check tests the sign and endpoints, not the asymptotic claims.

The last-ascent equivalence uses no unproved prime-tuple hypothesis; only the separate counting illustration is conditional. No exact value of the limsup or of the least recurring gap is asserted.
