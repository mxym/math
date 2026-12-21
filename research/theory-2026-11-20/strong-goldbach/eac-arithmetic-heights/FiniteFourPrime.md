# A finite four-prime criterion and a uniform bound for selected multipliers

Keep the notation of [Theorem 45](FourPrimeVariance.md), including the central weight $W=w^2$, $L=\log N$, $M=M_w$, the rough squarefree set $\mathcal A_\eta$ including 1, $X_a=a C_a/M$, $g_N=X_1$, and the simplex $\mathbf t(a)$ obtained by adjoining the residual coordinate $1-\log a/L$. Write
$$
 h(a)=J_{\mathbf t(a)}(f_*),\qquad f_*(u)=(1-4u)_+,\qquad
 R_\eta=\frac1{M^2}\sum_{\substack{a\in\mathcal A_\eta\\a>1}}
            a h(a)^2\sum_{q\ne q'}c_a(q)c_a(q').                   \tag{1}
$$
The four primes $q,q',N-aq,N-aq'$ are all distinct. This statistic needs no subtraction of a term growing as $1/\eta$. Throughout this note $o_*(1)$ means a quantity whose absolute value has zero limit under $\lim_{\eta\downarrow0}\limsup_{N\to\infty,\,2\mid N}$.

**Theorem 47.** Uniformly in large even targets,
$$
          \frac{(4-g_N)^2}{3}-o_*(1)
            \ \le\ R_\eta\ \le\ 4(4-g_N)+o_*(1).                     \tag{2}
$$
The reference mass from replacing $X_a^2$ by 1 on the nontrivial multipliers is $3+o_*(1)$. The upper bound that would suffice for a positive lower limit of $g_N$ is
$$
             \liminf_{\eta\downarrow0}\limsup_{N\to\infty,\,2\mid N}
                         R_\eta<16/3.                               \tag{3}
$$
In fact, on every sequence with $g_N\to0$,
$$
    R_\eta=\frac{16}3+
       \sum_{\substack{a\in\mathcal A_\eta\\a>1}}
              \frac{h(a)^2}{a}\left(X_a-\frac43\right)^2+o_*(1).     \tag{4}
$$
An unconditional byproduct sharpens [Theorem 46](FourPrimeUpper.md) to
$$
       \limsup_{\eta\downarrow0}\limsup_{N\to\infty,\,2\mid N}
                   \frac{Q_\eta}{e^{-\gamma_E}/\eta}\le4.            \tag{5}
$$

## 1. A bound on the whole exceptional set

For fixed $\eta$ we have
$$
         \sum_{a\in\mathcal A_\eta}\frac{(X_a-4)_+}{a}=o_\eta(1).
                                                                        \tag{6}
$$
This uses one sieve on a selected convolution. Choose arbitrary $0\le b_a\le1$ before using the distribution estimate, and form the source
$$
     W(n/N)\sum_{\substack{aq=n,\,a\in\mathcal A_\eta\\q\ {\rm prime}\\(q,N)=1}}
                                b_a\log q/L.
$$
For this upper bound the cut at $q>N^\eta$ and $(a,q)=1$ may be dropped. On the enlarged support $q\ge N^\eta/3$. Sieve $N-n$ up to $D^{1/2}$ at level $D=N^{1/2}\exp(-\sqrt L)$, omitting primes of $N$. Use [the convolution estimate (3)](AllPrimeMultipliers.md#1-convolution-in-full-scale-progressions) with $\gamma=\delta=\eta$. For $d$ coprime to $N$, the principal contribution in class $N\bmod d$ is
$$
 \frac1{\phi(d)}\sum_{(a,d)=1} b_a
       \sum_{\substack{q\ {\rm prime}\\(q,Nd)=1}} W(aq/N)\log q/L .
$$
Removing $(q,d)=1$ from the principal sums over $d$ costs $O(N^{1-\eta} L^{O(1)})$ by the number of prime divisors of $d$. The unrestricted inner sum is $(1+o_\eta(1))N\int W/(aL)$ uniformly by the prime number theorem.

The upper linear weights at ratio 2 are common to all $a$, with the [signed error form used in Theorem 44](MultiplierChen.md#2-retaining-all-coefficient-weights-in-the-switch). Evaluate their principal inequality separately at each $a$. The densities are $1/(\ell-1)$ away from $aN$, zero on $aN$. The upper multiplier is
$$
  (1+o_\eta(1))\,\frac{4\mathfrak S(aN)}{L}
       =(1+o_\eta(1))\,\frac{4\mathfrak S(N)}{L},
$$
since all factors of $a$ exceed $N^\eta$. The target prime weight $\log p/L$ is at most one. Therefore
$$
         \sum b_a X_a/a\le(4+o_\eta(1))\sum b_a/a+o_\eta(1).
$$
Taking $b_a={\bf1}_{X_a>4}$ proves (6), since $\sum 1/a=O_\eta(1)$ here.

The individual bound (3) of Theorem 46 gives $X_a\ll_\eta 1$ even on the exceptional set. Consequently for fixed $\eta$ and any weights $0\le v_a\le C_\eta$ we have
$$
       \sum_{a\in\mathcal A_\eta}\frac{v_a X_a^2}{a}
                   \le4\sum_{a\in\mathcal A_\eta}\frac{v_a X_a}{a}
                               +o_{\eta,C_\eta}(1).                 \tag{7}
$$
Taking $v_a=1$ and using (10) of Theorem 45 proves (5).

## 2. The weighted first moment at the exact quarter

We will prove
$$
 \sum_{a\in\mathcal A_\eta}\frac{h(a)^2}{a}=4+o_*(1),\qquad
 \sum_{a\in\mathcal A_\eta}\frac{h(a)^2 X_a}{a}=4+o_*(1).            \tag{8}
$$
First take a fixed smooth real $f$, supported for nonnegative arguments in $[0,\theta]$, $\theta<1/4$, with derivative bounds as in [Theorem 20](BothComposite.md) but with no flatness required at zero. Write $h_f=J_{\mathbf t(a)}(f)$, $S_f(n)=\sum_{d\mid n}\mu(d) f(\log d/L)$. The model moment of $h_f^2$ in (8) is $\int_0^1 f'(u)^2\,du+o_*(1)$ by (4) and (6) of Theorem 45.

For the prime-weighted moment begin with the sum over $n+p=N$, $p$ prime, $(n,N)=1$, weighted by $W(n/N)(\log p/L) S_f(n)^2/M$. Expanding the two divisors gives moduli $[d,e]\le N^{2\theta}$ with multiplicity bounded by a divisor power. Prime Bombieri–Vinogradov gives
$$
  \frac{L}{S}\sum_{\substack{d,e\\(de,N)=1}}
    \frac{\mu(d)\mu(e) f(T_d) f(T_e)}{\phi([d,e])}+o(1),\qquad
                  T_d=\log d/L,\quad S=\mathfrak S(N).
$$
Possible primes dividing $N$ have negligible cost. Since $\phi((d,e))=\sum_{r\mid(d,e)}\prod_{\ell\mid r}(\ell-2)$ for squarefree $d,e$, the double sum without $L/S$ is
$$
 \sum_{\substack{r\le N^\theta\\(r,N)=1}}
  \frac{\mu^2(r)\prod_{\ell\mid r}(\ell-2)}{\phi(r)^2}
  \left(\sum_{(v,rN)=1}\frac{\mu(v)}{\phi(v)}f(T_r+T_v)\right)^2 .
$$
By [the harmonic multiplier calculation of Theorem 43](MarkedRankLaws.md), the inner sum is
$-\mathfrak S(rN) f'(T_r)/L+O_f(L^{-2}(\log L)^{O(1)})$ uniformly. Equivalently this follows by Taylor expansion after convolution with the correcting Euler factors at $rN$ and summation of $\mu(v)/v$ by parts. The sum of the outer coefficients is $O(L)$, and $\mathfrak S(rN)\ll(\log L)^{O(1)}$. Thus the normalized moment is
$$
       \frac{S}{L}\sum_{\substack{r\le N^\theta\\(r,N)=1}}
         \frac{\mu^2(r)}{\prod_{\ell\mid r}(\ell-2)} f'(T_r)^2+o(1). \tag{9}
$$

In applying (6) of Theorem 43 one uses the test $u\mapsto f(T_r+u)$ with translation in a compact interval and no extra shift. Its smooth extension and Fourier decay are uniform.

To evaluate (9), convolve $1/n$ with coefficients $b_N$ given at primes by the polynomials
$$
  1-X/\ell \quad(\ell\mid N),\qquad
  (1-X/\ell)(1+X/(\ell-2)) \quad(\ell\nmid N).
$$
These are the correcting factors for the $r$-weight, with $X$ recording the prime exponent. Their value at 1 gives $\sum b_N=1/S$. Also
$\sum_d |b_N(d)|(1+\log d)\ll(\log L)^{O(1)}$: the nonexceptional factors converge absolutely even with the logarithm, and at primes of $N$ use the product of $1+1/\ell$ and the sum of $\log\ell/\ell$, splitting at $L^2$. The weighted harmonic sum over $n$ with test $f'(T_d+T_n)^2$ differs from $L\int_0^1 f'^2$ by $O_f(1+\log d)$, including when the test vanishes throughout. This proves that (9) tends to $\int_0^1 f'^2$.

By the absolute estimates of Theorem 20 the normalized cost of $P^-(n)\le N^\eta$ or nonsquarefree $n$ is $O_f(\eta+1/L)$. Indeed $|S_f(n)|^2\le \|f\|_\infty 2^{\omega(n)}|S_f(n)|$, and the rank decay absorbs the extra exponential. The proof of the absolute estimates needs only the derivative bounds. Insert $\sum_{q\mid n}\log q/L=\log n/L$ on the remaining squarefree terms as in (5) of Theorem 45. For fixed $\eta$ the ranks are bounded, so replacing the last logarithm by $1-T_a$ gives the moment of $h_f^2 X_a$ up to $o_\eta(1)$. This proves both identities for smooth tests with common value $\int_0^1 f'^2$ in the successive limits.

Finally approximate $f_*$ by smoothing ramps with endpoints approaching $1/4$ from below as in Theorem 45. The derivatives converge in $L^2[0,1]$. The simplex isometry there extends to the ramp by completion and pointwise identification on each truncated simplex. Thus
$$
      \lim_{\eta\downarrow0}\lim_N\sum_{\mathcal A_\eta}
         (h_f(a)-h(a))^2/a=\int_0^1|f'-f_*'|^2 .
$$
With the factor $X_a$ the corresponding upper limit is at most four times this integral by (6), since the squared difference is bounded for fixed $\eta$. The triangle inequality for the two weighted norms gives (8), using $\int_0^1 f_*'^2=4$. This avoids applying Bombieri–Vinogradov directly at the exact square-root endpoint.

## 3. Off-diagonal inequalities

Remove $a=1$ in (8), at respective costs $1,g_N$. By (7) the second moment on the remaining multipliers is at most $4(4-g_N)+o_*(1)$. For fixed $\eta$, (1) differs from that second moment by $o_\eta(1)$, since $h(a)$ is bounded in terms of $\eta$ and the diagonal estimate of Theorem 45 applies. The weighted Cauchy inequality gives the lower bound in (2). Completing the square gives more generally
$$
 R_\eta=\frac{(4-g_N)^2}3+
       \sum_{\substack{a\in\mathcal A_\eta\\a>1}}
          \frac{h(a)^2}{a}\left(X_a-\frac{4-g_N}{3}\right)^2+o_*(1),
$$
which proves (4) and (3) as a sufficient condition. $\square$

The loss between the proved upper bound 16 on a putative exceptional sequence and the threshold $16/3$ remains substantial. Criterion (3) is insensitive to the divergent part of the unweighted statistic in Theorem 45.
