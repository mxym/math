# Sharp large-prime Erdős weights, uniformly in the factor count

Research note with a written proof. This version has not received independent whole-proof review or external peer review.

For a nonempty set $T$ of primes put
$$
 W=F_1(T)=\sum_{p\in T}\frac1{p\log p},\qquad
 F_k(T)=\sum_{\substack{\Omega(n)=k\\p\mid n\ \Rightarrow\ p\in T}}\frac1{n\log n},
$$
where $\Omega$ counts with multiplicity. Write $F_k^{\rm sf}(T)$ for the squarefree version. Define
$$
 E_1(t)=\int_t^\infty e^{-v}\frac{dv}{v},\qquad
 c_k=\frac1{k!}\int_0^\infty E_1(t)^k\,dt.
$$

**Theorem 1.** For every fixed $A>0$, uniformly over **all** integers $k\ge1$ and all nonempty $T\subseteq\{p:p\ge Y\}$ as $Y\to\infty$,
$$
 F_k^{\rm sf}(T)\le F_k(T)\le W\left(c_k+O_A((\log Y)^{-A})\right).
 \tag{1}
$$
For $T=\{p:p\ge Y\}$, both ratios equal $c_k+O_A((\log Y)^{-A})$, also uniformly in $k$. Thus the constant is sharp for each $k$, with no density assumption on the prime subset in the upper bound. The constants are strictly decreasing, with
$$
 c_1=1,\qquad c_2=\log 2,\qquad
 c_k=e^{-\gamma}+e^{-2\gamma}2^{-k}+O(3^{-k})\quad(k\to\infty).
 \tag{2}
$$
Here $\gamma$ is Euler's constant. This is not an exact arithmetic monotonicity theorem for $F_{k+1}(T)/F_k(T)$ at fixed $T$.

**Theorem 2 (sharp semiprime stability).** Set
$$
 \delta=\frac1W\sum_{\substack{p\in T\\1/\log p>W}}\frac1{p\log p},
 \qquad
 B(\delta)=5\log 2-(2-\delta)\log(2-\delta)-(2+\delta)\log(2+\delta).
$$
Uniformly in the same arbitrary prime subsets,
$$
 \frac{F_2(T)}{W}\le B(\delta)+O_A((\log Y)^{-A}).                \tag{3}
$$
For each prescribed $d\in[0,1]$ there are prime sets with least prime tending to infinity, $\delta\to d$, and both semiprime ratios tending to $B(d)$. The scale $W$ in the definition of $\delta$ is the reciprocal-logarithm coordinate of the optimal full tail, up to the prime-measure error below. The exact bound $B(0)-B(d)\ge d^2/2$ has equality to leading order as $d\downarrow0$, giving a sharp quadratic loss in this weighted mass imbalance.

## 1. A prime measure and quantile comparison

Place an atom of mass $w_p=1/(p\log p)$ at $x_p=1/\log p$ for each prime $p$, and let $\mu_T$ be the restriction to the indicated subset. For all primes the cumulative function satisfies, for any fixed $A>0$,
$$
 M(x):=\mu_{\mathcal P}((0,x])=x+O_A(x^{A+1})\quad(x\downarrow0). \tag{4}
$$
Indeed the prime number theorem with error $O_N(v/(\log v)^N)$ for every fixed $N$ permits Stieltjes partial summation of $\sum_{p\ge e^{1/x}}1/(p\log p)$. The continuous main term is $\int_{e^{1/x}}^\infty dv/(v(\log v)^2)=x$, and the remainder is $O_N(x^N)$: the boundary term is $O_N(x^{N+1})$ and the integrated derivative is $O_N(\int_{e^{1/x}}^\infty dv/(v(\log v)^{N+1}))$. A possible endpoint prime makes an exponentially small difference. Choose an integer $N>A+1$.

For $k\ge1$ put
$$
 K_k(x_1,\ldots,x_k)=
 \left(\sum_{i=1}^k\prod_{j\ne i}x_j\right)^{-1}.
$$
It is nonincreasing in every positive coordinate and homogeneous of degree $1-k$. In particular $K_1=1$. The symmetrized ordered sum is exactly
$$
 S_k(T)=\frac1{k!}\sum_{p_1,\ldots,p_k\in T}\frac1{p_1\cdots p_k\log(p_1\cdots p_k)}
       =\frac1{k!}\int K_k\,d\mu_T^{\otimes k}.                  \tag{5}
$$
The identity uses $\log p_i=1/x_{p_i}$. If $Q_T(u)$ is the generalized quantile on $0<u<W$, the last product integral can be taken over the cube $[0,W]^k$ evaluated at the quantiles. This formulation includes arbitrary discrete or infinite prime subsets; atoms are not approximated by an assumption on any local prime proportion in $T$.

For $x$ sufficiently small define $M_\pm(x)=x\pm C_Ax^{A+1}$, taking $C_A$ from (4), so that both are increasing with nonnegative densities. Put $x_0=1/\log Y$; our measures are supported on $(0,x_0]$, and $W\le2x_0$ for large $Y$. Since the cumulative function of $\mu_T$ is at most $M_+$ on this interval, $Q_T(u)\ge M_+^{-1}(u)$. For the full prime tail the reverse comparison with $M_-$ holds: $Q_T(u)\le M_-^{-1}(u)$. If the latter inverse extends above $x_0$, the inequality is automatic there from support; the comparison densities can be kept positive out to $2W$ for large $Y$. By monotonicity of $K_k$, these comparisons bound (5) by the continuous laws of densities $1\pm C_A(A+1)x^A$ on $(0,b_\pm]$, where $b_\pm=M_\pm^{-1}(W)=W(1+O_A(W^A))$. The upper comparison holds for every $T$ and the lower comparison is used only for the full tail.

## 2. Uniformity as the number of factors grows

For any nonnegative comparison density $\rho$ supported on $(0,b]$ use the nonnegative Laplace representation and Tonelli:
$$
 \frac1{k!}\int K_k \prod_{i=1}^k\rho(x_i)\,dx_i
 =\frac1{k!}\int_0^\infty
     \left(\int_0^b e^{-s/x}\rho(x)\frac{dx}{x}\right)^k ds.      \tag{6}
$$
For the unperturbed density $1$, the inner integral is $E_1(s/b)$, so this mass is $bc_k$. For either comparison density put $t=s/b$. The error in the inner integral is bounded in absolute value by
$$
 C_A(A+1)e^{-t}\int_0^b x^{A-1}dx=O_A(b^A e^{-t}).              \tag{7}
$$
The integrable **additive** error, rather than a constant multiplicative distortion raised to the power $k$, is useful here.

We will show $c_j\le1$ for all $j\ge1$ below. Let $\epsilon\ll_A b^A$ be the bound in (7) before $e^{-t}$. In the upper comparison the binomial terms with $1\le j<k$ integrate after division by $k!$ to at most $\epsilon^j c_{k-j}/j!\le\epsilon^j/j!$. The last term $j=k$ integrates to $\epsilon^k/(k!k)$. Thus the perturbed normalized $k$-th moment differs upwards by at most $O(\epsilon)$ for every $k$. For the lower density, use $a^k-b_0^k\le k(a-b_0)a^{k-1}$ for $0\le b_0\le a$. For $k\ge2$ the integrated difference after division by $k!$ is at most $\epsilon c_{k-1}$, and for $k=1$ it is at most $\epsilon\int_0^\infty e^{-t}dt=\epsilon$. Combining with (6), after rescaling, gives $bc_k+O_A(b^{A+1})$ uniformly over all $k$ for either comparison. Hence
$$
 S_k(T)\le W(c_k+O_A(W^A)),\qquad
 S_k(\{p:p\ge Y\})=W(c_k+O_A(W^A)).                              \tag{8}
$$

Ordered tuples give the same count as unordered products on the squarefree terms after division by $k!$, and at most the unordered count on repeated terms. Thus $F_k^{\rm sf}\le S_k\le F_k$. For $k\ge3$, by removing any repeated prime twice and allowing overcount,
$$
 0\le F_k(T)-F_k^{\rm sf}(T)
 \le\left(\sum_{p\in T}\frac1{p^2}\right) F_{k-2}(T).
$$
Indeed $f(p^2m)\le p^{-2}f(m)$ for $f(m)=1/(m\log m)$ and $m\ge2$. For $k=2$ the same difference is the sum over squares, at most $W/(2Y)$. By (8), $S_k(T)\le2W$ for large $Y$ and all $k$, while $\sum_{p\ge Y}p^{-2}=O(1/Y)$. Induction on $k$ gives $F_k(T)\le3W$, starting with $k=1,2$, and therefore the repeated-term difference is $O(W/Y)$ uniformly. Since $W\le2/\log Y$, (1), including its simultaneous lower comparison for the full tail, follows.

## 3. The limiting constants

The layer-cake formula with the decreasing inverse $t=t(v)$ of $E_1$ rewrites the constants as
$$
 c_k=\frac1{(k-1)!}\int_0^\infty v^{k-1} t(v)\,dv
     =\mathbb E\big[e^{V_k}t(V_k)\big],
 \qquad V_k\sim\operatorname{Gamma}(k,1).
$$
The inverse satisfies $t'(v)=-t(v)e^{t(v)}$, hence
$$
 \frac{d}{dv}\big(e^v t(v)\big)
       = e^v t(v)(1-e^{t(v)})<0 .
$$
Couple $V_{k+1}$ to $V_k$ by adding an independent mean-one exponential variable. This proves strict decrease and $c_k\le c_1=1$, where $c_1$ follows directly by Tonelli from the definition. For $k=2$, (6) with $b=1$ gives $c_2=\frac12\int_{[0,1]^2}(x+y)^{-1}\,dx\,dy=\log 2$.

The classical [exponential-integral expansion](https://dlmf.nist.gov/6.6.E2) gives
$$
 E_1(t)=-\gamma-\log t+t-t^2/4+O(t^3).
$$
Thus for large $v$, with $u=e^{-\gamma-v}$, the inverse has $t(v)=u+u^2+O(u^3)$, and
$$
 e^v t(v)=e^{-\gamma}+e^{-2\gamma}e^{-v}+O(e^{-2v}).
$$
The part of the gamma integral on $v\ge1$ therefore has error $O(3^{-k})$ after taking expectations. On $0<v\le1$, use $e^vt(v)\ll1+|\log v|$ (if $t(v)\ge1$, then $v=E_1(t(v))\le e^{-t(v)}$). This range has contribution $O((1/k+1/k^2)/(k-1)!)$, smaller than $3^{-k}$. As $\mathbb E e^{-V_k}=2^{-k}$, this proves (2).

## 4. Stability of the semiprime coefficient

Define $\varepsilon_Y=O_A((\log Y)^{-A})$ to be a positive uniform relative error from (4) on $0<x\le2x_0$. Let $0<r<1$ and put $x=Q_T(Wr)$. Below the quantile threshold $r\le1-\delta$, the earlier cumulative bound gives $x/W\ge r/(1+\varepsilon_Y)$. For $r>1-\delta$, we have $x>W$. The selected mass in $(W,x]$ is at least $W(r-1+\delta)$. It is at most the mass of all primes in that interval, so by (4)
$$
 W(r-1+\delta)\le M(x)-M(W)\le x-W+\varepsilon_Y(x+W).
$$
When the upper quantile range is nonempty we have $W<x_0$; thus both arguments are in the calibrated range. It follows that $x/W\ge (1-O(\varepsilon_Y))(r+\delta)$ on the upper range, using $r+\delta>1$. In other words, uniformly over both ranges,
$$
 \frac{Q_T(Wr)}W\ge(1-O(\varepsilon_Y)) q_\delta(r),\qquad
 q_\delta(r)=
 \begin{cases}r,&r\le1-\delta,\\ r+\delta,&r>1-\delta.\end{cases}
$$
Apply the decreasing kernel $K_2(x,y)=1/(x+y)$ in (5), and absorb repeated-prime terms using the square bound from Section 2. This bounds $F_2(T)/W$ by $O(\varepsilon_Y+Y^{-1})$ plus the half integral of $1/(x+y)$ on $J_\delta^2$, where $J_\delta=[0,1-\delta]\cup[1,1+\delta]$. For $a,b\ge0$ its primitive over $[0,a]\times[0,b]$ is
$$
 J(a,b)=(a+b)\log(a+b)-a\log a-b\log b,
$$
with the usual $0\log0=0$. Splitting $J_\delta^2$ into its rectangles gives the expression $B(\delta)$ in the theorem. Since $B'(0)=0$ and $-B''(d)=1/(2-d)+1/(2+d)\ge1$, the stated quadratic loss follows, and its coefficient at zero is exactly $1/2$.

To attain this stability curve, for each $w\downarrow0$ take **all** primes whose inverse logarithms are in the bands $(0,(1-d)w]\cup(w,(1+d)w]$. Equation (4) applied at the band endpoints gives their weight $W=w(1+o(1))$ and $\delta=d+o(1)$ (moving the cut from $w$ to $W$ changes the mass by $o(w)$). These statements include $d=0$ and $d=1$. The normalized cumulative measures converge to Lebesgue measure on $J_d$, as follows by applying (4) to each fixed scaled endpoint. Equivalently their normalized quantiles converge to $q_d$ at almost every rank. Since the quantiles are always bounded below by $r/(1+o(1))$, dominated convergence in the two-variable integral uses a constant times $1/(r_1+r_2)$ as an integrable majorant. The ordered and unordered ratios both tend to $B(d)$, completing the proof.

## Prior work and checks

- [Banks–Martin, *Optimal primitive sets with restricted primes*](https://arxiv.org/abs/1301.0948), *Integers* **13** (2013), A69, Theorem 6, compare layers and primitive subsets for restricted prime sets under a Dirichlet mass condition. [Lichtman, *A proof of the Erdős primitive set conjecture*](https://arxiv.org/abs/2202.02384) and [Alexeev, Barreto, Li, Lichtman, Price, Shah, Tang and Tao, *Primitive sets and von Mangoldt chains*](https://arxiv.org/abs/2605.00301) give complementary primitive-set inequalities. This note does not extend their full primitive-set theorems, since it treats a single fixed-order layer at a time even when the estimate is uniform in that order.
- [Gorodetsky–Lichtman–Wong, *On Erdős sums of almost primes*](https://doi.org/10.5802/crmath.650), *C. R. Math.* **362** (2024), Theorem 1.3, analyze the full sifted tail as $k$ grows for a fixed prime cutoff $y$, with an error constant depending on $y$. Their explicit leading terms are consistent with the constant and first exponential correction in (2): after multiplying their coefficient $a_y$ by $\log y$ it tends to $e^{-2\gamma}$ by Mertens's theorem and partial summation. The assertion here is simultaneous large-cutoff control of every $k$, sharp even when arbitrary prime subsets are allowed in the upper bound, and the stability curve at $k=2$.
- [Padhi, *Monotonicity of Erdős sums*](https://arxiv.org/abs/2611.11418), Theorems 1.1–1.2 and Proposition 7.2, treats arithmetic monotonicity for unrestricted and odd layers and eventual behavior for a prime set with thin complement. No arithmetic monotonicity follows directly here from decrease of the limiting constants, since the uniform cutoff error can exceed the difference of two successive $c_k$.
- Finite numerical checks compared the ordered, unordered and squarefree quantities on 160 finite choices of prime set and degree and compared the rectangle integral with the displayed stability expression at 17 rational imbalance values. These checks are separate from the proofs and are not uniform error estimates.
