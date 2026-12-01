# Cyclotomic exclusion for truncated fixed-order almost-prime mask polynomials

Research draft. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

For integer $X\ge2$ and fixed $k\ge1$, put
$$
 F_{k,X}(Z)=\sum_{\substack{1\le n\le X\\\Omega(n)=k}}Z^n,
 \qquad E(m)=\sum_{p^a\parallel m}(a-1)=\Omega(m)-\omega(m).
$$
The question here concerns roots of unity of this sparse polynomial, once its entire support has been specified. Prime powers are included with their ordinary multiplicities.

**Theorem.**
1. For each fixed $k,m\ge1$, the cyclotomic polynomial $\Phi_m$ does not divide $F_{k,X}$ for all sufficiently large $X$. More strongly, if $E(m)\ge k$, nondivisibility holds whenever $X\ge d_0$, where $d_0=\prod_{p^a\parallel m}p^{v_p}$ is any choice with $0\le v_p\le a-1$ and $\sum v_p=k$. In particular for these orders it holds for every $X\ge m$.
2. For $k=2$, for all sufficiently large $X$ no non-squarefree $m\le X/(8\log X)$ has $\Phi_m\mid F_{2,X}$. Furthermore, put $Y_X=\exp(\sqrt{\log X})$. A cyclotomic divisor of any order $m\le Y_X$ can occur only if
$$
  \operatorname{dist}(\log\log X+M,\mathbb Z)\ll (\log X)^{-1/2},
  \tag{1}
$$
where $M$ is the prime Meissel–Mertens constant. Consequently the exceptional set of integer cutoffs has **finite** $\sum_X (X\log X)^{-1}$. This is a uniform cutoff statement on the doubly logarithmic scale, not a natural-density assertion.

## 1. A primitive-frequency support test

A function on $\mathbb Z/m\mathbb Z$ is called primitive-frequency supported when its finite additive Fourier transform is supported on frequencies coprime to $m$. If $F_{k,X}$ vanishes at a primitive $m$-th root, then it vanishes at all its primitive conjugates, since its coefficients are rational. In that case the sum of any primitive-frequency supported test over $1\le n\le X,\Omega(n)=k$ is zero, by the Fourier expansion (complex-valued tests are allowed).

On $\mathbb Z/p^a\mathbb Z$, the imprimitive frequencies, those divisible by $p$, are precisely the characters constant on each class modulo $p^{a-1}$. Therefore a difference of two point masses on different lifts of the same parent class is primitive-frequency supported. Under CRT, the product of tests satisfying this local property at each prime power has primitive-frequency support modulo $m$. This is just the local grouping of the classical identities for vanishing sums of roots of unity, not a new cyclotomic decomposition.

Suppose $E(m)\ge k$ and choose the exponents $v_p$ in the theorem. For each component with $v_p\ge1$, take the local difference between the point mass at $d_0\bmod p^a$ and any different lift in its parent class modulo $p^{a-1}$. Every point in the support is divisible by $p^{v_p}$. This is true also at the endpoint $v_p=a-1$, when the parent class is zero and divisibility is at least $p^{a-1}$. At all other components take the single character $e^{2\pi i n/p^a}$, which never vanishes. The tensor test is nonzero at $d_0$ and vanishes outside multiples of $d_0$. Among positive integers with $\Omega(n)=k=\Omega(d_0)$, the only multiple of $d_0$ is $d_0$ itself. Therefore for $X\ge d_0$ its test sum is nonzero, proving the exact assertion.

## 2. Ramanujan trace and the remaining fixed-order cases

Use the Ramanujan sum $c_m(n)=\sum_{u\bmod m,\ (u,m)=1}e^{2\pi i un/m}$, itself a primitive-frequency supported test. Standard prime-power identities are
$$
 c_{p^a}(n)=
 \begin{cases}
 0 & v_p(n)<a-1,\\
 -p^{a-1} & v_p(n)=a-1,\\
 p^{a-1}(p-1) & v_p(n)\ge a,
 \end{cases}
$$
from subtraction of the sum over characters divisible by $p$ from the full group sum. They multiply over coprime moduli. Write $m=m_0m_1$, where $m_0$ contains all factors with $a\ge2$ and $m_1$ is the complementary squarefree factor. Put $d=\prod_{p^a\parallel m,\ a\ge2}p^{a-1}$ and $e=\Omega(d)=E(m)$. For $e<k$ the trace is supported on multiples of $d$, which are $n=d\ell$, $\Omega(\ell)=k-e$. When $(\ell,m)=1$ the weight is the same nonzero integer $(-1)^{\omega(m)}d$. At any other $\ell$ the weight is bounded in terms of fixed $m$. If $k-e=1$ only finitely many of these exceptional $\ell$ occur; otherwise the exceptional count is bounded by $\sum_{p\mid m}\#\{\ell'\le X/(pd):\Omega(\ell')=k-e-1\}$. This is a lower-order count by Landau's fixed-order asymptotic $\pi_j(x)\sim x(\log\log x)^{j-1}/((j-1)!\log x)$ for $j\ge1$. The main count diverges and dominates. The resulting nonzero trace proves the eventual claim for $e<k$ (for $m=1$ the test is constant one). For $e>k$ this particular trace is identically zero; the exact primitive tensor test in §1, rather than a trace sign, is essential there.

## 3. Uniform semiprime exclusions

For $k=2$ and $E(m)\ge2$, §1 applies in particular if $m\le X$. For $E(m)=1$, write $m=p^2 q$ with $q$ squarefree coprime to $p$. If $\mathcal T_X(m)=\sum_{\Omega(n)=2,n\le X}c_m(n)$, direct use of the prime-power weights gives the exact formula
$$
 \frac{\mathcal T_X(p^2q)}{\mu(q)p}
 =p\,\mathbf1_{p^2\le X}-\pi(X/p)
       +\sum_{\substack{r\mid q,\ r\ {\rm prime}\\r\le X/p}}r.
 \tag{2}
$$
Indeed each $n=pr$ with $r\ne p$ contributes $-1$ after normalization when $r\nmid q$, and $-1+r$ when $r\mid q$. The term $p^2$, when present, instead contributes $p-1$ rather than the $-1$ already counted in $-\pi(X/p)$. No $n$ not divisible by $p$ contributes.

The sum of the distinct primes dividing squarefree $q$ is at most $q$, by induction from $a+b\le ab$ for $a,b\ge2$, with the empty sum handled separately. For $m\le X/(8\log X)$, $p^2\le m$ and
$$
 p(p+q)\le 2m\le X/(4\log X)
 <p\pi(X/p)
$$
for all sufficiently large $X$. The final inequality follows from $\pi(Y)\ge Y/(2\log Y)$ for sufficiently large $Y=X/p\ge\sqrt X$. Thus (2) is strictly negative in the indicated normalization, excluding every such order.

Finally consider squarefree $m\le Y_X=\exp\sqrt{\log X}$. For $n$ of order two, the identity $c_m(n)/\mu(m)=\prod_{p\mid m}(1-p\mathbf1_{p\mid n})$ has no contributions from three different prime divisors. Hence
$$
 \frac{\mathcal T_X(m)}{\mu(m)}
 =\pi_2(X)-\sum_{p\mid m}p\,\pi(X/p)
                  +\sum_{\substack{p<q,\ pq\mid m\\pq\le X}}pq .
 \tag{3}
$$
This identity includes the square $p^2$ in the single-prime term when appropriate, without adding a double term. The leading two terms of the classical semiprime expansion give
$\pi_2(X)\log X/X=\log\log X+M+O(\log\log X/\log X)$. Uniformly for $p\mid m\le Y_X$, the ordinary PNT with logarithmic remainder gives
$$
 \frac{\log X}{X}p\pi(X/p)
 =\frac{\log X}{\log(X/p)}+O(1/\log X).
$$
Upon summing, the deviation of the rational terms from $\omega(m)$ is
$\sum_{p\mid m}\log p/\log(X/p)\le 2\log m/\log X=O((\log X)^{-1/2})$. The accumulated PNT errors are of the same or smaller size because $\omega(m)\le\log m/\log2$. The last sum of (3) is at most $m\,\omega(m)^2$, negligible after scaling. We obtain the uniform necessary condition for vanishing,
$$
 0=\frac{\log X}{X}\frac{\mathcal T_X(m)}{\mu(m)}
  =\log\log X+M-\omega(m)+O((\log X)^{-1/2}).
$$
As the non-squarefree cases already exclude all $m\le Y_X$ for sufficiently large $X$, this proves (1).

In the continuous parameter $t=\log\log X$, condition (1) confines the set to intervals around integers minus $M$ of total length $O(\sum_{j\ge1}e^{-j/2})<\infty$ after a harmless fixed enlargement. For integer $X$, replace its point by $[\log\log X,\log\log(X+1)]$, enlarging the same intervals by a constant factor for large $X$ since this length is much smaller than $e^{-t/2}$. The disjoint lengths are comparable to $1/(X\log X)$, proving the claimed summability. At a cutoff inside these intervals the theorem gives no assertion that a root exists: trace zero is only necessary.

An independent finite check used exact Ramanujan sums, both closed formulas (2)–(3), and polynomial remainders for the exact (E(m)≥2) regime over 720 cutoff/order pairs. The exact isolation and asymptotic arguments do not rely on this check.

## 4. Primary-source comparison and limitations

- The classical algebra of relations among roots of unity is treated by [Lenstra, Vanishing sums of roots of unity (1979)](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1979d/art.pdf) (in particular the reduction to squarefree conductor) and [Lam–Leung, On vanishing sums of roots of unity](https://arxiv.org/abs/math/9511209). The Rédei–de Bruijn–Schoenberg relation theorem appears with precise polynomial formulation in §5 of [Romanos-Diogenes Malikiosis, On the structure of spectral and tiling subsets of cyclic groups](https://doi.org/10.1017/fms.2022.14). Our use of basic local Fourier filters is compatible with those results. The specific isolation from the order budget $\Omega(n)=k$, and the trace across growing modulus ranges, are what is asserted.
- For the arithmetic input see [Crișan–Erban, On the counting function of semiprimes](https://people.maths.ox.ac.uk/erban/papers/paperDCRE.pdf), Eq. (1.3) for Landau and Eq. (1.5)/Theorem 2.5 for the two leading semiprime terms used in (3).
- Focused searches for cyclotomic factors of fixed-order almost-prime support polynomials found no direct statement of these exclusions. No exhaustiveness or full irreducibility claim. In particular the result is about the finite mask polynomial's cyclotomic divisors and does not address zeros of a prime or semiprime Dirichlet series, or any procedure for recovering integer factors.
