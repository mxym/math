# Factorization-free asymmetry data for totient-weighted divisor laws

For $N\ge1$, set $S=\log N$ (natural logarithm), and write
$$
A_N=\frac1N\sum_{x=1}^{N}\gcd(x,N),\qquad
H_N(u)=\frac{\sum_{1\le x\le e^u}\gcd(x,N)}{e^u A_N}.
$$
Use the divisor law that assigns probability $\phi(d)/(d A_N)$ to $Y_N=\log d$ for $d\mid N$. The classical totient divisor identity gives
$$
H_N(u)=\mathbf E K(u-Y_N),\qquad K(v)=e^{-v}\lfloor e^v\rfloor,
\qquad A_N=\sum_{d\mid N}\phi(d)/d.                                 \tag{1}
$$
Unknown prime powers occur in the proof of the law, not as algorithm inputs. Neither the amplitude $A_N$ nor the number of divisors is evaluated in the estimates below.

## 1. All-input transport distance and signed prefix area

Let $X_N$ denote the logarithm of a uniformly chosen divisor, and let $\widetilde Y_N$ have the reflected law $S-Y_N$. Define
$$
D_N=\sum_{p^a\parallel N}\frac{a\log p}{2((p-1)a+p)}.                \tag{2}
$$
Then the mean of $Y_N$ is $\mu_N=S/2-D_N$, and the one-dimensional Wasserstein distances (minimum expected absolute change over couplings) are
$$
W_1(X_N,Y_N)=D_N,\qquad W_1(Y_N,\widetilde Y_N)=2D_N.                \tag{3}
$$
In fact, in each independent prime-power coordinate let $V$ be uniform on $\{0,\dots,a\}$ and let $I$ be independent with $\Pr(I=0)=1/((p-1)a+p)$. The three ordered variables
$$
IV\ \le \ V\ \le\ (1-I)a+IV
$$
have, respectively, the totient-weighted exponent law, the uniform exponent law and the reflected totient-weighted law. For the first marginal, the weights before normalization are $1$ at zero and $1-1/p$ at all positive exponents; the upper marginal is the reflection since $a-V$ is uniform. Multiply coordinates by $\log p$ and sum. The ordered coupling has expected absolute difference equal to the difference of means, a lower bound for every coupling. This proves (2)–(3).

Both distances and $\mu_N$ admit additive $\varepsilon$ estimates in time polynomial in the bit length $L$ of $N$ and in $1/\varepsilon$ (including the length of its rational encoding). In (2), strip only the primes at most $T=\lceil16L/\varepsilon\rceil+1$ by trial division. The omitted sum is at most
$$
\sum_{p>T,\ p\mid N}\frac{\log p}{2(p-1)}
\le \frac{\log N}{2(T-1)}.
$$
The retained sum contains at most $L$ explicitly known logarithms with rational coefficients. Evaluate each by rational series with enough absolute accuracy for the requested error (see §2). This is not a claim of time polynomial in $\log(1/\varepsilon)$.

These same quantities give an actual integral of the normalized **floor** prefix. With $F_N$ the CDF of $Y_N$, Tonelli's theorem yields
$$
\begin{aligned}
\int_{\mathbb R}[F_N(u)-H_N(u)]\,du
&=\int_0^\infty(1-K(v))\,dv\\
&=\int_1^\infty \{x\}\frac{dx}{x^2}=1-\gamma ,
\end{aligned}                                                       \tag{4}
$$
where braces denote fractional part. Indeed at integer upper endpoint $m$ the last integral is $1+\log m-\sum_{j\le m}1/j$. Writing the centered step as $\mathbf1_{u\ge S/2}$ and using the mean,
$$
\int_{\mathbb R}\big[H_N(u)-\mathbf1_{u\ge S/2}\big]\,du
=D_N-(1-\gamma).                                                    \tag{5}
$$
These signed integrals converge absolutely: the law has finite support and the floor deficit beyond it decays exponentially. Equivalently, the integral of $H_N(u)+H_N(S-u)-1$ is $2D_N-2(1-\gamma)$. Its $L^1(du)$ norm is at most $2D_N+2(1-\gamma)$, by (4) and the ordering of the two reflected CDFs (the possible convention at their atoms has integral zero). The constant $\gamma$ can be estimated to error $\varepsilon$ using a harmonic sum to $\lceil 2/\varepsilon\rceil$; the standard integral-comparison tail lies below the reciprocal of that endpoint. Thus (5) and the $L^1$ bound have effective additive error certificates from $N$ only.

## 2. Uniform approximation of the reflected real Mellin ratio

Define
$$
R_N(t)=
\frac{\mathbf E\,e^{t(Y_N-S/2)}}{\mathbf E\,e^{-t(Y_N-S/2)}}.
$$
For arbitrary binary rational $t$ and $0<\varepsilon\le1$, a multiplicative $(1+\varepsilon)$ estimate for $R_N(t)$ is computable in deterministic time polynomial in $L$, the bit lengths of $t$ and $\varepsilon$, and the **numerical** value of $1/\varepsilon$. There is no bound on the **numerical** magnitude of $t$ in the running time. The conclusion is for this ratio, not for either transform separately.

For $t\ge0$, put $r=p^{-t}$ and $S_a(r)=1+r+\cdots+r^a$. In each prime-power coordinate the uniform geometric sum about its midpoint is even in $t$. The extra mass at exponent zero adds unequal terms to the two transforms. Dividing the numerator and denominator by the common dominant exponential and collecting the terms gives
$$
R_N(t)=\prod_{p^a\parallel N}f_{p,a}(p^{-t}),\qquad
f_{p,a}(r)=\frac{(p-1)S_a(r)+r^a}{(p-1)S_a(r)+1}.
                                                                        \tag{6}
$$
For all $0\le r\le1$ each factor lies in $[1-1/p,1]$. In particular
$$
\phi(N)/N\le R_N(t)\le1\qquad (t\ge0).
$$
Reciprocation treats negative $t$. The uniform lower bound on the local factor follows because $S_a(r)\ge1$, not by approximating a potentially large numerator or denominator in the definition of $R_N$.

Take $T=\lceil64L/\varepsilon\rceil$. Omitting primes above $T$ loses at most $L/T$ from the product, relative to the retained product. The rational function $f_{p,a}$ is $(a+1)^2$-Lipschitz on $[0,1]$: write it as $1-(1-r^a)/((p-1)S_a(r)+1)$, then use $|r^j-s^j|\le j|r-s|$ for both numerator and reciprocal denominator. Thus evaluating each retained $r$ to error $\delta=\varepsilon/[128L(L+1)^2]$ makes its relative error in $f$ at most $\varepsilon/(64L)$. The product with exact rational arithmetic, together with the truncation, is within factor $1+\varepsilon$ in both directions. Trial division stops at $\min(N,T)$ and the retained $p^a$ are explicitly known.

For the numerical evaluation, first compare the nonnegative rational $t$ to an integer $m$ with $2^{-m}\le\delta$: for $t\ge m$ replace $r$ by zero. Otherwise $t\le m$ and $t\log p=O(mL)$. Range-reduce a logarithm by powers of two and use $\log y=2\sum_{j\ge0}((y-1)/(y+1))^{2j+1}/(2j+1)$ on $1\le y\le2$. The ratio in this geometric tail is at most $1/3$ before squaring. To exponentiate a bounded negative argument, divide by a power of two to reach $[-1,0]$, use the alternating exponential series there and repeatedly square. Approximating the squared steps to sufficiently many bits costs only a polynomial in $L$, the input rational length, and $\log(1/\delta)$; each squaring expands absolute error by at most two on $[0,1]$. One may round the approximate base to a dyadic in $[0,1]$ before forming the exact finite sums $S_a$. Their rational bit cost is polynomial since $a\le L$. No explicit integer of magnitude $p^{\,\mathrm{numerator}(t)}$ is formed.

## 3. An actual one-sided normalized prefix on a checkable middle window

There is a direct single-prefix estimate when a known prime-power coordinate gives a long grid. Suppose $N=Q M$ with $Q=p^a$, $p\nmid M$, and the given cutoff satisfies $M\le B\le Q$. The rest $M$ need not be factored. Then
$$
\left|\frac{G_N(B)}{BA_N}
-\frac{\log B-\mu_M}{\log Q}\right|\le \frac{6}{a+1},\qquad
G_N(B)=\sum_{1\le x\le B}\gcd(x,N).                                 \tag{7}
$$
This result concerns just one prefix; it does not average the two reciprocal cutoffs.

To prove it put $h=\log p$ and condition (1) on $Y_M$, independent of the $Q$ coordinate. The difference $s=\log B-Y_M$ belongs to $[0,ah]$. On that interval the uniform exponent grid CDF is $(\lfloor s/h\rfloor+1)/(a+1)$, within $1/(a+1)$ of $s/(ah)$. The totient-weighted grid law differs from the uniform in CDF by at most the zeroing probability in §1, at most $1/(a+1)$. Its largest atom is at most $2/(a+1)$. The deficit from replacing its CDF by the floor kernel expectation in (1) is bounded by that atom bound times $\sum_{j\ge0}p^{-j}\le2$, since below the largest included exponent the gaps increase by $h$. This costs at most another $4/(a+1)$, uniformly in $s$. The mean of $s$ is $\log B-\mu_M$, proving (7).

For example, find $a=v_2(N)$ from $N$, and check $M=N/2^a\le B\le2^a$ by rational comparisons. If $a+1\ge12/\varepsilon$, (7) and §1 give an additive $\varepsilon$ approximation from $N,B$ to this actual normalized prefix, in time also polynomial in the bit length of the rational cutoff. The same check can be made for any $p$ found by a polynomial-sized numerical trial bound. Computing each logarithm and $\mu_M$ to absolute error $\varepsilon/32$ suffices: the true quotient lies in $[0,1]$ and its denominator is at least $\log 2>1/2$. The residual $M$ may have unbounded bit length and unexplored prime factors. Outside the displayed interval the affine function becomes clipped, and averaging it depends on a truncated mean of $Y_M$, not simply on $\mu_M$.

## 4. Scope and a limitation of reflected data

The reflected transform can tend uniformly to $1$ even while single normalized prefixes differ by a positive constant. For instance, take two families of rough squarefree products of two primes with $\log p/\log N\le\log q/\log N$ approaching respectively $(1/2,1/2)$ and $(1/4,3/4)$. Such abstract families exist by Bertrand's postulate using, respectively, disjoint intervals near $x$ and $2x$, or near $x$ and $x^3$. At $B=\lfloor N^{1/3}\rfloor$, the normalized prefix tends to $1/4$ in the first family and $1/2$ in the second. In each family the divisor weights tend to one, and the floor kernel tends to one for divisors at any fixed logarithmic fraction strictly below $1/3$, or zero strictly above it. Yet (6) and reciprocation show $R_N(t)\to1$ uniformly over all real $t$ in both families. This only shows that the reflected approximation itself does not give access to the single-prefix shape. It is not a complexity lower bound for algorithms reading the integer.

Thus (2)–(7) give factorization-free data about normalized laws, and an estimate on a specified verifiable family of cutoffs. They leave both the unknown amplitude and the general pointwise single-prefix problem open.

## References and checks

The complete-period normalization in (1) is classical; see [Broughan, *The gcd-sum function*, Theorems 2.2–2.3](https://kevinbroughan.nz/papers/gcdsum.pdf). Writing a uniform log divisor as independent uniform prime-power coordinates, and its exact reflection, is standard; see [Drappeau and Tenenbaum, *Lois de répartition des diviseurs des entiers friables*, §1](https://tenenb.perso.math.cnrs.fr/PPP/diviseurs.pdf). Their distributional estimates concern a different unweighted law and averaging/smoothness regimes. The preceding repository note [on reciprocal prefix concentration](reciprocal-gcd-prefix-concentration.md) already uses zeroing to bound pointwise **paired** error. Here it gives the exact transport cost and exact log-area, the uniform real Mellin-ratio approximation, and a different one-sided criterion. A bounded source search did not establish a priority claim for these formulas.

Sanity checks included 1,536 exact rational Mellin ratios, 1,024 exact local mean coefficients, 1,920 exact local Lipschitz controls, and 1,530 central-window checks (exact prefix values with independently evaluated logarithmic means). These are controls and are not used as asymptotic proofs.
