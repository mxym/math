# What saturation of the parity condition would force for actual prime pairs with a multiplier

Use $M_w=U_N\int w^2$, $I,L,S$ as in [Theorem 29](ThreeRealShifts.md). For each fixed $\tau>0$ write $E_\tau(N)$ for the sum of $w(n/N)^2$ over central unit pairs such that
$$
     n,r\ \text{squarefree},\quad P^-(nr)>N^\tau,\quad
                             \omega(n)\equiv\omega(r)\pmod 2 .
$$
The [second alternative of Theorem 30](ShiftRigidity.md) is equivalent to $E_\tau(N)=o(M_w)$ for every fixed $\tau>0$ on the given sequence.

Fix $0<\alpha<\beta<1/19$ and take the **whole** set
$$
 \mathcal A=\{a:1\le a\le N^\beta,\ (a,N)=1,\ \mu^2(a)=1,\
                                   P^-(a)>N^\alpha\}
$$
with $P^-(1)=\infty$. Define the genuine weighted counts
$$
    C_a=\sum_{\substack{a q+r=N,\ (aq,N)=1\\ q,r\ {\rm prime}}}
                  w(aq/N)^2\frac{\log q\log r}{L^2}.
$$
Here $q$ is automatically much larger than every factor of $a$. In particular each eligible prime pair is counted with a uniquely determined multiplier once $aq$ is given.

**Theorem 33 (unconditional inequality).** For every fixed $0<\tau<\alpha$,
$$
   \sum_{a\in\mathcal A}
       \left| C_a-\frac{1-(-1)^{\omega(a)}}a M_w\right|
         \ll_{\alpha,\beta,w} \sqrt{M_w E_\tau(N)}+\tau M_w+o_{\alpha,\beta,w}(M_w).
                                                                    \tag{1}
$$
The implicit multiplier of $\tau$ is independent of $\tau$. In particular, in the second alternative the sum on the left is $o(M_w)$. For a single marked prime in a fixed power interval this says
$$
           \sum_{N^\alpha<p\le N^\beta,\ p\nmid N}
                        |C_p-2M_w/p|=o(M_w).                         \tag{2}
$$
In contrast, any even number of marked primes in the stated range of products gives total mass $o(M_w)$. The sums of absolute errors allow arbitrary subsets of the multipliers, without an asymptotic for each separate summand.

For example, (2) predicts total weighted mass $(2\log(\beta/\alpha)+o(1))M_w$ by Mertens. An independent upper bound with a strict deficit relative to this value, even on one fixed subinterval with positive harmonic mass, would **exclude that alternative**. It would not exclude the slower-decay alternative in Theorem 30. Results about multipliers of polylogarithmic or other subpower size such as the [polylogarithmic multiplier estimate](../polylog_prime_multiplier/Proof.md) do not meet the fixed power lower cutoff used here.

## 1. A comparison with a marked divisor

Choose $0<\delta<1/38-\beta/2$. Let $\omega_0$ be a smooth nonincreasing function on the line, one up to $1-\delta$, zero from $1+\delta$ on, with $\omega_0(t)+\omega_0(2-t)=1$. It can be obtained from the distribution function of a centered symmetric smooth density as in [Theorem 20](BothComposite.md#1-producing-the-kernels), using the convolution of centered uniforms there. Use
$$
                       \varphi(t)=(1-t)^2\omega_0(t).
$$
It has the derivative bounds of that theorem on every fixed compact interval. In particular
$$
 \varphi(t)+\varphi(2-t)=(1-t)^2,\qquad
                   \varphi''(s/2)=2 \quad(0\le s\le\beta).
$$
For $a\mid n$ put $m=n/a$, $s=T_a=\log a/L$ and
$$
     K_a(n,r)=\sum_{d\mid m,\ e\mid r}
                   \mu(d)\mu(e)\varphi(T_d+T_e+s/2).
$$
For any real coefficients $|\lambda_a|\le1$, possibly depending on $N$, we claim
$$
 \sum_{a\in\mathcal A}\lambda_a
   \sum_{\substack{\text{central unit pairs}\\a\mid n}} w(n/N)^2 K_a(n,r)
              =2 M_w \sum_{a\in\mathcal A}\frac{\lambda_a}{a}
                      +o_{\alpha,\beta,w}(M_w) .                     \tag{3}
$$
The error is uniform in the coefficients. In particular the assertion includes the absolute error sum for the signed $K_a$ by choosing signs.

The two progression labels are now $u=ad$ and $v=e$, with
$$
                T_u+T_v\le1+\delta+\beta/2<39/38 .
$$
They must be coprime to each other and to $N$. The coefficient on $u$ before smooth weights is
$$
           \sum_{\substack{a\mid u\\a\in\mathcal A}}
                   \lambda_a\mu(u/a).
$$
The number of terms is bounded in terms of $\alpha$ alone, since a number of size $\le N^2$ has at most $2/\alpha$ distinct prime factors above $N^\alpha$. No coprimality of $a$ with $d$ needs to be imposed.

Here are the changes to [Theorem 32](BeyondProduct.md) needed to justify the uniform progression estimate. In its notation one label is marked, the other retains the ordinary Möbius weight. The possible $T_a$ in $\varphi(T_u+T_v-T_a/2)$ is a third smooth parameter. On the relevant compact range it may be separated by Fourier inversion at finite absolute cost. In particular $a$ carries only bounded coefficients also after this separation. The product cutoff is enforced by keeping only dyadic boxes that can meet the support. The absolute discarded $g$ estimate, the small-product rounding bound, and the nearly equal case (6) are unchanged up to constants. For the other cases use the following details.

* When the **long label is unmarked**, its uniform PNT, the small-modulus proof, and the Type I and II estimates there all go through, since the short label is treated with absolute values.
* When the **long label is marked**, write it as $a d$ with $d\asymp D/a\ge N^{.499-\beta}$ up to fixed factors. The model uses the same PNT on $d$, uniformly in $a$, and the cost of summing $1/a$ is bounded since $\prod_{N^\alpha<p\le N^\beta}(1+1/p)\ll_{\alpha,\beta}1$. In the small-modulus case the short label $q_0$ is $<2N^{.1}$ and $D\ge N^{.89}$. At fixed $a$ with $(a,q_0)=1$ and fixed cofactor $k$, the reduced class is $d\equiv Z\overline{ka}\bmod q_0$. Apply (3) of Theorem 32 at length $D/a$, still $\gg N^{.83}$, then sum over the $O(Z/D)$ choices of $k$ and over $a$ with the reciprocal weight. All variations of the smooth interval factors are bounded.
* In section 5 there apply the same convolution identity to $\mu(d)$ at $U=N^{.06}$. In Type I the product of the two short variables times $a$ is now $\le N^{.12+\beta}$. The bound divided by $D$ becomes
$$
       \ll N^{o(1)}
       \left(H^2/Q+N^{.12+\beta} Q^{1/2} H^{3/2}/D\right).
$$
  This follows by summing the period terms with weight $1/a$, and counting at most $N^\beta$ choices in the incomplete terms. The second exponent is at most $.12+1/19+.25+3(.027)/2-.499<-.035$. In Type II place $a$ into the second coefficient, keeping the first variable $k>U$ and grouping $a l$ with $l>U$. The grouped coefficients are divisor bounded, the two lengths are still at least a constant times $U$, and the product length is still comparable to $D$. The collision estimate (7) in Theorem 32 applies unchanged.

This proves the comparison to the CRT model at any fixed log precision. To evaluate that model at each $a$, pull out $1/a$ and apply the calculation (7)–(8) of [Theorem 30](ShiftRigidity.md#2-the-limiting-distribution-and-the-empty-interval) to the translated test $\varphi(t+s/2)$, with a common smooth cutoff at negative $t$ if needed. The local factors for $p\mid a$ change from $1-2p^{-1-z}$ to $1-p^{-1-z}$ before zeta extraction since then $p\nmid e$ but $p$ may divide $d$. On $\Re z=1/L$ their joint ratio is $1+O_\alpha(N^{-\alpha})$. Dominated convergence is uniform for the compact family of translates since their Fourier transforms have uniform rapid decay. The main coefficient is $\varphi''(s/2)=2$. This proves (3).

## 2. Absolute errors when a marked prime is removed

For all marked scores together one has the following bounds, also for a bounded family of kernels in place of $\varphi$ with the same derivative bounds on $[-1,3]$:
$$
 \sum_{\substack{\text{central unit pairs}\\ a\mid n,\ a\in\mathcal A}}
       |K_a(n,r)|{\bf1}_{P^-(nr)\le N^\tau}
                        \ll_{\alpha,\beta} \tau U_N,\qquad
 \sum_{\substack{\text{central unit pairs}\\ a\mid n,\ a\in\mathcal A\\
                              \mu^2(nr)=0}} |K_a(n,r)|
                        \ll_{\alpha,\beta} U_N/L.                    \tag{4}
$$
An unrestricted sum is $O_{\alpha,\beta}(U_N)$. To check this use the proof in sections 3–5 of Theorem 20 on the **original** $n,r$, without imposing the mark on the progression count. Choose the constant $A_0$ in its sieve parameter sufficiently large in terms of $\alpha$ so every small prime selected there is below $N^\alpha$. Such primes are not removed by any $a$. The $s$ and $t$ small-prime differences now act on the **same** function. Their joint derivative bound of order $s+t$ is
$$
 \le C^{s+t+1}s!t!\log^{2s}(2s+2)\log^{2t}(2t+2)
$$
with a larger constant. Indeed $(s+t)!\le2^{s+t}s!t!$, and if $1\le s\le t$ the smaller logarithm costs at most $(1+t/s)^{2s}\le e^{2t}$ by concavity of $\log(2x+2)$. The larger logarithm costs at most $2^{2t}$. For a zero index omit its factor. All remaining prime choices cost at most $2^{\omega(n)+\omega(r)}$ as before, and the number of allowed marks at fixed $n$ is bounded by $2^{1/\alpha}$. Thus the finite-difference envelope applies uniformly before summing the progressions, giving (4) by the same rank and square computations. Coefficients depending on the whole pair are allowed in these absolute estimates if their sup and derivative bounds in the test variable are uniform.

In fact the unrestricted sum of $|K_a|^2$ is $O_{\alpha,\beta}(U_N)$ too. Use $|K_a|\ll 2^{2R}$ at maximum rank $R$ for one factor, and absorb it into the superexponential rank estimate for the other. Thus the weighted absolute sum on same-parity rows with squarefree product and all factors above $N^\tau$ is $O_{\alpha,\beta,w}(\sqrt{M_w E_\tau(N)})$ by Cauchy, allowing the bounded number of marks per pair.

## 3. The complementary divisors

First sum (3) only over odd $\omega(a)$. On a squarefree pair of opposite parities, $mr=nr/a$ has even rank. Complementing the divisors on both remaining variables therefore preserves their joint Möbius sign. If $x=T_d+T_e+s/2$, the complementary argument is $2-x+\Delta$, where $\Delta=T_n+T_r-2=O(1/L)$. In the resulting divisor sum the replacement of $\varphi(2-x+\Delta)$ by $\varphi(2-x)$ costs $O_{\alpha,\beta,w}(M_w/L)$ in total absolute value by the unrestricted bound of section 2 applied to the integral of the first derivative along that segment. Derivatives of this new kernel satisfy the same type of bound.

Hence on these rows the symmetrized score equals, up to the stated summed error,
$$
 \tfrac12\sum_{d\mid m,\ e\mid r}\mu(d)\mu(e)
                   (1-T_d-T_e-s/2)^2=\Lambda(m)\Lambda(r)/L^2 .
$$
Indeed $m,r>1$ and only the mixed term contributes. The right side on squarefree rows detects exactly the two genuine primes, with the weights in $C_a$. Every such prime row for an odd mark has opposite original parities and is squarefree since $q,r>N^\beta$, $(n,r)=1$ and $a$ is squarefree. The discarded rows are bounded by (4) and the Cauchy estimate after it. Use $\lambda_a$ equal to the sign of $C_a-2M_w/a$ on odd marks and zero otherwise.

Finally for even marks each actual prime row is a same-parity row with all prime factors above $N^\tau$ on squarefree support. Its log weights are at most one. The total is therefore at most $E_\tau(N)$, and is also $O_{\alpha,\beta,w}(M_w)$ by the same moment method: the product of the two prime indicators with their log weights is bounded above by the score with kernel $(1-x)^2/2$, by the exact mixed-term identity. Equivalently apply the uniform squared bound for this polynomial and Cauchy immediately. These arguments prove (1), then (2) follows by taking $N$ to infinity before $\tau$ tends to zero.
