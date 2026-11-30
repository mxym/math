# Hafner–McCurley (1989): a missing $1/u$ term in a counting integral

This note audits the approximation in §4.3, p. 553, equation (4.9) of [Hafner and McCurley's paper](https://doi.org/10.1016/0196-6774(89)90004-7) ([author-hosted journal pages](https://www.mccurley.org/papers/running.pdf)). The correction concerns a counting function, not a way of finding a factor of an input integer. It gives no new factoring algorithm, bit-time guarantee or operational recommendation.

In §1, $F(x,t,A)$ counts inputs up to $x$ on which a specified method returns the full prime factorization within $t$ charged operations, with probability at least $1/2$ in the randomized case. This is a count of per-input success thresholds, not a worst-case or mean bit running time. The unit is a bounded-size arithmetic operation on $O(\log x)$-bit integers, not one bit operation. The only quantity treated below is $\psi_2(x,y)$, the number of positive integers $n\le x$ with at most one prime factor greater than $y$, **counting multiplicity**.

## 1. The exact coefficient that is missing

Write $\ell=\log x$, $z=\log y$, $u=\ell/z$, $b=\min(z^{-1},\ell^{-1/2})$, and $L=b\ell=\min(u,\sqrt\ell)$. For $2\le y\le x$ define
$
D_y(s)=\prod_{p\le y}(1-p^{-s})^{-1},\qquad
A_y=D_y(1),\qquad F_y(s)=D_y(s)/s,\qquad
I(x,y)=\int_{1-b}^{1}F_y(s)x^s\,ds .
$
For every fixed integer $K\ge1$, as $x\to\infty$, uniformly in $2\le y\le x$,
$
I(x,y)=\frac{x}{\ell}
\left[\sum_{j=0}^{K-1}\frac{a_j(y)}{\ell^j}
+O_K\!\left(A_y\left[\left(\frac{1+z}{\ell}\right)^{\!K}+e^{-L}\right]\right)\right],
\qquad a_j(y)=(-1)^j F_y^{(j)}(1).
\tag{A}
$
In particular,
$
a_0(y)=A_y,\qquad
a_1(y)=A_y\left(1+\sum_{p\le y}\frac{\log p}{p-1}\right).
\tag{B}
$

For $s\in[1-2b,1]$ and $x$ sufficiently large, $s\ge3/4$ and $p^{-s}\le e^2/p$, so
$
|(\log F_y)^{(j)}(s)|
\ll_j 1+\sum_{p\le y}(\log p)^j p^{-s}
\ll_j (1+z)^j\quad(j\ge1).
$
The first inequality follows by differentiating $-\log s-\sum_{p\le y}\log(1-p^{-s})$, because $p^{-s}\le2^{-3/4}$. The second follows by partial summation from $\sum_{p\le v}\log p=O(v)$. Integrating the $j=1$ estimate gives $F_y(s)\ll A_y$ there, since $b(1+z)\ll1$; the product rule then gives $|F_y^{(j)}(s)|\ll_j A_y(1+z)^j$. Apply Taylor's formula to $F_y(1-t/\ell)$ for $0\le t\le L$ and integrate against $e^{-t}\,dt$. Extending the polynomial terms to $t=\infty$ gives $a_j(y)$, since $\int_0^\infty t^j e^{-t}\,dt=j!$. The omitted tails are $O_K(A_y e^{-L})$ inside the brackets: the incomplete gamma polynomial of degree $j$ is multiplied by $((1+z)/\ell)^j$, and $b(1+z)\ll1$. This proves (A).

The prime number theorem with its classical exponential error and the Mertens product give
$
A_y=e^\gamma z(1+O(e^{-c\sqrt z})),\qquad
\sum_{p\le y}\frac{\log p}{p-1}=z+O(1).
$
Now take $z=\ell^{1/3}$, so $u=\ell^{2/3}$. Equations (A)–(B) imply
$
\frac{I(x,y)}{xe^\gamma/u}=1+\ell^{-2/3}+O(\ell^{-1}).
\tag{C}
$
But (4.9) prints only the relative errors $O(\ell^{-1})+O(e^{-\sqrt z})$, both $o(\ell^{-2/3})$ along this sequence. The positive term in (C) is therefore outside its stated error. It comes from the derivative term of the integration by parts displayed immediately below (4.9); the bound there $F_y'=O(z^2)$ contributes a relative $O(z/\ell)$, not $O(1/\ell)$. The correction is to this remainder statement, not to the earlier leading-scale theorems. When $y$ stays fixed, the right leading coefficient of $x/\ell$ is $A_y$ itself, e.g. $A_2=2$ and $A_3=3$.

## 2. An independent bound for the actual input count

One can transfer (A) to $\psi_2$ in the small-$y$ regime without using the contour result in Theorem 4.2. In fact, for $2\le y\le x^{1/4}$ there is an absolute $c>0$ such that
$
\psi_2(x,y)=I(x,y)+O\!\left(x A_y\big(e^{-c\sqrt\ell}+e^{-L/2}\big)\right).
\tag{D}
$
Consequently the expansion in (A), with error $O_K\big(A_y((1+z)/\ell)^K\big)$ inside its brackets, also holds for $\psi_2$ whenever $u\ge C_K\log\ell$ for a sufficiently large fixed $C_K$. The more explicit combined error from (A) and (D) still applies when this asymptotic range condition is not imposed.

To verify (D), let $S_y$ be the set of positive integers with all prime divisors at most $y$. A term counted by $\psi_2$ is either in $S_y$, or uniquely of the form $a p$ with $a\in S_y$ and $p>y$ prime. This is the same combinatorial decomposition as the source's (4.1). The count of the first type is at most $x^{1-b}D_y(1-b)\ll x A_y e^{-L}$. The contribution to the second type from $a>\sqrt x$ is bounded by
$
x\sum_{\substack{a>\sqrt x\\a\in S_y}}\frac1a
\le x^{1-b/2}D_y(1-b)\ll x A_y e^{-L/2}.
$
On the integral side, expand $D_y(s)=\sum_{a\in S_y}a^{-s}$ on the real interval; the series is nonnegative and convergent. For $a>\sqrt x$ the same inequality gives $x^{-b/2}D_y(s-b)\ll A_y e^{-L/2}$ for the tail of this series, so its integral contributes $O(x A_y e^{-L/2})$.

For $a\le\sqrt x$, put $Y=x/a\ge\sqrt x$. The contribution to the count is $\pi(Y)-\pi(y)$, and the contribution to the integral is $\operatorname{li}(Y)-\operatorname{li}(Y^{1-b})$. Here $\operatorname{li}$ can be defined with any common fixed lower endpoint greater than 1. The cumulative cost of the $\pi(y)$ subtraction in this head is at most $y\sqrt x\le x^{3/4}$; the truncated $\operatorname{li}$ terms are bounded in sum by $O(x^{1-b}D_y(1-b)/\ell)$. The error in replacing $\pi(Y)$ by $\operatorname{li}(Y)$ is at most $O(x e^{-c\sqrt\ell}\sum_{a\in S_y}1/a)=O(x A_y e^{-c\sqrt\ell})$. These errors give (D).

## 3. Polynomial coefficients and their domain

The exact finite coefficients $a_j(y)$ are step functions of $y$. The polynomial approximation suggested after (4.9) is best read as a large-$y$ description. For each fixed $j\ge1$, put $G(t)=t\zeta(1+t)$, continued at $t=0$ with $G(0)=1$, and define
$
\kappa_j=(j-1)!+(-1)^j(\log G)^{(j)}(0).
$
Then, as $y\to\infty$,
$
(-1)^j(\log F_y)^{(j)}(1)=z^j/j+\kappa_j+O_j(e^{-c_j\sqrt z}).
\tag{E}
$
In particular $\kappa_1=1-\gamma$. Multiplying the complete exponential Bell polynomial in the quantities in (E) by $A_y$ expresses $a_j(y)$ exactly before approximation. Thus $a_j(y)$ is approximated, with error $O_j(e^{-c'_j\sqrt z})$ for some $c'_j>0$, by the polynomial
$
e^\gamma z\cdot \mathcal B_j\left(z+\kappa_1,z^2/2+\kappa_2,\ldots,z^j/j+\kappa_j\right),
$
where $\sum_{j\ge0}\mathcal B_j(w_1,\dots,w_j)t^j/j!=\exp(\sum_{j\ge1}w_jt^j/j!)$. Its leading coefficient after removing the common $e^\gamma$ is the $c_j$ generated in the original paper. At fixed $y$, (A) must retain the finite Euler factors; for varying $y$, there is also an error for replacing them by their polynomial approximants.

For (E), the logarithmic derivative of the product gives $(j-1)!+\sum_{p\le y}\sum_{r\ge1}r^{j-1}(\log p)^j/p^r$. Restricting to $p^r\le y$ changes this sum by $O_j(z^j/\sqrt y)$: for $p>\sqrt y$ sum the tail starting at $r=2$, and for $p\le\sqrt y$ start at the first $r$ with $p^r>y$ and use the geometric tail. The resulting sum is $\int_0^z v^{j-1}\,dH(v)$, where $H(v)=\sum_{n\le e^v}\Lambda(n)/n$. Partial summation with the prime number theorem shows $H(v)=v+c_0+O(e^{-c\sqrt v})$. The signed measure $d(H(v)-v)$ therefore has convergent integrals against every fixed power of $v$, interpreted as limits of truncations, with exponentially small tails after shrinking $c$. Its Laplace transform for $t>0$ is
$
-\frac{\zeta'(1+t)}{\zeta(1+t)}-\frac1t=-(\log G)'(t).
$
For $k=j-1$, integration by parts gives the transform's $k$th signed derivative as
$
\int_0^\infty e^{-tv}v^k\,d(H(v)-v)
=c_0\mathbf 1_{\{k=0\}}-\int_0^\infty(H(v)-v-c_0)(e^{-tv}v^k)'\,dv.
$
The right side converges as $t\downarrow0$, by the decay of $H(v)-v-c_0$, to the same value as the unweighted truncated integrals. Hence this integral is $(-1)^j(\log G)^{(j)}(0)$ at $t=0$, proving (E) including the constants. The product estimate for $A_y$ used above follows from partial summation of the same effective prime number theorem and the constant in [Mertens' product formula](https://gdz.sub.uni-goettingen.de/id/PPN243919689_0078?tify=%7B%22view%22%3A%22info%22%2C%22pages%22%3A%5B50%5D%7D).

## Scope and checks

[Knuth–Trabb Pardo](https://doi.org/10.1016/0304-3975(76)90050-5) treated the limiting distribution and its expansions; [Bach–Peralta](https://cr.yp.to/bib/1996/bach-semismooth.pdf) and [Bach–Sorenson](https://arxiv.org/abs/1301.5293) use the corresponding semismooth counting framework. [Tenenbaum](https://doi.org/10.1093/qjmath/51.3.385) treats higher-order expansions for ranked large prime factors with a distinct-prime convention. This note claims only a source-specific correction, the above derivation of its exact coefficients and a direct justification of the count in the stated range, not priority for semismooth asymptotics.

Fixed mathematical checks compared 2,200 prefix counts on integers at most 200 with an independent test for divisibility by two primes above the cutoff (allowing a repeated prime). In addition, 56 derivative coefficients were checked against moments of finite-prime geometric laws and 24 normalized integrals against direct high-precision quadrature. For example, for $y=11,\ \ell=10^6$, $a_1/A_y$ is approximately $3.208920688458$, and $\ell(\ell I/(xA_y)-1)$ is approximately $3.208936030073$. These are checks of mathematical identities, not algorithm performance measurements.
