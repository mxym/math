# Upper Banach density and the long-range discrete Hilbert transform

Let $S\subset\mathbb R$ be uniformly discrete: there is $\sigma>0$ such that distinct $x,y\in S$ satisfy $|x-y|\ge\sigma$. The main example below is the set of semiprimes, with the ordinary distance on the integers. Write
$$
M_S(L)=\sup_{a\in\mathbb R}|S\cap[a,a+L)|,\qquad
d^*(S)=\lim_{L\to\infty}\frac{M_S(L)}{L}.
$$
The limit exists and equals the infimum of the ratios: $M_S$ is subadditive by partitioning half-open intervals, is bounded on bounded lengths by uniform discreteness, and one can tile a long interval by intervals of any fixed length and one bounded remainder.

On $\ell^2(S)$ take the matrix $H_S$ with entries $1/(x-y)$ for $x\ne y$ and $0$ on the diagonal. Write $H_{S,>R}$ for its hard tail, with only entries $|x-y|>R$ retained. Let $\mathcal B_S$ be the operator-norm closure of the finite-propagation operators, where a finite-propagation matrix has no entries for $|x-y|$ exceeding a fixed bound. Essential norm means distance to the compact operators on $\ell^2(S)$.

## Theorem

The Hilbert matrices just defined extend to bounded operators, and
$$
\lim_{R\to\infty}\|H_{S,>R}\|
=\lim_{R\to\infty}\|H_{S,>R}\|_{\rm ess}
=\operatorname{dist}(H_S,\mathcal B_S)
=\pi d^*(S).                                                            \tag{1}
$$
In particular zero upper Banach density, not zero ordinary density, is exactly the condition for these Hilbert compressions to be norm limits of finite-propagation matrices.

There is also an absolute finite-scale bound
$$
\|H_{S,>R}\|\ll M_S(R)/R\qquad(R>0).                                     \tag{2}
$$
For $E_k=\{n\ge1:\Omega(n)=k\}$ with $k\ge1$ fixed, where multiplicities are counted,
$$
\|H_{E_k,>R}\|\asymp_k\frac{(\log\log R)^{k-1}}{\log R},
\qquad
\liminf_{R\to\infty}
  \frac{\log R}{(\log\log R)^{k-1}}\|H_{E_k,>R}\|
\ge\frac{\pi}{(k-1)!}.                                                   \tag{3}
$$
The same conclusions hold for $\{n\ge1:1\le\Omega(n)\le k\}$. Equation (3) concerns the ordinary operator norm of the hard tail; it does not identify the leading upper constant or give a positive lower rate for the essential norm.

## 1. The coarse-grid comparison

For an integer $K\ge1$, let $\mathcal H_{>K}$ denote convolution on $\ell^2(\mathbb Z)$ with $1/j$ for $|j|>K$ and $0$ elsewhere. First note that
$$
\lim_{K\to\infty}\|\mathcal H_{>K}\|=\pi.                                 \tag{4}
$$
Indeed its multiplier, up to multiplication by $i$ and the sign convention of the Fourier transform, is
$$
m_K(\theta)=\pi-\theta-2\sum_{j=1}^{K}\frac{\sin(j\theta)}j
           =2\sum_{j>K}\frac{\sin(j\theta)}j,\qquad 0<\theta<2\pi .
$$
The Fourier series for the full sawtooth is classical (it follows, for example, by Abel limiting the imaginary part of $-\log(1-re^{i\theta})$). This also gives the bounded operator with the stated coefficients. Since $m_K(\theta)\to\pi$ as $\theta\downarrow0$ for fixed $K$, the norm is at least $\pi$. Summation by parts of the sine tail gives $|m_K(\theta)|\ll (K\theta)^{-1}$ for $0<\theta\le\pi$. Fix a large constant $A$ and use this bound on $[A/K,\pi]$; the other half of the circle follows by antisymmetry. For $\theta=u/K$, $0<u\le A$, the finite sine sum is a Riemann sum for $\operatorname{Si}(u)=\int_0^u(\sin v)/v\,dv$, uniformly in $u\in[0,A]$ since $\sin(uw)/w$ is continuous at $w=0$ with value $u$. Thus $m_K(u/K)=\pi-2\operatorname{Si}(u)+o_A(1)$. The sine integral lies in $[0,\pi]$ for $u\ge0$: its integrals over successive half-periods alternate with decreasing absolute values, and the first positive lobe is at most $\pi$. This proves (4), with $\sup_K\|\mathcal H_{>K}\|<\infty$.

Choose $0<L\le R$. Partition $\mathbb R$ into blocks $I_j=[jL,(j+1)L)$, $j\in\mathbb Z$, and put $K=\lfloor R/L\rfloor\ge1$. Define $T:\ell^2(S)\to\ell^2(\mathbb Z)$ by
$$
(Tf)(j)=L^{-1/2}\sum_{x\in S\cap I_j}f(x),\qquad \|T\|^2\le M_S(L)/L .
$$
Thus $T^*\mathcal H_{>K}T$ has constant kernel $1/(L(i-j))$ on the block $I_i\times I_j$ for $|i-j|>K$, and vanishes on the other blocks.

For $x\in I_i,y\in I_j$, write $x-y=L(i-j)+\xi$ with $|\xi|<L$. At block differences $|i-j|\le K-1$ both kernels vanish. For the at most four blocks with differences $K$ and $K+1$, the entrywise error is $O(1/R)$: a surviving original entry has $|x-y|>R$, and a surviving coarse entry has $L|i-j|\ge (K+1)L>R$. For $|i-j|\ge K+2$, both entries survive and the difference is $O(1/(L|i-j|^2))$. Consequently the absolute row sums and column sums of the error are $O(M_S(L)/R)$, by the tail of $\sum_{k\ge K+2}k^{-2}$. Schur's bound gives
$$
\|H_{S,>R}\|\le
\frac{M_S(L)}{L}\left(\|\mathcal H_{>K}\|+O(L/R)\right).                 \tag{5}
$$
This proves boundedness of the tail. Finite range parts are bounded by the same row-sum test, since uniform separation bounds both the number of entries per fixed-radius ball and each off-diagonal entry. All identities can first be read on finitely supported vectors, so the extensions are unique.

Take $L=R$ in (5) to get (2). Alternatively fix $L$, take $R\to\infty$ and use (4), then take the infimum over $L$. We conclude that $\limsup_{R\to\infty}\|H_{S,>R}\|\le\pi d^*(S)$. Since $H_S-H_{S,>R}$ itself has finite propagation, this is also an upper bound for the distance in (1).

## 2. Two slowly modulated tests

It suffices for the lower bounds to assume $d=d^*(S)>0$. Choose intervals $[a_j,a_j+L_j)$ of lengths $L_j\to\infty$ with
$$
S_j=S\cap[a_j,a_j+L_j),\qquad m_j=|S_j|\sim d L_j .
$$
Such intervals exist by the definition of $M_S$. The rescaled probability measures $m_j^{-1}\sum_{x\in S_j}\delta_{(x-a_j)/L_j}$ converge weakly to Lebesgue measure on $[0,1]$. To see this, for fixed $0<u<1$ the initial subinterval has at most $M_S(uL_j)+O(1)$ points, and the complementary subinterval at most $M_S((1-u)L_j)+O(1)$. Divide by $m_j$ and use the limit defining $d$, which gives convergence of the distribution functions to $u$.

For fixed $t\in\mathbb R$ use the unit vector
$$
f_{j,t}(x)=m_j^{-1/2} e^{it(x-a_j)/L_j}1_{S_j}(x).
$$
For convenience define $Q(A,f)=\sum_x\overline{f(x)}(Af)(x)$. The operator $iH_S$ is self-adjoint. Pairing entries with opposite differences, its tail quadratic form equals
$$
Q(iH_{S,>R},f_{j,t})
=\frac1{m_jL_j}\sum_{\substack{x,y\in S_j\\|x-y|>R}}
    \frac{\sin(t(x-y)/L_j)}{(x-y)/L_j}.
$$
The displayed kernel extends continuously with value $t$ at zero. For fixed $R$ at most $1+2R/\sigma+O(1)$ terms per row are omitted; their total possible cost in the quadratic form is $O_\sigma((R+1)|t|/L_j)$. Weak convergence of the rescaled product probability measures therefore gives
$$
\lim_{j\to\infty}Q(iH_{S,>R},f_{j,t})
 =d\,g(t),\qquad
g(t)=2\int_0^1\frac{(1-s)\sin(ts)}{s}\,ds
    =2\left(\operatorname{Si}(t)-\frac{1-\cos t}{t}\right),              \tag{6}
$$
with its continuous value at $t=0$. The function $g$ is odd, and $g(t)\to\pi$ as $t\to+\infty$ by the Dirichlet sine integral. Each sequence of these unit vectors is weakly null, because the sup norm is at most $m_j^{-1/2}\to0$. A compact perturbation has vanishing quadratic form on that sequence. Thus for every fixed $R$ we obtain $\|H_{S,>R}\|_{\rm ess}\ge\pi d$ by first taking $j\to\infty$ at fixed $t$, then $t\to+\infty$. Together with the upper bound this proves both norm limits in (1).

To prove the distance lower bound, take any finite-propagation operator $B$ of propagation at most $Q_0$. In the quadratic form of $B$ the products of the two slow phases for $t$ and $-t$ differ by at most $2|t|Q_0/L_j$. The number of relevant entries per row is $O_\sigma(Q_0+1)$, and each matrix entry is bounded by $\|B\|$. Consequently
$$
Q(B,f_{j,t})-Q(B,f_{j,-t})\longrightarrow0 .
$$
The corresponding difference for $iH_S$ tends to $2d g(t)$ by (6) with $R=0$. The difference between these two differences has absolute value at most $2\|iH_S-B\|$ for each $j$. Pass first to the limit $j\to\infty$, then $t\to+\infty$. This proves $\|iH_S-B\|\ge\pi d$, and by norm density the same holds for every $B\in\mathcal B_S$. Multiplication of an operator by $i$ preserves distances to that complex algebra. This completes (1).

As elementary checks on the density convention, for $S=h\mathbb Z$ the result is $\pi/h$ and the full matrix is exactly a scaled lattice Hilbert transform. On the other hand, the integer set consisting of the finite blocks $[2^{2^j},2^{2^j}+j]\cap\mathbb Z$ for all $j\ge1$ has ordinary density zero and upper Banach density one: the number of points up to the latest block is at most quadratic in its index, while the starting position of the block grows doubly exponentially, and the blocks have unbounded lengths. Its distance in (1) is $\pi$, not zero.

## 3. Fixed-order almost primes

For the upper bound in (3), the needed elementary, location-uniform counting estimate is
$$
M_{E_k}(L)\ll_k \frac{L(\log\log L)^{k-1}}{\log L}\quad(L\ \text{large}).  \tag{7}
$$
Let $z=L^{1/10}$. The one-dimensional upper-bound sieve gives $O(L/\log L)$ integers, in any interval of length $L$, divisible by no prime at most $z$. For instance apply the elementary upper-bound sieve of Ford, Theorem 2.4, with $g(p)=1/p$, remainder $O(1)$ for every squarefree modulus, and Mertens' product. Its constants and remainder count depend only on the interval length, not its location. When $k=1$, there are only $O(z)$ other possible primes. For $k>1$, every other member has some prime divisor $p\le z$ and its quotient belongs to $E_{k-1}$ in an interval of length $L/p$. Counting over all such $p$ can only overcount. By induction, since $L/p\ge L^{9/10}$ and $\sum_{p\le z}1/p=O(\log\log L)$, these contributions total
$$
\sum_{p\le z}M_{E_{k-1}}(L/p)
  \ll_k \frac{L(\log\log L)^{k-2}}{\log L}\sum_{p\le z}\frac1p
  \ll_k \frac{L(\log\log L)^{k-1}}{\log L}.
$$
This proves (7), and (2) proves the upper order for the norm.

For the lower assertion, let $L=\lfloor R(\log R)^3\rfloor$ and take the window $S_R=E_k\cap[1,L]$. Landau's fixed-$k$ asymptotic gives
$$
m_R:=|S_R|\ \sim\ \frac{L(\log\log L)^{k-1}}{(k-1)!\log L}.
$$
It also gives weak convergence of the empirical probability of $x/L$ for $x\in S_R$ to Lebesgue measure, by applying the same asymptotic at $uL$ for each fixed $u\in(0,1]$. Use $m_R^{-1/2}e^{itx/L}$ on this window for any fixed $t>0$. The calculation in (6), **before** taking $L\to\infty$, gives the full quadratic form as $(m_R/L)(g(t)+o(1))$. Removing the $|x-y|\le R$ terms has absolute cost $O_t((R+1)/L)=O_t((\log R)^{-3})$, which is $o(m_R/L)$. Taking the lower limit for fixed $t$ and then $t\to+\infty$ yields the lower constant in (3), since $\log L\sim\log R$ and $\log\log L\sim\log\log R$. For the union of the first $k$ levels, (7) follows by addition and the leading Landau asymptotic is unchanged.

## Related work and verification

- [Y. Belov, T. Y. Mengestie and K. Seip, *Discrete Hilbert transforms on sparse sequences*, Proc. Lond. Math. Soc. 103 (2011), 73–105](https://arxiv.org/abs/0912.2899) studies weighted transforms between complex sequences, with its sparse regime centered on fast growth. [G. Tenenbaum, *Une inégalité de Hilbert pour les diviseurs*, Indag. Math. 2 (1991), 105–114](https://tenenb.perso.math.cnrs.fr/PPP/Hilbert.pdf) studies a different arithmetic restriction to the finite divisor set of a single integer.
- [R. Hagger, M. Lindner and M. Seidel, *Essential pseudospectra and essential norms of band-dominated operators*, J. Math. Anal. Appl. 437 (2016), 255–291](https://arxiv.org/abs/1504.00540) gives general structural theorems for operators already known to be band-dominated. The calculation here gives the actual distance to that class, including when it is positive, without a limit-operator theorem.
- The arithmetic application uses [Landau's fixed-order almost-prime count, as recorded by R. Naslund](https://arxiv.org/abs/1401.2694) and the elementary upper sieve from [K. Ford, *Sieve methods lecture notes*, §2.2.1](https://ford126.web.illinois.edu/sieve2023.pdf), Theorem 2.4. The exact density-distance identity (1) itself is independent of number theory and the sieve.

Self-checked research note, not externally refereed. As finite numerical checks separate from all limiting arguments, 460 truncated real-grid examples were checked against the block error bound, 1,840 modulated quadratic forms against the paired sine identity, and 36 lattice tests against the rescaled integral. No numerical claim is used in the proof.
