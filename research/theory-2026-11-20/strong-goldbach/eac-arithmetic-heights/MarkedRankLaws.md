# Prime, two-factor and three-factor complements with the same set of multipliers

Retain $\mathcal A,\gamma,\delta,\eta,M_w,E_\tau$ of [Theorem 41](AllPrimeMultipliers.md), including $a\le N^{1-\delta}$, and set
$$
        \mathcal R_\tau=M_w^{24/25}E_\tau^{1/25}
                   +(\tau^{.04}+L^{-.002})M_w,\qquad 0<\tau<\eta .
$$
In every sum at fixed $a$, take $n=aq\in I$ with $q$ prime, $r=N-n$, $(n,N)=1$ and both $n,r$ squarefree. Write $W_q=w(n/N)^2\log q/L$. For $j=1,2,3$ define the nonnegative quantities
$$
       P_j(a)=\sum_{\omega(r)=j} W_q
                                  \prod_{\ell\mid r}\frac{\log\ell}{\log r}.
$$
The product is over distinct primes. In particular $P_1(a)$ uses weight 1 on the prime complement.

**Theorem 43.** For each even target in the large range, the following unconditional bound holds:
$$
 \sum_{a\in\mathcal A}\left(
 \left|P_1(a)-(1-\mu(a))\frac{M_w}{a}\right|
 +\left|P_2(a)-\frac{1+\mu(a)}{2}\frac{M_w}{a}\right|
 +\left|P_3(a)-\frac{1-\mu(a)}{12}\frac{M_w}{a}\right|\right)
          \ll_{\gamma,\delta,w}\mathcal R_\tau.                       \tag{1}
$$
More generally for any fixed entire function $f$ write
$$
      J_r(f)=\sum_{d\mid r}\mu(d) f(\log d/\log r).
$$
Then
$$
   \sum_{a\in\mathcal A}
         \left|\sum_q W_q J_r(f)
                    -(-f'(0)+\mu(a)f'(1))\frac{M_w}{a}\right|
                       \ll_{\gamma,\delta,w,f}\mathcal R_\tau .       \tag{2}
$$
Thus on the parity-saturated sequence of [Theorem 31](ShiftRigidity.md) all three nonnegative counts obey simultaneous asymptotics in summed absolute error. For $f(t)=e^{-zt}$ the main coefficient in (2) is $z(1-\mu(a)e^{-z})$ for any fixed complex $z$.

In particular, if $0<u<v<1/2$ are fixed, choose $\gamma<u$ and $\delta<1-v$. Under saturation, summing $P_3(a)$ over genuine prime $a\in(N^u,N^v]$ gives
$$
                ( \tfrac16\log(v/u)+o(1))M_w.                        \tag{3}
$$
The represented integers have two and three prime factors respectively. The first prime factor on the two-factor side is specified in a power interval. More precisely (1) controls the sum of the errors in this prediction before summing over individual $a$. Nothing in (3) says that these are prime pairs.

## 1. Short tests with a linear endpoint

It suffices to work separately with each $s=\mu(a)\in\{-1,1\}$. Put
$$
       B_s(t)=f(t)+s f(1-t),\qquad
       b_s(t)=(B_s(t)-B_s(1/2)){\bf1}_{t<1/2}.
$$
We claim on all large even targets without any parity assumption that
$$
     \sum_{a:\mu(a)=s}\left|\sum_q W_q J_r(b_s)
                   +B_s'(0)\frac{M_w}{a}\right|
                             \ll_{\gamma,\delta,w,f} M_w L^{-.002}.  \tag{4}
$$
We also need the small-prime and rank bounds
$$
 \begin{split}
     \sum_{a,q} W_q\,1.03^{\omega(r)}|J_r(b_s)|&\ll M_w,\\
     \sum_{\substack{a,q\\P^-(r)\le N^\sigma}}
                 W_q\,1.03^{\omega(r)}|J_r(b_s)|&\ll \sigma^{.04}M_w.
 \end{split}                                                        \tag{5}
$$
Both bounds in (5) hold for $f$ in place of $b_s$ as well.

Here are details of the short-test extension. The identities and bounds in [Theorem 41, sections 2–3](AllPrimeMultipliers.md#2-a-signed-sum-evaluated-at-its-natural-normalization) hold for the ramps $(u-t)_+$ uniformly on $.4992\le u\le1/2$. In its fixed-center calculation take the logarithmic threshold
$$
                    T=\min(uL,L/2-\sqrt L)
$$
and multiply the normalized ramp by $u$. Its main coefficient $uL/T$ is $1+O(L^{-1/2})$. The moving threshold $u\log r$ remains in $[.499 L,.5L]$ and differs from $T$ by $O(\sqrt L)$. In the proof of the absolute estimate (7) there, the only split side is $r$, and the integral is in the logarithm of its divisor with $\log r$ fixed. The proof for the threshold $(\log r)/2$ is unchanged for $u\log r$: the same Lipschitz bound holds in each box and both remaining factors stay in $[N^{.49},N^{.51}]$. The same discarded ranks and small primes thus give the stated error.

For a smooth function $g$ supported below $.4999$ with the derivative bounds in [Theorem 20](BothComposite.md), the same assertion holds with main coefficient $-g'(0)$. In the progression calculation use first $g(\log d/L)$. The harmonic main term follows from the simple zeta zero as in [Theorem 38, section 1](OneSidedShifts.md#1-a-functional-for-the-reflected-divisor-sums) with $aNv$ removed. For clarity the expansion required when a square divisor $v^2$ is present is, for $D=aNv$ and $l\mid\operatorname{rad}(v)$, $v\le L^J$,
$$
   \sum_{(d,D)=1}\frac{\mu(d)}{\phi(d)}g(T_d+T_l)
       = -\frac{\mathfrak S(D)}L\,g'(0)
                    +O_{g,J}\left(\frac{\mathfrak S(D)(1+\log L)}{L^2}\right).
                                                                    \tag{6}
$$
Indeed at $z=(1-iy)/L$ the harmonic multiplier after pole extraction is $1/\zeta(1+z)$ times the Euler correction. The latter is $\mathfrak S(D)$ at zero, is $\ll\mathfrak S(D)$ in $\Re z\ge0$, and has derivative $O(\mathfrak S(D)(1+\log L))$ there by summing $\log p/(p-1)$ over $p\mid D$ and $O(\log p/p^2)$ elsewhere. Fourier invert the test multiplied by $e^t$ with a smooth negative-side extension. On $|y|\le L^{1/3}$ expand the pole and use $T_l=O_J(\log L/L)$, and on the tail use rapid decay and $1/|\zeta(1+z)|\ll L$. This proves (6). The factor $\sum_{l\mid\operatorname{rad}(v)}\mu(l)$ cancels the main term for $v>1$. Summing the errors is harmless since $\sum_v 2^{\omega(v)}\mathfrak S(aNv)/(\phi(v^2)\mathfrak S(aN))\ll1$ by an absolutely convergent Euler product. Formula (3) of Theorem 41 handles the physical errors.

The absolute estimates for smooth $g$ and for $f$ follow directly from [Theorem 20, sections 3–5](BothComposite.md). On the $n$ side take the rough condition $P^-(n)>N^\eta$ alone and the bounded multiplicity in $q$, as in the one-sided argument in Theorem 41. Equivalently insert a smooth divisor score with a test equal to 1 at zero and supported below $\eta$, which is identically 1 on these $n$. The rank tail absorbs $1.03^{\omega(r)}$, including the least-prime estimate by using the same rank calculation before summing. Replacing $\log d/L$ by $\log d/\log r$ costs $O(M_w/L)$ by applying the absolute bound to the derivative along this dilation. The kernels have uniform derivative bounds since $r\asymp N$. Entire functions on the fixed compact interval have the required derivative bounds by Cauchy's formula.

Finally cut $b_s$ into a smooth part, equal to it up to $.4992$ and zero from $.4998$ onwards, and the remainder $h$. Use the smooth cutoff of Theorem 20 to retain its derivative bounds. On the left of $1/2$, $h$ is smooth with $h(1/2)=0$, and on the whole interval one has
$$
 h(t)=-h'(1/2-)(1/2-t)_+
                  +\int_{.4992}^{1/2} h''(u)(u-t)_+\,du .
$$
This follows by two integrations and the fact that $h''=0$ below $.4992$. The ramp estimates and the smooth estimate prove (4) and (5), including their asserted uniformity after taking absolute values.

## 2. Complementation and extraction of three positive counts

For squarefree $r$, replacing $d$ by $r/d$ multiplies its Möbius sign by $\mu(r)$. Since $r>1$, the score of a constant is zero. Hence if $\mu(r)=s$,
$$
 J_r(f)=\tfrac12 J_r(B_s)=J_r(b_s).
$$
The second equality follows from $B_s(1-t)=s B_s(t)$ and $B_{-1}(1/2)=0$. Because $\mu(aq)=-s$, equality fails to be guaranteed only on pairs of equal original parity. Bound the cost there by (5) for both functions on $P^-(r)\le N^\tau$. For the remaining terms the $25/24$ moments are $O(M_w)$ by (5) and $|J_r(g)|\le 2^{\omega(r)}\|g\|_\infty$. Hölder and the bounded multiplicity of the prime $q$ give $O_{\delta,w,f}(M_w^{24/25}E_\tau^{1/25})$. This proves (2) using $-B_s'(0)=-f'(0)+s f'(1)$.

For $f_j(t)=(1/2-t)^j$, complementary signs kill the score if $\omega(r)$ and $j$ have different parities. More than $j$ prime differences kill a polynomial of degree $j$. At equal rank and degree the score is $j!$ times the product of the $j$ logarithmic coordinates of $r$. Thus the three rows of (2) are
$$
\begin{array}{c|c|c}
j&\sum_q W_q J_r(f_j)&-f_j'(0)+s f_j'(1)\\ \hline
1&P_1(a)&1-s\\
2&2P_2(a)&1+s\\
3&P_1(a)/4+6P_3(a)&3(1-s)/4 .
\end{array}
$$
Subtract one quarter of the first row from the third and divide by six. This proves (1), including the coefficient $1/12$. Mertens gives (3).

For example an upper bound below the coefficient in (3) by a fixed positive amount would preclude saturation, just as an upper bound below (9) of [Corollary 42](AllPrimeMultipliers.md#4-a-whole-simplex-of-true-prime-factor-distributions) would. Neither upper bound follows from the signed estimates here. The unrestricted fourth-degree test already mixes a nonconstant weight at rank two with rank four, so the argument does not automatically identify arbitrary higher ranks of $r$.
