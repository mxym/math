# High-order cancellation in normalized cyclotomic derivatives at the input modulus

Let $N>1$, let $P$ be its least prime divisor, and put $\zeta_N=e^{2\pi i/N}$. No factor of $N$ appears in the definition of the observations
$$
A_{N,k}=\frac{2\pi k}{N\Phi_N(1)}\,|\Phi'_N(\zeta_N^k)|,\qquad 1\le k<P .
$$
Here the small-angle range is a promise. In particular each such $k$ is automatically coprime to $N$. The scalar $\Phi_N(1)$ equals $1$ except at prime powers, where it equals the underlying prime; the classical formula can be evaluated using exact integer roots and primality without factoring general $N$. For any positive integer $d<P$ define the positive real observation
$$
U_{N,d}=\prod_{k=1}^d A_{N,k}^{\,(-1)^{d-k}\binom{2d}{d-k}} .
$$
Write $W_j(N)=1-\prod_{\ell\mid N}(1-\ell^{-j})$, with the product over distinct primes. The factors in this last formula are used only to describe the exact Taylor coefficients.

**Theorem.** Uniformly for $P\ge 4d^{3/2}$,
$$
\log U_{N,d}
=\frac{(2d)!\,\zeta(2d)}{2d}\,W_{2d}(N)
 \left(1+O(d^3/P^2)\right)>0.
$$
If $L$ is the bit length of $N$, then in the same range
$$
0<U_{N,d}-1\le 4L(2d/P)^{2d}.
$$
Consequently on the promised family $P\ge N^\delta$, for any fixed $\delta>0$ and $d$ at most a fixed polynomial in $L$, the factor-free output $1$ has the displayed error, which for large $L$ is $2^{-\Omega_\delta(d L)}$. This is a positive approximation at a stated precision, not a procedure to evaluate the derivatives individually or the first nonzero correction. The roughness condition is assumed, not inferred from the approximation. The definition has $d$ probes and the integer weights have $O(d)$ bits each; nothing here treats an exponentially large binary $d$ as a small explicit panel.

## 1. The normalized derivative is a small-angle product

The cyclotomic product formula is $\Phi_N(X)=\prod_{e\mid N}(X^{N/e}-1)^{\mu(e)}$. At $\zeta_N^k$ only the $e=1$ factor vanishes, and its derivative has modulus $N$. Since $k<e$ for every divisor $e>1$,
$$
|\Phi'_N(\zeta_N^k)|=N\prod_{e\mid N,\ e>1}(2\sin(\pi k/e))^{\mu(e)} .
$$
Here only squarefree $e$ are relevant. By $\sum_{e\mid N}\mu(e)=0$ and by the same product formula at $X=1$, the product of all linear sine prefactors $2\pi k/e$ equals $\Phi_N(1)/(2\pi k)$. Thus, with $\operatorname{sinc}(z)=\sin(z)/z$,
$$
A_{N,k}=\prod_{e\mid N,\ e>1}\operatorname{sinc}(\pi k/e)^{\mu(e)} .
$$
Taking real logarithms is valid because all sinc values here are positive. The [Euler sine product](https://dlmf.nist.gov/4.22.E1) gives $\log\operatorname{sinc}(\pi t)=-\sum_{j\ge1}\zeta(2j)t^{2j}/j$ for $|t|<1$. Consequently
$$
\log A_{N,k}=\sum_{j\ge1}\frac{\zeta(2j)}j W_{2j}(N)k^{2j}.
$$
This uses an absolutely convergent series and the finite Möbius product. In particular all coefficients are positive, with no squarefree hypothesis on the input $N$.

## 2. Exact cancellation, leading coefficient, and uniform error

Set $u_k=k^2$ and $G(X)=\prod_{k=1}^d(X-u_k)$. Direct multiplication gives
$$
u_k G'(u_k)=(-1)^{d-k}(d-k)!(d+k)!/2 .
$$
Thus the weight assigned to probe $k$ equals $C_d/(u_kG'(u_k))$, where $C_d=(2d)!/2$. The elementary partial-fraction identity
$$
\sum_{k=1}^d\frac{1}{G'(u_k)(1-u_k t)}
=\frac{t^{d-1}}{\prod_{k=1}^d(1-u_k t)}
$$
shows that the weighted power sum of $u_k^j$ vanishes for $1\le j<d$, equals $C_d$ at $j=d$, and equals $C_d h_{j-d}(u_1,\ldots,u_d)$ for $j\ge d$. Here $h_r$ is the complete homogeneous symmetric polynomial of degree $r$, with $h_0=1$. Therefore all remaining series terms for $\log U_{N,d}$ are positive, and the first one has the stated coefficient.

For the relative tail, let $a_j=\zeta(2j)W_{2j}(N)/j$. For $j\ge1$, put $S_j=\sum_{\ell\mid N}\ell^{-2j}<1$. Then $S_j/2\le W_{2j}(N)\le S_j$: the upper bound is the elementary union bound for independent events, and the lower bound follows from $1-\prod(1-\ell^{-2j})\ge 1-e^{-S_j}\ge S_j/2$. Hence $a_{d+r}/a_d\le 2P^{-2r}$. Combining this with
$h_r(u_1,\ldots,u_d)\le\binom{d+r-1}{r}d^{2r}$ bounds the relative tail by
$$
2\sum_{r\ge1}\binom{d+r-1}{r}(d/P)^{2r}
=2\bigl((1-d^2/P^2)^{-d}-1\bigr)=O(d^3/P^2).
$$
Under the stated promise this last upper bound is less than $1$, since $d^2/P^2\le1/(16d)$ and $(1-d^2/P^2)^{-d}\le e^{1/15}$.

In particular $\log U_{N,d}\le (2/d)(2d)^{2d} S_d$. Since $S_d\le\omega(N)P^{-2d}$, this is at most $2L(2d/P)^{2d}$. To justify passing to the value, $\log U_{N,d}\le1$ uniformly in this range. For $d=1$, $\log U_{N,1}=\log A_{N,1}\le2\sum_{n\ge P}(n^2-1)^{-1}=(P-1)^{-1}+P^{-1}<1$. For $d\ge2$, use $S_d\le P^{-2d}(1+P/(2d-1))$ and $2d/P\le1/(2\sqrt d)$ in the previous bound, yielding an upper bound strictly below one. The inequality $e^t-1\le2t$ for $0\le t\le1$ gives the displayed constant.

The order of exact power cancellation is maximal for a nonzero fixed weighted product of $d$ magnitudes at distinct positive probe indices $k$. Indeed the $d$ rows $(k^{2j})_{k}$ for $1\le j\le d$ form a Vandermonde matrix multiplied by nonzero diagonal factors. If each of the first $d$ power sums vanished, every weight would be zero. This statement concerns exact formal cancellations in the small-angle series, not approximate or arbitrary transformations of the observations.

## References and scope

The Möbius product and the values at $1$ are standard; see [Bzdęga, Herrera-Poyatos and Moree, equation (4), Lemma 4](https://arxiv.org/abs/1611.06783). Their Theorem 31 deals with logarithmic derivatives at a root whose order is coprime to the index. [Herrera-Poyatos and Moree, Theorem 3.3](https://arxiv.org/abs/1805.05207) uses Jordan totients for the distinct Taylor problem at $X=1$. The contribution here is the explicit centered-power combination at the primitive root of order $N$, its first surviving term, and the uniform accuracy bound when the least prime factor is large. It is not an exact or unrestricted high-precision evaluation result.

Finite checks: 1,140 exact integer power-sum identities, for $1\le d\le40$ and $1\le j\le d+8$, and 79 direct numerical derivative comparisons covering primes, prime powers, squarefree composites, and nonsquarefree composites.
