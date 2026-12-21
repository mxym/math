# A signed comparison with one small prime and two factors near the square root

Use the central third $I$, $L=\log N$, $S=\mathfrak S(N)$ and $g_N=G/(S|I|)$ from [Proposition 77](SparseSignedTest.md). In particular $\Lambda_*(p)=\log p$ for primes and zero otherwise. Keep $N$ even. We use the fixed-floor angular upper for composite complements of primes, either with $C=4$ from [the ordinary convolution sieve](../CenteredMarkerHighRows.md#2-fixed-target-reference-and-upper-sieve-for-prime-products) or $C=3.446$ from [the stronger estimate](../angular_prime_first_composite/Proof.md). Neither uses a zero hypothesis. The second uses additional distribution inputs. There is no use of the floor estimate of Proposition 88 or of a bilinear estimate with auxiliary prime factors.

**Proposition 89.** Fix the absolute constants
$$
 \rho=10^{-44},\qquad \eta=5\cdot10^{-10},\qquad
 y=N^\rho,\qquad t_d=\frac{\log d}{L}.
$$
Let $F(t)=1$ for $t\le 1/2-2\eta$ and zero for $t\ge1/2-\eta$. On the intervening interval let $v=(t-1/2+2\eta)/\eta$, and use $1-2v^2$ up to $v=1/2$, then $2(1-v)^2$. Write
$$
 T_a(N)=\frac{L}{S|I|}
 \sum_{\substack{y<q<N^a\\q\ {\rm prime}}}
 \ \sum_{\substack{e,u\ge1,\ qeu\in I\\P^-(eu)>q}}
       \mu(e)\,[F(t_e)-F(t_e+t_q)]\,[\Lambda_*(N-qeu)-S].
                                                               \tag{1}
$$
Here $P^-(1)=\infty$. The bracket involving $F$ belongs to $[0,1]$. All nonzero terms satisfy
$$
              N^{1/2-a-10^{-8}}< e,u,\qquad
              e<N^{.5-\eta},\qquad u<N^{.5+2\eta}
                                                               \tag{2}
$$
for sufficiently large $N$. In particular for $a=.1499$ both exceed $N^{.35}$. For each listed choice we have
$$
              \liminf_{2\mid N,\ N\to\infty} (g_N+T_a(N))\ge b .
                                                               \tag{3}
$$

| $a$ | angular input $C$ | $b$ |
|---|---:|---:|
| .1499 | 3.446 | .00010 |
| .1500 | 3.446 | .00110 |
| .1520 | 4 | .00890 |
| .1550 | 3.446 | .04940 |

For any of these rows a bound $\limsup T_a(N)< b$ would therefore prove existence in $I$ for all sufficiently large even $N$. No such bound has been obtained. Each summand concerns a composite $qeu$, with the least factor $q$ specified. There is no contribution at modulus 1, no term involving two primes adding to $N$, and no demand for a maximum over residues.

The cutoff in the [earlier comparison](../CenteredMarkerHighRows.md) is $.155$ and the absolute constant for the smallest retained prime there is unspecified. We use the entire divisor sum on the low rows, so (1) has a different weight. We derive a numerical estimate for the omitted very small primes and use the incidences among pairs in a five-prime factorization. These changes allow all three factors in (1) to be confined to fixed polynomial ranges.

## 1. Passing to the prime row

Write $H(n)=\sum_{d\mid n}\mu(d)F(t_d)$. Since $F'(0)=0$, the ordinary first moment from [Proposition 77, part 2](SparseSignedTest.md#2-the-comparison), applied by linearity, gives
$$
  \frac{L}{S|I|}\sum_{\substack{n\in I\\(n,N)=1}}
                           \Lambda_*(N-n)H(n)=o(1).
$$
In detail $d\le N^{1/2-\eta}$, so prime Bombieri–Vinogradov applies. The principal evaluation integrates the linear hinge evaluation against $dF'$ of total mass zero. The same argument gives $L\sum_{n\in I}H(n)/|I|=o(1)$ by counting multiples with error $O(1)$ each and using the ordinary Möbius harmonic sum. This second sum has **no** unit restriction. Thus the centered sum with the constant $S$ subtracted is $o(1)$ in the normalization of (1). Dropping the unit condition in the first sum costs only $N^{o(1)}$ before normalization, as the contributing primes would divide $N$.

For clarity, the comparison on factor lists of fixed positive floor uses the measures $\lambda_k$ from [Proposition 34](ProfileModels.md). The ordinary source with weight $L/|I|$ has these limiting measures by the prime number theorem. For the $\Lambda_*$ source with weight $L/(S|I|)$ every limiting measure $\nu_k$ on the composite ranks obeys $0\le\nu_k\le C\lambda_k$ by the indicated angular input. Consequently at those ranks the centered source has measure between $-\lambda_k$ and $(C-1)\lambda_k$. The cap 4 argument applies on the central third using the two corresponding endpoints. For bounded fixed ranks, replacing the logarithmic total $\log n/L$ by 1 costs $o(1)$ in continuous tests. Repeats above any fixed floor cost $o(1)$ by counting multiples of prime squares.

Prime $n$ contributes $g_N-1+o(1)$ to the centered sum. Indeed $H(n)=1$ there, and replacing $\log n$ by $L$ in $G$ costs $o(1)$ after normalization by the elementary prime-pair upper sieve. For squarefree composite $n=q\kappa$ with least prime factor $q$ we have the exact identity
$$
                 H(n)=\sum_{eu=\kappa}\mu(e)[F(t_e)-F(t_e+t_q)] .
$$
This is the pairing between divisors containing $q$ and those missing it. The support forces $t_e<1/2-\eta$ and $t_e+t_q>1/2-2\eta$. Since $1-\log 3/L\le t_{qeu}<1$, both the upper and lower bounds in (2) follow. The factor $u$ may be above the square root by a factor as large as $N^{2\eta}$. Summation over $y<q<N^a$ now gives (1) up to $o(1)$, since on this range the cost of a repeated prime is negligible even on expanding the divisors.

## 2. Explicit cost of the small primes

For a function $f$ denote by $J_{\mathbf t}(f)$ the alternating subset sum used in Proposition 34. For a residual list of total $T>0$ the identity used in [Theorem 45, part 2](FourPrimeVariance.md#2-norm-of-the-test) is
$$
               \int J_{\mathbf t}(f)^2\,d\lambda_T
                            =\int_0^T |f'(v)|^2\,dv .
$$
Here $\lambda_T$ sums all ranks with total $T$. The identity holds for the present real $C^1$ piecewise quadratic functions by smooth approximation in the derivative norm. Indeed smooth approximants are Cauchy on the left by the identity on differences and converge pointwise on each finite list by uniform convergence. Additive constants are immaterial.

The measure of lists of total $T$ with all coordinates at least $x$ is at most $1/x$. To see this, write this mass as $m(T)$ and mark one coordinate with its size. Then
$$
             Tm(T)=1+\int_x^{T-x}m(v)\,dv \qquad(T\ge x)
$$
with an empty integral interpreted as zero. The 1 is the singleton. Induction on successive intervals of length $x$ gives $m(T)\le1/x$.

Mark the least coordinate $x\le\rho$. In the residual list the difference function is $\Delta_x F(v)=F(v)-F(v+x)$ and all coordinates are at least $x$. Its derivative norm is bounded by $x\|F''\|_2=4x\eta^{-3/2}$. Thus Cauchy gives
$$
 \int_{\min t_i\le\rho}|J_{\mathbf t}(F)|\,d\lambda
    \le \int_0^\rho x^{-1/2}\,(4x\eta^{-3/2})\,\frac{dx}{x}
    =8\eta^{-3/2}\sqrt\rho .
$$
To transfer the bound, first restrict to $\min t_i>\epsilon'$ with $\epsilon'>0$ fixed and use the angular comparison. Send $\epsilon'$ to zero using the small-prime bound of [Proposition 77, part 1](SparseSignedTest.md#1-small-factors-for-c1-quadratic-splines). For the ordinary source the multiplicative estimate in that argument follows directly. With $b(n)=\prod_{p\mid n}b_p$, $0\le b_p\le2$, expand $\log n=\sum_{p^j\parallel n}j\log p$ and use $\sum_{p^j\le Y}2j\log p\ll Y$. This gives
$$
   \sum_{X/3\le n\le2X/3}b(n)\ll
   \frac{X}{\log X}\sum_{m\le X}\frac{b(m)}m
   \ll\frac X{\log X}\exp\left(\sum_{p\le X}\frac{b_p}p\right).
$$
To include a factor $p\le N^{\epsilon'}$, first sum over its exact power $p^j\le\sqrt N$, applying this estimate with $X=N/p^j$. The extra factor is $\ll\sum_{p\le N^{\epsilon'}} b_p/p$. For the Fourier weights this gives the same gain as in Proposition 77 by taking the minimum with the unrestricted estimate. Higher powers of these primes cost $o(N/L)$ uniformly by the divisor bound $b(n)\le\tau(n)$ and counting multiples, for $\epsilon'<1/4$. This argument also discards nonsquarefree terms in both limiting sources by first fixing the floor. The absolute value of the **centered sum** omitted below $y$ is therefore bounded in upper limit by
$$
                  3\cdot8\eta^{-3/2}\sqrt\rho<.00000022 .
                                                               \tag{4}
$$
This uses $|d\nu_k-d\lambda_k|\le3d\lambda_k$, not the sum of the two upper bounds.

## 3. Six ranks above the new floor

It remains to bound the centered composite contribution with $\min t_i\ge a$. There are at most six factors. Replace $F$ in this comparison by $1_{t<1/2}$. The change in $J$ is bounded by the number of subsets with sum in $[1/2-2\eta,1/2]$. For a specified subset of size $j$, the unweighted simplex density of its sum at $v$ is $v^{j-1}(1-v)^{k-j-1}/((j-1)!(k-j-1)!)$, bounded by $1/(k-2)!$. This follows from the binomial formula. Hence the total cost on the centered measure is at most
$$
            3\cdot 2\eta\sum_{k=2}^6\frac{2^k}{k!(k-2)!a^k}
                            <.0000063 .                          \tag{5}
$$
For the sharp test, away from subset equalities of measure zero, complementary subsets have equal signs in even ranks. Exactly one member of each pair contributes, giving half the full alternating sum, namely zero. A coordinate above $1/2$ also gives zero on all composite ranks. At rank three with all coordinates below $1/2$, the answer is $-2$. Its contribution to the centered sum is at most
$$
 C_3(a)=
  2\int_a^{1/4}\frac{\log(1/(1-2x))}{x(1-x)}\,dx
 +2\int_{1/4}^{1/3}\frac{\log((1-2x)/x)}{x(1-x)}\,dx .
                                                               \tag{6}
$$
Indeed, with $x$ the least coordinate, the middle one ranges from $\max(x,1/2-x)$ to $(1-x)/2$.

At rank five all coordinates are $<1/2$, since $1-4a<1/2$. Draw an edge if two coordinates have sum $>1/2$, and let $j$ be the number of edges. The alternating sum is $6-2j$, since $10-j$ pairs and $j$ triples are retained. No two edges are disjoint. If the edges have no common vertex, two incident edges and a third missing their common vertex form a triangle, and no further edge is possible. Thus $j\le4$, with equality only for four edges at a single vertex. Put
$$
 U=\int 1\,d\lambda_5,\quad J=\int j\,d\lambda_5,\quad
 K=\int 1_{j=4}\,d\lambda_5,
 \qquad \text{all with }\min t_i\ge a .
$$
The upper cost is
$$
                 (C-1)(6U-2J)+2C K.                             \tag{7}
$$
Indeed $(C-1)(6-2j)$ suffices for $j\le3$. For $j=4$ the score is $-2$ so we need 2 instead. This accounts for the correction in (7).

## 4. A rational upper bound

The following details specify the enclosures in [the short checker](check_balanced_rows.py). Put $w=1-5a$, $B=a+w$ and $r=w/B$. In $U$ change variables to $t_i=a+w v_i$, $v_i\ge0$, $\sum v_i=1$. Bound each reciprocal coordinate by
$$
 \frac{1}{a+wv_i}\le
 \frac{\sum_{\ell=0}^{36}r^\ell(1-v_i)^\ell}{B(1-r^{37})}.
$$
Integrate the resulting product of five polynomials exactly using the simplex integral of $\prod v_i^{m_i}$, namely $\prod m_i!/(4+\sum m_i)!$. Multiply by $w^4/5!$. The polynomial products in the checker insert the factorials before convolution.

For $J$, distinguish an edge of sum $t$. The integral over its two coordinates at fixed $t$ is $2\log((t-a)/a)/t$. On the other three coordinates the reciprocal product is at least $27/(1-t)^3$ by the arithmetic-geometric mean inequality. Their simplex area in projected coordinates is $(1-t-3a)^2/2$. Hence
$$
 J\ge \frac{27}{12}
        \int_{1/2}^{1-3a}
       \frac{\log((t-a)/a)(1-t-3a)^2}{t(1-t)^3}\,dt.
$$
For $K$, fix the common vertex $t$ in one of five ways. Each other coordinate exceeds $\max(a,1/2-t)$. Thus $1/3<t<1-4a$. Bound the reciprocal product by $3/a^4$ and use the projected volume of the other four coordinates. The residual length $1-t-4\max(a,1/2-t)$ is a tent with height $1/2-3a$, so its cubed integral is one fourth the base times the cubed height. This gives
$$
          K\le\frac5{720}\frac{3}{a^4}
                (1-4a-1/3)\frac{(1/2-3a)^3}{4}.
$$

The code applies lower rectangles to the separate positive factors in $J$ and the midpoint rule on each part of (6), with 2048 panels per interval. For the latter the first three derivative orders starting at zero of $1/(x(1-x))=1/x+1/(1-x)$ are bounded in modulus by $8,46,620$. For the two logarithms the corresponding bounds are $1,10,36$. The product rule therefore gives a second derivative bound $5000$ including the factor 2. For $1\le v\le2$ the first 13 odd powers in $2\operatorname{arctanh}((v-1)/(v+1))$ have a tail $<10^{-13}$, and the code allows for 13 additional downward roundings of that size. Larger arguments in the lower estimate for $J$ are divided by two, adding a lower bound for $\log 2$.

| $a$ | $C$ | upper for (6) plus (7) |
|---|---:|---:|
| .1499 | 3.446 | .999893 |
| .1500 | 3.446 | .998876 |
| .1520 | 4 | .991088 |
| .1550 | 3.446 | .950551 |

The sum of (4) and (5) is less than $.00000652$. Subtracting this and the last column from 1 gives (3) by the centered identity in part 1. $\square$

## 5. Size of an individual dyadic range

Write $R_q$ for the inner sum in (1), without normalization. For $Q<q\le2Q$ restricted as in (1) we have uniformly
$$
             \sum_q |R_q|\ll_\rho \frac{SN}{L^2}.
                                                               \tag{8}
$$
In fact the same bound holds with absolute values on all summands. To see this, fix $q,e$ on the indicated support. All prime factors of $qe$ exceed $y$. On $u\asymp X=N/(qe)$, with $X\ge N^{.34}$, sieve $u$ and $N-qeu$ by primes up to $y$. For $\ell\le y$ the forbidden roots are $0$ and $N/(qe)\bmod\ell$, distinct unless $\ell\mid N$. The ordinary dimension-two upper sieve at level $X^{1/2}$ gives $\ll_\rho SX/L^2$ survivors by the defining Euler product of $S$ and Mertens. The error from counting roots is bounded by the sum of $2^{\omega(d)}$ up to the level, up to fixed divisor weights, hence negligible. The prime log weight costs at most $L$. For the constant term with coefficient $S$, the corresponding one-root upper bound is $\ll_\rho X/L$. These uses of the upper sieve are on intervals of length comparable to $X$, with an arbitrarily large fixed ratio of level exponent to sieve exponent.

By the same one-root estimate on successive dyads of $e$ above $N^{.34}$ we have $\sum_{e}1/e\ll_\rho1$ since $P^-(e)>y$. Also $\sum_q1/q\ll_\rho 1/L$ by the prime number theorem. This proves (8). Hence the unsigned sum in (1) has a fixed bound independent of $N$, possibly very large because of $\rho$. The remaining problem is quantitative and signed. For instance if $g_N\to0$, (3) gives $\sum_q R_q\ge (b-o(1))S|I|/L$. There are $O(L)$ dyads. By (8), a positive proportion of them must have a **positive** signed sum of size $\gg_{\rho,b} SN/L^2$. Merely bounding the dyads at the order of magnitude in (8) leaves this possibility open.

## 6. Exchange on the rows $q\ge N^{.02}$

Every inequality (3) remains true with the following **simultaneous replacement** in (1). Keep the terms with $q<N^{.02}$ unchanged. For $N^{.02}\le q<N^a$, use
$$
 \sum_{\substack{e,u<\sqrt N,\ qeu\in I\\P^-(eu)>q,\ \mu^2(eu)=1\\
                     \mu(e)=\mu(u)}}
      \mu(e)[\Lambda_*(N-qeu)-S] .                              \tag{9}
$$
In particular only the odd ranks of $qeu$ remain in this second range. This exchange does not dispose of the odd ranks or justify changing the first range.

For a proof, replace $F$ by the sharp cutoff on **all** rows with least coordinate at least $\tau=.02$, including those above $a$. This replaces (5) by a single bound. Indeed a nonempty proper subset and its complement give two lists. With the factorials canceled against the number of choices of positions, their total measure on the transition region is at most
$$
       \int_{1/2-2\eta}^{1/2} m_\tau(s)m_\tau(1-s)\,ds\le 2\eta/\tau^2 ,
$$
where $m_\tau$ is the function of part 2 with $x=\tau$. Thus the centered cost is at most $(C-1)2\eta/\tau^2$. Together with (4) it is less than $.00000634$ for $C=3.446$, and less than $.00000772$ for $C=4$. These still fit in each row of (3).

In the paired divisor formula the sharp cutoff selects $e<\sqrt N$, $qe\ge\sqrt N$. The latter is equivalent to $u\le (qeu)/\sqrt N$. Extending that endpoint to $\sqrt N$ costs $o(1)$ in the normalized sum. The change lies within $O(1/L)$ of a subset equality on the fixed floor $\tau$. To justify this with fixed tests, bound by each fixed positive strip before shrinking its width. Square factors cost $o(1)$ as before. Now the allowed domain is symmetric in $e,u$. On $\mu^2(eu)=1$ the sum of the two signs vanishes unless $\mu(e)=\mu(u)$, proving (9).

## 7. Deleting part of the sum at the small end

Here and in part 8 use [B. Pouly, *Primes in arbitrary residue classes for more than two fifths of the moduli just beyond the square root*, v1](https://hexagonmath.org/pdf/2612.04983v1#page=2), Theorem 1.3. We use its analytic estimate as an input. Part 8 additionally uses the finite sum reported in its Table 2. Neither input is a theorem about Goldbach.

Put $\lambda=3\cdot10^{-8}$, $\delta_0=8\cdot10^{-6}$, $\epsilon_0=10^{-8}$. Call $e$ eligible when its divisors meet the two tests of that theorem with $X=N$ and these $\delta_0,\epsilon_0$. The tests persist on passing to any multiple of $e$ up to $N^{1/2+\delta_0}$, since the same divisor witnesses still work. Let $x=t_q$ and $D_x(t)=F(t)-F(t+x)$. Then
$$
 \limsup\frac{L}{S|I|}
 \sum_{y<q\le N^\lambda}\,
 \sum_{\substack{e\ {\rm eligible}\\P^-(e)>q}}
       \mu^2(e)D_x(t_e)
       \left|\sum_{\substack{qeu\in I\\P^-(u)>q}}
                    (\Lambda_*(N-qeu)-S)\right|
                    <10^{-90} .                                  \tag{10}
$$
As always $q$ runs over primes. Thus one may delete even an arbitrary subfamily of these $(q,e)$ from (1), or from the unchanged small part in the version using (9). This costs less than $10^{-90}$ in (3). In fact the displayed roundings in part 4 leave room for this loss in every row. The absolute value in (10) is **outside** the sum over $u$.

Write $m=qe$. We may suppose $(m,N)=1$ and sieve $u$ by primes $<q$ only. Indeed the changed terms have $q^2\mid qeu$ or a common factor of $qeu$ and $N$ above $y$. Counting multiples gives $O(N/y)$ integers in all, with an implied constant depending on $\rho$. The multiplicity at each integer is $N^{o(1)}$. For the prime count we may also omit $N-qeu\mid N$, at negligible cost.

Here are the sieve details, to keep the numerical loss independent of a constant in a fundamental lemma. On the interval $mu\in I$ the two nonnegative sequences are the ordinary count and the logarithmically weighted prime count with the exceptional primes dividing $N$ omitted. At squarefree $b$ formed of primes $<q$, their principal masses on $b\mid u$ are respectively
$$
  \frac{|I|}{m}g_0(b),\qquad
  \frac{|I|}{\phi(m)}g_1(b),\qquad
  g_0(p)=1/p,\qquad g_1(p)=\frac{1_{p\nmid N}}{p-1}
$$
with multiplicative extension. In the second case a factor $p\mid(b,N)$ makes the count zero. Otherwise the progression has class $N\bmod mb$.

Partition the sieving primes into layers
$q^{2^{-j-1}}<p\le q^{2^{-j}}$ for $0\le j<J$, intersected with $p<q$. Choose $J$ so $q^{2^{-J}}$ is between $\exp\sqrt L$ and $\exp(2\sqrt L)$, and put all smaller or equal primes in a last block. In layer $j$ take upper and lower inclusion-exclusion polynomials $U_j,L_j$ of even and preceding odd orders $h_j=100+2j,h_j-1$. In the last block take $h_J=2\lceil100\log L\rceil$. For either sequence the product of the uppers majorizes the survivor indicator. A minorant is
$$
           \prod U_j-\sum_i (U_i-L_i)\prod_{j\ne i}U_j .
$$
Indeed telescope the difference between the upper product and the product of the exact indicators, using nonnegativity of the upper factors. Every resulting divisor satisfies
$$
       b\le q^{\sum_{j\ge0}(100+2j)2^{-j}}N^{o(1)}
         = q^{204}N^{o(1)},\qquad
       mb\le N^{1/2+205\lambda+o(1)}<N^{1/2+\delta_0}.
$$
For $g_0$ or $g_1$ each ordinary layer has sum of local densities at most $.8$ by Mertens, uniformly for large $N$. Its exact product of survival probabilities is at least $.2$. The principal evaluation of $U_j-L_j$ is at most $.8^{h_j}/h_j!$. In the last block the sum is at most $\log L$ and the product is $\gg L^{-1}$ (here $N$ is even). The gap relative to this product tends to zero by the factorial bound. Since $5\sum_{j\ge0}.8^{100+2j}/(100+2j)!<10^{-160}$, both product bounds evaluated on the principal masses differ from the respective exact Euler products by a relative error at most $10^{-150}+o(1)$. This follows by multiplying the factors $1+$ relative gap, and summing the individual relative gaps for the subtraction.

All progression errors summed over $q,e,b$ are $o(N/L)$ even in absolute value. For fixed $d=mb$, multiplicity including expansion coefficients is bounded by $O((1+J_{\max})\tau(d)^3)$, $J_{\max}=O(\log L)$. The ordinary counting and exceptional-prime errors cost at most $O(L^2)$ per occurrence. For the prime progression apply (1.1) of the cited theorem to the prime indicator, then partial summation. A fixed power of $\tau(d)$ is admissible by Cauchy, using the trivial bound $O(N L^2/d)$ for a weighted discrepancy and $\sum_{d\le N}\tau(d)^6/d\ll L^{64}$. Replacement of the mean over units by $|I|/\phi(d)$ follows from the prime number theorem with arbitrary log saving and removal of the primes dividing $d$. These estimates also apply if the choice between lower and upper polynomials depends on $q,e$.

Finally, uniformly here,
$$
 \frac{m}{\phi(m)}
  \prod_{p<q}\frac{1-g_1(p)}{1-g_0(p)}=(1+o(1))S,\qquad
  \prod_{p<q}(1-g_0(p))\le\frac2{\rho L}.
$$
Indeed the tail for $p\nmid N$ costs $O(1/y)$, and $N$ and $m$ have at most $1/\rho$ prime factors each above $y$. Also
$$
 \sum_{q,e} \frac{\mu^2(e)D_x(t_e)}{qe}
 \le \int_\rho^\lambda \int D_x(t)m_x(t)\,dt\,\frac{dx}{x}+o(1)
 \le \log(\lambda/\rho)+o(1)<90 .
$$
The sum here keeps $P^-(e)>q$ but can drop eligibility. This is the ordinary harmonic prime-factor limit on a fixed floor, $m_x$ being the mass from part 2 at floor $x$. One can order the prime factors, use Mertens in fixed boxes, and then refine the boxes. All boundaries have zero measure, ranks are bounded by $1/\rho$, and the last inequality uses $m_x\le 1/x$ and $\int D_x(t)\,dt=x$ for $t\ge0$. Thus the upper limit in (10) is at most $90\cdot 2\cdot 3\cdot10^{-150}/\rho$, as required.

## 8. What proportion is eligible?

The answer here is about the **ordinary harmonic weight**, not about the absolute discrepancies or the amount of the proof completed. Uniformly for primes $y<q\le N^\lambda$, one has for large $N$
$$
 \frac{\displaystyle\sum_{\substack{P^-(e)>q\\ e\ {\rm eligible}}}
                   \mu^2(e)D_x(t_e)/e}
      {\displaystyle\sum_{P^-(e)>q}\mu^2(e)D_x(t_e)/e}
                    >.401 .                                      \tag{11}
$$
For $q\le N^{10^{-8}}$ the right side can be replaced by $.420$, and for $q\le N^{5\cdot10^{-10}}$ by $.430$. Pouly's density for unrestricted integers does not immediately give (11). The floor on the factors, the location of $e$ and the weighting differ. We give the transfer in detail.

For an allowed set $A\subset(0,\infty)$ bounded away from zero, put
$$
 m_A(v)\,dv=\sum_{k\ge1}\frac{1}{k!}
         (1_A(z)\,dz/z)^{*k}(dv).
$$
Write $m_\xi$ if $A=[\xi,\infty)$. Distinguishing one coordinate by its value gives the renewal relation
$$
        v m_A(v)=1_A(v)+\int_0^v1_A(v-w)m_A(w)\,dw .
$$
Thus $\xi m_\xi(v)=\omega(v/\xi)$ with $\omega$ zero below 1, equal to $1/u$ on $1\le u\le2$, and $(u\omega(u))'=\omega(u-1)$ for $u>2$. On $[j,j+1]$, $j\ge2$, values lie between the previous interval's extrema, by integrating from $j$. The oscillation is at most the preceding oscillation divided by $j$, by the derivative formula. Hence some $1/2\le c\le 1$ satisfies
$$
 \left|\omega(u)-c\right|\le 1/j!\quad(j\le u\le j+1,\ j\ge1),
 \qquad
 \int_0^\infty|\xi m_\xi(v)-c|\,dv<3\xi .                         \tag{12}
$$
Its precise value is unnecessary.

Take $t$ on the support of $D_x$. Write $r=t/.500010$, so $.99997<r<1$. Pull the factor coordinates of $e$ back by dividing by $r$, giving total $.500010$ and floor $\xi=x/r$. The Jacobian at fixed total is a common $1/r$ in the densities on returning to $t$. Use the disjoint stopping lists in [Pouly, Section 12 and Table 2](https://hexagonmath.org/pdf/2612.04983v1#page=25), at width $.000300$. Every witness from those lists works after scaling back. Indeed in (1.4) the lower endpoint decreases by a factor $.8$ and the upper endpoint stays fixed. In (1.6), $.99997\cdot .100040>.100032$, and the upper endpoint stays fixed. In (1.7) the additive requirement decreases from $.000060$ to $.000048$ while $b_0$ increases. For (1.8) the new $b_0$ exceeds $r$ times the old $b_0$. Each margin still exceeds $10^{-8}$.

Put $B=.119$ and let $a_0\ge .0011$ be the lower endpoint of the last bin read. After the chosen factors are extracted the residual list avoids $[a_0,B)$. Its density is $m_A(v)$ with $A=[\xi,a_0)\cup[B,\infty)$. For $0\le v<.500010$ let $f(v)$ be Pouly's rounded-down value (12.3) on the cell containing $v$ in units of $10^{-6}$, at this last bin. It lies in $[0,1]$, equals 1 below $a_0$, and satisfies
$$
     v f(v)\le\int_0^v 1_{\{v-w\notin[a_0,B)\}} f(w)\,dw .
$$
In fact for a cell of index $i$ starting at or above $a_0$, (12.3) uses just the earlier whole cells admitted throughout the cell of $v$ and divides by the upper endpoint. Values at individual endpoints do not affect the integrals.

Set $H(v)=\int_0^v(c f(w)-\xi m_A(w))_+dw$. Below $a_0$ use (12), giving $H(a_0)\le3\xi$. For $v\ge a_0$ compare the last inequality and the renewal relation. The missing interval $0\le v-w<\xi$ costs at most $\xi$ and the singleton term helps. Hence
$$
    H'(v)\le(\xi+H(v))/v,\qquad
    \xi m_A(v)\ge c f(v)-4\xi/a_0 .
$$
The second follows because $(\xi+H(v))/v$ is nonincreasing there. The same lower bound holds below $a_0$ for all required residuals. Indeed the stopping lists contributing to Table 2 have a **positive integer** lower endpoint in units of $10^{-6}$ for the residual, so $v/\xi>33$ and (12) suffices.

The disjointness is unchanged under scaling. The last bin specifies exactly the primes at or above it and below $B$, and no larger last bin could have stopped first. Retain the table's lower sums for the $f$ term. In the error use the actual integrals, bounded in total over the marked positions by
$$
     \sum_{k=2}^5\frac{1}{k!}\left(\int_{.0011}^{.119}\frac{dz}{z}\right)^k
                       <108 .
$$
This bound uses unordered lists, including the factorials for repeated bins. Consequently the fraction of the full density at $t$ retained by our witnesses is at least
$$
        \frac{.43081\, c-108\cdot 4x/(.99997\cdot .0011)}
             {c+10^{-20}} .                                      \tag{13}
$$
Here (12) was applied at total $.500010$ for the denominator. Formula (13) even exceeds $.407$ at $x=3\cdot10^{-8}$. Integrate with $D_x(t)$ and use Mertens on the factor boxes to obtain (11). Uniformity follows also by taking any subsequence on which $x$ converges in $[\rho,\lambda]$. The moving walls are linear equalities of measure zero in the unrestricted factor integrals and the denominator has limit at least $.49$ by (12) and $\int D_x=x$.

The two assertions have different roles. Equation (10) transfers a family estimate for primes to the signed comparison. Equation (11) locates that family inside the rough divisor sum. The untreated part can still carry all the discrepancy in (3).
