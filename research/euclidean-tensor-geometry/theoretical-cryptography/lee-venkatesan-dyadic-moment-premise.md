# A fixed-input expectation and the exact dyadic tail premise

## 1. Which conclusion is being bounded?

[Lee–Venkatesan, arXiv:1805.08873v1](https://arxiv.org/pdf/1805.08873v1), Theorem 2.1, bounds the **expected** running time of their randomised number field sieve for each fixed input $n$. Its specified output is a congruence of squares. It does not promise that the congruence is nontrivial, that an arbitrary input is completely factored, that the input is random, or that every random tape runs within that bound. Theorem 2.3 is separate: the nontrivial-output conclusion invokes Conjecture 7.1 in the case of two prime factors congruent to $3\bmod 4$. In particular the character argument in §7 uses two distinct CRT primes; that argument is not for a repeated-prime modulus. Merely producing the pair in Theorem 2.1 does not control its nontriviality probability. This note does not change either theorem or give a procedure for finding any factors.

In the proof of Theorem 2.5, the mean of a bounded relation count is taken over internal random choices at fixed $n$. The step from that mean to a useful dyadic tail is Lemma 5.6, not a uniform lower bound on the count for each parameter choice. Two details in the frozen PDF matter if one reads its intermediate displayed bounds literally (printed p. 18). Lemma 5.6 guarantees probability **at least $2^{-i-1}$**. For that same lemma index, simply rescaling the count cutoff does not give the stronger displayed strict probability bound $>2^{-i}$: for $X\equiv\mathbb E X>0$ and $K=1$ the lemma's only index is $i=0$. The retained bound $2^{-i-1}$ is already enough for the constant-probability inference there, since $(1-2^{-i-1})^{2^i}\le e^{-1/2}$ for the stated independent draws. Also, the positive $L_n(2/3,\kappa-\delta^{-1})$ immediately after the repetition sentence cannot itself express a decaying probability. The reciprocal scale is the one in the statement of Theorem 2.5. For a fixed premise of independent round success at least $p_0>0$, $r$ rounds give failure at most $e^{-p_0r}$, so $r=\Theta(\log L_n(2/3,\kappa-\delta^{-1}))$ gives that reciprocal scale with a polylogarithmic cost factor. These points concern the probability bookkeeping, not an algorithmic change. The paper's $L_n$ bound is subexponential in binary input length, not a polynomial-time guarantee.

## 2. Exact moment frontier for the specified finite grid

Here is a standalone result about the hypothesis of Lemma 5.6. Scale a nonnegative random variable $X$ to have $\mathbb E X=1$ and $X\le K$ almost surely. For $0<t_0<\cdots<t_m\le K$ and $1>p_0>\cdots>p_m>0$, ask whether it is possible to **fail every test**
$$
                   \Pr(X\ge t_i)\ \ge\ p_i .
$$
Set $t_{m+1}=K$ and put
$$
 E(t)=
 \begin{cases}
 1 & 0\le t<t_0,\\
 p_i & t_i\le t<t_{i+1},\quad 0\le i\le m,\\
 0 & t\ge K .
 \end{cases}
\qquad
 M=\int_0^K E(t)\,dt .
\tag{1}
$$
When $t_m=K$, the last interval is empty; the value at a single point in the integral is immaterial.

**Proposition.** Failure of every test is possible if and only if $M>1$. When $M>1$, there is a unique $u\in(0,K)$ with $\int_0^u E(t)\,dt=1$, and the infimum of the second moment among failing laws is exactly
$$
                              B=\int_0^u 2t E(t)\,dt .
\tag{2}
$$
If $t_0<1$, this infimum is not attained. Consequently knowing $\mathbb E X^2\le B$ forces some test to hold in that case, whereas every second-moment budget strictly above $B$ allows a failing law. For an original nonzero mean $\mu$, apply the result to $X/\mu$; the budget is on the second moment divided by $\mu^2$.

**Proof.** A failing law has $T(t)=\Pr(X>t)\le E(t)$ almost everywhere, by monotonicity. If some $t_i<K$, the inequality is strict by a uniform positive gap throughout its next nonempty interval, since $T(t)\le\Pr(X\ge t_i)<p_i$ there. Thus $1=\int T<M$. If no $t_i<K$, the only test is at $K$, and $M=K$; $M=1$ would force $X=K=1$ almost surely and the test holds. Conversely, the right-continuous function $E$ is the strict survival function of a finite-support law $Z$, of mean $M$. Replace $Z$ by $(1-\epsilon)Z$ with probability $1-\epsilon$, by zero otherwise. Call the new variable $Z_\epsilon$. For each positive test threshold, the strict shrinkage and thinning give
$$
 \Pr(Z_\epsilon\ge t_i)\le (1-\epsilon)\Pr(Z>t_i)
                         \le (1-\epsilon)p_i .
$$
But its mean is $(1-\epsilon)^2M>1$ for small $\epsilon>0$, so a mixture with zero yields a mean-one failing law. This argument treats the atoms at the grid endpoints rather than replacing $\ge$ by $>$.

For (2), let $T_* = E\,\mathbf 1_{[0,u)}$. It has the same integral as $T$. Since $T-T_*\le0$ below $u$ and $T-T_*\ge0$ above $u$,
$$
 \int_0^K 2t(T-T_*)\,dt
     =\int_0^K 2(t-u)(T-T_*)\,dt\ \ge\ 0 .
$$
When $t_0<1$, necessarily $u>t_0$, and the strict gap in the first grid interval makes the inequality strict for a failing law. The law of $\min(Z,u)$ has tail $T_*$ and mean one. Apply to it the same shrinkage and thinning, obtaining a failing law of mean $(1-\epsilon)^2<1$. Mix with $Z_\epsilon$ to restore mean one. The weight on $Z_\epsilon$ tends to zero, since $M>1$; boundedness gives convergence of the second moment to $B$. This proves the infimum.

This is a finite prescribed-grid result, not the claim that a random variable with a prescribed mean and cap has a large tail at a prechosen scale. For comparison, the continuous analogue using all levels has the familiar equal-revenue survival envelope $\min(1,r/t)$ for the constraint $t\Pr(X\ge t)\le r$; see [Hart–Nisan, Lemma 10](https://ma.huji.ac.il/hart/papers/m-approx201405.pdf). The step envelope here uses the exact tests from Lemma 5.6 rather than that continuous constraint. The argument imposes no claims about the second moment of the paper's actual count distribution.

## 3. Consequences on the paper's grid

Use $m=\lceil\log_2 K\rceil$, $t_i=a\,2^i$ and $p_i=2^{-i-1}$. For $a2^m\le K$, (1) evaluates to
$$
                    M=\frac{m+1}{2}a+\frac{K}{2^{m+1}} .
\tag{3}
$$
In particular $a=(m+1)^{-1}$ gives $M\le1$, recovering Lemma 5.6. For $m\ge2$ the exact largest common cutoff multiplier guaranteed from mean and cap alone is $a_*=(2-K/2^m)/(m+1)$. It lies at or below $K/2^m$, using $K>2^{m-1}$. At equality (3) prevents simultaneous strict failure. For $a>a_*$ sufficiently close to $a_*$ the proposition gives a failing law; monotonicity of the tests in $a$ gives failure examples at any larger $a$ as well. In particular at dyadic caps $K=2^m$, the cutoff multiplier of the original lemma cannot be increased based on mean and cap alone.

For dyadic $K=2^m$, set $a=c/(m+1)$ for a fixed $c>1$, and let $m$ tend to infinity. Then $M=(1+c)/2>1$. The exact infimum $B$ of the normalized second moment needed to fail every test satisfies
$$
 \begin{array}{ll}
 B=\frac{(2-c)^2}{2}K+a^2(K-1/2), & 1<c<2,\quad m\text{ sufficiently large},\\
 B=a^2\bigl(1+\tfrac32(2^{m-1}-1)\bigr), & c=2,\quad m\ge1,\\
 B=\Theta_c(K^{2/c}/m^2), & c>2 .
 \end{array}                                                    \tag{4}
$$
Indeed, before the last grid point $\int_0^{t_j}E=a(1+j/2)$. If $1<c<2$, its last value tends to $c/2<1$ and $u=(2-c)K$ lies in the final interval, giving the first line by summing squared endpoint differences with the step weights. For $c=2$, exactly $u=t_{m-1}$. For $c>2$, $u\in[t_j,t_{j+1}]$ with $j=\lfloor2/a-2\rfloor=2m/c+O_c(1)$ for large $m$. The integrals $\int_0^{t_j}2tE(t)dt$ and $\int_0^{t_{j+1}}2tE(t)dt$ bound $B$ and are both of order $a^2 2^j$.

Thus a variance estimate could give a genuinely different cutoff guarantee, but such an estimate is not entailed by the first moment in the original inputwise analysis. Formula (4) is an exact-moment statement about hypothetical count laws, not a bound on their occurrence at actual inputs.

## 4. Granularity and fixed mathematical checks

If the normalized count belongs to a prescribed lattice $\{0,1/D,\ldots,J/D\}$, its left-continuous tails on positive mesh points obey
$$
 T_j=\Pr(X\ge j/D)\le E_j,\qquad
 E_j=\min(\{1\}\cup\{p_i:t_i\le j/D\}).
$$
Replacing strict failure by these nonstrict inequalities gives an exact envelope for that closed problem: the largest possible mean is $D^{-1}\sum_{j=1}^J E_j$, since the nonincreasing upper tail is itself a law. When this mean bound is at least one, the smallest second moment at mean one comes from filling these tail capacities in increasing $j$ up to total $D$, then setting later tails to zero. The resulting tails are nonincreasing and feasible. Optimality follows by matching the total and weighting the difference of the tails by their increasing second-moment increments $(2j-1)/D^2$, just as in (2). This is a closed relaxation for the strict test; endpoint equality need not be strict failure. It does not assume the relation count is continuously distributed.

For $K=16,m=4$, rational integration gives $B=679/200,46/25,59/50$ for $c=3/2,2,3$, respectively. Fixed synthetic checks matched atom expansions and integrals on 84 rational grids and separately compared 5,041 equally weighted synthetic finite laws to their discrete envelopes, including 563 strict failures. No factoring input, modulus, sieving routine, or recovery operation appears in these checks.

The scope is the theorem's fixed-input versus random-output quantifiers, and a sharp moment calculation for a stated proof premise. It is not a new arithmetic algorithm, a changed bound for the source theorem, or a lower bound on integer factorization.
