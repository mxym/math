# A common positive weight on the two summands, including the individual parities

Fix $X=N/3$, $L=\log N$, $I=[N/3,2N/3]$, $S=\mathfrak S(N)$ for even $N$. Fix a symmetric, nonnegative smooth $W$ supported inside $(1/3,2/3)$ with $B=\int W>0$. For $m=N-n$ use the sums
$$
 [C,E]=\frac{1}{M}\sum_{\substack{n\in I\\(n,N)=1}}
            W(n/N) C(n) E(m),\qquad
 M=\frac{NSB}{L^2},\qquad
 \overline C=\frac{L}{NB}\sum_{\substack{n\in I\\(n,N)=1}}W(n/N) C(n).
$$
Here $P$ is the unweighted indicator of the primes, and $\lambda(n)=(-1)^{\Omega(n)}$. We use the distribution inputs of the [first-prime subtraction](../angular_prime_first_composite/Proof.md), including [Lichtman, Propositions 3.2, 5.2, 6.1 and the one-long-variable estimate](https://arxiv.org/html/2309.08522v1). This note uses the classical Rosser model and that note's [rational scalar certificate](../angular_prime_first_composite/check.py). It does not assume a zero-free half-plane.

**Proposition 106.** There is a family of nonnegative weights $U=U_\xi$ on the integers with $U(p)=1$ on central primes. Only prime factors up to $X^{.1975}$ are inspected, with multiplicity when necessary. Each weight is bounded for fixed $\xi$ and supported on integers with no prime factor $\le X^\xi$. There are numbers $D=D_{N,\xi}$ with
$$
   2-o_*(1)\le D\le 3.446+o_*(1)
$$
such that
$$
 \begin{split}
 \overline U&=D+o_*(1),\qquad
                \overline{\lambda U}=o_*(1),\\
 [P,U]&=D+o_*(1),\qquad [U,U]=D^2+o_*(1),\qquad
              [\lambda U,U]=o_*(1).                                \tag{1}
 \end{split}
$$
Here $o_*(1)$ denotes an error tending to zero in upper absolute limit as $N\to\infty$ and then $\xi\downarrow0$. The meshes of the weights are chosen in Section 1. The entry $[\lambda U,\lambda U]$ is **not** evaluated.

Consequently, under the probability proportional to $W(n/N)U(n)U(m)$ on unit rows, both prime probabilities equal
$$
                    \alpha=1/D+o_*(1)>.2901                          \tag{2}
$$
for sufficiently small fixed $\xi$ and then sufficiently large $N$. Each summand separately has either parity with probability $1/2+o_*(1)$. If $[P,P]=o(1)$, then for the same choice of parameters, eventually
$$
 \begin{split}
   \operatorname{Corr}(P(n),P(m))&<-.4085,\\
   \mathbb P(n,m\text{ both composite})&<.42,\\
   \mathbb E\,\lambda(n)\lambda(m)&<.68 .                            \tag{3}
 \end{split}
$$
The first bound strengthens the $-3/8$ limit in [Proposition 73](DoubleLinear.md). The last one is an upper bound. It still allows completely opposite signs.

The key issue with using a one-sided bound twice is that the short-prime cutoff of the source then equals the one in the sieve. We give a uniform choice of the auxiliary levels before this cutoff is fixed. In particular we use the underlying **centered progression estimates** from the cited argument. Its final one-sided inequality alone would not imply (1).

## 1. A pointwise positive weight

Write $R_v(n)=\mathbf1_{P^-(n)>X^v}$, $a_j=.1125+j/4000$, $b_j=a_j+1/4000$ for $0\le j<340$. Use the following large-prime sums from the [first-prime subtraction, Sections 1–2](../angular_prime_first_composite/Proof.md).

* $H_0$ is the upper Rosser sum for primes in $(X^\xi,X^{.1125}]$ at level $X^{.555}$.
* $L_j$ is the lower Rosser sum for primes in $(X^\xi,X^{b_j}]$ at level $X^{r_j}$, where
$$
 \begin{split}
 \vartheta&=7/32,\quad \alpha_0=1.001,\\
 V_j&=\min\{(1+a_j)/2,\ (1-(3/2-2\vartheta)b_j)/(1+\vartheta),\
                              1-(\alpha_0\vartheta+3b_j)/2\},\\
 r_j&=V_j-.00015-b_j .
 \end{split}
$$
Use the upper odd cubic and lower even cubic prefix tests, rounding the exponents upwards in these tests. The first lower square test is automatic by $2b_j<r_j$. Choose a sufficiently fine fixed mesh $\Delta=\Delta(\xi)>0$, as below. The genuine marked prime $q$ stays in its specified half-open interval. Define
$$
 U(y)= R_\xi(y)\left(H_0(y)-
     \sum_{j=0}^{339}\ \sum_{\substack{X^{a_j}<q\le X^{b_j}\\
                            q\ {\rm prime},\ q\mid y}} L_j(y/q)\right).
                                                                    \tag{4}
$$
All sums here can include primes dividing $N$. On unit rows they do not contribute to any divisor label.

The first term majorizes $R_{.1125}(y)$. Each subtracted term including $R_\xi$ is bounded above by $\mathbf1_{q\mid y}R_{b_j}(y/q)$. These latter indicators are disjoint since a success specifies the least prime factor of $y$ and excludes its repetition. Every success is on the base rough set and has composite $y$ in the central interval. The inclusion-exclusion tree argument for the rounded weights in the cited note therefore gives $U\ge P$ on $I$ and $U(p)=1$. We may set $U=0$ outside $I$.

Write the parenthesis as $\sum_{d\mid y}h_d$. Thus $d=1$, a base divisor, or $q$ times a lower divisor, including genuine repeated labels before any negligible deletions. All $d\le X^{.6}$ have least prime factor above $X^\xi$ when $d>1$. For fixed $\xi$ there are boundedly many prime positions in a label. In addition
$$
          \sum_d |h_d|/d\ll 1/\xi .                                 \tag{5}
$$
Indeed the unrestricted squarefree product bound is $\prod_{X^\xi<p\le X^{.1975}}(1+1/p)\ll1/\xi$, and the outer marked sum of $1/q$ is bounded absolutely. All assertions as $\xi\downarrow0$ take the upper limit in $N$ first.

Put $V(z)=\prod_{p\le z}(1-1/p)$, $z=X^\xi$, and
$$
                    D=L V(z)\sum_d h_d/d.                           \tag{6}
$$
This is the same coefficient in both slots. In the ordinary model the independent harmonic label densities are $1/p$. The possible square $q^2$ has density $1/q^2$ there. By [the linear-sieve calculation and (6)–(7) in the cited note](../angular_prime_first_composite/Proof.md) one has
$$
 \begin{split}
 D\ \le\
  &\frac{2}{.555}\left(1+\int_3^{.555/.1125}
                        \frac{\log(u-2)}{u-1}\,du\right)\\
  &-\sum_{j=0}^{339}\frac{2}{r_j}
               \log(r_j/b_j-1)\log(b_j/a_j)+o_*(1)
           \ <\ 3.446+o_*(1).                                       \tag{7}
 \end{split}
$$
To see the normalization directly, for the base upper multiply the survival product $V(X^{.1125})$ by $L F(.555/.1125)$. For a named prime sum $1/q$ over its interval and multiply by $L V(X^{b_j}) f(r_j/b_j)$ for the residual lower. The classical dimension-one sieve applies with the primes $\le z$ omitted in the large list. At fixed $\xi$, passage to arbitrarily small mesh in these model sums costs arbitrarily little, by Mertens on the finitely many strips around the cubic boundaries. Choose $\Delta(\xi)$ so this error in $D$ is at most $\xi$ and so the grouping margins in Section 3 hold. All physical comparisons use the rounded lists themselves.

## 2. The ordinary mean and sign

Choose a fixed small $b>0$ as justified below. Sandwich $R_\xi$ between upper and lower fundamental-lemma sums of level $X^b$. Their difference is nonnegative, and its model expectation is $\ll_A \xi^A V(z)$ for each fixed $A$ when $\xi$ is sufficiently small. This is the dimension-one [fundamental lemma](https://ford126.web.illinois.edu/sieve2023.pdf#page=38) with $b/\xi$ tending to infinity. In sums with the signed $h_d$, charge this error against $|h_d|$. The disjoint prime ranges and (5) give error $O_A(\xi^{A-2})$ after normalizing the ordinary mean. The rounding errors are $O_\xi(X^{.6+b+o(1)})$ before normalization. For this calculation we may ignore the unit condition since the actual weight is rough, bounded for fixed $\xi$, and prime factors of $N$ above $z$ remove $O(N L/z+L)$ integers.

This proves $\overline U=D+o_*(1)$. For $\overline{\lambda U}$ the very same nonnegative error majorizes the replacement cost. For each remaining divisor $dc$, $c\le X^b$, extract $\lambda(dc)$ and use the ordinary Liouville prime number theorem with arbitrary log savings in length $\gg X^{.4-b}$, by partial summation with $W$. This version follows from the Möbius prime number theorem by $\lambda(j)=\sum_{s^2\mid j}\mu(j/s^2)$. The reciprocal sum over $c$ costs at most another log power. This gives $\overline{\lambda U}=o_*(1)$. Since the prime mass $\overline P=1+o(1)$ lies entirely in the negative sign and $U\ge P$, we obtain $D\ge2-o_*(1)$.

## 3. Distribution with the same cutoff in the source

We prove, for $C=P,U$ and $U\mathbf1_{\{\lambda=\pm1\}}$,
$$
                   [C,U]=D\,\overline C+o_*(1).                      \tag{8}
$$
For fixed $\xi,\Delta$, up to negligible repeated factors each of these sources is a bounded nonnegative function of the prime logarithms on finitely many squarefree ranks, with every prime $>X^\xi$. The cut surfaces of (4) are finite unions of walls in these coordinates. We can use smooth separated source tests first. Positive lower and upper approximations with arbitrarily small difference in ordinary mass suffice because the actual second slot $U$ is nonnegative. For the approximation use the full simplex integral $dt_1\cdots dt_{k-1}/(k!\prod t_i)$, $\sum t_i=1$, for symmetrized coordinates, by iterated PNT on polynomial ranges. The rank-one atom is treated separately. The walls here are at single-prime bin boundaries (ordering can be symmetrized) and have zero volume at every higher rank. The change from $X$ to the actual product in the normalization moves the boundaries by $O(1/L)$. Repeated factors on the rough support and primes $>z$ dividing $N$ give a power saving for fixed $\xi$ by counting divisibility. All approximation tolerances can depend on $\xi$.

For the second slot, replace $R_\xi(m)$ by one small-prime upper sum. As in Section 2 the error is bounded by the difference of the two small sums times $\sum_{d\mid m}|h_d|$, using alternatively the sum of the absolute coefficients of the individual uncombined lists. On the unit rows sieve only at primes missing $N$. We require an arbitrarily logarithmic saving for each resulting centered progression sum
$$
 \sum_{c,d}\sigma_c h_d \sum_{n\in I} W(n/N) C(n)
    \left(\mathbf1_{n\equiv N\bmod cd}
              -\frac{\mathbf1_{(n,cd)=1}}{\phi(cd)}\right),            \tag{9}
$$
where $c\le X^b$ is the small label, $(cd,N)=1$, and absolute list coefficients are also allowed. The unit mask on the source can be suppressed before decomposition and restored in reassembly, since all source primes are polynomially large. In deleting the exceptional source integers here, use divisor bounds on $N-n$ in the physical term and reciprocal log-power bounds for the model. Repeats $q^2\mid d$ cost a power in the two terms of (9), by the square-multiple and harmonic bounds in [the marked-label argument](../angular_prime_first_composite/Proof.md).

**Choice of levels.** We give the details allowing $b$ to be fixed independently of $\xi$. Use a sufficiently small packing parameter $0<\tau<10^{-6}$, then $0<b<\tau/100$, then $\xi\ll b$. In the intermediate-length argument below a selected factor of scale $V$ always has
$$
           X^{2\tau}\le V\le X^{1/3+\tau/4}
$$
up to harmless fixed scale constants, for which the lower cutoff may be moved to $X^{2\tau}$ exactly when choosing boxes. Use the [level .555 base packing](../angular_prime_level_555/Proof.md) or the [marked packing at $V_j-.00007$](../angular_prime_first_composite/Proof.md) on the other side. For the latter, inserting $q$ in the lower list preserves every prefix square bound at $r_j+b_j$. At its own position use $Bpq^2\le Bp^2 q$ if the previous prime was $p$ with prefix $B$, and $q^2\le X^{2b_j}$ if it is first. The largest prime then lies in the specified band. This permits [Lichtman, Proposition 6.1, (6.2)](https://arxiv.org/html/2309.08522v1#S6). For the base label with at most two primes and largest exponent below $.1107$, use ordinary convolution Bombieri–Vinogradov at level below $.23$ as in the base argument (or the same inequalities of Proposition 5.2 with a suitable first group when applicable).

In Proposition 6.1 choose $A=V X^{-\tau}$ on the actual dyadic product scale, replacing $X$ by that scale if needed. The three margins $3\tau,3\tau,2\tau$ in (6.3) spend $2\tau,\tau,(1+2\vartheta)\tau$ respectively in passing to $V$. The first group has length $\le A$. Put $c$ in the third group, spending at most $(2+2\vartheta)b$. For each fixed rounded box and each source scale use the grouping of one representative for all the prime positions there, partitioning also at band boundaries. Take $\Delta$ small enough relative to $\xi,\tau$ to preserve strict margins, since there are $O(1/\xi)$ positions. Permutations of residual primes within equal bins are counted with the usual factorial divisor, leaving the named prime separate. Replacing distinctness by unrestricted multiplication between groups creates only the negligible repeated labels already discussed. The three modulus coefficients are now independent and bounded for fixed $\xi$. This argument uses the size hypotheses of [Lichtman, Proposition 5.2](https://arxiv.org/html/2309.08522v1#S5), including the one involving $N^{7/32}$ for the actual residue. The small positive parameter in that proposition can be chosen last.

**Selecting a source factor.** A direct use of a parameter smaller than the smallest source exponent, followed by $b$ smaller still, would conflict with $\xi\ll b$. We use the following split on the dyadic prime scales in a smooth source. Use exponents of the lower endpoints, admitting $o(1)$ changes in sums of exponents for fixed $\xi$.

1. If a prime has exponent in $[.02,.32]$, use that genuine prime as the selected factor. Otherwise, if the primes below $.02$ have total exponent at least $.02$, group them until this value is first reached. The selected length then has exponent in $[.02,.04]$ up to $o(1)$. No identity for primes is required in these cases. The grouped coefficient is bounded for fixed $\xi$ and supported on integers free of primes through $X^{1/(\log\log X)^3}$. It satisfies the Siegel–Walfisz condition of Proposition 5.2. In a progression of log-power modulus fix all factors except one prime of length $\gg X^{\xi/2}$ and use maximal prime Siegel–Walfisz in its resulting class, with partial summation. The fixed product must be coprime to the modulus and to any auxiliary unit mask, just as in the comparison term. Removing prime divisors of the auxiliary mask $r$ in the last prime costs at most $\omega(r)$ per fixed product, absorbed in the permitted divisor bound. Sum over the fixed products. This also works with a dyadic restriction on the selected product. Constants and log-saving requests may depend on $\xi$.

2. In the remaining case the small primes together have product at most $X^{.02+o(1)}$. There are at most three other primes, each of exponent above $.32$. Expand **only those** by the order-three Heath–Brown identity with the subpower roughness cut of the [source argument, Section 2](../AngularPrimeDomination.md). All resulting Möbius variables have lengths at most $2X^{1/3}$. If a variable lies in the intermediate range above, use the same Siegel–Walfisz estimate for rough ordinary, logarithmic or Möbius coefficients as in that argument. The unexpanded small primes are in the other coefficient. Product cutoffs and the smooth logarithmic functions separate as there, by dyadic partitioning and Mellin inversion with log-power truncation. One may use smooth upper and lower boxes for the original prime scale partition as well, with the strict gaps to the intermediate endpoints unchanged. Large divisor coefficients are trimmed at a log power using fixed divisor moments and the divisor bound on the count of labels of $N-n$ as in the cited source proof. These steps cost fixed log powers for fixed $\xi$.

3. If no intermediate variable is present in case 2, each expanded prime has at least one free slot longer than $X^{1/3+\tau/4}$. Six short variables cannot make $X^{.32}$. At most two such long slots occur in the entire product. All remaining variables together have product at most $X^{.02+36\tau+o(1)}$. For two long slots, [Lichtman, Proposition 3.2](https://arxiv.org/html/2309.08522v1#S3) applies, since the modulus exponent is below $.6+b$ while
$$
                (.98-36\tau)(2/3-3\tau)>.6+b.
$$
Use the smooth two-slot version and the subpower roughness restriction as in the cited source proof. For a single long slot use the one-long-variable estimate there, or sieve its subpower roughness at level $X^{.1}$ and count progressions by rounding. In the latter argument, if the frozen product is not coprime to the modulus both terms vanish. Otherwise both counts in (9) have identical local factors away from the modulus and automatically avoid its primes. The fundamental-lemma error saves arbitrary logs and the summed rounding cost is $\ll X^{.02+36\tau+.6+b+.1+o(1)}$, allowing divisor multiplicities. Smooth log-power variations are harmless.

In every intermediate case the complementary slot is allowed general divisor-bounded coefficients with the indicated trimming. The selected product restriction costs only the interval separation in the cited proof. In particular the number of Heath–Brown slots in cases 2 and 3 is bounded independently of $\xi$. These arguments prove (9) with error $O_{\xi,A}(N L^{-A})$ for each fixed smooth test, with $\tau,b$ chosen before $\xi$.

## 4. Main terms and joint consequences

In the centered model for each original squarefree source integer the small primes do not divide that integer. In a smooth approximation extending just past the cutoff, omitting the additional source primes at least $X^{\xi/2}$ costs $o(1)$ relatively for fixed $\xi$. In either case
$$
 \prod_{p\le z,\ p\nmid N}(1-1/(p-1))=(1+o_\xi(1)) S V(z)
$$
where here $o_\xi(1)$ tends to zero with $N$ at fixed $\xi$. On large labels, excluding factors of $N$ or of the source and replacing $1/\phi(d)$ by $1/d$ costs $o_\xi(1)/L$ in the unnormalized harmonic sum. This follows from the power cutoff $z$, bounded ranks, (5), and $O(L)$ possible excluded primes. The fundamental-lemma difference for the small bank costs at most $O_A(\xi^{A-2})$ in the coefficient multiplying $\overline C$, by (5). Thus (9) gives (8) after the positive source sandwiches. The error from the small bank is relative to the **ordinary mass** of each nonnegative source. These masses are bounded in the iterated limit by Sections 1 and 2, even when the pointwise bound depends on $\xi$. This justifies the common-cutoff use in (1), by adding or subtracting the two sign sources.

The total weight in (1) is $(D^2+o_*(1))M$. The prime probability follows from $U(p)=1$. If $[P,P]=o(1)$ then the joint prime probability tends to zero, hence the correlation is $-\alpha/(1-\alpha)+o(1)$ and the both-composite probability is $1-2\alpha+o(1)$. For the last inequality in (3), put $v=\mathbb P(\lambda(n)=\lambda(m)=-1)$. Outside the prime pairs this event requires at least one negative-sign composite. Therefore
$$
     v\le 2(1/2-\alpha)+o_*(1),\qquad
     \mathbb E\,\lambda(n)\lambda(m)=4v-1+o_*(1)\le3-8/D+o_*(1).
$$
Use $3-8/3.446<.679$ and $1/(3.446-1)>.4088$.

No contradiction follows from the marginals alone. For $D\ge2$ a probability model can pair a negative sign with a positive sign in either orientation with equal probability, and mark the negative entry prime with probability $2/D$. It gives the two individual marginals and no joint prime mass. This example is only a test of those marginals. It does not satisfy an asserted arithmetic realization.
