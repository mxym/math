# Many large real-shift errors in every moving interval, or a prime-semiprime excess

Use $F_N(j),A_N(j)$ of [Theorem 37](MovingRealShifts.md) with the **full** Euler product, and $g_N,C_N$ of [Theorem 53](CubicEndpoint.md). In particular
$$
 F_N(j)=\frac1M\sum_{\substack{n+r=N\\(n,N)=1}}W(n/N)
                      \prod_{\ell\mid nr}(1-\ell^{-j/L}),\qquad
 A_N(j)=\frac{L^2\phi(N)}{NS}
                      \prod_{\ell\nmid N}(1-2\ell^{-1-j/L}).
$$
The indices $\ell$ are prime. This note permits exceptional indices among the real shifts. Both endpoints of the interval are constant multiples of a completely free moving parameter.

**Theorem 55.** There exist constants $B>1$, $c,\delta>0$ such that for all sufficiently large even $N$ with
$$
                         C_N+.941g_N\le1.63                          \tag{1}
$$
and for **every** sufficiently large integer $K$, at least $\delta K$ integers $K\le j\le BK$ satisfy
$$
          |F_N(j)-A_N(j)|> e^{cK}j^2 e^{-1.95j}.                    \tag{2}
$$
The two lower thresholds on $N$ and $K$ can be taken independently. In particular if $g_N\to0$ and the shifted errors are at most $j^2 e^{-1.95j}$ off $o(K)$ indices in one such moving interval at each $N$, then $\liminf C_N\ge1.63$. The same conclusion holds if the estimates are known on a window $[K,K H(K)]$ with $H(K)\to\infty$ and $o(K)$ exceptions over the whole window.

The rate in [Theorem 54](DampedEndpoint.md) is defined after taking a subsequence and then a limsup of roots. A limsup alone need not yield any density of large indices or a comparison uniform in moving $K$. We prove the stronger statement by an approximation which removes **any prescribed small fraction of the exponents**.

## 1. A smooth test separated from the endpoint

Let $G_N$ be the pushforward of $T_N-H_N^0$ by $s=2-t$, using [Theorem 37, section 1](MovingRealShifts.md#1-a-bounded-functional-with-the-right-moments). It has uniformly bounded norm against $C^6[0,2]$ and
$$
      G_N(e^{js})=e^{2j}(F_N(j)-A_N(j))+O_{w,A}(L^{-A})
                                      \quad(j\ge1).                  \tag{3}
$$
The uniform error uses monotonicity of $e^{j(2-t)}$ on the omitted tail $t\ge2$. Along any convergent subsequence as in Theorem 30, $G_N$ tends on fixed smooth tests to the reflected discrepancy $G$ of Theorem 53, since $H_N^0\to\delta_0''$ by the Euler multiplier calculation there and the tail estimate.

Fix a smooth probability density for $A$ supported inside $(.059,.060)$ and set
$$
             \psi(s)=\mathbb E[(s-A)_+^3/6].
$$
It vanishes for $s\le .059$. Without any rate hypothesis, (9) of Theorem 54 with $H=.06$ gives
$$
               |G(\mathbb E[(A-s)_+^3/6])|\le5.11\cdot .06 .
$$
That integral estimate only used the upper support of $A$, before the replacement by a polynomial on the support of $G$. Since $(s-A)_+^3=(s-A)^3+(A-s)_+^3$, equation (2) of Theorem 53 gives
$$
        G(\psi)\le C+g-2+\mathbb E[A](1-g)+.3066
                         \le C+.941g-1.6334 .                       \tag{4}
$$
Here $g\ge0$. Thus for all sufficiently large even $N$ satisfying (1), $G_N(\psi)\le-.003$. Otherwise compactness from Theorem 30 would give a convergent subsequence contradicting (4).

## 2. Approximation with prescribed missing exponents

We prove the following elementary lemma. Let $1<r<a<E$, and let $f$ be smooth on $[1,E]$, zero up to $a$. For a fixed nonnegative integer $d$ there exist $B>1$, $\delta,c_0>0$ such that for every sufficiently large $K$ and every set $\mathcal J$ of at most $\delta K$ integers in $[K,BK]$ there is a real polynomial
$$
              P(x)=\sum_{\substack{K\le j\le BK\\j\notin\mathcal J}}
                                  p_j x^j
$$
satisfying
$$
        \|P-f\|_{C^d[1,E]}=o(1),\qquad
                       \sum |p_j| r^j\le e^{-c_0K}.                  \tag{5}
$$
The error is uniform over $\mathcal J$. Only real $f$ is needed.

### 2.1. A polynomial starting in degree $K$

Fix $r<b<a$. We construct $W$ of degree $O(K)$ with no powers below $K$ such that
$$
   \sum |W_j|r^j\le e^{-2K},\qquad
   \sup_{[1,E]} |W|\le2,\qquad \sup_{[b,E]}|1-W|\le e^{-2K}.          \tag{6}
$$
Write $y=x/r$ and $t=y+y^{-1}$. On $1\le y\le E/r$ the variable $t$ runs over $[2,T]$ with $T=E/r+r/E$. At $x=b$ it equals $t_b>2$. There is a real polynomial $q$ on $[-2,T]$ of degree $O_{b,r,E}(K)$, bounded between 0 and 1, within $e^{-C K}$ of 0 on $[-2,2]$ and within $e^{-C K}$ of 1 on $[t_b,T]$. Here $C$ is an arbitrarily large fixed constant. For example take the probability of at least a fixed fraction of successes in a binomial experiment whose success parameter is $(t+2)/(T+2)$, choosing the threshold strictly between the two parameter ranges. The exponential errors follow from the binomial large-deviation bound, or Markov's inequality on the exponential of the number of successes.

In the Laurent expansion of $q(y+y^{-1})$ each coefficient has modulus at most $e^{-CK}$ by integration on $|y|=1$. Retain only the powers $y^j$ with $j\ge K$, defining $W(x)$. On $[r,E]$ the discarded terms cost $O(K e^{-CK}(E/r)^K)$, and on $[1,r]$ the retained terms themselves are negligible. This proves (6) by choosing $C$ sufficiently large.

### 2.2. Inverting the factors for the missing exponents

Let $P_0$ be the Bernstein polynomial of $f$ of degree $n=\lfloor\epsilon K\rfloor$ on $[1,E]$ for a sufficiently small **fixed** $\epsilon>0$. It converges to $f$ in $C^d$: the $j$th derivative is the degree $n-j$ Bernstein average of the scaled $j$th differences with factorial multiplier $n(n-1)\cdots(n-j+1)$ and interval scale $(E-1)^{-j}$. The scaled differences converge uniformly to the corresponding derivative by its repeated integral formula, and binomial concentration then gives uniform convergence. Also for each fixed $b'<a$,
$$
       \sup_{[1,b']}|P_0|\ll_f e^{-c_{b'} n},\qquad
       \sum |(P_0)_i|E^i\le C_f C_E^n.                              \tag{7}
$$
The first estimate uses the same binomial tail, and the second follows by expanding the two affine factors of the Bernstein basis and using the triangle inequality.

Put $\mathcal D=x\,d/dx$ and
$$
       \mathcal L=\prod_{j\in\mathcal J}(1-\mathcal D/j),\qquad
       Q(x)=\mathbb E[P_0(xe^Z)],\qquad Z=\sum_{j\in\mathcal J}Z_j ,
$$
where the $Z_j$ are independent exponential variables of rates $j$. For an empty set take $Z=0$. Since $n<K/2$,
$$
 \mathbb E[e^{iZ}]=\prod_{j\in\mathcal J}(1-i/j)^{-1}\quad(0\le i\le n)
$$
with $i$ an integer power index. Hence $\mathcal L Q=P_0$. Also $\mathbb E[e^{KZ/2}]\le2^{|\mathcal J|}$, so $\sum |Q_i|E^i\le C_f C_E^n 2^{|\mathcal J|}$.

Choose $b<b'<a$ and $\sigma>0$ such that $b e^\sigma<b'$. On $[1,b]$ the part with $Z\le\sigma$ in $Q$ is exponentially small by (7). The rest is at most
$$
           C_f C_E^n 2^{|\mathcal J|} e^{-(K/2-n)\sigma}
$$
in modulus. Choose $\epsilon$ small enough in terms of $\sigma,C_E$, then $\delta$ small. In particular the weighted coefficient bound just obtained for $Q$ is $\le e^{K/2}$ for large $K$. From the two parts of (6) it follows that
$$
                 \|(W-1)Q\|_{\infty,[1,E]}\le e^{-\gamma K}          \tag{8}
$$
for a fixed $\gamma>0$ that remains valid as $\delta$ is decreased.

### 2.3. Applying the differential operator

Take $B$ sufficiently large for $\deg(WQ)\le BK$, independently of $\delta$ and the missing set. Define $P=\mathcal L(WQ)$. It has only the permitted exponents. Each coefficient multiplier of $\mathcal L$ up to degree $BK$ has modulus at most $(1+B)^{|\mathcal J|}$. By (6), the coefficient bound for $Q$ and a further decrease of $\delta$, the second estimate in (5) follows.

We detail why the differential operator preserves the exponential approximation in (8). If $V$ is any polynomial of degree $\le BK$ and $0<\zeta<1/2$, then
$$
 \sup_{\substack{x\in[1,E]\\|z|\le\zeta}} |V(xe^z)|
       \le (2BK+1)\exp(C_{B,E}K\sqrt\zeta)\,\|V\|_{\infty,[1,E]} .
$$
Indeed map $[1,E]$ affinely to $[-1,1]$. The new argument $w$ is within $O_E(\zeta)$ of that interval. If $w=(u+u^{-1})/2$ with $|u|\ge1$, then $|u|\le1+O_E(\sqrt\zeta)$ by the quadratic formula, comparing its square root with either sign of the square root at a nearest real point. The Laurent coefficients of the transformed polynomial are bounded by its interval supremum, which proves the estimate. Cauchy's formula at $z=0$ bounds $\mathcal D^m V$ by this right side times $m!\zeta^{-m}$.

Set $\zeta=\delta^{2/3}$. Each term with $m$ derivatives in the expansion of $\mathcal L$ has a denominator at least $K^m$ and $m!\le(\delta K)^m$ for $1\le m\le|\mathcal J|$. The total loss including all subsets is at most
$$
       (2BK+1)\exp(C_{B,E}K\delta^{1/3})(1+\delta^{1/3})^{\delta K}.
$$
It is less than $e^{\gamma K/2}$ for sufficiently small $\delta$ and large $K$. Apply this to $V=(W-1)Q$. Since $P-P_0=\mathcal L V$, we obtain an exponentially small uniform error. The same holds through $d$ fixed derivatives by Markov's polynomial inequality on the fixed interval. This finishes (5).

## 3. Returning to actual integer shifts

Apply the lemma to $E=e^2$, $r=e^{.05}$, $a=e^{.059}$, $f(x)=\psi(\log x)$, $d=6$. Suppose there were at most $\delta K$ indices satisfying (2). Use those indices as $\mathcal J$. The coefficient estimate, (3) and the surviving bounds on the other indices give
$$
 \left|G_N(P(e^s))\right|
       \le e^{-c_0K}\left((BK)^2 e^{cK}+O_w(1)\right).
$$
With $c=c_0/2$ this tends uniformly to zero. The norm bound for $G_N$ and (5), by the chain rule on a compact interval, give $G_N(\psi)=o_{K\to\infty}(1)$ uniformly in $N$. This contradicts (4) and its finite consequence for sufficiently large $N,K$. $\square$

All constants in the polynomial argument are qualitative, and $B$ can be large. The conclusion forces many deviations if the two actual counts are small. No estimate that prevents these deviations has been used.
