# Exact interval counts and estimates across every tensor split

[Proposition 110](AllCuts.md) allowed arbitrary splits of several multiplier coordinates but tested only a subset of the original pairs. We now use an independent additive coordinate as well. This gives **exactly the original inner product**, and we can bound both centered arrays across every split using classical estimates. In particular no Karalis–Cleveland estimate, no zero-free half-plane and no deletion of targets are needed here.

Use $N$ even, $I=[N/3,2N/3]\cap\mathbb Z$, $L=\log N$ and $S=\mathfrak S(N)$. Use counting probability on $I$ and on all product spaces. Write
$$
 \Lambda_*(n)=\mathbf1_{n\ {\rm prime}}\log n,\qquad
 G(N)=\sum_{n\in I}\Lambda_*(n)\Lambda_*(N-n),\qquad
 F_w(n)=\mathbf1_{P^-(n)>w}\prod_{\ell\le w}(1-1/\ell)^{-1}.
$$
Here $\ell$ denotes primes.

**Theorem 111.** Fix $s\ge1$ and $A>0$. For each sufficiently large even $N$ there is an explicit isometry $\mathcal L$ from functions on $I$ into real arrays on $s+2$ independent integer coordinates, all of polynomial size. For a sufficiently large fixed $B=B(A,s)$ put $w=L^B$ and
$$
 R(n)=\mathbf1_I(n)(\Lambda_*(n)-F_w(n)),\qquad
          X=\mathcal L R,\quad Y=\mathcal L(R(N-\cdot)).
$$
The following hold.
* Across **every** nonempty proper subset of the coordinates versus its complement, the operator norms of both $X,Y$ as kernels on probability spaces are $O_{s,A}(L^{-10A-10})$.
* Apply up to $L^A$ deletions as in Proposition 110, each time choosing an arbitrary nonempty proper coordinate subset and removing an orthogonal projection of rank at most $L^A$ on that subset, extended by the identity on the other coordinates. Let the resulting operators be $\mathcal U$ on $X$ and $\mathcal V$ on $Y$. The choices can be different for each array, adaptive and in any order. Then
$$
 \begin{split}
     \|X\|_2^2=\|Y\|_2^2&=L+O_{s,A}(\log L),\\
     \|X-\mathcal U X\|_2+\|Y-\mathcal V Y\|_2&\ll_{s,A}L^{-A-2},\\
     \langle\mathcal U X,\mathcal V Y\rangle
                     &=\frac{G(N)}{|I|}-S+O_{s,A}(L^{-A}).            \tag{1}
 \end{split}
$$

Consequently if $G(N)=0$, the negative inner product $-S$ must persist up to the stated error on the entire interval under all these operations. Small operator norms on the individual cuts are compatible with this conclusion. A uniform estimate $\langle\mathcal U X,\mathcal V Y\rangle\ge -(1-\delta)S$ with any fixed $\delta>0$ for one such choice at each sufficiently large even $N$ would give $G(N)>0$. We do not have that estimate.

## 1. The exact change of variables

Let $Z=N^{1/(s+1)}$ and take $\xi>0$ with $(1+\xi)^s<1.01$. The independent uniform integer coordinates are
$$
   Z<a_i\le(1+\xi)Z\ (1\le i\le s),\qquad
   h\in\mathcal H=(Z/6,3Z/4]\cap\mathbb Z,\qquad
   1\le b\le M=\lfloor N/10\rfloor.
$$
Put $a=\prod_i a_i$, $n=b+ah$. Given $a$ and any $v\in I$, the number of lifts $(b,h)$ of $v$ is
$$
        k_a(v)=\#\{1\le b\le M:b\equiv v\bmod a\}
                                   =M/a+O(1).
$$
Indeed $(v-b)/a$ automatically lies in the $h$-range if integral, as $(1/3-1/10)/1.01>1/6$. In particular $k_a(v)\gg Z$. Set
$$
       (\mathcal L f)(\mathbf a,h,b)
         =\mathbf1_I(n)\left(\frac{M|\mathcal H|}{|I| k_a(n)}\right)^{1/2}f(n).
                                                                    \tag{2}
$$
Use zero outside $I$. Summation over the lifts proves the isometry even conditional on any fixed multiplier tuple. In particular
$$
       \langle\mathcal L\Lambda_*,\mathcal L(\Lambda_*(N-\cdot))\rangle
                              =G(N)/|I|
$$
exactly. For operator estimates we may replace the factor in parentheses to power $1/2$ by $(a|\mathcal H|/|I|)^{1/2}$, a bounded product of separated factors, with uniform error $O_s(Z^{-1})$. Hence it suffices to estimate the arrays $R(b+ah)$ and $R(N-b-ah)$.

## 2. A classical Fourier bound

We give the needed details on the quantitative choice of the sieve limit. Given any fixed $C>1$, a sufficiently large fixed $B$ gives, also for any larger fixed $B$,
$$
   \sup_{J,\alpha}\left|\sum_{n\in J}R(n)e(\alpha n)\right|
                              \ll_{C,B} N L^{-C}.                     \tag{3}
$$
Here $J$ ranges over intervals in $I$, $\alpha$ is real and $e(x)=\exp(2\pi i x)$. The reflected sequence has the same property.

Choose $K>4C+60$ and $B>2K$. Approximate $\alpha$ by a reduced $c/q$ with $q\le NL^{-K}$ and $|\alpha-c/q|\le 2 L^K/(qN)$, using the integer part of $NL^{-K}$ in Dirichlet approximation so the error is also at most $1/q^2$. For $q\le L^K$, [Siegel–Walfisz](https://kskedlaya.org/ant/chapter-11.html) gives the expected sum of $\Lambda_*$ in every reduced class, with arbitrary log savings. In the unreduced classes the prime sum on $I$ vanishes. For $F_w$ the comparison is identical. All primes of $q$ are at most $w$. In each reduced class omit those primes from inclusion-exclusion. The expected density there after the Euler normalization, per integer of the entire interval, is
$$
               c_w q^{-1}\prod_{\ell\le w,\ \ell\nmid q}(1-1/\ell)
                        =1/\phi(q),\qquad c_w=\prod_{\ell\le w}(1-1/\ell)^{-1}.
$$
Truncating at adjacent orders near $C'\log L$ for sufficiently large fixed $C'$ saves arbitrary prescribed log powers, since the sum of densities is $O_B(\log\log L)$ and the total number of divisors retained is $N^{o(1)}$. The unreduced sums are zero. Sum the errors over the classes and use partial summation to introduce $e((\alpha-c/q)n)$, costing at most another $O(L^K)$.

For $q>L^K$ the [Vinogradov–Vaughan prime sum bound](https://jordanbell.info/LaTeX/mathematics/vinogradov-estimate/) is
$$
       \ll (Nq^{-1/2}+N^{4/5}+\sqrt{Nq})L^4 .
$$
Use partial intervals by subtraction and remove proper powers at cost $O(\sqrt N L^2)$. For $F_w$ expand the same truncation, bounding the absolute remainder by the next nonnegative inclusion-exclusion sum. Its total over $I$ is negligible to the prescribed accuracy. By the geometric sum bound the retained terms cost
$$
       \ll c_w\sum_{d\le D}\min(N/d,1/\|\alpha d\|),
                  \qquad D=w^{O_{C,B}(\log L)}=N^{o(1)},
$$
where $\|\cdot\|$ is distance to the nearest integer. In blocks of $\lfloor q/2\rfloor$ consecutive values of $d$, the points $\alpha d$ have spacing at least $1/(2q)$ modulo one. The first such block also stays that far from zero. Thus each block costs $O(q\log q)$ apart from at most one term in each later block, for which use $N/d$. Their total gives
$$
                 \ll c_w\big((q+D)\log(2q)+(N/q)\log(2D)\big),
$$
sufficient by the two bounds on $q$. This proves (3).

## 3. Shifts created by a split

Let $f$ be either sequence in (3), extended by zero, and put
$$
             E(d)=\sup_J\left|\sum_{n\in J} f(n)f(n+d)\right|.
$$
For every fixed $C_1>0$ we can take $B$ so large that
$$
           \sum_{0<|d|\le 2N}\tau_{s+2}(|d|) E(d)
                  \ll N^2L^{-C_1}                                    \tag{4}
$$
with $d=0$ omitted. Here $\tau_j$ counts ordered factorizations into $j$ positive integers. To prove the estimate take all intervals in a binary partition tree of $[1,2^{\lceil\log_2 N\rceil}]$. For one such interval $J$ Parseval bounds the sum of squared correlations over $d$ by
$$
                  \|\widehat f\|_\infty^2\sum_{n\in J}|f(n)|^2 .
$$
Any interval uses $O(L)$ tree intervals, while the sum of the last factors over the tree is $O(L\|f\|_{\ell^2}^2)$. Consequently $\sum_d E(d)^2\ll L^2\|\widehat f\|_\infty^2\|f\|_{\ell^2}^2$, using the unnormalized sums in this paragraph. Now apply Cauchy, (3), $\|f\|_{\ell^2}^2\ll NL^2$, and $\sum_{j\le2N}\tau_{s+2}(j)^2\ll_s NL^{O_s(1)}$. The latter follows by $\tau_k^2\le\tau_{k^2}$ and the elementary harmonic bound. This proves (4).

Take any split of the coordinates into two nonempty sets. The side missing $b$ consists of $k$ multiplicative coordinates among $a_1,\ldots,a_s,h$, where $1\le k\le s+1$. Denote their tuple by $\mathbf u$ and their product by $u$. Write $\mathbf v$ for the remaining multiplicative coordinates, $v$ for their product, with empty product one. This treats $h$ exactly like any of the other factors. Put $U=Z^k$, $V=Z^{s+1-k}$, so $UV=N$. There are $\asymp_s U$ and $\asymp_s V$ tuples respectively, and all products have their corresponding orders of magnitude.

For arbitrary weights $|\alpha(\mathbf u)|,|\beta(\mathbf v,b)|\le1$, Cauchy gives
$$
 \begin{split}
  |\mathbb E \alpha(\mathbf u)\beta(\mathbf v,b) f(b+uv)|^2
       &\le \mathbb E_{\mathbf v,b}
                     |\mathbb E_{\mathbf u}\alpha(\mathbf u) f(b+uv)|^2\\
       &\ll_s \frac1{U^2VN}\sum_{\mathbf u,\mathbf u',\mathbf v}
                                                E((u'-u)v).          \tag{5}
 \end{split}
$$
The last line follows by summing first over the whole interval of $b$ after expansion. The number of pairs of tuples giving the same product $u$ is $\ll_s U L^{O_s(1)}$ by the divisor second moment. Since $E(0)\ll NL^2$, the equal-product contribution is $\ll_s L^{O_s(1)}/U$.

For any fixed nonzero difference $e=u'-u$ there are still $\ll_s U L^{O_s(1)}$ such pairs by Cauchy on the two translated multiplicity sequences. Thus for fixed $d\ne0$ the number of triples with $(u'-u)v=d$ is at most
$$
                  \ll_s U L^{O_s(1)}\tau_{s+2}(|d|),
$$
by factoring $|d|$ into $|e|$ and the remaining coordinates. All differences have magnitude at most $2N$. By (4) and $UV=N$ the nonzero contribution to (5) is $\ll_s L^{O_s(1)-C_1}$. Since $U\ge Z$, by taking the constants successively large we obtain any prescribed fixed inverse log power in the original bilinear average.

The same assertion holds with the separated factor from (2) and its $O_s(L/Z)$ remainder. To pass to probability $L^2$ operator norm, truncate both unit $L^2$ test functions at height $L^J$ for $J=10A+15$. Each tail has $L^1$ norm at most $L^{-J}$, so the tails cost $O_s(L^{1-J})$. Use the estimate just proved with saving $L^{-4J}$ on the bounded part. This proves the first assertion of the theorem.

## 4. The inner product

It remains to compute three one-prime or integer means on $I$. We have
$$
  \mathbb E_I F_w(n)=1+O(L^{-A-5}),\qquad
  \mathbb E_I F_w(n)F_w(N-n)
    =\mathbb E_I F_w(n)\Lambda_*(N-n)+O(L^{-A-5})
    =S+O(L^{-A-5}).                                                    \tag{6}
$$
For the integer means use the truncation of Section 2 on one or two root classes at each prime. The pair has one forbidden class at primes dividing $N$ and two elsewhere. For the second equality involving a prime variable use [maximal Bombieri–Vinogradov](https://kskedlaya.org/ant/chap-bombieri.html) on the prime $p=N-n$. At a prime $\ell\le w$ missing $N$ it avoids the reduced residue $N\bmod\ell$ with model probability $1-1/(\ell-1)$, and at a prime dividing $N$ there is no restriction. In the truncation each modulus $d\le w^{O_{A,B}(\log L)}$ coprime to $N$ requires one prime progression, so the total error saves any desired power of $L$. The normalized Euler products in both computations equal the same truncated singular series. The omitted factors are $1+O(L/w)$ in product. Enlarge $B$ if necessary. Also $\mathbb E_I\Lambda_*^2=L+O(1)$ and $c_w=O_B(\log L)$, giving the norms in (1).

The isometry now gives $\langle X,Y\rangle=G(N)/|I|-S+O(L^{-A-5})$. For each projection of rank $r$ on one side of a split the removed component of the **original** tensor has norm $\ll\sqrt r\, L^{-10A-10}$ by the operator estimate. The telescope of [Proposition 110, Section 3](AllCuts.md#3-simultaneous-deletion-of-directions) bounds the total change by $O(L^{3A/2-10A-10})$ on each array. Apply Cauchy to conclude (1).

The argument does not gain a small factor on $\langle X,Y\rangle$ itself. In particular the proof of the operator estimates would work with $Y=X$, in which case the inner product is of order $L$. What remains to be used is the specific relation between the two arrays under the reflection.
