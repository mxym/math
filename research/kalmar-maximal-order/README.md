# Exact second term for the maximal number of ordered product representations

Research manuscript. The written proof received an independent internal mathematical review. It has not been externally peer reviewed. This note concerns enumeration of ordered products of prescribed types. An [alternative proof of the classical case](NEGATIVE_BINOMIAL_PROOF.md) uses independent negative binomial random variables.

Let $\Omega(n)$ count prime factors with multiplicity, and put $\Omega(1)=0$. Fix one of the allowed factor sets
$
\mathcal A=\{2,3,\ldots\}\quad\text{or}\quad
\mathcal A=\{d\ge2:\Omega(d)=r\},\qquad r\ge1\text{ fixed}.
$
An ordered product representation of $n$ is an ordered tuple of members of $\mathcal A$ with product $n$; entries may repeat, and the empty tuple is counted once for $n=1$. Let $F_k(n)$ count tuples of length $k$, $F(n)=\sum_k F_k(n)$, and $M(X)=\max_{1\le n\le X}F(n)$. The unrestricted case is the Kalmár function. The case $r=2$ consists of ordinary semiprime factors, including prime squares. For example, for distinct primes $p,q,u,v$ the latter count gives $F(p^4)=1$, $F(p^2q^2)=3$, and $F(pquv)=6$. Indeed, the middle case has the two orders of $p^2q^2$ as two square factors and the single repeated pair $(pq,pq)$; four distinct primes give three pairings and two orders.

Let $\rho>1$ be the unique root of $\sum_{d\in\mathcal A}d^{-\rho}=1$, and set
$
\mu=\sum_{d\in\mathcal A}d^{-\rho}\log d,\qquad
A=
\begin{cases}
\zeta(\rho)=2,&\mathcal A=\{2,3,\ldots\},\\
\displaystyle\sum_{\Omega(h)=r-1}h^{-\rho}, &\mathcal A=\{d:\Omega(d)=r\}.
\end{cases}
$
For $r=1$ the latter $A$ is 1; for $r=2$ it is the prime zeta value $\sum_p p^{-\rho}$. Existence and uniqueness of $\rho$ follow by continuity and strict monotonicity on $s>1$, decay at infinity, and divergence as $s\downarrow1$. For fixed $r$, the divergence follows from $\sum_{\Omega(d)=r}d^{-s}\ge(\sum_p p^{-s})^r/r!$. In the semiprime case the defining equation is $((\sum_p p^{-\rho})^2+\sum_p p^{-2\rho})/2=1$.

**Theorem.** For each of the specified factor sets,
$
\log M(X)=\rho\log X-
\bigl(C_{\mathcal A}+o(1)\bigr)
\frac{(\log X)^{1/\rho}}{\log\log X},
\qquad
C_{\mathcal A}=-\rho^2\zeta(1/\rho)(A/\mu)^{1/\rho}>0,
\tag{1}
$
as real $X\to\infty$. In the unrestricted case, $\mu=-\zeta'(\rho)$, so the coefficient is
$
C_{\mathcal A}=-\rho^2\zeta(1/\rho)\left(\frac{2}{-\zeta'(\rho)}\right)^{1/\rho},
\qquad \zeta(\rho)=2 .
$
This statement is for the maximum over all $n\le X$, not just for a subsequence of record values. In particular it implies the first-order deficit asymptotic at every sufficiently large strict Kalmár champion by setting $X$ equal to that champion.

## 1. Independent Poisson representation

For $d\in\mathcal A$ let $w_d=d^{-\rho}$; these weights sum to 1. If $k$ independent factors are drawn with probabilities $w_d$, their product $N_k$ satisfies
$
\Pr(N_k=n)=n^{-\rho}F_k(n).
\tag{2}
$
For $t>0$, instead take independent Poisson variables $Z_d$ of means $t w_d$, over $d\in\mathcal A$. The total $K_t=\sum_d Z_d$ is ${\rm Poi}(t)$ and is finite almost surely. Write $N(t)=\prod_d d^{Z_d}$, a finite product almost surely. Conditional on $K_t=k$, the counts are distributed as the unordered counts of $k$ independent draws with probabilities $w_d$. Therefore
$
\Pr(N(t)=n)=n^{-\rho}\sum_k \Pr({\rm Poi}(t)=k)F_k(n)
\le n^{-\rho}F(n).
\tag{3}
$
This also proves the relations for a countably infinite factor set, for instance by starting with a single Poisson number of draws and using finite-dimensional Poisson splitting. In the unrestricted case several values of $k$ can contribute to (3); none are identified with one another.

Write
$
V=t^{1/\rho},\qquad D(t)=V/\log V,\qquad R=\epsilon V
$
for a fixed cutoff $0<\epsilon<1/2$. Classify a factor $d$ according to the number of its prime occurrences exceeding $R$, counted with multiplicity: head factors have none, cross factors have one, and bad factors have at least two (including a squared tail prime). Each cross factor is uniquely $p h$ with $p>R$ prime and $h$ composed of primes $\le R$. The possible set $\mathcal H_R$ of $h$'s, including $1$ when allowed, is independent of $p$: all such $h$ in the unrestricted case, or $\Omega(h)=r-1$ in the fixed case. Put $A_R=\sum_{h\in\mathcal H_R}h^{-\rho}$. Then $A_R\to A>0$ as $R\to\infty$.

The cross multiplicity at $p$ is
$
Z_p^{\rm cross}=\sum_{h\in\mathcal H_R}Z_{ph}
\ \sim\ {\rm Poi}(\lambda_p),\qquad \lambda_p=t A_R p^{-\rho}.
\tag{4}
$
These variables are independent for the different tail primes and are independent of the head and bad counts. On conditioning each $Z_p^{\rm cross}$ to equal an integer $m_p$, the $m_p$ corresponding cofactors have the unordered counts of independent choices from $\mathcal H_R$ with probabilities $h^{-\rho}/A_R$. This follows by Poisson splitting. Below the vector $(m_p)$ has finite support.

For estimates let $S_R=\sum_{p>R}p^{-\rho}$ and $T_R=\sum_{p>R}p^{-\rho}\log p$. Partial summation of the prime number theorem, or the corresponding upper Chebyshev bounds, gives $S_R\ll R^{1-\rho}/\log R$ and $T_R\ll R^{1-\rho}$. Every bad integer has a divisor $pq$ for some tail primes $p,q$, allowing $p=q$. Dropping the restriction on $d/(pq)$ and counting possible pairs with overcount gives
$
\begin{split}
t\sum_{\rm bad} w_d &\le t\zeta(\rho)S_R^2
  \ll_\epsilon V^{2-\rho}/(\log V)^2=o(D(t)),\\
t\sum_{\rm bad} w_d\log d
&\ll t(S_R T_R+S_R^2)
  \ll_\epsilon V^{2-\rho}/\log V=o(V).
\end{split}
\tag{5}
$
For the second inequality expand $\log(pqh)=\log p+\log q+\log h$ and use $\sum_{h\ge1}h^{-\rho}\log h<\infty$. These bounds hold at fixed $\epsilon$.

## 2. The common tail modal cost

For $u\ge0$ put $b(u)=-\log\max_{j\ge0}\Pr({\rm Poi}(u)=j)$. One mode is $\lfloor u\rfloor$ (at a positive integer there is a second tied mode). Thus $b(u)=u$ on $0\le u\le1$; it is continuous and $b(u)=\frac12\log u+O(1)$ as $u\to\infty$ by Stirling. Define
$
B_\epsilon=\int_\epsilon^\infty b(Ay^{-\rho})\,dy,\qquad
B=\int_0^\infty b(Ay^{-\rho})\,dy .
$
Both are finite, and $B_\epsilon\uparrow B>0$ as $\epsilon\downarrow0$. For each fixed $\epsilon$,
$
\sum_{p>\epsilon V} b(\lambda_p)=\bigl(B_\epsilon+o(1)\bigr)D(t).
\tag{6}
$
Indeed, on $[\epsilon,L]$ the normalized prime counting measure $(\log V/V)\sum_p\delta_{p/V}$ converges on bounded intervals to Lebesgue measure by the prime number theorem, and $b(A_R y^{-\rho})$ converges uniformly to $b(Ay^{-\rho})$. The portion $p>LV$ is bounded by $t A_R\sum_{p>LV}p^{-\rho}\ll D(t)L^{1-\rho}$ for $L\ge1$, since $b(u)\le u$. This also bounds the integral tail, and one takes $L\to\infty$ after $t\to\infty$. The small-$y$ integral converges since $b(Ay^{-\rho})=O(1+|\log y|)$.

For each integer $n$, condition on the bad counts in the Poisson model. The event $N(t)=n$ fixes all $Z_p^{\rm cross}$ once the bad counts are fixed, or is impossible; no head factor has a prime exceeding $R$. Independence in (4) therefore gives
$
\Pr(N(t)=n)\le \exp\!\left[-\sum_{p>R} b(\lambda_p)\right].
\tag{7}
$
The same cost is attained for the joint cross event $E_{\rm cross}$ in which $Z_p^{\rm cross}=\lfloor\lambda_p\rfloor$ for every $p>R$, with no assumption on head or bad factors. The modal vector is finitely supported because $\lambda_p\to0$. The infinite product of the modal probabilities is justified by decreasing finite-coordinate events and $\sum_{p>R} b(\lambda_p)\le\sum_{p>R}\lambda_p<\infty$. No independence of the full tail prime valuations is being asserted.

## 3. Lower bound with a witness near the endpoint

Set $t=(\log X)/\mu$, still with $\epsilon$ fixed. Impose $E_{\rm cross}$ from section 2 and the independent event $E_{\rm bad}$ that all bad counts vanish. The latter has probability $\exp[-t\sum_{\rm bad}w_d]=\exp[-o(D(t))]$ by (5).

Reserve a single fixed allowed head factor $d_0$, namely $2$ in the unrestricted case and $2^r$ in the fixed-$r$ case. It is head once $R\ge2$, and $Z_{d_0}\sim{\rm Poi}(\lambda_0)$ with $\lambda_0=t d_0^{-\rho}$ remains independent of the conditioning and the rest. Let $L'$ denote the log of the product excluding this reserved count. Under the conditioning, all tail prime exponents of this product are fixed by the cross counts, while the head prime exponent vector, denoted $H=(H_q)_{q\le R,\ q\ {\rm prime}}$, has a joint countable distribution.

**Mean and variance of $L'$.** Unconditionally the full log product has mean $t\mu=\log X$. Under the two events, omitting the reserved factor, one has
$
\mathbb E L'=\log X-\lambda_0\log d_0-O_\epsilon(V),\qquad
\operatorname{Var}(L')\ll t.
\tag{8}
$
For the mean, the nonnegative loss consists of the bad contribution in (5) and
$\sum_{p>R}(\lambda_p-\lfloor\lambda_p\rfloor)(\log p+\bar\eta_R)$, where $\bar\eta_R$ is the mean of $\log h$ under the cofactor law. It is bounded uniformly for large $t$, as is the second moment of $\log h$, since $A_R$ is bounded below and the sums over all positive integers of $h^{-\rho}(\log h)^j$ converge for $j=1,2$. Choose a fixed $C>0$ with $A C^{-\rho}<1$. For $R<p\le CV$, the rounding loss is at most $\sum_{p\le CV}(\log p+\bar\eta_R)=O(V)$. For $p>CV$ it is at most $t A_R (T_{CV}+\bar\eta_R S_{CV})=O(V)$. This proves the mean estimate. For the variance, head counts excluding $d_0$ give at most $t\sum_{d\ge2}d^{-\rho}(\log d)^2$. For cross factors, the number of cofactors is deterministically $\sum_{p>R}\lfloor\lambda_p\rfloor\le\sum_{p>R}\lambda_p\le t$. Conditional Poisson splitting gives independent cofactor draws, and the tail $\log p$ contributions are fixed, so their variance is $O(t)$. The two parts are independent.

**Entropy of the head exponents.** The conditional mean of each $H_q$ is bounded by $Ct q^{-\rho}$, with a constant depending only on the fixed factor set, not on $\epsilon$. To see this, deleting the bad and reserved factors can only reduce the exponent mean, and the rounded cross means $\lfloor\lambda_p\rfloor$ do not exceed their unconditioned values. Finally
$
t\sum_{d\ge2}d^{-\rho}\nu_q(d)
\le t\zeta(\rho)\sum_{j\ge1}q^{-j\rho}\ll t q^{-\rho},
$
by counting each power $q^j$ dividing $d$. The entropy of a nonnegative integer variable of mean $m$ is at most
$
g(m)=(1+m)\log(1+m)-m\log m.
$
For $m>0$ this is obtained by comparison with the geometric law of mean $m$ via nonnegativity of relative entropy, and $m=0$ is trivial; the inequality also holds for countable support since the geometric cross-entropy is finite. The function $g$ is increasing and $g(m)\le1+\log(1+m)$. Subadditivity therefore gives
$
\begin{aligned}
\mathcal E(H)
&\ll \sum_{q\le R}\bigl(1+\log(V/q)\bigr) \\
&\ll \frac{R}{\log R}\left(1+\log(V/R)\right)
\ll \epsilon(1+|\log\epsilon|)\,D(t).
\end{aligned}
\tag{9}
$
Here $R<V$ and $Ct q^{-\rho}=C(V/q)^\rho$; the second estimate uses $\sum_{q\le R}\log(R/q)=\int_2^R\pi(u)\,du/u\ll R/\log R$. The last implicit constant depends only on the fixed factor set and not on $\epsilon$, once $t$ is sufficiently large at fixed $\epsilon$, since then $\log R\ge\frac12\log V$.

Apply Markov's inequality to the head self-information $-\log\Pr(H)$, with expectation $\mathcal E(H)$ computed under the two imposed events. Taking four times the right-hand bound in (9) as cutoff gives total probability at least $3/4$ for the set of atoms of information at most that cutoff. Chebyshev and (8) give probability at least $3/4$ for $|L'-\mathbb E L'|\le C'\sqrt t$ with $C'$ fixed. Since the conditioned tail exponents are fixed, $L'$ is a deterministic function of $H$, so the events intersect in an atom $H=h_*$ for which, writing $L_*'$ for the associated log product,
$
-\log\Pr(H=h_*)\ll \epsilon(1+|\log\epsilon|)D(t),\qquad
L_*'=\log X-\lambda_0\log d_0+O_\epsilon(V+\sqrt t).
\tag{10}
$
No independence of the head exponents is needed.

Choose $j=\lfloor(\log X-L_*')/\log d_0\rfloor$ as the value of the independent reserved count. It is nonnegative for large $t$, because $j=\lambda_0+O_\epsilon(V+\sqrt t+1)$ and $V=o(t)$. The resulting integer $n$ has $\log X-\log d_0<\log n\le\log X$. Stirling and Taylor expansion of $\lambda_0-j+j\log(j/\lambda_0)$ around $\lambda_0$ give
$
-\log\Pr(Z_{d_0}=j)\ll_\epsilon \frac{(j-\lambda_0)^2}{t}+\log t
\ll_\epsilon V^2/t+\log t=o(D(t)),
\tag{11}
$
since $V^2/t=V^{2-\rho}$. It is the fixed reserve count that permits endpoint adjustment without a loss on the main scale. Combining (3), (5), (6), (10), and (11) gives
$
\log M(X)\ge \rho\log X -
\left(B_\epsilon+O\bigl(\epsilon(1+|\log\epsilon|)\bigr)+o_\epsilon(1)\right)D(t).
\tag{12}
$
The $O$-constant here is uniform as $\epsilon\downarrow0$, by (9).

## 4. Upper bound and the possible tuple lengths

For a fixed integer $k$ tending to infinity, apply (7) at Poisson parameter $t=k$. Since $\Pr({\rm Poi}(k)=k)\asymp k^{-1/2}$, (2) and the conditional Poisson law give for every $n$
$
F_k(n)n^{-\rho}=\Pr(N_k=n)
 \le O(\sqrt k)\exp[-(B_\epsilon+o(1))D(k)] .
\tag{13}
$
The error in the exponent is independent of $n$; it comes solely from (6).

To show that the correct $k$ is central, choose an integer $n\le X$ attaining $M(X)$ and a $k$ maximizing $F_k(n)$. There are at most $1+\log X/\log2$ possible lengths because every factor is at least 2. By (12) at one fixed cutoff and (2),
$
\log F_k(n)\ge \rho\log X-O(D(t)),\quad
\log n=\log X-O(D(t)),\quad
\Pr(N_k=n)\ge \exp[-O(D(t))],\qquad t=(\log X)/\mu .
\tag{14}
$
In fact the first inequality follows from $F(n)\le(1+\log X/\log 2)\max_k F_k(n)$, and the second from $F_k(n)\le n^\rho$. The third follows by using $n\le X$ in (2).

For one independently drawn factor $d$, the centered log $Y=\log d-\mu$ has $\log\mathbb E e^{uY}=O(u^2)$ as real $u\to0$, because $\sum_{d\in\mathcal A}d^{-\rho+u}$ converges in a neighborhood of zero. For any fixed $\delta>0$, if $|\log n-\mu k|\ge\delta\log X$, a two-sided Chernoff bound gives $\Pr(N_k=n)\le 2e^{-c_\delta\log X}$ uniformly in $k\le\log X/\log2$: choose $u>0$ sufficiently small depending on $\delta$, and apply the bound at $u$ or $-u$. Since $D(t)=o(\log X)$, this contradicts (14) for sufficiently large $X$. Hence $k/t\to1$, so $D(k)/D(t)\to1$. Now (13) and the length count imply
$
\log M(X)\le \rho\log X-(B_\epsilon+o(1))D(t).
\tag{15}
$
The factors polynomial in $\log X$ from the length count and Poisson conditioning have logarithms $o(D(t))$.

In (12) and (15), first take $X\to\infty$ at fixed $\epsilon>0$, and then let $\epsilon\downarrow0$. We obtain $\log M(X)=\rho\log X-(B+o(1))D((\log X)/\mu)$.

## 5. Computing the constant

For $\lambda$ not an integer, differentiation of the modal probability gives $b'(\lambda)=\{\lambda\}/\lambda$, with $\{\lambda\}$ the fractional part. The function is continuous at the integers and locally absolutely continuous. With $s=1/\rho\in(0,1)$, substitution $\lambda=Ay^{-\rho}$, followed by integration by parts, shows
$
B=\frac{A^{1/\rho}}{\rho}\int_0^\infty b(\lambda)\lambda^{-s-1}d\lambda
=A^{1/\rho}\int_0^\infty \{\lambda\}\lambda^{-s-1}d\lambda
=-\rho A^{1/\rho}\zeta(1/\rho).
$
Both boundary terms vanish by the linear bound at zero and logarithmic bound at infinity. The last equality follows, for $0<s<1$, by combining the integral on $(0,1)$ with
$\zeta(s)=s/(s-1)-s\int_1^\infty\{u\}u^{-s-1}du$, the continuation of the floor-integral identity from $\Re s>1$. The fractional-part integral is positive. Since
$D((\log X)/\mu)\sim\rho\mu^{-1/\rho}(\log X)^{1/\rho}/\log\log X$, this proves (1).

## Prior work and precise scope

- Einar Hille, [A problem in “Factorisatio Numerorum”](https://doi.org/10.4064/aa-2-1-134-144), *Acta Arith.* 2 (1936), 134–144, is an early source for maximal order and restrictions on the allowed factors.
- For the unrestricted Kalmár function, Marc Deléglise, Mohand-Ouamar Hernane, and Jean-Louis Nicolas, [Grandes valeurs et nombres champions de la fonction arithmétique de Kalmár](https://doi.org/10.1016/j.jnt.2007.07.003), *J. Number Theory* 128 (2008), 1676–1716, Theorem 3, gave bounds with two constants on the scale $(\log X)^{1/\rho}/\log\log X$. The published version, p. 1715, §6, open problem 2 (see the [published author copy](https://www.academia.edu/113323670/Grandes_valeurs_et_nombres_champions_de_la_fonction_arithm%C3%A9tique_de_Kalm%C3%A1r)), asks whether there is one constant $C$ for
$\log K(N)=\rho\log N-(C+o(1))(\log N)^{1/\rho}/\log\log N$ as $N\to\infty$ through strict Kalmár champions. The earlier [arXiv version](https://arxiv.org/abs/math/0702222) has an abbreviated open-problem section.
- Noah Lebowitz-Lockard, [The distribution of numbers with many ordered factorizations](https://www.numdam.org/item/JTNB_2021__33_2_583_0.pdf), *J. Théor. Nombres Bordeaux* 33 (2021), 583–607, p. 584, states the corresponding conjecture for $X^\rho\exp[-(C+o(1))(\log X)^{1/\rho}/\log\log X]$ as the maximum over all $n\le X$, with $X\to\infty$. Equation (1) directly treats this all-$X$ form and implies the champion-subsequence form. Lebowitz-Lockard’s later [On a theorem of Erdős and Loxton](https://arxiv.org/abs/2504.03446) concerns the average for a different divisor-chain partition count.
- Mohand-Ouamar Hernane and Jean-Louis Nicolas, [Grandes valeurs du nombre de factorisations d’un entier en produit ordonné de facteurs premiers](https://link.springer.com/article/10.1007/s11139-007-9028-6), *Ramanujan J.* 14 (2007), 277–304, give the two-constant order for prime factors, with $P(\rho)=1$. Their published abstract specifies that upper and lower form. Hernane's [2005 doctoral dissertation](https://dspace.usthb.dz/server/api/core/bitstreams/ed3a6c85-7bb7-42c0-9f86-659a89758425/content#page=51), *Méthodes asymptotiques en analyse et théorie des nombres*, USTHB, p. 46, §2.7, open problem 1, formula (2.7.130), explicitly asks for a common coefficient along strict prime-factorization champions, with $\lambda$ the root of $\sum_p p^{-\lambda}=1$. Formula (1) for $r=1$ treats all $X$ and specializes to the dissertation's champion-point form. The semiprime factors studied here are unordered internally but their sequence in an ordered product is ordered; fixed $r>1$ does not reduce to the prime-only multinomial.
- Samuel Karlin, [Central limit theorems for certain infinite urn schemes](https://doi.org/10.1512/iumj.1968.17.17020), *J. Math. Mech.* 17, 373–401, is a classical source for occupancy Poissonization. The present split uses Poissonization of whole factors, not independent Poisson modeling of all their prime exponents.

A focused check of later papers did not locate an existing value of the common constant in these maximal-order results. No claims are made about other open questions concerning Kalmár champions, uniformity in a growing $r$, or unordered multiplicative partitions.

## Proof verification checklist

1. Verify (2)–(3), especially lengths in the unrestricted case; the maximum over lengths loses only $O(\log\log X)$ in the logarithm.
2. In the tail cut, check factors with two copies of the same tail prime are bad. Every other factor with one tail occurrence is uniquely $ph$, and all its cofactor choices have the same normalized law independently of $p$.
3. Check both bad-factor bounds (5), including the $\log d$-weighted one. At fixed $\epsilon$, the first is $o(D(t))$ and the second $o(V)$, not merely $o(t)$.
4. Check that the common tail modal event exists with its full probability product; for the upper bound condition on bad counts instead of assuming full tail independence. The prime Riemann sum takes $t\to\infty$ at fixed $\epsilon,L$, and then $L\to\infty$.
5. In the lower bound, confirm rounding causes at most $O_\epsilon(V)$ log-mass loss and all retained conditional fluctuations have variance $O(t)$; the head atom entropy cost has a constant independent of $\epsilon$ for all sufficiently large $t$ at fixed $\epsilon$.
6. Confirm the head atom event determines $L'$ because every tail exponent is then fixed; no conditioning on the reserved variable has occurred. Its adjustment costs $O_\epsilon(V^2/t+\log t)=o(D(t))$, with a nonnegative count, and makes $\log n$ lie within a bounded interval below $\log X$.
7. In the upper bound, (14) forces both $\log n=\log X-o(\log X)$ and a non-exponentially-small atom for some $k$; the mgf bound excludes noncentral lengths and permits $D(k)\sim D((\log X)/\mu)$.
8. Only after taking $X\to\infty$ may $\epsilon\downarrow0$; verify the factor $\rho$ from converting $V/\log V$ and the second factor $\rho$ from integrating the Poisson modal cost. No numerical evaluation or unproved hypothesis is used.
