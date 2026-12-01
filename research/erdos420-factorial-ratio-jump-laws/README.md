# Logarithmic windows for the divisor function of a factorial

Research note with a complete written proof and finite arithmetic checks; not independently reviewed. Parts I and II are unconditional. Part III assumes a specified **uniform prime-tuples hypothesis**. Neither the uniform growth question nor the unconditional density question in [Erdős problem 420](https://www.erdosproblems.com/420) is claimed here.

Let $D(n)=\tau(n!)$ and
$$
 F_H(n)=\frac{D(n+H)}{D(n)},\qquad w_r=\log(1+1/r).
$$
Use natural logarithms. Unless specified otherwise, the starting point $n$ is uniform among integers in $(X,2X]$.

**I. Unconditional sparse-window law.** For any integer sequence $1\le H=H(X)=o(\log X)$, the measures
$$
 \frac{\log X}{H}\,\mathcal L\big(\log F_H(n)\big)
$$
converge vaguely on $(0,\infty)$ to $\sum_{r\ge1}r^{-1}\delta_{w_r}$. More specifically,
$$
 \Pr(F_H(n)\ge2)\sim H/\log X.                                    \tag{1}
$$
For every fixed $T>0$, uniformly for $1\le H\le T\log X$,
$$
 \mathbb E\log F_H(n)=\frac{H}{\log X}
          \left(\sum_{r\ge1}\frac{w_r}{r}+o(1)\right).              \tag{2}
$$

**II. Unconditional failure of constant normal order.** If $H(n)$ is any integer function with $H(n)/\log n\to\lambda\in(0,\infty)$, then for every fixed integer $m\ge1$,
$$
 \liminf_{X\to\infty}\frac1X
       \#\{n\le X:F_{H(n)}(n)\ge2^m\}>0.                            \tag{3}
$$
In particular there is no finite constant $g$ to which $F_{H(n)}(n)$ tends along a set of starts of natural density one. This corrects two incompatible normal-order assertions as printed in §3 of Erdős–Graham–Ivić–Pomerance (1996); it does not change their one-step theorem or their worst-case interval results.

**III. Conditional critical-window process.** Under hypothesis (H) in §4 below, for each fixed $T>0$ the process
$$
    \left(\log F_{\lfloor t\log X\rfloor}(n):0\le t\le T\right)
       \ \Longrightarrow\
    \left(\sum_{r\ge1} w_r Z_r(t):0\le t\le T\right)                \tag{4}
$$
in the Skorokhod $J_1$ topology, where the $Z_r$ are independent Poisson processes of respective rates $1/r$. The series of paths converges uniformly almost surely on compact time intervals. The limit at every $t>0$ is atomless, with full support $[0,\infty)$. Thus the density question for the particular window $\lfloor\log n\rfloor$ has an affirmative answer under (H), in fact with positive limiting dyadic proportion in each nonempty open subinterval of $(1,\infty)$ for $F_{\lfloor\log n\rfloor}(n)$. No corresponding claim is made for all smaller, variable windows.

## 1. Reduction to prime-cofactor marks

Write $P(u)$ for the largest prime factor of $u\ge2$ and $\rho(u)=u/P(u)$. The one-step estimate in [Erdős–Graham–Ivić–Pomerance, Theorem 2](https://math.dartmouth.edu/~carlp/factorial.pdf#page=4) is
$$
 D(u)/D(u-1)=1+\frac{P(u)}u+O(u^{-1/2})
           =1+\frac1{\rho(u)}+O(u^{-1/2}),
$$
uniformly in $u\ge2$. Taking logs, both exact and main ratios are at least one, so telescoping gives
$$
 \log F_H(n)=\sum_{i=1}^{H} w_{\rho(n+i)}+O(H/\sqrt X)
       \qquad(X<n\le2X).                                          \tag{5}
$$
For fixed $R$, sufficiently large $X$, and $r\le R$, the mark $\rho(n+i)=r$ is equivalent to $r\mid n+i$ and $(n+i)/r$ prime: the latter quotient is bigger than every divisor of $r$. For arbitrary $r$, the implication from the mark to the primality of the quotient always holds.

Define $Q_r(n,H)=\#\{1\le i\le H:\rho(n+i)=r\}$. For each fixed $r$ the prime number theorem gives, uniformly for $0\le H\le T\log X$,
$$
 \mathbb E Q_r(n,H)=\frac{H}{r\log X}(1+o_r(1))                    \tag{6}
$$
when $H\ge1$. Indeed, for each $i$ the quotient primes run over the interval $((X+i)/r,(2X+i)/r]$, of length $X/r$ and comparable endpoints. For the large-cofactor remainder we have the uniform estimate
$$
 \mathbb E\sum_{i=1}^H w_{\rho(n+i)}\mathbf1_{\rho(n+i)>R}
 \ll \frac{H}{R\log X}+\frac H{\sqrt X}
       \qquad(1\le R\le\sqrt X).                                  \tag{7}
$$
For $R<r\le\sqrt X$ use $w_r\le1/r$ and the upper bound $\pi((2X+H)/r)\ll X/(r\log X)$ for each site. The sum of $1/r^2$ past $R$ is $O(1/R)$. For $r>\sqrt X$ the weight is at most $1/\sqrt X$ at every site. Combining (5)–(7), first with fixed $R$ and then with $R\to\infty$, proves (2); it also gives an unconditional $O(H/\log X)$ bound for the total mean.

We will use the following pair-count bound:
$$
 \mathbb E\left(\sum_{r\le R} Q_r(n,H)\right)_2
          \ll_R H^2/(\log X)^2                                  \tag{8}
$$
for fixed $R$, where $(z)_2=z(z-1)$. To prove it, two marks must occur at distinct sites. Fix sites $i\ne j$ and marks $r,s\le R$. The two divisibility constraints are incompatible unless $\gcd(r,s)\mid i-j$ and then give one residue class $n=a\bmod L$, $L=[r,s]$. The candidate primes are
$$
      (L/r)v+(a+i)/r,\qquad (L/s)v+(a+j)/s,\qquad n=a+Lv.
$$
The slope-intercept determinant is $L(j-i)/(rs)\ne0$. The classical two-linear-form upper sieve bounds their simultaneous prime count by
$$
 \ll_R \frac{X}{(\log X)^2}
           \prod_{p\mid |j-i|}(1-1/p)^{-2}.                       \tag{9}
$$
For clarity, the local root count equals two except at primes dividing the two slopes or their determinant. The slopes are bounded in terms of $R$, and every prime divisor of the determinant divides $j-i$. On an admissible system the bound is $O(X/(\log X)^2)$ times the normalized local Euler product, which is at most the factor in (9) times an $R$-constant. If some prime obstructs every residue, it is bounded in terms of $R$ (at most 2 if neither slope vanishes there); the forms take only values comparable to $X$ in the interval, so there are no prime pairs for large $X$. The general upper sieve with this uniformity is given, for example, in [Ford, Theorem 2.5 and its proof](https://ford126.web.illinois.edu/sieve2023.pdf#page=19), applied after translating the interval for $v$. The multiplicative factor in (9) has bounded mean over $1\le d\le H$: expand it as $\sum_{e\mid d}\mu^2(e)\prod_{p\mid e}\big((1-1/p)^{-2}-1\big)$ and use the convergent Euler product after summing $\lfloor H/e\rfloor\le H/e$. Summation over the sites and over fixed marks now gives (8). The same method for $R=1$ gives second moment $O_{\lambda,c}(X)$ for the **unnormalized sum over starts** $cX<n\le X$ of the squared prime count in a window of length at most $2\lambda\log X+O(1)$, for any fixed $c>0$: the index-range length is still $O(X)$, and the one-site prime count has the same $O(X/\log X)$ bound.

## 2. The unconditional sparse-window law

Let $\phi$ be continuous with compact support in $(0,\infty)$; extend it by zero at zero and on the negative half-line. For fixed $R$, put $V_R=\sum_{r\le R}w_r Q_r(n,H)$. If there is at most one mark at most $R$, then $\phi(V_R)=\sum_{r\le R}\phi(w_r)Q_r(n,H)$. On the remaining event the discrepancy has absolute value at most a constant times the number of such marks. By (8) its expected absolute value is $O_{\phi,R}(H^2/\log^2 X)=o_{\phi,R}(H/\log X)$. Equation (6) yields
$$
   \frac{\log X}{H}\mathbb E\phi(V_R)\ \longrightarrow\
                   \sum_{r\le R}\frac{\phi(w_r)}r.                \tag{10}
$$
To remove the cutoff in this scaled expectation, choose $a>0$ such that $\phi$ vanishes below $a$ and fix $0<\eta<a/2$. If $|\log F_H-V_R|\le\eta$, the difference between the tests is at most the continuity modulus $\omega_\phi(\eta)$ and vanishes unless $V_R\ge a/2$. The latter event has probability $O_a(H/\log X)$ by (6)–(7), with an absolute bound on the mean uniform in $R\le\sqrt X$. The complementary event $|\log F_H-V_R|>\eta$ has probability $O_\eta(H/(R\log X)+H/\sqrt X)$ by (5), (7), and Markov. Hence the normalized limsup difference in (10) is $O_a(\omega_\phi(\eta))+O_{\phi,\eta}(1/R)$. First send $R\to\infty$ and then $\eta\to0$. This proves vague convergence, including bounded or constant $H$.

To obtain (1), observe that a prime in the window gives a factor exactly 2 at that one step and every other step is nondecreasing. By (6) and (8), the probability of at least one prime is asymptotic to $H/\log X$. Conversely, on the event of no prime and at most one mark $r\le R$, $V_R\le w_2<\log 2$. To have $F_H\ge2$ there must then be an error plus discarded contribution at least $\log 2-w_2$. The discarded contribution is controlled by (7). The probability of two or more fixed-range marks is $o_R(H/\log X)$ by (8). Letting $X$ and then $R$ tend to infinity shows that the no-prime event gives $o(H/\log X)$ additional cases. This separate argument is needed because $\log 2$ is an atom of the limiting **sparse** measure.

## 3. Positive lower density of large ratios at every critical length

Fix $m\ge2$ and $\lambda>0$, and choose $0<\epsilon<\min(1/4,\lambda/16)$. [Maynard's dense-cluster theorem, Theorem 3.3](https://arxiv.org/pdf/1405.2593#page=3) gives $\gg_{\lambda,m} X/\log X$ primes $p\le X/2$ beginning $m$ consecutive primes of diameter at most $\epsilon\log(X/2)$. Here one can take modulus $q=2$ and class 1. Since the theorem counts primes up to an endpoint, not necessarily in each dyadic interval, use the prime number theorem to remove $p\le cX$ for a sufficiently small fixed $c=c_{\lambda,m}>0$, retaining $\gg_{\lambda,m} X/\log X$ primes. The case $m=1$ follows from the case $m=2$.

For each retained $p$ take every integer $n$ with $1\le p-n\le\lfloor\lambda\log X/8\rfloor$. Each such $n$ is in $[cX/2,X]$ for large $X$. As $H(n)\sim\lambda\log n$ and $\log n/\log X\to1$ uniformly on this range, its window $(n,n+H(n)]$ contains all $m$ cluster primes. Let $A(n)$ be the number of retained primes assigned to start $n$ in this way. Then $\sum A(n)\gg_{\lambda,m}X$. Also $A(n)$ is bounded by the number of primes in a window of length $\lceil2\lambda\log X\rceil$ starting at $n$; its sum of squares is $O_{\lambda,m}(X)$ by the second-moment bound after (9). By Cauchy–Schwarz there are $\gg_{\lambda,m}X$ distinct starts with $A(n)>0$. Their factorial ratios are at least $2^m$, proving (3).

The [1996 author-hosted PDF, p. 5](https://math.dartmouth.edu/~carlp/factorial.pdf#page=5), in two adjacent sentences after equation (6), says both that the normal order is 1 for $H(n)=o((\log n)^2)$ and that it is a constant $g(\lambda)>1$ when $H(n)\sim\lambda\log n$. These statements are mutually incompatible as written. Equation (3) rules out both asserted constant normal orders in the critical regime. The first-order expectation (2) is an average of the **logarithm** and does not rescue either normal-order assertion.

## 4. Uniform hypothesis and the mixed singular-series mean

The additional hypothesis is the following uniform version of the prime-tuples asymptotic, including affine forms with finitely many allowed slopes.

**(H)** Fix integers $j,R\ge1$ and real $T>0$. For any marks $r_1,\ldots,r_j\le R$, distinct shifts $1\le i_\nu\le T\log X$, and integer $0\le a<L=[r_1,\ldots,r_j]$ with $r_\nu\mid a+i_\nu$ for all $\nu$, put
$$
 \ell_\nu(v)=(L/r_\nu)v+(a+i_\nu)/r_\nu .
$$
The number of $v$ with $X<a+Lv\le2X$ for which all $\ell_\nu(v)$ are prime is
$$
  \frac{X}{L(\log X)^j}\bigl(\mathfrak S(a,\mathbf i)+o_{j,R,T}(1)\bigr)
                                                                    \tag{11}
$$
uniformly in the indicated choices, where
$$
  \mathfrak S(a,\mathbf i)
      =\prod_p \frac{1-\nu_p/p}{(1-1/p)^j}
$$
and $\nu_p=\#\{v\bmod p:\prod_\nu\ell_\nu(v)=0\bmod p\}$. The assertion at singular series zero is immediate for sufficiently large $X$ since any obstructing prime is bounded in terms of $j,R$. Distinct shifts give distinct, nonproportional forms. They all have size comparable to $X$ on the indicated interval; this accounts for the normalization by $\log X$ rather than individual logarithms. Hypothesis (H) is not a consequence used here of bounded prime gaps or of the sieve in (9).

Let $U\to\infty$. For fixed marks $r_\nu\le R$ let each shift $i_\nu$ range over an integer interval $I_\nu$ of length comparable to $U$, within $[-C U,C U]$ for a fixed constant $C$, and require the shifts distinct. Then the following average is unconditional:
$$
 \frac{1}{\prod_\nu |I_\nu|}
 \sum_{\substack{\mathbf i\in\prod I_\nu\\i_\nu\ {\rm distinct}}}
 \frac1L\sum_{\substack{a\bmod L\\r_\nu\mid a+i_\nu\ (\forall\nu)}}
            \mathfrak S(a,\mathbf i)
          =\frac{1+o(1)}{\prod_\nu r_\nu}.                         \tag{12}
$$
The normalizing factor $1/L$ counts the congruence class of the starting point; one must not replace it by $1/\prod r_\nu$ pointwise.

Here is a proof. Truncate at $z=c_1\log U$ with $c_1>0$ small, put $P_z=\prod_{p\le z}p$, and average complete independent shift residues mod $L P_z$. For fixed $a\bmod L$ the divisibility conditions have joint probability $1/\prod r_\nu$. Conditional on them, the intercepts $(a+i_\nu)/r_\nu$ are independent uniform residues mod $P_z$: each divisibility class has $LP_z/r_\nu$ representatives and that number is a multiple of $P_z$. For each prime $p\le z$ and fixed $v\bmod p$, each linear form is therefore nonzero with probability $1-1/p$, independently over the coordinates. Averaging $v$ shows that the mean normalized local factor is 1. The intercepts at different primes are independent by CRT, so the mean truncated product conditional on the divisibility constraints is also 1. Averaging over $a$ gives the desired complete-residue answer. Because $LP_z\le U^{1/2}$ for sufficiently small fixed $c_1$ and large $U$, the relative frequencies of individual residues on each real shift interval are $1+O(LP_z/U)$ times the uniform frequencies; the summand is nonnegative. The removal of diagonals has error $O_j(U^{-1}(\log z)^j)$: the truncated product is bounded by the inverse of the first $z$ Mertens product raised to power $j$.

It remains to put back the primes $p>z$ on the distinct-shift tuples. For these primes the slopes are units for large $U$, and the roots coincide only when $p$ divides some $i_\nu-i_\mu$. The normalized local factor is $1+O_j(p^{-2})$ at other primes and $1+O_j(p^{-1})$ at a collision. The nonzero product of differences has log absolute magnitude $O_{j,C}(\log U)$, so it has $O(\log U/\log z)$ prime factors bigger than $z$. The omitted factors consequently have product $1+o(1)$ uniformly, since $\log U/(z\log z)=o(1)$. If a small-prime factor is zero, both the full and truncated products are zero. This proves (12), a marked, finite-slope version of the singular-series averaging in Gallagher's argument.

## 5. Proof of the conditional process statement

For fixed $R$ consider the point measure with one atom $(i/\log X,r)$ when $1\le i\le T\log X$ and $\rho(n+i)=r\le R$. Take disjoint time intervals of positive length and a finite list of such marks. Each mixed factorial moment of the associated box counts expands into a sum over the indicated shift boxes, with the shifts distinct: the same site cannot have two different marks, and factorial moments already exclude repeats within one box. Congruence classes on $n$ produce the factor $1/L$ in (11). Apply (11) to the shifted forms and (12) with $U=\log X$. The uniform $o(1)$ in (11) causes total error $o(1)$ in every fixed-order normalized moment because there are only $O((\log X)^j)$ tuples. The limiting factorial moments are exactly those of independent Poisson counts, with mean equal to the length of the time interval divided by $r$.

For completeness, bounded first moments give tightness of each finite vector. Bounded moments of higher order of the sum give uniform integrability of every fixed mixed moment. Any subsequential limit has the displayed mixed factorial moments. Expanding the joint generating function at $1+t_i$ for $t_i\ge0$ into its nonnegative series shows that it is $\exp(\sum_i \lambda_i t_i)$ with $\lambda_i$ the box means, identifying the law. This proves the joint counts. For the point measures on the compact space $[0,T]\times[1,R]_{\mathbb Z}$, their total counts are tight, which gives tightness of the measures themselves (the configurations of at most any fixed number of points on a compact space form a compact set). Step functions on fine partitions approximate continuous tests uniformly, with error bounded by the test approximation error times the total count. Thus the joint counts identify the point-process limit as the finite marked Poisson process of independent rates $1/r$. Its atoms have distinct times almost surely and avoid both endpoints. Mapping the point process to the cumulative sum of weights $w_r$ is continuous there for $J_1$: match the finitely many ordered jumps and use piecewise-linear time changes that match their times. The cutoff cumulative processes therefore converge in $J_1$ at fixed $R$.

Now (5) and (7), used at the largest time $T$, imply that the sup norm error between the full and cutoff log processes tends to zero in probability uniformly in large $X$ as $R\to\infty$. The corresponding limiting Poisson tail has expected sup norm $T\sum_{r>R}w_r/r\ll T/R$; the whole nonnegative series has finite sum almost surely at time $T$, yielding almost sure uniform convergence of its paths. Since the $J_1$ distance is at most the sup distance when the time change is the identity, these two truncations and convergence at each fixed $R$ give (4).

For support at any $t>0$, approximate any nonnegative target by an integer multiple of one sufficiently small $w_r$. Choose a fixed cutoff large enough to include that mark and to make the expected tail as small as desired. The event of that many jumps of the chosen type and zero jumps of the other finitely many types has positive probability. Independently the tail is small with positive probability by Markov. This proves full support. To see absence of atoms, restrict to marks indexed by primes $p\ge5$. The numbers $w_p=\log((p+1)/p)$ for any finite group of such primes are linearly independent over the rationals: the factor of the largest remaining prime cannot be supplied by smaller primes or their successors. Thus the maximum point mass of their finite weighted sum equals the product of the individual Poisson maximum point masses, $\exp(-t\sum 1/p)$ over sufficiently large primes, for which mean $t/p<1$. This tends to zero by divergence of the prime harmonic series. Adding independent remaining marks cannot increase a maximum atom. Finally, for $n\in(X,2X]$, the difference between $\lfloor\lambda\log n\rfloor$ and $\lfloor\lambda\log X\rfloor$ is bounded by an absolute-in-$X$ number of additional sites for each fixed $\lambda$. Their expected total log contribution tends to zero by the one-site bound used in (2). So the marginal limit applies to the original moving length $\lfloor\log n\rfloor$, and full support and atomlessness give the stated conditional density result.

## Closest sources and checks

* The original ratio questions are [Erdős–Graham, printed p. 83](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf) and [problem 420](https://www.erdosproblems.com/420). [Erdős–Graham–Ivić–Pomerance, *On the number of divisors of n!*, 1996](https://doi.org/10.1007/978-1-4612-4086-0_19), author-hosted pp. 4–5, gives the one-step result and indicates the fixed-window average order and the two normal-order statements just discussed. [The recent *Long runs of integers with small prime factors and the divisor function of n!*](https://arxiv.org/abs/2609.15597) improves the extreme lower bound for the first window with ratio at least 2, a different question. The [Problem a Day working report](https://erdosproblemaday.com/report/420) already explicitly identifies the contradictory printed sentences and derives the prime-cofactor reduction; it does not give the correction (3) or the laws here. We used the scanned printed paragraph, not an inference from an OCR exponent.
* [Maynard, *Dense clusters of primes in subsets*, Theorem 3.3](https://arxiv.org/pdf/1405.2593#page=3) supplies the unconditional high-cluster input. [Gallagher, *On the distribution of primes in short intervals*](https://doi.org/10.1112/S0025579300016442) treats the conditional Poisson limit for the unmarked prime count; setting $r=1$ recovers that input and mechanism. [Freiberg, *Biases in the distribution of primes in short intervals*](https://arxiv.org/abs/2609.33692) studies finer conditional asymptotics for unmarked prime counts. The extra statements here concern the varying cofactor marks, the weighted factorial observable, and its unconditional and conditional regimes. No earlier full weighted law of this form was located in the checked sources.
* Finite checks, separate from proof: exact rational CRT averages for ten mixed-mark/prime-cutoff configurations, including repeated marks and slopes with local nonunits, with 131,520 compatible shift/residue evaluations and 304,200 exact determinant checks. Also compared the 3,999 exact Legendre-factorial increments through 4,000 to the logarithmic approximation, including 2,913 exact large-prime components. These test identities and arithmetic conventions, not (H), the asymptotic laws, or originality.

The unconditional results here are distribution statements, not the all-starts growth in the first question of #420. The affirmative density statement in the logarithmic window is conditional exactly as stated.
