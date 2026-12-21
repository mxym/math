# What an interval without sums would force on products of four or more primes

Suppose $x\to\infty$ along a sequence, $L=\log x$ and
$$
      L\log L=o(H),\qquad H\le L^3,\qquad
      (x,x+H]\ \text{contains no sum of two odd primes}.              \tag{1}
$$
Let $\ell=\log(1+H/x)$ and define
$$
 E=\{0<y<x:(y,e^\ell y]\text{ contains no odd prime}\},\qquad
 e=|E|/x\ge1/2
$$
by reflection. Take smooth $g\ge0$ supported inside $(0,1)$ with integral 1. For products of primes use the functions $Z_s$ of [Theorem 116](ProductVariance.md), now with this $\ell$. For a fixed $j$, compact smooth $s_j$ selects the proportions of the prime factors of a product with $j+1$ factors, one of them distinguished. A fully symmetric test is evaluated at $(1-\sum t_i,t_1,\ldots,t_j)$. As in (13) there, repeated factors and proper prime powers have negligible first moment for each such fixed test.

**Proposition 117.** Under (1) it is impossible that for every fixed $j\ge3$ and every such fully symmetric test one has
$$
                 \frac1{ex}\int_E Z_s(y)\,dy=m(s)+o(1).              \tag{2}
$$
This part is unconditional. A complete loss of primes in half the windows cannot be balanced by changing just the distributions of semiprimes and three-prime products.

There is a further restriction under RH if $H/L^2\to c>0$. In the notation below, the discrepancy densities must have finite total squared norm, at most $2\int g^2/c$. In particular a fixed nonzero excess on all semiprime proportions, even just near the face with a very small factor, is excluded. The argument does not prove that the discrepancies at higher ranks vanish.

## 1. Conditional densities

Use the fully symmetric measures at total mass $T>0$
$$
 d\lambda_{k,T}=\frac{dt_1\cdots dt_{k-1}}{k!\prod_{i=1}^k t_i},
 \qquad t_i>0,\qquad t_k=T-\sum_{i<k}t_i ,
$$
with mass $1/T$ at rank 1. Write $\lambda_k=\lambda_{k,1}$.

For every fixed compact test the full mean with $0<y<x$ is $m(s)+o(1)$. Indeed integrate over starts first. The inner weight contributes $1/x$ per coefficient away from the upper boundary, since $dy/(\ell y)$ gives the window coordinate. Sum $\Lambda(n_0)$ by the prime number theorem up to $x/(n_1\cdots n_j)$, which is at least a fixed power of $x$, and then sum the remaining factors harmonically. The boundary terms at $x$ cost $o(1)$ by crude divisor counting. The same calculation up to $\rho x$ gives $\rho m(s)+o(1)$ for fixed $\rho>0$.

Since $e\ge1/2$, every nonnegative test on $E$ has conditional mean between zero and twice the full mean. Passing to a subsequence on compact subsets of the simplices therefore gives measurable, fully symmetric $D_k$, with
$$
 -1\le D_k\le1,\qquad D_1=-1,\qquad
 \frac1{ex}\int_E Z_s(y)\,dy-m(s)
      \longrightarrow \sum_{k\ge1}\int s_{k-1}D_k\,d\lambda_k          \tag{3}
$$
for finite families of fully symmetric compact tests. This follows by vague compactness and absolute continuity of the limiting measures, or diagonal extraction on countable dense test sets. At rank 1 the prime contribution is zero on $E$ and proper powers are negligible. Equation (2) says $D_k=0$ for all $k\ge4$.

If RH holds and $H/L^2\to c>0$, then
$$
                         \sum_k\int |D_k|^2\,d\lambda_k
                                  \le 2\int g^2/c.                    \tag{4}
$$
To prove it, pair $Z_s-m(s)$ with $\mathbf1_E/e-1$ in measure $dy/x$. This test has squared norm $1/e-1\le1$. On $[\rho x,x]$ use (3) of Theorem 116, valid unchanged for $H/L^2\to c>0$. The omitted part is $O_s(\rho)+o(1)$ by the full mean bound applied to absolute coefficients. Let $\rho\downarrow0$. The right side of (3) is thus bounded in absolute value by $(2\int g^2/c)^{1/2}\|s\|$, by (2) of that theorem. This proves (4) by duality. For example $\lambda_2$ has density $dt/(2t(1-t))$, which explains the restriction on semiprimes. In the exact alternating parity model the discrepancy at rank 2 would be $+1$ everywhere.

## 2. Removing up to two marked primes

Suppose henceforth $D_k=0$ for $k\ge4$. For $b=0,1,2$ mark $b$ distinct prime factors with exponents $\mathbf u=(u_1,\ldots,u_b)$ of total $m<1/2$. For almost every such vector and smooth $f$ compactly supported on the right below $1/2-m$,
$$
       \sum_{k=1}^{3-b}\int J_f(\mathbf t)D_{k+b}(\mathbf u,\mathbf t)
                                     \,d\lambda_{k,1-m}(\mathbf t)=0.  \tag{5}
$$
Here $J_f$ is the alternating subset sum from Section 3 of Theorem 116, evaluated on the residual entries without rescaling. We give details because a value condition at the marked primes alone would not imply (5).

Take a smooth compact test $A(\mathbf u)$ with the marked entries bounded below by $\delta>0$, and $m+\sup\operatorname{supp}f<\theta<1/2$ throughout its support. Use the statistic
$$
       B(n)=\sum_{p_1\cdots p_b\mid n}^{*}
              A(\log p_1/L,\ldots,\log p_b/L)S_f(n/(p_1\cdots p_b)),
$$
where the star means ordered distinct primes. With no marks use $S_f(n)$. This is a divisor sum of level $x^\theta$ with bounded coefficients, because a divisor has a bounded number of prime factors above $x^\delta$. It satisfies (8) of Theorem 116 for both exponents 1 and 2. In fact there are boundedly many assignments for each $n$. For each fixed marked product $P$ use that proof on $n/P\asymp x/P\ge x^{1/2}$ up to fixed factors, then sum with weights $1/P$, of bounded total by Mertens. The proof of the small-prime estimate there applies with the cutoff for the exact power at $(x/P)^{1/2}$ and $\eta<\min(\delta,1/8)$. In both uses the log scale of the test remains $L$, comparable to $\log(x/P)$. Hence (9)–(10) of Theorem 116 still hold for this divisor sum, the final error tending to zero by (1). Thus its normalized short-interval statistic is constant up to $o(1)$ in mean square on $[\rho x,x]$.

The constant is bounded independently of $\rho$ by first taking $\rho=1/2$ and using the ordinary first moment. On $(0,\rho x)$ the absolute first moment of the normalized statistic is $O_{A,f}(\rho)+o(1)$. To see this, use the same dyadic first moment bound down to $n\ge x^{.9}$, where $\log(n/P)\gg L$, and count smaller $n$ trivially using the divisor bound. Pairing with $\mathbf1_E/e-1$ now gives zero in the limit, by first sending $x\to\infty$ then $\rho\to0$.

Cut off all the prime factors below $x^\eta$ as in (13) of Theorem 116. The same first moment bound and the uniform bound on the test of $E$ justify removing this cutoff at the end. For squarefree products each marked choice leaves a score $J_f$ on its residual list. Passing to (3) and summing over ordered choices produces $A(\mathbf u)\prod du_i/u_i$ times the expression in (5), since the ordered marks cancel the corresponding part of the factorial. A list consisting only of the marks has total exponent below $1/2$, hence cannot occur in the limiting compact ranges. Only the three indicated ranks survive. Their integrals converge absolutely as the cutoff goes to zero, by the finite difference bound $|J_f(\mathbf t)|\le\|f^{(k)}\|_\infty\prod t_i$. Testing by $A$ gives (5). One can take a common null set using a countable dense family of tests on rational compact ranges.

## 3. The mass contradiction

Taking $b=2$ and $f(0)=1$ in (5) gives $D_3=0$ whenever two entries sum to less than $1/2$. Thus $D_3$ is supported up to null sets on
$$
                  \Omega=\{t_1+t_2+t_3=1,\quad 0<t_i<1/2\}.
$$
Here $\lambda_3(\Omega)<\infty$. For example fixing $t_1=t$ leaves $1/2-t<t_2<1/2$, and the factor $1/t$ is cancelled by the length of this interval near zero. Apply the same argument near either of the other two faces.

For $b=1$, $0<t<1/2$, take $f(0)=1$ with support on the right strictly below $1/2-t$. On the support of $D_3$ the two remaining entries exceed $1/2-t$ and their score is 1. Hence
$$
 \frac{D_2(t,1-t)}{1-t}
        =-\int D_3(t,u,1-t-u)\,\frac{du}{2u(1-t-u)} .                 \tag{6}
$$
In particular $D_2$ is integrable against $\lambda_2$ by integrating the absolute bound in $dt/t$ on $0<t<1/2$. Write $m_k=\int D_k\,d\lambda_k$. Equation (6) integrated with sign gives $m_2=-3m_3$. In (5) with $b=0$ take uniformly bounded smooth tests of value 1 at zero with supports shrinking to zero. By integrability the limiting equation is $-1+m_2+m_3=0$. Thus $m_3=-1/2$.

On $\Omega$ let $r$ count entries above $1/3$. Then $r=1$ or $2$ almost everywhere. By (6) and $D_2\le1$,
$$
       \int_\Omega r(-D_3)\,d\lambda_3
           =\int_{1/3}^{1/2}D_2(t,1-t)\frac{dt}{t(1-t)}\le\log 2 .
$$
Since $-D_3\le1$, it follows that
$$
             1=-2m_3\le\log2+\lambda_3(\Omega\cap\{r=1\}).
$$
Fix the unique entry $a>1/3$ and integrate the next entry from $2/3-a$ to $1/3$. The last measure is
$$
 \int_{1/3}^{1/2}\frac1{a(1-a)}
               \log\frac{1/3}{2/3-a}\,da
       \le \frac34\int_0^1-\log(1-z/2)\,dz
       =\frac34(1-\log2),
$$
using $z=6a-2$ and $1/(a(1-a))\le9/2$. Thus $1\le3/4+(\log2)/4<.924$, a contradiction.

The argument uses the upper bound 1 on the **excess** of each conditional density over its full mean. For a single prescribed sum $N$, restricting one summand to be prime does not give an event of ambient probability at least $1/2$. The same bound on the excess is then unavailable. Within the window problem itself, terms of rank at least four would enter (5) and the deduction of (6) would have to change.
