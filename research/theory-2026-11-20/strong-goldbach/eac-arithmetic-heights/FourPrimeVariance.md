# A variance obstruction using only four-prime coincidences at nontrivial multipliers

Use $I,L,w,S,M_w,g_N$ of [Theorem 37](MovingRealShifts.md). Let $0<\eta<.01$ be fixed first. Set
$$
 \begin{split}
 \mathcal A_\eta&=\{1\le a\le N^{1-\eta}:\ (a,N)=1,\ \mu^2(a)=1,\
                                                  P^-(a)>N^\eta\},\\
 c_a(q)&=w(aq/N)^2\frac{\log q\log (N-aq)}{L^2}
 \end{split}
$$
where $c_a(q)$ is zero unless $q>N^\eta$ and $p=N-aq$ are genuine primes, $aq\in I$, $(aq,N)=1$ and $(a,q)=1$. Write
$$
 C_a=\sum_q c_a(q),\qquad X_a=\frac{a C_a}{M_w}.
$$
These definitions include $X_1=g_N$ for sufficiently large $N$. The following two quantities **omit $a=1$**:
$$
 \begin{split}
  V_\eta(N)&=\sum_{\mathcal A_\eta,\ a>1}\frac{(X_a-1)^2}{a},\\
  Q_\eta(N)&=\frac1{M_w^2}\sum_{\mathcal A_\eta,\ a>1}
                             a\sum_{q\ne q'}c_a(q)c_a(q').
 \end{split}                                                        \tag{1}
$$
The inner sum counts the two simultaneous equations $aq+p=aq'+p'=N$. All four primes are distinct: $q\ne q'$ implies $p\ne p'$, and the $q$'s are at most $2N/9$ while the $p$'s are at least $N/3$.

**Theorem 45.** On any sequence of even targets tending to infinity on which $g_N\to0$, one necessarily has
$$
 \begin{split}
  \liminf_{\eta\downarrow0}\liminf_N V_\eta(N)&\ge1.000014,\\
  \liminf_{\eta\downarrow0}\liminf_N
           \left(Q_\eta(N)-e^{-\gamma_E}/\eta\right)&\ge2.000014 .
 \end{split}                                                        \tag{2}
$$
Here $\gamma_E$ is Euler's constant. No assumption of saturation or of any zero-free region is made. In particular a bound
$$
  \liminf_{\eta\downarrow0}\ \limsup_{\substack{N\to\infty\\2\mid N}}
             \left(Q_\eta(N)-e^{-\gamma_E}/\eta\right)<2.000014         \tag{3}
$$
would force a positive lower limit of the normalized prime count. The two orders of limits are important. A relative error $o_{\eta\downarrow0}(1)$ in front of the diverging main term need not suffice. We have not established (3).

## 1. An identity for projecting the deficit

We use the simplex measures of [Proposition 34](ProfileModels.md), denoted by $\lambda$ on the disjoint union of ranks $k\ge1$. Thus at total logarithmic mass 1 the measure of rank $k$ is $d\mathbf t/(k!\prod_i t_i)$ in the first $k-1$ coordinates. Rank 1 is a unit atom. Set
$$
 J_{\mathbf t}(f)=\sum_{D\subseteq\{1,\ldots,k\}}(-1)^{|D|}
                               f\left(\sum_{i\in D}t_i\right).
$$
For $a\in\mathcal A_\eta$ form the list $\mathbf t(a)$ of logarithms of its prime factors divided by $L$, followed by $1-\log a/L$. Let $h_f(a)=J_{\mathbf t(a)}(f)$.

For any fixed continuous symmetric function $H$ on each truncated simplex $\min_i t_i\ge\eta$,
$$
  \lim_N\sum_{a\in\mathcal A_\eta}\frac{H(\mathbf t(a))}{a}
                       =\int_{\min t_i\ge\eta}H(\mathbf t)\,d\lambda. \tag{4}
$$
Indeed for rank $k$ the $k-1$ prime divisors are unordered and have product at most $N^{1-\eta}$. Their harmonic sums converge by Mertens to $\prod_{i<k}dt_i/t_i$ with factor $1/(k-1)!$. Repeated primes and primes dividing $N$ cost $o_\eta(1)$ on this fixed-power range. The resulting measure is $kt_k\,d\lambda$; symmetry and $\sum t_i=1$ give (4). There are only finitely many contributing ranks, and the boundary of each positive-dimensional simplex has measure zero. The same statement permits extra restrictions with measure-zero boundary.

Let $f$ be a fixed real smooth test with $f(0)=1$ supported on the positive half-line up to some $\theta<1/2$, extended smoothly across zero and compactly to the left. Use the derivative bounds of [Theorem 20](BothComposite.md), without any flatness at zero. On a composite or prime integer $n$ put $S_f(n)=\sum_{d\mid n}\mu(d)f(\log d/L)$. We have
$$
  \frac1{M_w}\sum_{\substack{n+p=N,\ p\ {\rm prime}\\(n,N)=1}}
                    w(n/N)^2\frac{\log p}L S_f(n)=-f'(0)+o_f(1).
$$
Here and below weights restrict $n$ to $I$. This follows by prime Bombieri–Vinogradov and the single harmonic multiplier calculation (6) of [Theorem 43](MarkedRankLaws.md), or directly by its proof with $a=1$. The unit condition permits restricting to $(d,N)=1$, and primes dividing $N$ have negligible cost. The absolute small-prime and square bounds of [Theorem 20](BothComposite.md) permit restricting to squarefree $n$ with $P^-(n)>N^\eta$ at cost $O_f(\eta)+o_f(1)$ after normalization. For the other leg one may dominate the prime indicator by the modulus of a smooth divisor score equal to 1 at all central primes.

On this support insert $\sum_{q\mid n}(\log q)/L=\log n/L=1+O(1/L)$ and set $a=n/q$. The last logarithm in $\mathbf t(a)$ differs from the true one $\log q/L$ by $O(1/L)$. There are at most $1/\eta$ factors, so the resulting substitution costs $o_{\eta,f}(1)$ after normalization by the two-root upper sieve for rough pairs. Thus
$$
       \sum_{a\in\mathcal A_\eta}h_f(a)\frac{X_a}{a}
                      =-f'(0)+O_f(\eta)+o_{\eta,f}(1).               \tag{5}
$$
In this note the dependence of implicit constants on the fixed $w$ is suppressed.

## 2. Norm of the test

For smooth compactly supported real functions the following identities hold:
$$
        \int J_{\mathbf t}(f)\,d\lambda=-f'(0),\qquad
        \int J_{\mathbf t}(f)^2\,d\lambda=\int_0^1 f'(u)^2\,du .      \tag{6}
$$
For the first see [Proposition 34, section 1](ProfileModels.md#1-two-exact-transforms). For the second, use $Z_z(\mathbf t)=\prod_i(1-e^{-zt_i})$. At variable total mass $T>0$, the Laplace transform in $T$ of the rank sum of the products $Z_z Z_v$ for real $z,v>0$ is
$$
    \exp\left(\int_0^\infty
        (1-e^{-zx})(1-e^{-vx})e^{-s x}\,\frac{dx}x\right)-1
       =\frac{(s+z)(s+v)}{s(s+z+v)}-1
       =\frac{zv}{s(s+z+v)}.
$$
This follows from ordinary additive convolution and the factorial in each rank. At $T=1$ inversion gives $zv\int_0^1 e^{-(z+v)u}\,du$. Uniform convergence on compact sets of $(z,v)$ follows by bounding each factor $|1-e^{-zt_i}|$ by $C t_i$ there. For imaginary $z,v$, the absolute integral grows at most polynomially: choose a largest coordinate, bound its reciprocal by $k$ and its numerator by 4, and integrate the remaining coordinates independently with cost at most $4\log(2+|z|+|v|)+O(1)$ each before summing with $1/k!$. Fourier inversion now proves the second identity, with the same argument justifying absolute integrability for the first.

Since $h_f(1)=1$, equations (4)–(6) imply, along any sequence with $g_N\to0$,
$$
 \begin{split}
   \lim_{\eta\downarrow0}\limsup_N
       \left|\sum_{\mathcal A_\eta,\ a>1}
                      h_f(a)(X_a-1)/a-1\right|&=0,\\
   \lim_{\eta\downarrow0}\lim_N
          \sum_{\mathcal A_\eta,\ a>1} h_f(a)^2/a
                           &=\int_0^1 f'(u)^2\,du-1 .                \tag{7}
 \end{split}
$$
Thus a projection of the discrepancy on **nontrivial** multipliers has a forced positive sign.

## 3. An explicit strict gain from nonnegativity

For $X\ge0$ and real $h$ we have
$$
       (X-1)^2\ \ge\ 2h(X-1)-h^2+(-1-h)_+^2 .
$$
Keep the last term just on the rank-eight ball
$$
      \mathcal B=\{\mathbf t:\ \sum t_i=1,\,
                \|\mathbf t-(1/8,\ldots,1/8)\|_2<2/25\}.
$$
Its closure lies strictly inside the simplex. By (4) and (7),
$$
 \liminf_{\eta\downarrow0}\liminf_N V_\eta(N)
       \ge 3-\int_0^1 f'(u)^2\,du
                     +\int_{\mathcal B}(-1-J_{\mathbf t}(f))_+^2\,d\lambda .
                                                                    \tag{8}
$$
Only now approximate $f_0(t)=(1-2t)_+$ on $[0,1]$ by smooth functions with the required strict support. For example convolve the affine ramp $(1-t/b)_+$, $b=1/2-2h$, with an even smooth probability density supported in $[-h,h]$ from Theorem 20 and cut off smoothly at negative $t$ away from zero. For $h\downarrow0$ these functions have value 1 at 0, converge uniformly to $f_0$ on $[0,1]$ and their derivatives converge in $L^2[0,1]$. Bounds on derivatives in (5) may depend on $h$, which is fixed until after (8). The limiting squared derivative integral is 2.

Write $v_i=t_i-1/8$. On the ball every sum of at most three coordinates is below $1/2$: the deviation for a triple is at most $\sqrt{15/8}\|\mathbf v\|_2$ by projecting its indicator onto the zero-sum hyperplane. Sums of five or more coordinates exceed $1/2$ by complementation. The terms of ranks 0 through 3 in $J_{\mathbf t}(f_0)$ therefore add to $1-6+14-14=-5$ by linearity and symmetry. The remaining positive contribution from four-element subsets equals
$$
       \sum_{|D|=4}\left|\sum_{i\in D}v_i\right|
                    \le70\sqrt{2/7}\,\|\mathbf v\|_2 ,
$$
where the equality uses pairing with the complementary quadruple. For the inequality take the mean square over the 70 subsets: each coordinate occurs in half and each distinct pair occurs in $3/14$, giving $(1/2-3/14)\sum_i v_i^2$ since $\sum_i v_i=0$.

By the arithmetic-geometric mean inequality $\prod t_i\le8^{-8}$. Euclidean seven-dimensional volume in this hyperplane is $\sqrt8$ times $dt_1\cdots dt_7$, by the Gram matrix of the coordinate parametrization. Consequently the excess term in (8) in the limit is at least
$$
 \frac{8^8}{8!\sqrt8}\,\frac{16\pi^3}{105}
       \left(\frac2{25}\right)^7
       \left(4-70\sqrt{2/7}\,\frac2{25}\right)^2
                     > .000014.                                     \tag{9}
$$
For the strict numerical inequality use $\pi>3.14$, $\sqrt8<2.83$, $\sqrt{2/7}<.535$. This proves the first assertion of (2).

## 4. Removing the centering terms and diagonal

For the full set including 1 we claim
$$
 \begin{split}
    \sum_{\mathcal A_\eta}1/a
       &= e^{-\gamma_E}/\eta+O(e^{-c/\eta}/\eta)+o_\eta(1),\\
    \sum_{\mathcal A_\eta}X_a/a
       &= e^{-\gamma_E}/\eta+O(e^{-c/\eta}/\eta)+o_\eta(1)
 \end{split}                                                        \tag{10}
$$
for some absolute $c>0$ and all sufficiently small fixed $\eta$. We give the argument to obtain additive precision in the subsequent limit.

For the first sum, start with uniformly counted integers $n\in I$, weighted by $w(n/N)^2$. Sieve out primes $\le N^\eta$ with level $N^{.4}$, by the [fundamental lemma of the sieve, Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf#page=38). The relative sieve error is $O(e^{-c/\eta})$ for sufficiently small $\eta$; the floor error is $O_w(N^{.4})$ by partial summation. The product is $(1+o_\eta(1))e^{-\gamma_E}/(\eta L)$ by Mertens. Removing nonsquarefree survivors and nonunits of $N$ costs $O_\eta(N^{1-\eta}L)$ by counting square multiples and the primes of $N$ above the cutoff. On the survivors insert $\sum_{q\mid n}\log q=\log n=L+O(1)$ and divide the weighted sum by $N\int w^2$.

Write $a=n/q$. For $a\le N^{1-\eta}/3$ the sum of $w(aq/N)^2\log q$ over the eligible primes is $(1+o_\eta(1))N\int w^2/a$ uniformly by the prime number theorem, since excluding divisors of $aN$ costs $O(L^2)$. The remaining interval $N^{1-\eta}/3<a\le N^{1-\eta}$ has harmonic mass $O_\eta(1/L)$ on $\mathcal A_\eta$ by the elementary upper sieve at $N^\eta$. The unrestricted harmonic mass is $O_\eta(1)$ by Mertens. This proves the first formula.

For the second sum the source is now $n=N-p$ weighted by $w(n/N)^2\log p/L$ with $p$ prime and $(p,N)=1$. Sieve out primes $\le N^\eta$ not dividing $N$, at the same level. The local densities are $1/(\ell-1)$ and the progression errors save arbitrary log powers by prime Bombieri–Vinogradov. The survival product is $(1+o_\eta(1))S e^{-\gamma_E}/(\eta L)$ by Mertens and the negligible correction at primes of $N$ beyond $N^\eta$. Counting nonsquarefree survivors as before is sufficient. Inserting $\log n/L$ and dividing by $M_w$ gives exactly the left side of the second formula. The two sieve errors in (10) can be different, but each tends to zero in absolute size as $\eta\downarrow0$.

The diagonal in $\sum_{a>1}X_a^2/a$ costs $o_\eta(1)$ since $c_a(q)$ is bounded, $a\le N^{1-\eta}$ and $\sum C_a/M_w=O_\eta(1)$. Hence (10) yields
$$
       V_\eta(N)=Q_\eta(N)-e^{-\gamma_E}/\eta-1+2g_N
                            +O(e^{-c/\eta}/\eta)+o_\eta(1).
$$
This proves the second part of (2), and (3) follows by taking a hypothetical sequence with $g_N\to0$.

The remaining task in this criterion is an upper bound for the off-diagonal counts at additive precision. A bound on individual prime pairs at each $a$ with a fixed multiplicative loss would in general leave an error of order $1/\eta$.
