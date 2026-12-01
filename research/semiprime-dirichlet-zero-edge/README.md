# The right edge of the zeros of the squarefree semiprime Dirichlet series

Research draft. The claim only concerns the half-plane of absolute convergence. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

Let
$$
E(s)=\sum_{p<q}(pq)^{-s}=\tfrac12(P(s)^2-P(2s)),\qquad P(s)=\sum_p p^{-s},\qquad \Re s>1.
$$
The primes in a term are distinct. For real $\sigma>1$ write
$$
a(\sigma)=(3/2)^\sigma,\qquad C(\sigma)=\sum_{p\ge5}(3/p)^\sigma,\qquad Q(\sigma)=\sum_{p\ge5}(3/p)^{2\sigma}.
$$
There is a unique $\sigma_0>1$ with $C(\sigma_0)=1$, and a unique $\beta>\sigma_0$ with
$$
(a(\beta)-C(\beta))(1-C(\beta))=\tfrac12(C(\beta)^2+Q(\beta)). \tag{1}
$$
Then:
- The closure of the real parts of the zeros of $E$ **relative to** $(1,\infty)$ is exactly $(1,\beta]$.
- There is no zero on $\Re s=\beta$, and there are no zeros further right. In particular the upper endpoint is a supremum, not an attained maximum.
- In any fixed strip $1<\alpha<\Re s<\gamma<\beta$, the zero count for $0<\Im s<T$ is $\Theta_{\alpha,\gamma}(T)$, with or without multiplicity.
- One has $2<\beta<3$. For contrast, the ordinary semiprime series $\sum_{p\le q}(pq)^{-s}$, which includes prime squares, is already zero-free for $\Re s\ge2$. No exact right edge is claimed for that other series.

The known generating functions are in Richard J. Mathar, *Series of Reciprocal Powers of $k$-almost Primes*, [arXiv:0803.0900](https://arxiv.org/pdf/0803.0900), §3.1 (15) and §3.3 Definition 3 (26), the latter at $k=2$ giving exactly $E$. See also M. Belton, [Riemann functions for almost primes and their counting errors](https://arxiv.org/abs/2610.11024), for a different use of these functions' continuation and counting oscillations. The transfer from prime phases to actual zeros is standard Bohr–Kronecker almost periodicity with Rouché; the count lies in classical Jessen–Tornehave theory, *Mean motions and zeros of almost periodic functions*, Acta Math. 77 (1945), 137–279 ([original](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5656-11511_2006_Article_BF02392225.pdf)). For related real-projection questions see J. M. Sepulcre and T. Vidal, *On the real projections of zeros of analytic almost periodic functions*, Carpathian J. Math. 38 (2022), 489–501 ([journal PDF](https://www.carpathian.cunbm.utcluj.ro/wp-content/uploads/2022_vol_38_2/carpathian_2022_38_2_489_501.pdf)). Its independent-exponents setting is not to be applied directly to $\log(pq)$, which have relations; the transfer here uses independent prime logs. The public discussion titled “Zeros of the semiprimes” focuses on a different Euler product, not $E$; no direct statement of (1) or the exact zero projection was found in the sources inspected.

## 1. Phase geometry

For a prime phase vector $\xi\in\prod_p\mathbb T$ put
$$
E_\xi(s)=\sum_{p<q}\xi_p\xi_q(pq)^{-s}.
$$
At a real $\sigma>1$, normalize by $(3^{-\sigma}\xi_3)^2$ and let $t_p=(3/p)^\sigma\,\xi_p/\xi_3$ for $p\ge5$, with $w=\sum t_p$, $v=\sum t_p^2$. The normalized variables of the primes 3 and 2 are respectively $1$ and $x=a(\sigma)\xi_2/\xi_3$. The normalized series equals
$$
x(1+w)+w+\tfrac12(w^2-v).
$$
For $w\ne-1$, it vanishes for some phase at 2 if and only if $|g|=a(\sigma)$, with
$$
g=\frac{w+\frac12(w^2-v)}{1+w}
  =w-\frac{w^2+v}{2(1+w)}. \tag{2}
$$
For all tail phases $|w|\le C$ and $|v|\le Q$.

We shall use $Q(\sigma)<1$ for $\sigma>1$. Indeed
$$
Q(\sigma)\le 9\sum_{p\ge5}p^{-2}
 \le 9\left(\frac1{25}+\frac1{49}+\frac1{121}+\frac1{169}+\frac1{289}+\frac1{34}\right)<1.
\tag{3}
$$
The last two terms bound the sum over odd integers starting at 17 by a first term and an integral; the parentheses are less than $110/1000$. In particular $C(2)=Q(1)<1$, where $Q$ at 1 means its convergent endpoint sum. If $w=-1$, the constant term of the normalized series is $-(1+v)/2$, nonzero by (3).

When $C<1$, (2) gives the **exact maximum**
$$
|g|\le C+\frac{C^2+Q}{2(1-C)}=:M(\sigma). \tag{4}
$$
Equality is attained with all tail phases equal to $-1$ relative to the phase at 3, so $w=-C,\ v=Q$ and $g=-M$. Conversely equality requires $|w|=C$ and $|1+w|=1-C$: if the first inequality were strict then the contribution $|w|$ to the bound is strict, and if the second were strict the numerator $|w|^2+|v|>0$ gives strictness. Thus $w=-C$, and equality in the triangle inequality for the absolutely convergent sum forces all the tail phases to coincide in that direction.

As $\sigma\downarrow1$, $C\to\infty$ by divergence of the prime reciprocals; as $\sigma\to\infty$, $C\to0$ and $Q\to0$. Both are continuous strictly decreasing in $\sigma>1$, by absolute convergence locally uniform there. Thus $\sigma_0$ exists uniquely, and $M$ strictly decreases from $+\infty$ to 0 on $(\sigma_0,\infty)$. Since $a(\sigma)$ strictly increases, $M=a$ has exactly one root, equivalent to (1). No twisted zero can occur at any $\sigma>\beta$. For $\sigma_0<\sigma\le\beta$, the all-positive tails give $g=C-(C^2+Q)/(2(1+C))$ between $C/(1+C)$ and $C$, since $Q\le C^2$; in particular $|g|<a$. The all-negative tails give $|g|=M\ge a$. Rotating the common phase continuously between these options and using $1+w\ne0$ yields a phase vector with $|g|=a$.

For $1<\sigma\le\sigma_0$, $C\ge1$. The possible moduli of the tail sum $w$ form the full polygon interval $[r,C]$ where $r=\max(0,2(3/5)^\sigma-C)<1/5$. The finite polygon theorem gives this by taking sums of vectors with fixed lengths; pass to an absolutely summable infinite list since the omitted norm tends to 0 and the phase torus is compact. Every direction at each attainable modulus is available by common rotation. In particular we can attain $w=r$ real positive (or zero), and separately $w=-1$. At $w=r$, (2) and (3) give
$$
|g|\le \frac{r+(r^2+Q)/2}{1+r}<\frac{1+r}2<\frac35<a .
$$
Choose a continuous coordinatewise path from this phase vector to one giving $w=-1$. Absolute convergence makes $w,v$ continuous along the path. Before the first time $w=-1$, the function $|g|$ is continuous and tends to $+\infty$ at that time, because its numerator at $w=-1$ has modulus at least $(1-Q)/2>0$. Thus $|g|=a$ occurs for some nonsingular $w$, giving a twisted zero at $\sigma$. This proves the full real interval $(1,\beta]$ of possible twisted zeros.

At $\sigma=\beta$, the equality condition in (4) forces $x=a$, the 2 and 3 phases to coincide, and all $p\ge5$ to have the opposite phase. Actual phases at height $t$ satisfy $\xi_p=p^{-it}$. The conditions at primes $2,3,5$ would give $e^{it\log(3/2)}=1$ and $e^{-it\log(5/3)}=-1$. They are inconsistent for $t=0$. For $t\ne0$ they would make $\log(5/3)/\log(3/2)$ rational, in contradiction to unique factorization of integers. Thus the boundary phases cannot be actual phases.

## 2. Zeros of the actual series and their order of frequency

Every $E_\xi$ is holomorphic for $\Re s>1$; none is identically zero because its leading term as the real part tends to infinity is $\xi_2\xi_3\,6^{-s}$. Given a twisted zero at real $\sigma>1$, choose a small closed disk centered there in that half-plane on whose boundary $E_\xi\ne0$. The vertical translates $E(s+it)$ approximate $E_\xi(s)$ arbitrarily closely there. To see this, first bound uniformly the total contribution from terms with a prime outside a sufficiently large finite prime set, using absolute convergence at the leftmost real part of the disk. On the finite set, the logs of the primes are $\mathbb Q$-linearly independent by unique factorization, so the continuous Kronecker flow $t\mapsto(p^{-it})_p$ approximates the prescribed phases. Rouché then puts a zero of $E(s+it)$ in the disk. Arbitrarily small disks show that the real parts of the actual zeros accumulate on every point of $(1,\beta]$, while §1 supplies the opposite inclusion and boundary exclusion.

For completeness, given a fixed disk in a strip $1<\alpha<\Re s<\gamma<\beta$, the suitable $t$'s are relatively dense. In the finite-dimensional torus, translates of any target open phase box by the dense flow cover the torus. A finite subcover gives a bound on the time adjustment, uniformly for any starting $t$, since the translating times are a finite set. Taking Rouché disks with centers at suitably spaced such times gives $\gg T$ distinct actual zeros in the strip up to height $T$. This argument does not need an assertion at either vertical boundary of the strip.

The $\ll T$ bound including multiplicities can also be obtained directly. Choose real $c>\gamma$ sufficiently large that the $6^{-s}$ term gives $|E(c+it)|\ge6^{-c}/2$ uniformly in $t$; the absolute relative tail tends to zero with $c$. With $\eta=(\alpha-1)/2$, take an outer disk of radius $R=c-(1+\eta)$ centered at $c+it$, and inner radius $r=\sqrt{(c-\alpha)^2+1}<R$, increasing $c$ if necessary. The outer disk has $|E|\le E(1+\eta)$, and the inner disk contains the part of $[\alpha,\gamma]$ with vertical distance at most one from $t$. Jensen gives an absolute bound on the number of zeros there depending only on this fixed strip, by the ratio of radii and the uniform lower and upper modulus bounds. One may use a slightly smaller intermediate outer radius to avoid boundary zeros. Covering heights by unit intervals proves the upper bound.

## 3. Bracketing and effect of the diagonal

At $\sigma=2$, $C<1$ by (3), while $C>39/50$ by summing $9/p^2$ over primes $5\le p\le47$. For a finite rational check, the lower sum of $\lfloor 900000/p^2\rfloor$ on those primes is $78529>78000$, to be divided by $10^5$. With $Q\ge(3/5)^4$, (4) gives $M(2)>9/4=a(2)$. At $\sigma=3$, $C\le(3/5)C(2)<3/5$, and $M\le C/(1-C)<3/2<a(3)$, using $Q\le C^2$. Hence $2<\beta<3$. Floating-point exploration suggests $\beta\approx2.0703$; no certified precision beyond the displayed bracket is needed or claimed here.

Now let $H(s)=\sum_{p\le q}(pq)^{-s}$. Normalize by $2^{-2s}$ as a nonzero scalar, put $w_2=\sum_{p\ge3}(2/p)^s,\ v_2=\sum_{p\ge3}(2/p)^{2s}$, and write $2H(s)/2^{-2s}=(1+w_2)^2+1+v_2$. For $\Re s\ge2$, $|w_2|\le A_2:=\sum_{p\ge3}(2/p)^2<22/25$, using the odd-integer sum with 9 and 15 removed:
$$
A_2\le 4(\pi^2/8-1-9^{-2}-15^{-2})<22/25.
$$
Here $\pi<22/7$ suffices. Also $|v_2|\le B_2:=\sum_{p\ge3}(2/p)^4\le16(3^{-4}+5^{-4}+7^{-4}+1/(6\cdot7^3))<1/4$, bounding the odd-integer tail starting at 7 by its first term and integral. The two factors of $(1+w_2)^2+1$ have modulus at least $\sqrt2-A_2$, so
$$
|(1+w_2)^2+1|\ge(\sqrt2-A_2)^2>(7/5-22/25)^2>1/4.
$$
This cannot be canceled by $v_2$. Thus $H$ is already zero-free at and to the right of 2, unlike $E$.
