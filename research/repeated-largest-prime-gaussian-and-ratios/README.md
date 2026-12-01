# Gaussian and successive-prime ratio laws at a repeated largest prime

**Research note.** We study a random integer conditioned to contain a fixed power of its largest prime. The scalar saddle point is classical in the square case; the result here combines the exact Gaussian scale with independent, ordinary multiplicative ratios of successive large prime factors. An application to bad intervals uses Tao's theorem for Erdős–Graham problem 380. It is not a new proof of that theorem. This note is not externally refereed.

Let $P(n)$ be the largest prime factor of $n$, with $P(1)=1$. Fix an integer $a\geq2$ and set
$$
\mathcal S_a(x)=\{2\leq n\leq x:P(n)^a\mid n\}.
$$
For $n\in\mathcal S_a(x)$ put $q_0=P(n)$ and list the prime factors of $n/q_0^a$ in decreasing order, with multiplicity, as $q_1,q_2,\ldots$, adjoining 1's if necessary. Throughout, $a$ and the number of ratios being observed are fixed.

Put $c=a-1$, $L=\log x$, and let $\xi(u)>0$ solve $e^{\xi}=1+u\xi$ for $u>1$. Define
$$
E(v)=\int_0^v\frac{e^t-1}{t}\,dt,\qquad
J(u)=u\xi(u)-E(\xi(u)),\qquad
F(w)=cw+J(L/w-a)\quad(0<w<L/(a+1)).
$$
Let $w_x$ be the unique solution of
$$
c w_x^2=L\,\xi(L/w_x-a),\qquad
s_x=F''(w_x)^{-1/2}.
\tag{1}
$$
The two scales satisfy
$$
w_x\sim\sqrt{\frac{\log x\,\log\log x}{2c}},
\qquad
s_x\sim\sqrt{\frac{w_x}{2c}} .
\tag{2}
$$
The center in the limit below is $w_x$, not just its leading equivalent in (2).

**Theorem.** For $N$ drawn uniformly from $\mathcal S_a(x)$, and each fixed $j\geq1$, the vector
$$
\left(\frac{\log P(N)-w_x}{s_x},\ \frac{N}{x},\
\frac{q_1}{q_0},\frac{q_2}{q_1},\ldots,\frac{q_j}{q_{j-1}}\right)
\tag{3}
$$
converges in distribution to mutually independent variables: a standard normal, a uniform variable on $[0,1]$, and $j$ variables with distribution function $r^c$ for $0\leq r\leq1$. With probability tending to one, the largest prime has exponent exactly $a$ and the displayed $q_0,\ldots,q_j$ are all distinct and greater than 1. Thus the ratio statement is unchanged if one removes all copies of $P(N)$ and lists subsequent prime factors without multiplicity. In particular, for $a=2$ the successive ratios are independent uniform variables in the limit.

**Corollary.** The conclusion for $a=2$ also holds for $N$ uniform on the integers at most $x$ lying in any bad interval of problem 380, when the ratios are defined using the distinct prime factors of $N$. Here an interval of consecutive integers is bad if the largest prime factor of their product occurs at least twice in that product.

## 1. Analytic inputs and the scalar saddle

Write $\Psi(X,Y)=\#\{m\leq X:P(m)\leq Y\}$, including $m=1$, and let $\rho$ be the Dickman function. The [Hildebrand estimate](https://doi.org/10.1016/0022-314X(86)90013-2) gives
$$
\Psi(X,Y)=X\rho(u)\left(1+O_\varepsilon\left(\frac{\log(u+1)}{\log Y}\right)\right),
\qquad u=\frac{\log X}{\log Y},
\tag{4}
$$
uniformly in $\exp((\log\log X)^{5/3+\varepsilon})\leq Y\leq X$ for any fixed $\varepsilon>0$. Here $\gamma$ below is Euler's constant. We only use it with $\log Y\asymp\sqrt{\log x\log\log x}$ and $\log X\sim\log x$, including when $X,Y$ change by the operations specified below. The Dickman saddle formula in [Hildebrand–Tenenbaum, Theorem 2.1](https://www.numdam.org/item/JTNB_1993__5_2_411_0.pdf) is
$$
\rho(u)=\frac{e^\gamma}{\sqrt{2\pi}}\sqrt{\xi'(u)}\,e^{-J(u)}
                  (1+O(1/u)).
\tag{5}
$$
In particular $\log\rho(u)=-(1+o(1))u\log u$. We will also use, uniformly for bounded real $h$,
$$
\frac{\rho(u+h)}{\rho(u)}
=\exp\{-h\xi(u)+O((1+h^2)/u)\}\qquad(u\to\infty).
\tag{6}
$$
This follows from (5): $J'(u)=\xi(u)$ because $E'(\xi(u))=u$, and $\xi'(u)\sim1/u$, $\xi''(u)=O(1/u^2)$. To see the derivative bounds, differentiate $e^\xi=1+u\xi$ to obtain $\xi'=\xi/(1+u(\xi-1))$ and differentiate once more, using $\xi\sim\log u$. The estimate (6) is also a special case of Hildebrand–Tenenbaum, Corollary 2.4.

Every $N$ counted in $\mathcal S_a(x)$ has a unique largest prime $p$, giving the exact relation
$$
|\{N\in\mathcal S_a(x):P(N)=p\}|=\Psi(x/p^a,p)
\qquad (p\leq x^{1/a}).
\tag{7}
$$
The square case of this identity and its integral asymptotic are in [Ivić, (3.4)](https://arxiv.org/pdf/math/0311056). We derive the localized asymptotic needed for the normal law.

Differentiation gives
$$
F'(w)=c-\frac{L}{w^2}\xi(L/w-a),\qquad
F''(w)=\frac{2L}{w^3}\xi(L/w-a)+\frac{L^2}{w^4}\xi'(L/w-a)>0.
\tag{8}
$$
The right-hand side of the equation in (1) is strictly decreasing from infinity to zero as $w$ ranges from 0 to $L/(a+1)$, while its left-hand side is strictly increasing. This proves uniqueness. Evaluating $F'$ at $w=t\sqrt{L\log L/(2c)}$ for any fixed $t>0$ gives $c(1-t^{-2}+o(1))$ because $\xi(L/w-a)\sim \tfrac12\log L$. This gives the first part of (2). If $u_x=L/w_x-a$, then the second term of $F''(w_x)$ is $O(c/(w_x\log L))$, using $\xi'(u_x)\sim1/u_x$. The first is exactly $2c/w_x$, proving the second part of (2).

We can restrict (7) to $\log p\in I_x=[w_x/4,4w_x]$. For smaller $p$, all such $N$ are counted by $\Psi(x,\exp(w_x/4))$. By (4) and the logarithmic form of (5), this is at most $x\exp(-(4c+o(1))w_x)$. For larger $p$, the trivial bound $\Psi(x/p^a,p)\leq x/p^a$ and summation over all integers above $\exp(4w_x)$ gives $O_a(xe^{-4cw_x})$. Both bounds are exponentially smaller than the main term derived below, since $F(w_x)\sim2cw_x$. To verify the latter, use $w_x$ from (2), $\xi(u_x)\sim\tfrac12\log L$, and $E(\xi(u_x))=O(u_x)=o(u_x\xi(u_x))$, which follows from $E(v)\sim e^v/v$.

On $I_x$ the bounds (4) and (5) apply uniformly with relative error $o(1)$. Set
$$
A(w)=\frac{\sqrt{\xi'(L/w-a)}}{w}.
$$
Upon summing over primes, the resulting integral for a log interval $I\subseteq I_x$ is
$$
x\frac{e^\gamma}{\sqrt{2\pi}}\int_I A(w)e^{-F(w)}\,dw .
\tag{9}
$$
Here is a uniform error justification, also for a variable right endpoint. Before prime summation the continuous approximating weight without the factor $x e^\gamma/\sqrt{2\pi}$ is $g(w)=e^{-aw-J(L/w-a)}\sqrt{\xi'(L/w-a)}$. On $I_x$ its logarithmic derivative is $O_a(1)$, by the bounds after (6) and because $L\xi(L/w-a)/w^2\asymp_a1$. The prime number theorem with $\pi(t)=\operatorname{li}(t)+O_B(t/(\log t)^B)$ and Stieltjes partial summation give an error for the sum of $g$ over any interval within $I_x$ of size
$$
O_B\left(w_x^{-B}\left\{w_x A(w_x)e^{-F(w_x)}
                +\int_{I_x} g(w)e^w\,dw\right\}\right).
$$
Indeed the endpoint weights $g(w)e^w$ are $O_a(w_x A(w_x)e^{-F(w_x)})$, since $F$ is minimized at $w_x$ and $\xi'(L/w-a)\asymp \xi'(u_x)$ on $I_x$. The integral is at most $4w_x$ times the full integral in (9) without constants. Taking, for instance, $B=3$ makes this error $o(s_x A(w_x)e^{-F(w_x)})$, using the evaluation below. Any equality at an interval endpoint obeys the same error bound (or may be retained by choosing the corresponding one-sided Stieltjes interval). The relative $o(1)$ errors from (4) and (5) summed over any such interval likewise cost $o(1)$ times the full positive main term.

On $I_x$, $F''(w)\asymp_a w_x^{-1}$, $F'''(w)=O_a(w_x^{-2})$, and $A(w)\asymp_a A(w_x)$. The derivative estimate follows by differentiating (8) and using $\xi'(L/w-a)=O(w_x/L)$ and $\xi''(L/w-a)=O(w_x^2/L^2)$. For fixed $z$,
$$
F(w_x+s_x z)-F(w_x)\longrightarrow z^2/2,
\qquad
\frac{A(w_x+s_x z)}{A(w_x)}\longrightarrow1 .
$$
The curvature lower bound provides an integrable Gaussian majorant in $z$ throughout the rescaled $I_x$. Therefore for the full interval (9) equals
$$
(1+o(1)) x e^\gamma s_x A(w_x)e^{-F(w_x)} .
\tag{10}
$$
The outside mass already bounded is negligible relative to (10), since $s_x A(w_x)$ is of polynomial size in $\log x$. With the endpoint $w_x+s_x z$ the normalized integral instead tends to the standard normal distribution function $\Phi(z)$. This proves the first marginal law, as well as the scalar asymptotic (10). The scalar calculation is included to fix the precise center and to justify truncation, not as a claim that the repeated-largest-prime counting asymptotic was previously unknown.

## 2. Uniform smooth-cofactor ratios

Fix $M>0$, and restrict temporarily to primes $p$ with $|\log p-w_x|\leq M s_x$. Conditional on $P(N)=p$, the quotient $m=N/p^a$ is uniform among the $p$-smooth integers at most $x/p^a$. For any fixed $0<t\leq1$,
$$
\mathbb P(N\leq tx\mid P(N)=p)
=\frac{\Psi(tx/p^a,p)}{\Psi(x/p^a,p)}
=t+o(1)
\tag{11}
$$
uniformly in these primes. Indeed the Dickman variable changes by $\log t/\log p$, whose product with $\xi(u)$ tends to zero, so (4) and (6) give this ratio.

We may now also condition on $N\leq tx$. Suppose the first $i$ prime factors of the cofactor have been exposed, where $i$ is fixed; for $i=0$ use $q_0=p$. Conditional on the observed primes, the remainder is uniform among the $q_i$-smooth integers at most
$$
X_i=\frac{tx}{p^a q_1\cdots q_i}.
$$
This follows by removing the specified primes one at a time: prescribing the largest prime $q$ of a smooth integer is exactly prescribing divisibility by $q$ and that the remaining factor is $q$-smooth. Repetitions are allowed in this identity. The following estimates are uniform provided $q_i/p\geq\kappa>0$ for fixed $\kappa$. Write $w_i=\log q_i$ and $u_i=\log X_i/w_i$. Then $\log X_i=L+O_{a,i,t}(w_x)$, $w_i=w_x+O_M(s_x)+O_\kappa(1)$, and
$$
\frac{u_i\xi(u_i)}{w_i}\longrightarrow c.
\tag{12}
$$
Indeed $u_i\sim L/w_x$, $\xi(u_i)\sim\tfrac12\log L$, and $w_x^2\sim L\log L/(2c)$.

For fixed $0<r<1$, the conditional probability that the next prime is at most $r q_i$ is $\Psi(X_i,rq_i)/\Psi(X_i,q_i)$. Replacing $q_i$ by $rq_i$ changes the Dickman variable by
$$
\Delta=-\frac{u_i\log r}{w_i+\log r}.
$$
Here $\Delta$ is bounded (indeed $O_r(1/\log L)$) and $\Delta\xi(u_i)\to-c\log r$ by (12). Formulae (4) and (6) yield
$$
\frac{\Psi(X_i,rq_i)}{\Psi(X_i,q_i)}\longrightarrow r^c
\tag{13}
$$
uniformly on the stated range. The probability of another copy of $q_i$ in that residual integer is
$$
\frac{\Psi(X_i/q_i,q_i)}{\Psi(X_i,q_i)}
=(1+o(1))\frac{e^{\xi(u_i)}}{q_i}
=O_a(w_x/q_i)=o(1),
\tag{14}
$$
where the change in the Dickman argument is exactly $-1$ and $e^{\xi(u_i)}=1+u_i\xi(u_i)$. Taking $i=0$ accounts for the possible extra copy of $p$.

For clarity, the uniform restriction in (12) can be removed at any fixed depth as follows. Fix $\eta\in(0,1)$ and stop tracking a history if any ratio has fallen below $\eta$. Before the $j$-th ratio of an unstopped history, $q_i\geq \eta^j p$, so all the uniform statements apply with $\kappa=\eta^j$. By (13) the conditional probability of stopping at the next step is at most $\eta^c+o(1)$, uniformly; thus the probability of a stopped history through depth $j$ is at most $j\eta^c+o(1)$. For fixed cutoffs $r_1,\ldots,r_j\in(0,1)$, choose $\eta<\min_\ell r_\ell$. On the unstopped histories each conditional interval probability is $r_\ell^c-\eta^c+o(1)$, uniformly. The same limit holds regardless of boundary conventions: by applying (13) at two fixed nearby cutoffs and then squeezing, the conditional mass at a prescribed cutoff tends to zero. Iterated conditioning and the stopping bound, followed first by $x\to\infty$ and then by $\eta\downarrow0$, give the product $\prod_{\ell=1}^j r_\ell^c$. This works after conditioning on $N\leq tx$ as well. Equation (14) and the same truncation show that the displayed primes are distinct and greater than 1 with probability tending to one.

Combining (11) and (13), uniformly for $|\log p-w_x|\leq M s_x$, the joint probability of a fixed size cutoff $t$ and ratio cutoffs $r_\ell$ given $p$ tends to $t\prod_\ell r_\ell^c$. By §1 the normalized $\log p$ is tight and converges to the normal law. Restrict to the band of size $M$, integrate that conditional probability using the normal marginal, and then let $M\to\infty$. For every fixed real $z$ and interior cutoffs, the joint distribution function at $(z,t,r_1,\ldots,r_j)$ tends to
$$
\Phi(z)\,t\prod_{\ell=1}^j r_\ell^c .
$$
This proves (3), including the independence from the size of $N$ relative to $x$.

## 3. Application and distinction from previous results

- [T. Tao, *Products of consecutive integers with unusual anatomy*, arXiv:2603.27990v3](https://arxiv.org/html/2603.27990v3), Theorem 1.7, shows that the integers in bad intervals outside $\mathcal S_2(x)$ have size $o(|\mathcal S_2(x)|)$, with a quantitative saving. The uniform measures on the two sets consequently differ by $o(1)$ in total variation. Apply that fact to the statistics defined by distinct prime factors; they agree with our cofactor conventions on a set of probability $1-o(1)$ by (14). This proves the corollary. Tao's Lemma 1.6 and Definition 6.4/Proposition 6.5 also identify the leading scale $p=x^{1/u_0+o(1/u_0)}$ and give many further primes on a coarse logarithmic scale. The assertions here concern the Gaussian fluctuations and successive *ordinary* ratios, which require finer scales than that concentration.
- The repeated-largest-prime condition and its scalar asymptotics were studied by [A. Ivić and C. Pomerance, *Estimates for certain sums involving the largest prime factor of an integer*](https://math.dartmouth.edu/~carlp/paper48.pdf), and [A. Ivić, *On a problem of Erdős involving the largest prime factor of \(n\)*](https://arxiv.org/pdf/math/0311056), especially equations (2.5), (3.1)–(3.4). The latter paper gives the scalar square-case integral and sharpens the analysis of integers not dividing $P(n)!$; the latter is a different conditioning event. The precise saddle is also closely related to [K. Ford's earlier calculation for that factorial event](https://fs.unm.edu/SNJ/TheNormalBehaviorOfTheSmarandacheFunction.pdf), whose scalar constant for the factorial event was corrected by Ivić. We do not claim the saddle mechanism or the leading scale is new.
- The variables in (3) differ from the normalized logarithmic masses of prime factors in the classical Billingsley law. See [R. Arratia and F. Kochman, *A Simple Direct Proof of Billingsley's Theorem*](https://arxiv.org/abs/1401.1553) for that setting and [W. Sun, *Tilting Billingsley's model toward a giant prime: two phase transitions*](https://arxiv.org/abs/2609.11735) for a different weight that rewards a giant prime. In (3) the sampling condition forces a subpower largest prime, and the nondegenerate successive comparators are the unlogged ratios. The targeted comparison did not locate the above joint limit for the repeated-largest-prime condition. This is not a priority claim.
