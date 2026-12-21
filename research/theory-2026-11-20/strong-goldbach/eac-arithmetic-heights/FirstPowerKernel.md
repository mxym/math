# Three resolvents for the quadratic first-power subtraction

This note gives an explicit estimate used in [Proposition 64](AllEven999.md).
Assume GRH for primitive Dirichlet characters, including the trivial character of conductor one. The underlying sieve problem and normalization are from [Li–Shen](https://zenodo.org/records/24603388) and [Guo et al., `4](https://arxiv.org/pdf/2612.04463#page=35).

Let $N$ be even, $58\le a\le L=\log N\le77$, $5.375\le Z=\log z\le7.125$, $Z<Y=\log y\le26.5$. Write $P$ for the odd primes $\le z$, $g_p=1/(p-1)$, $v=\prod_{p\in P}(1-g_p)$ and $V_N=\prod_{p\in P,p\nmid N}(1-g_p)$. There are fewer than 250 such primes and $v>.1$ (direct product). For $F(x)=x(1-x)$, put
$$
 B=\frac{3}{NV_N}\sum_{z<q\le y}\ \sum_{\substack{p<N,\ p\equiv N\bmod q\\
    \ell\nmid N-p\text{ for all }\ell\in P\text{ with }\ell\nmid N}}
              (\log p)F(p/N).
$$
Here $p,q$ are primes. Thus $B$ includes the factor $1/2$ in the subtraction in units $NV_N/6$.

**Proposition 63.** Set $s=.25461$. For each $t=\log q$ one can use a different upper sieve polynomial $U$ on the Boolean cube of $P$. Require $U\ge0$ there and $U(0)\ge1$. Use its multilinear extension. Expand
$$
 \frac{U((g_\ell+(1-g_\ell)w_\ell)_{\ell\in P})}{v}
      =\sum_{d\mid\prod_{\ell\in P}\ell} b_d\prod_{\ell\mid d}w_\ell .
$$
Use $A=b_1$, $S=\sum|b_d|$ and $T=\sum|b_d|\log d$. Then
$$
 B\le 10^{-7}+\frac12\sum_{z<q\le y}\frac{H(\log q)}q,\qquad
 H(t)=\frac A{1-e^{-t}}+6e^{t-a/2}\{S(st-.28)+sT\}.               \tag{1}
$$
The constant $s$ comes from an upper bound for the absolute value of the Mellin kernel. The negative offset uses an average over the new modulus $q$ before taking absolute values of logarithmic derivatives.

## 1. Zero sum

Write $\chi$ for a primitive character of conductor $f$ and parity $\kappa$. The Hadamard product of the completed function gives, at $\sigma=1/2+\alpha>1$, with zeros counted with multiplicity,
$$
 \sum_{\rho=1/2+i\gamma}\frac{\alpha}{\alpha^2+\gamma^2}
  =\frac12\log(f/\pi)+\frac12\psi((\sigma+\kappa)/2)
       +\Re\frac{L'}{L}(\sigma,\chi)
       +{\bf1}_{f=1}\left(\frac1\sigma+\frac1{\sigma-1}\right).       \tag{2}
$$
Here $\psi=\Gamma'/\Gamma$. For the pole case multiply the completed zeta function by $w(w-1)$. On $\Re w=1/2$ away from zeros the logarithmic derivative of the completed entire function has real part zero by the functional equation. Subtract this real part from the Hadamard expansion at $\sigma$. Each zero contributes zero real part on the critical line. This proves (2).

The Mellin transform is $K(w)=1/((w+1)(w+2))$. The geometric mean of two positive numbers is the geometric mean of their arithmetic and harmonic means. Bound the latter by their average, taking the two original numbers to be $1/(\gamma^2+9/4)$ and $1/(\gamma^2+25/4)$. This gives
$$
 |K(1/2+i\gamma)|\le
 \frac{1/4}{\gamma^2+9/4}+\frac{1/2}{\gamma^2+17/4}
       +\frac{1/4}{\gamma^2+25/4}.                                \tag{3}
$$
Let $(\alpha_i,\lambda_i)$ be $(3/2,1/4),(\sqrt{17}/2,1/2),(5/2,1/4)$. Fix any primitive character $\xi$ of conductor $d$ supported on $P$ (allow $d=1$). Average (2) for the inducing primitive characters of $\xi\chi_q$ over all $q-1$ characters modulo $q$. Their conductors are at most $dq$ and exactly half are even. In the absolutely convergent logarithmic derivative series, terms survive the average only at $n\equiv1\bmod q$ apart from the omitted Euler factor at $q$ for the principal character modulo $q$. Thus an upper bound for the averaged logarithmic derivative is
$$
 \sum_{k\ge1}\frac{\log(1+kq)}{(1+kq)^2}
       +\frac{\log q}{(q-1)(q^2-1)}
 \ \le\ \frac{2\log q+2}{q^2}+\frac{\log q}{(q-1)(q^2-1)}.
$$
Indeed $(\log x)/x^2$ decreases for $x\ge q$, $\sum k^{-2}<2$, and $\sum k^{-2}\log k<2$ by the integral test from 2. The pole terms cost at most $1.5/(q-1)$. Using $\psi(x)\le\log x-1/(2x)$ for $x>0$ (Binet's formula), put $P_0(x)=\log x-1/(2x)$. With $\sigma_i=.5+\alpha_i$,
$$
 \sum_i\frac{\lambda_i}{2\alpha_i}<.25461,\qquad
 \sum_i\frac{\lambda_i}{2\alpha_i}
 \left(\frac{P_0(\sigma_i/2)+P_0((\sigma_i+1)/2)}2-\log\pi\right)<-.287.
$$
The total positive correction from the logarithmic derivative and poles, after multiplication by $\sum_i\lambda_i/\alpha_i$, is below $.0042$ for $q>210$. In particular, writing $\chi^*$ for the inducing character,
$$
 \frac1{q-1}\sum_{\chi_q}\sum_{\rho\text{ of }(\xi\chi_q)^*}|K(\rho)|
       \le .25461\log(dq)-.2828.                                  \tag{4}
$$

## 2. Contour and deleted chains

For each primitive character the sum $\sum_{n\le N}\Lambda(n)\chi(n)F(n/N)$ has pole term $\mathbf1_{f=1}N/6$, zero terms $-\sum_\rho K(\rho)N^\rho$, and an error of absolute value below 2 for the conductors in (4). Indeed shift the Mellin line from 2 to $-1/2$. The only possible extra residue is at 0 from a simple trivial zero, of size $1/2$. Use the standard explicit-formula contours avoiding zero ordinates, for which $L'/L=O_f(\log^2(2+|\Im w|))$ on the horizontal segments (see the [explicit formula for Dirichlet characters](https://dms.umontreal.ca/~andrew/Courses/Chapter11.pdf#page=5)). The kernel decays quadratically. On the new line the functional equation gives
$$
 |L'/L(-1/2+it,\chi)|\le\log f+50+4\log(3+|t|).                  \tag{5}
$$
The dual series is bounded by $\sum_{n\ge2}(\log n)n^{-3/2}<6$. In the two gamma derivatives shift a negative real part up by 1 at cost at most 4. In $\psi(w)=-\gamma_E+\sum_{n\ge0}(1/(n+1)-1/(n+w))$ the real part after any shift lies in $[1/4,2]$. Sum the first $\lceil 2+|t|\rceil$ terms absolutely and use $|w-1|/n^2$ for the rest. This gives (5) with room. As $|K(-1/2+it)|\le1/(1/4+t^2)$, the integral costs at most $(\log f+100)/\sqrt N<1$ since $\log f<1900$.

For $q\nmid N$ restrict $n$ to units at $P\cup\{q\}$. Removing powers of any one of those primes costs at most $L/4$ in the sum with weight $F$. Therefore the contour error plus all removed chains cost less than $.00001\sqrt N$ per primitive coefficient. The same unit restriction on the original prime input and the possible term $p=q$ for $q\mid N$ cost in total less than $10^{-7}$ in (1), since $3(251)(77)e^{26.5-58}/(.1\cdot4)<10^{-7}$.

## 3. Deletion and character expansion

For $\ell\mid N$ put the corresponding Boolean input of $U$ equal to $g_\ell$. Interpret this as averaging independent Bernoulli variables. On a survivor at the remaining primes the average is at least the probability all deleted inputs are zero, namely $v/V_N$. Elsewhere it is nonnegative. Consequently $U/v$ majorizes the required indicator divided by $V_N$, and deletion merely sets the corresponding $w_\ell$ to zero. This argument does not require a sign theorem for the remaining coefficients.

For unit $n$ and $\ell\nmid N$ set the input to $\mathbf1_{n\equiv N\bmod\ell}$. Then $w_\ell$ is the average of $\bar\chi(N)\chi(n)$ over the $\ell-2$ nonprincipal characters. Each surviving monomial is an average over primitive characters of conductor $d$. Detect $n\equiv N\bmod q$ using all characters modulo $q$. Enlarge the prime sum to von Mangoldt weights before expanding, as the polynomial is nonnegative. The pole comes only from $d=1$ and the principal character at $q$. Its normalized cost is $A/(2(q-1))$. Apply (4) to every contribution, including the errors for the principal term. Absorb the deleted chains into the rounding to $-.28$, and use $N^{-1/2}\le e^{-a/2}$. This proves (1).

## 4. Evaluating the upper bound

Take the exact product of $1-x_p$ on the first $k$ primes, times the alternating elementary symmetric polynomial through even degree $j$ on the next $m-k$ primes. Ignore later primes. This is nonnegative by Bonferroni. Require $\sum_{\rm tail}g_p<1$. Every alternating sum truncated on any subset of the tail is nonnegative, since $(i+1)e_{i+1}\le e_i\sum g_p$. Thus the signs of the transformed coefficients agree with $\mu(d)$ whenever nonzero. For $A$ evaluate at $w=0$. For $S,T$ set $w_p=-p^u$, evaluate at $u=0$ and differentiate there. The head factors give $2^k\prod_{\rm head}(1-g_p)$ with logarithmic derivative $\frac12\sum_{\rm head}\log p$. In the tail the positive elementary symmetric sums use $1-2g_p$ with first derivative $(1-g_p)\log p$. This computes all three numbers without enumerating subsets.

On $(u,w]$ in log coordinates write an upper envelope for $H(t)$ as
$$
 h(t)=\frac A{1-e^{-t}}+e^t(C+Dt),\quad D=6e^{-a/2}sS,\quad
 C=6e^{-a/2}\max(0,sT-.28S).
$$
The implementation rounds $A,C,D$ upward. With $\rho(t)=.12te^{-t/2}$, [Lee–Nosal, Corollary 1.3](https://arxiv.org/pdf/2312.05628v4#page=3) gives
$|E(t)|\le\rho(t)$ for $E(t)=\sum_{p\le e^t}1/p-\log t-B_1$, where $B_1<.26157$. Integrate against $dt/t+dE$. Use the exact prime list at $Z$ for $-h(Z)E(Z)$, $\rho(Y)h(Y)$ at the top, and $\rho(u)$ times the absolute jump of $h$ at every internal cut. On each piece bound the variation term by $\rho(u)$ times the sum of the absolute increments of the two monotone summands of $h$. An upper bound for the integral against $dt/t$ is
$$
 A\left(\log(w/u)+\frac{e^{-u}-e^{-w}}{u(1-e^{-u})}\right)
 +D(e^w-e^u)+C\frac{(u+1)e^w-(w+1)e^u}{uw}.
$$
The last term uses the chord of $1/t$. Divide the entire sum by two, then add $10^{-7}$ as in (1). This evaluation and the finite applications are in [the checker](check_all_even_999.py).
