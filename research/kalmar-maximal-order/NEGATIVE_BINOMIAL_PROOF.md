# An alternative proof of the Kalmár constant via independent negative binomials

Research manuscript. The written proof received an independent internal mathematical review. It has not been externally peer reviewed.

This argument treats only the classical Kalmár function $K(n)$, the number of ordered tuples of integers $\ge2$ with product $n$ (with one empty tuple at $1$). It is independent of the head/cross/bad decomposition in the [companion manuscript](README.md), and does not establish the semiprime- or fixed-$\Omega$-block cases.

Let $\zeta(\rho)=2$ with $\rho>1$, $\mu=-\zeta'(\rho)$, and $\ell=\log X$. We verify
$
\log\max_{n\le X}K(n)
=\rho\ell-
\left(-\rho^2\zeta(1/\rho)(2/\mu)^{1/\rho}+o(1)\right)
\frac{\ell^{1/\rho}}{\log\ell}.
\tag{1}
$

## 1. The exact mixture and negative-binomial coordinates

Let $\tau_j(n)$ count ordered $j$-tuples of positive integers with product $n$, and $F_k(n)$ count ordered $k$-tuples of integers $\ge2$. Inserting $j-k$ ones gives $\tau_j(n)=\sum_k\binom jk F_k(n)$. Since $\sum_{j\ge k}\binom jk2^{-j}=2$,
$
K(n)=\tfrac12\sum_{j\ge0}2^{-j}\tau_j(n).
$
This is the identity used in Deléglise–Hernane–Nicolas [1, (1.4) of the arXiv version]. Let $D_1,D_2,\ldots$ be i.i.d. with $\Pr(D_i=d)=d^{-\rho}/2$ for $d\ge1$, and $N_j=D_1\cdots D_j$, $N_0=1$. The identity becomes
$
K(n)n^{-\rho}=\tfrac12\sum_{j\ge0}\Pr(N_j=n),
\qquad \mathbf E\log D_i=\mu/2.
\tag{2}
$
The prime exponents of each $D_i$ are independent geometric variables: for $q_p=p^{-\rho}$, the Euler product gives mass $(1-q_p)q_p^a$ at exponent $a\ge0$. For example, one can construct them independently, note that $\sum_p q_p<\infty$ so only finitely many exponents are positive almost surely, and calculate that the resulting integer has mass $n^{-\rho}\prod_p(1-q_p)=n^{-\rho}/2$. Hence for fixed $j\ge1$ the variables $Z_{p,j}=\nu_p(N_j)$ are independent with masses
$
\Pr(Z_{p,j}=a)=(1-q_p)^j\binom{j+a-1}{a}q_p^a,\qquad
\lambda_{p,j}=\mathbf E Z_{p,j}=\frac{j q_p}{1-q_p}.
\tag{3}
$
The ratio of the masses at $a$ and $a-1$ is $q_p(j+a-1)/a$. Thus a mode is $m_{p,j}=\lfloor (j-1)q_p/(1-q_p)\rfloor$, the larger one when there is a tie. In particular,
$
0\le\lambda_{p,j}-m_{p,j}\le 1+\frac{q_p}{1-q_p}\ll_\rho1 .
\tag{4}
$

## 2. Tail modal cost

For $j\to\infty$, set $V=j^{1/\rho}$ and $S(j)=V/\log V$. For $0<\epsilon<1/2$ fixed and $b(u)=-\log\max_a\Pr({\rm Poi}(u)=a)$, put
$
B_\epsilon=\int_\epsilon^\infty b(y^{-\rho})\,dy,\qquad B=\int_0^\infty b(y^{-\rho})\,dy .
$
Then
$
\sum_{p>\epsilon V}-\log\Pr(Z_{p,j}=m_{p,j})
=(B_\epsilon+o_\epsilon(1))S(j).
\tag{5}
$
For $\epsilon\le p/V\le T$ with $T$ fixed, $q_p=(p/V)^{-\rho}/j$; both the negative-binomial and corresponding Poisson modes are bounded by a constant depending on $\epsilon$. On these finitely many possible index values, (3) converges uniformly to the Poisson masses of means $(p/V)^{-\rho}$: use $(1-q_p)^j=e^{-j q_p}(1+O_\epsilon(j^{-1}))$ and
$\binom{j+a-1}{a}q_p^a=(j q_p)^a\prod_{h=0}^{a-1}(1+h/j)/a!$.
The maximum masses are bounded below by their zero masses on this compact window, so the logarithms also converge uniformly. The prime number theorem then gives the Riemann-sum limit on $[\epsilon,T]$ with measure $(\log V/V)\sum_p\delta_{p/V}$. For $p>TV$, the negative log of the modal mass is at most the negative log of the zero mass, namely $-j\log(1-q_p)\ll j p^{-\rho}$. Partial summation over primes bounds this portion by $O(S(j)T^{1-\rho})$ for $T\ge1$. Thus take $j\to\infty$ at fixed $\epsilon,T$, then $T\to\infty$. The integral near zero converges because $b(u)=O(\log(2+u))$ at infinity by Stirling, and the integral at infinity converges because $b(u)=u$ for $0\le u\le1$. Hence $B_\epsilon\uparrow B$ as $\epsilon\downarrow0$.

## 3. Lower bound: take every mode except at the prime 2

Take $j_0=\lfloor2\ell/\mu\rfloor$ and use $j=j_0$ in this section. Let $n_0=\prod_{p\ne2}p^{m_{p,j}}$, a finite product. The event taking all these modes has probability equal to the product of their masses by independence and continuity under decreasing finite-coordinate conditions; the negative logs are summable since the modal mass is at least the zero mass and $\sum_p q_p<\infty$.

For the head $p\le\epsilon V$ (omitting $2$), the negative log of each modal mass is at most the Shannon entropy: the self-information at any value is at least the negative log of its modal mass. For a nonnegative integer variable of mean $\lambda$, comparison with the geometric law of that mean gives entropy at most $(1+\lambda)\log(1+\lambda)-\lambda\log\lambda\le1+\log(1+\lambda)$. By (3) and $p<V$, the head modal costs sum to at most
$
O_\rho\left(\sum_{p\le\epsilon V}(1+\log(V/p))\right)
=O_\rho\left(\epsilon(1+|\log\epsilon|)S(j)\right),
\tag{6}
$
with the final constant independent of $\epsilon$ for sufficiently large $j$ at fixed $\epsilon$. Indeed, set $R=\epsilon V$, use $\pi(R)\ll R/\log R$, and $\sum_{p\le R}\log(R/p)=\int_2^R\pi(u)\,du/u\ll R/\log R$, with $\log R\ge\tfrac12\log V$ eventually.

All modes lie at or below their means. The loss in log size, ignoring the reserved prime, satisfies
$
0\le\sum_{p\ne2}(\lambda_{p,j}-m_{p,j})\log p\ll_\rho V.
\tag{7}
$
For $p\le C V$, use (4) and $\sum_{p\le CV}\log p=O(V)$. For $p>CV$ with any sufficiently large fixed $C$, the mean is below 1 for large $j$, the mode is 0, and the sum is $O(j\sum_{p>CV}p^{-\rho}\log p)=O(V)$. The unrestricted log-product mean is $j\mu/2=\ell+O(1)$. Therefore $a=\lfloor(\ell-\log n_0)/\log2\rfloor$ satisfies $a=\lambda_{2,j}+O_\rho(V+1)$, is nonnegative for large $j$, and gives $n=2^a n_0\in(X/2,X]$.

To bound the cost at 2, hold $q=q_2$ fixed and write $z=a/j$, $z_*=q/(1-q)>0$. Stirling in (3), using $\binom{j+a-1}{a}=\frac{j}{j+a}\binom{j+a}{a}$, gives its log probability as
$
j\bigl(\log(1-q)+z\log q+(1+z)\log(1+z)-z\log z\bigr)+O_\rho(\log j).
$
The bracket and its derivative both vanish at $z_*$, and its second derivative is bounded near $z_*$. Since $a-\lambda_{2,j}=O(V)$ and $V=o(j)$, the negative logarithmic cost is $O_\rho(V^2/j+\log j)=o(S(j))$. By (2), one term of the mixture suffices for the lower bound
$
\log\max_{n\le X}K(n)\ge
\rho\ell-\left(B_\epsilon+O_\rho(\epsilon(1+|\log\epsilon|))+o_\epsilon(1)\right)S(j_0).
\tag{8}
$

## 4. Upper bound: discard the unbounded lengths, then center the largest term

For all $n\le X$, the event $N_j=n$ requires at most $\ell/\log2$ of the $D_i$ to be nonunits. That count is ${\rm Bin}(j,1/2)$ since $\Pr(D_i=1)=1/2$. Thus for $j>J=\lceil8\ell/\log2\rceil$, $\Pr(N_j=n)\le e^{-c j}$ by a binomial lower-tail bound, uniformly in $n$. Summing this tail gives $O(e^{-c'\ell})$. In particular $K(n)n^{-\rho}=O(1+\ell)$ uniformly for $n\le X$ by (2).

Choose $n\le X$ attaining the maximum, and $j_*\le J$ maximizing $\Pr(N_j=n)$ on this finite range. From (8) at one fixed $\epsilon$, the preceding crude bound, and (2),
$
\log n=\ell-O(S(j_0)),\qquad
\Pr(N_{j_*}=n)\ge e^{-O(S(j_0))}.
\tag{9}
$
For the second relation, $K(n)n^{-\rho}\ge e^{-O(S(j_0))}$; the tail just bounded is exponentially smaller, and taking the largest of $O(1+\ell)$ terms loses only $O(\log\ell)=o(S(j_0))$ in the logarithm. For a fixed $\delta>0$, any $j\le J$ with $|\log n-j\mu/2|\ge\delta\ell$ has $\Pr(N_j=n)\le 2e^{-c_\delta\ell}$. This is the Chernoff estimate from $\log\mathbf E \exp(u(\log D-\mu/2))=O(u^2)$ for small real $u$, using $j=O(\ell)$. It contradicts (9) for $j_*$, so $j_*/j_0\to1$. For this $j_*$ the probability of any integer product is at most the product of all tail modal masses. Apply (5) and put back only the $O(1+\ell)$ factor and the exponentially small tail:
$
\log\max_{n\le X} K(n)\le \rho\ell-(B_\epsilon+o_\epsilon(1))S(j_0).
\tag{10}
$
Here $S(j_*)/S(j_0)\to1$, and $e^{-c'\ell}$ remains negligible compared with $e^{-(B_\epsilon+o_\epsilon(1))S(j_0)}$.

## 5. Constant and scope

First take $X\to\infty$ with $\epsilon$ fixed, then $\epsilon\downarrow0$ in (8) and (10); the normalized loss converges to $B$. For $u>0$ not an integer, $b'(u)=\{u\}/u$, where braces denote fractional part. With $s=1/\rho$, the substitution $u=y^{-\rho}$ and integration by parts (the linear and logarithmic bounds give zero boundary terms) show
$
B=\frac1\rho\int_0^\infty b(u)u^{-s-1}\,du
 =\int_0^\infty\{u\}u^{-s-1}\,du=-\frac{\zeta(s)}s .
$
The last fractional-part identity follows from
$\zeta(s)=s/(s-1)-s\int_1^\infty\{u\}u^{-s-1}\,du$ and the integral on $(0,1)$; it also shows $B>0$. Since $S(j_0)\sim\rho(2/\mu)^{1/\rho}\ell^{1/\rho}/\log\ell$, this is (1) with the same constant as the companion manuscript. In particular the source of the factor $2^{1/\rho}$ here is the center $j_0\sim 2\ell/\mu$, not a factor in the Poisson mean of an individual prime. This proof does not use or claim independence of prime exponents for the distribution of a single fixed-$\Omega$ block.

[1] Marc Deléglise, Mohand-Ouamar Hernane, and Jean-Louis Nicolas, [Grandes valeurs et nombres champions de la fonction arithmétique de Kalmár](https://arxiv.org/abs/math/0702222), J. Number Theory 128 (2008), 1676–1716. The $\tau_j$ formula is (1.4) in the arXiv preprint; the published version p. 1715, §6, open problem 2 asks for a common constant through strict champions.
