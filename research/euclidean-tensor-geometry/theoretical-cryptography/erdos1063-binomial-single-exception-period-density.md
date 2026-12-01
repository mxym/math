# The whole-period density of single-exception binomial windows (Erdős problem 1063)

Author-checked research note, 2026-12-01. This concerns the distribution of all witnesses, not a new bound on the first witness.

For $k\ge2$ and $n\ge2k$, let
$
E_k(n)=\{0\le i<k: n-i\nmid {n\choose k}\}.
$
Let $\delta_{k,e}$ be the natural density, with k and e fixed, of $n\ge2k$ such that $E_k(n)=\{e\}$, and let $\delta_k$ be the density for $|E_k(n)|=1$. Define
$
C_m=\int_0^1\![-\log\{1/t\}](-\log t)^m\,dt
\quad(m\ge0),
$
where the integrand is interpreted off the countable set $\{1/j:j\ge1\}$.

**Theorem.** The densities exist and are positive. For every fixed integer $R\ge0$, uniformly over $0\le e<k$ as $k\to\infty$,
$
-\log\delta_{k,e}
=\sum_{m=0}^{R} C_m\,\frac{k}{(\log k)^{m+1}}
+O_R\!\left(\frac{k}{(\log k)^{R+2}}\right).
\tag{1}
$
This holds with $\delta_k$ as well. In particular
$
C_0=\sum_{j=1}^{\infty}\frac{\log(1+1/j)}{j}=1.2577468869\ldots .
$
The order of limits is a full period (equivalently $n\to\infty$ for fixed k), then $k\to\infty$. No conclusion about a short search interval or about the least witness $n_k$ is claimed.

## 1. Local sets and a product bound

Write $V_p=v_p(k!)$. For each $i$, the test $n-i\mid\binom nk$ is equivalent to $k!\mid\prod_{0\le j<k,\,j\ne i}(n-j)$. Thus for each $p\le k$ it tests whether a sum of valuations is at least $V_p$, and truncating each valuation at $V_p$ preserves the truth of the test. The result depends only on $n\bmod p^{V_p}$. In particular $E_k(n)$ is periodic with period $k!$ for $n\ge2k$.

For clarity, $E_k(n)$ cannot be empty. Choose a prime $p\mid k$, write $a=v_p(k)$, and choose an index of maximum p-valuation in the k-term interval. The maximum is at least a. For every $p^r$ with $1\le r\le a$, the interval has exactly $k/p^r$ multiples and removal of the chosen index costs one. For $r>a$, its original count is at most $\lceil k/p^r\rceil$; the chosen index is removed if any such multiple exists, so the remaining count is at most $\lfloor k/p^r\rfloor$. Summing over r shows the product after removal has valuation at most $V_p-a$.

Consequently $E_k(n)=\{e\}$ if and only if every index other than e satisfies every local p-test. The Chinese remainder theorem gives $\delta_{k,e}=\prod_{p\le k}\delta_{p,e}$, where $\delta_{p,e}$ is the fraction of residues modulo $p^{V_p}$ satisfying the p-tests for all $i\ne e$. For an arbitrary p and e, a useful crude lower bound is
$
\delta_{p,e}\ge p^{-T_p},\qquad
L_p=\lfloor\log_p(k-1)\rfloor,\quad T_p=2L_p+v_p(k)+1.
\tag{2}
$
Indeed, prescribe $n\equiv e\bmod p^{T_p}$. Then for $i\ne e$, $v_p(n-i)=v_p(e-i)\le L_p$. The valuation of the binomial coefficient is
$
v_p(n-e)-v_p(k)-v_p\binom{k-1}{e}.
$
Each summand in the factorial floor formula for $v_p\binom{k-1}{e}$ is 0 or 1, and only powers up to $k-1$ contribute, giving the bound $L_p$. The binomial valuation above is therefore at least $L_p$. The prescribed progression has density $p^{-T_p}$, whether or not $T_p\le V_p$. This also proves positivity, and $T_p\log p\le 4\log k$.

For $p>\sqrt{k}$, put $q=\lfloor k/p\rfloor$ and $r=k-pq$. The k-term interval has $q+1$ multiples of p if $n\bmod p<r$, and q otherwise; $V_p=q$. In the first case deleting any one denominator leaves at least q p-multiples, so all local tests pass. In the second case at most one of the q multiples can be divisible by $p^2$ because the interval has diameter less than $p^2$. Deleting a maximal-valuation multiple leaves valuation $q-1$, so such a maximal multiple is a failing index. If all tests except possibly e pass, then this failing index must be e and thus $p\mid n-e$. These inclusions show
$
\frac{r}{p}\le\delta_{p,e}\le\frac{r+1}{p}
\tag{3}
$
(the upper bound need not be exact, nor do we need it at r=0).

## 2. Removing small primes and exceptionally close approaches

Fix a real $A>3$, to be chosen sufficiently large in terms of R, and put $K=k/(\log k)^A$. For all large k, $K>\sqrt{k}$. The total loss in $\log\delta_{k,e}$ from the primes $p\le K$, and from any $p>K$ dividing k, is $O_A(k/(\log k)^A+\log k)$ by (2) and $\pi(K)\ll K/\log K$. There is at most one such larger prime divisor of k.

Set $f(t)=-\log\{1/t\}$ for $0<t\le1$ away from the reciprocal-integer points. For $K<p\le k$, $p\nmid k$, define $u=\{k/p\}$, $j=\lfloor k/p\rfloor$, and $u_0=k^{-1/4}$. For $u\ge u_0$, the difference between the logarithms of the two sides of (3) is at most $1/r\le(\log k)^A k^{-3/4}$. The total there is $O_A(k^{1/4}(\log k)^A)$, even counting every integer $p\le k$. For $0<u<u_0$, the p under consideration are contained, for each $j\le ( \log k)^A$, in
$
I_j(u_0)=\left(\frac{k}{j+u_0},\frac{k}{j}\right].
$
The number of possible integers is at most $\sum_j(1+ku_0/j^2)=O_A(k^{3/4}+(\log k)^A)$. As $r\ge1$, the log difference is at most $\log 2$, and $0\le f(p/k)\le\log k$ also holds there. In particular for some $M_A$ depending only on A, (2)–(3) give uniformly in e
$
-\log\delta_{k,e}
=\sum_{\substack{K<p\le k\\p\nmid k}} f(p/k)
+O_A\!\left(\frac{k}{(\log k)^A}+k^{3/4}(\log k)^{M_A}\right).
\tag{4}
$

## 3. From the weighted prime sum to an integral

Take $T=\sqrt{\log k}$, $w=e^{-T}$, and clip f at T, assigning value T at the reciprocal-integer points. We check that the omitted prime tail is smaller than $k/(\log k)^B$ for every fixed B. For $u_0\le v\le w$, primes with $0<u\le v$ and a specified j lie in $I_j(v)$. The length $kv/(j(j+v))$ has logarithm $\gg_A\log k$, since $j\le(\log k)^A$ and $v\ge k^{-1/4}$. The uniform unrestricted-interval [Brun–Titchmarsh inequality, Montgomery–Vaughan, Theorem 2, (1.10)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3), with modulus 1 and this interval length, bounds the count by $O_A(kv/(j^2\log k))$. After summing j, the count is $O_A(kv/\log k)$. Integrating the tail $\int_T^{(\log k)/4} \#\{p:u\le e^{-s}\}\,ds$ bounds the clipped difference in the range $u\ge u_0$ by $O_A(k e^{-T}/\log k)$. The extreme range $u<u_0$ is already bounded in §2, using $f\le\log k$. Removing the omission of $p\mid k$ in the clipped sum changes it by at most T.

Over $[K,k]$ the clipped weight $f_T(y/k)$ has supremum T and total variation $O_A(T(\log k)^A)$. On each of at most $O_A((\log k)^A)$ bands between successive $k/j$ it is monotone, with at most one jump at the boundary, and each variation is at most T. Partial summation and the classical de la Vallée Poussin uniform prime number theorem
$
\pi(y)=\operatorname{Li}(y)+O(y \exp(-c\sqrt{\log y}))
$
for $K\le y\le k$ thus give
$
\sum_{K<p\le k} f_T(p/k)
=\int_K^k f_T(y/k)\frac{dy}{\log y}
+O_A(k \exp(-c'\sqrt{\log k})).
\tag{5}
$
For a discontinuous weight this follows by partial summation on each band and bounding the jump terms by the same error times total variation; choosing either value at the exact band endpoint makes at most $O_A(T(\log k)^A)$ extra error. The unweighted integral of $f-f_T$ over $(0,1]$ is $O(e^{-T})$: substitute $t=1/(j+u)$ on each band, obtaining
$
\sum_{j\ge1}\int_0^w \frac{-\log u-T}{(j+u)^2}\,du
\le \Bigl(\sum_{j\ge1}j^{-2}\Bigr)w.
$
Since $\log y\asymp_A\log k$ on $[K,k]$, removing the clip in the integral in (5) costs $O_A(k e^{-T}/\log k)$. With (4), this proves
$
-\log\delta_{k,e}=k\int_{(\log k)^{-A}}^1
 \frac{f(t)}{\log k+\log t}\,dt
+O_A\!\left(k/(\log k)^A\right).
\tag{6}
$

## 4. Coefficients

Indeed all $C_m$ converge. On $t=1/(j+u)$, $0<u<1$, the absolute weight is
$
\frac{-\log u}{(j+u)^2}(\log(j+u))^m,
$
and its integral over one such band is $O_m(j^{-2}(1+\log j)^m)$. The same bound summed for $j\ge 1/z-1$ gives
$\int_0^z f(t)|\log t|^m dt=O_m(z(1+|\log z|)^m)$ as $z\downarrow0$. Over the range in (6), $-\log t\le A\log\log k$, hence geometric expansion of the denominator to order R has absolute remainder at most $2|\log t|^{R+1}/(\log k)^{R+2}$ for sufficiently large k. Integrating that remainder and extending each coefficient integral to $0$ proves (1) if $A\ge R+4$. For $m=0$, integration by parts on each u-band using the antiderivative $1/j-1/(j+u)$, which vanishes at zero, gives $C_0=\sum_{j\ge1}\log(1+1/j)/j$. The tail after J is between $1/(J+1)$ and $1/J$ by $x/(1+x)\le\log(1+x)\le x$. The sets counted by different e are disjoint. Passing from any $\delta_{k,e}$ to $\delta_k=\sum_e\delta_{k,e}$ costs at most the uniform logarithmic error in (1) and $\log k$, which is absorbed for every fixed R.

## 5. Comparison with the divisor count of $k!$

The leading constant is not new as a number. In the [Erdős–Graham–Ivić–Pomerance expansion for $\log\tau(k!)$, Theorem 1 and (3)](https://math.dartmouth.edu/~carlp/factorial.pdf#page=3), the coefficients at the same powers are
$
D_m=\int_0^1\log(\lfloor 1/t\rfloor+1)(-\log t)^m\,dt.
$
One has $D_0=C_0$, and the higher coefficients obey $D_m>C_m$ for every $m\ge1$. Thus the common leading term does not give an asymptotic ratio of 1 for $\delta_{k,e}\tau(k!)$; rather, uniformly in e,
$
\log(\delta_{k,e}\tau(k!))
=(D_1-C_1)\frac{k}{(\log k)^2}+O\!\left(\frac{k}{(\log k)^3}\right),
\qquad D_1-C_1>0.
\tag{7}
$
The same conclusion holds for $\delta_k$.

For the comparison proof let $F(s)=\int_0^1 f(t)t^{s-1}\,dt$ and $G(s)=\int_0^1\log(\lfloor 1/t\rfloor+1)t^{s-1}\,dt$, for s near 1. On each band $t=1/(j+u)$, integration by parts gives
$
F(s)=\frac1s\sum_{j\ge1}\int_0^1
\frac{j^{-s}-(j+u)^{-s}}u\,du.
$
Summing by parts over the same bands gives $G(s)=\frac1s\sum_{j\ge1}j^{-s}\log(1+1/j)$. Write $\log(1+1/j)=\int_0^1du/(j+u)$ and put $s=1-z$. Subtraction gives
$
G(1-z)-F(1-z)
=\frac1{1-z}\sum_{j\ge1}\int_0^1
\frac{(j+u)^z-j^z}{u(j+u)}\,du.
\tag{8}
$
Absolute convergence with all fixed derivatives for $|z|\le1/4$ follows from the mean value bound in u, dominated by a constant times $j^{-7/4}(1+\log j)^m$ for derivative order m. Equation (8) vanishes at z=0. Each coefficient of $z^m$ for $m\ge1$ is positive: $(j+u)^z-j^z$ has coefficients $(\log^r(j+u)-\log^r j)/r!>0$ in every positive degree, and $1/(1-z)$ has nonnegative coefficients. The left coefficients are $(D_m-C_m)/m!$. This yields (7) by subtracting the expansions. For example $D_1-C_1=\sum_{j\ge1}\int_0^1\log(1+u/j)/(u(j+u))\,du$.

## 6. Scope and finite checks

The [Erdős–Selfridge/Monier question 6447](https://doi.org/10.2307/2322464), recorded as [Erdős problem 1063](https://www.erdosproblems.com/1063), asks about the least witness $n_k$, not the period density. The $p$-adic carry framing is shared with prior first-witness constructions, including White's [public upper-bound note](https://github.com/pw/erdos1063-upper-bound). The [problem literature and claim index](https://erdosproblems.ai/wiki/problems/integer_sequences/E1063) also documents Cipollini's claimed upper/lower bounds and the later linked LEAP Lean upper-bound proof. The full Cipollini write-up was not openly accessible from the cited link, so no claim of priority is made relative to its accessible summary or hidden text. Neither those bounds on $n_k$ nor an estimate over a full period automatically gives an estimate for the other question. In particular the period in our proof may be far longer than $1/\delta_k$, and no assertion is made about interval-scale equidistribution. No relative estimate between the individual $\delta_{k,e}$ is implied by their identical logarithmic expansions.

Finite checks only: over all $46,232$ pairs $(k,n)$ in one full period $2k\le n<2k+k!$ for $2\le k\le8$, independent direct binomial divisibility matched the complete product of local p-adic counts at every e. For example, for $k=8$ the counts for e=0 through 7 were $(72,144,168,192,192,168,144,72)$ out of $40320$. Further exact valuation tests used Python Random(1063), sampling k uniformly in 2..249, a prime p at most k, and an offset e in 0..k−1, in this order, over 7,000 trials: select $n=e+t p^{T_p}$ with t uniform in 2..999 for the forced progression, and independently select n in $[2k,2k+10^5)$ in the $p^2>k$ cases. All 7,000 forced local tests and 5,744 checks of the large-prime inclusions passed. Summation to J=300,000 gives $C_0$ near 1.2577468869 from the stated tail estimates. Separate 35-digit numerical quadrature on the first 100 bands checked the finite-band version of (8) coefficient-by-coefficient through degree 3, after expressing G by the summation-by-parts series to avoid a cutoff boundary term. These tests are diagnostics, not proofs of asymptotics or priority.
