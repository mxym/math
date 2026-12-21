# A translated target and the diagonal of true prime pairs

Write $T=2N$, $L=\log T$, $I=[N/3,2N/3]$, with $N$ even. Write $\Lambda_*(n)=(\log n)1_{\{n\ \mathrm{prime}\}}$, extended by zero to $n<2$. Use the family $\mathcal A$ from [Proposition 67](SevenShort.md) at **$T$**, with $k\ge7$. Fix $0<\gamma<(k-6)/4$, take the constants of its part 4 and let $B$ be sufficiently large. We use its square estimate (2) and the same hypotheses on the analytic inputs of [Karalis and Cleveland, version 4](https://doi.org/10.5281/zenodo.24915629), abbreviated KC. In particular the results using that square below are conditional on the zero-free half-plane and the specified component estimates.

The change of variables is
$$
       p=T-ah,\qquad q=bh-N,\qquad p+q-N=(b-a)h.                 \tag{1}
$$
For a fixed $b$, the prime test on $q$ is a single function of $h$. On the diagonal it is a different function for each row.

## 1. The prime matrix

For a positive integer $b$ coprime to $T$ consider $a\in\mathcal A$ with $19/20\le b/a\le21/20$. Put
$$
 \begin{split}
 K_{ab}&=\sum_{h\ge1}1_I(T-ah)\Lambda_*(T-ah)\Lambda_*(bh-N),\\
 D&=(2b-a)N,\qquad
 S_{ab}=\mathfrak S(D)
   \prod_{\ell\mid ab,\ \ell\nmid D}\frac{\ell-1}{\ell-2}
   \prod_{\ell\mid(a,b)}\frac{\ell}{\ell-1},\\
 E_{ab}&=K_{ab}-|I| S_{ab}/a,\qquad
 \mathfrak S(D)=2\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
             \prod_{\ell>2,\ \ell\mid D}\frac{\ell-1}{\ell-2}.
 \end{split}                                                   \tag{2}
$$
Here and below products indexed by $\ell$ are over primes. In this range $N/4<q<4N/5$ apart from possible endpoint equality, and $D>0$. The last product in $S_{ab}$ is essential when $a=b$.

**Proposition 68.** With the inputs just specified, uniformly in $b$ and any subset $U$ of the indicated rows, write $s=\sum_{a\in U}1/a$. For $d_1=2\gamma+1$,
$$
 \sum_{a\in U}|E_{ab}|
       \ll N L^{-\gamma}\max(s,L^{-2d_1})^{1/4}.                \tag{3}
$$
Consequently the rows with $|E_{ab}|\ge\lambda N/a$ have reciprocal mass
$$
      \ll L^{-2d_1} + (\lambda L^\gamma)^{-4/3}.                \tag{4}
$$
This holds for choices of $U$ made after observing the matrix. For example for any $\delta,\nu\ge0$ with $\delta+\nu<4\gamma/3$, there is an interval of relative length $\le L^{-\delta}/100$ in which one may specify up to $L^\nu$ columns $b\in\mathcal A$. All but a vanishing fraction of the rows in that interval have the asymptotic formula in (2) simultaneously in all the specified columns. At $k=7$ any $\delta+\nu<1/3$ is possible with suitable $\gamma$. In these cells both entries in (1) are primes for many $h$. This argument permits the loss of every specified diagonal entry.

## 2. Type I, including non-coprime multipliers

Let $z=\exp(L^\zeta)$, $\zeta=1-C$ with $C$ as in Proposition 67. Write $R_z(n)=1_{P^-(n)>z}$, $U_0=V_0=T^{1/10}$, $\nu_z=\mu R_z$ and $c(r)=\sum_{j\mid r,\ j>V_0}\Lambda(j)$. Use the pointwise version of KC (8.1) on $I$,
$$
 R_z(v)\Lambda(v)=B(v)+R(v),\qquad
 R(v)=\sum_{mr=v,\ m>U_0,\ r>V_0}\nu_z(m) R_z(r)c(r),
$$
$$
 B(v)=R_z(v)\left(\sum_{m\mid v,\ m\le U_0}\mu(m)\log(v/m)
        -\sum_{mj\mid v,\ m\le U_0,\ j\le V_0}\mu(m)\Lambda(j)\right).
$$
For every fixed $H$ one has, without the zero hypothesis,
$$
  \sum_h 1_I(T-ah)B(T-ah)\Lambda_*(bh-N)
                 =\frac{|I|}{a}S_{ab}+O_H(N L^{-H}).            \tag{5}
$$
The constants can depend on the fixed exponents of all the logarithmic scales. We give details because ignoring the common factors of $a,b$ would give the wrong diagonal mean.

First take a divisor $t=m$ or $t=mj$, all of whose prime factors exceed $z$. In a sum with $t\mid v$, test the remaining small primes by squarefree $e$ supported on $\ell\le z$. The condition $te\mid T-ah$ is impossible unless $(te,a)=1$. Otherwise it gives one residue for $h\bmod te$, hence one residue for $q\bmod bte$. That residue is a unit precisely when $(te,D)=1$, since $aq\equiv D\bmod te$ and $(N,b)=1$. A nonunit contributes zero for large $N$ since $bte<q$ for the levels below. For the unit residue the integral in $v$ has density $b/(a\phi(bte))$. Relative to $b/(a\phi(b))$ the small prime densities for divisibility are
$$
 g(\ell)=
 \begin{cases}
 0 & \ell\mid aD,\\
 1/\ell & \ell\mid b,\quad\ell\nmid aD,\\
 1/(\ell-1)&\text{otherwise}.
 \end{cases}
$$
This includes $g(2)=0$. The density for the large part is $1_{(t,D)=1}/\phi(t)$.

For precision, truncate inclusion-exclusion for $e$ at adjacent even and odd orders near $K\log L$, using the two Bonferroni inequalities separately for each nonnegative summand before restoring its sign. The product of the first $j$ densities summed over unordered sets of $j$ primes is at most $(\log L+O(1))^j/j!$. Thus the integrated error saves any prescribed power of $L$ by choosing $K$ large. Also $e\le z^{K\log L+2}=T^{o(1)}$ and $bte\le T^{1/4}$ for large $T$. The Bombieri–Vinogradov theorem with a maximum over the endpoint and residue gives $O_H(NL^{-H})$ for the total progression error, with partial summation for the logarithm. Indeed $b$ is fixed, $e$ is determined by the small prime part of $te$, and $\sum_{mj=t}\Lambda(j)\le\log t$, so the coefficient costs $O(L)$ per modulus. Replacing $\Lambda$ by $\Lambda_*$ also fits by the elementary prime power bound summed over $\le T^{1/4}$ moduli. The absolute integral factors to be multiplied by the truncation error are polynomial in $L$, by $\sum_{n\le T}1/\phi(n)\ll L$.

In the resulting large-divisor sums one can replace $1_{(t,D)=1}/\phi(t)$ by $1/t$ with an error smaller than any fixed negative power of $L$. Indeed $t/\phi(t)=1+O(L/z)$ on these rough integers, and $\sum_{\ell\mid D,\ \ell>z}1/\ell\ll L/z$. The two remaining sums in the integrand are
$$
 \sum_{m\le U_0}\frac{\nu_z(m)}m\log(v/m)
 -
 \left(\sum_{m\le U_0}\frac{\nu_z(m)}m\right)
 \left(\sum_{j\le V_0}\frac{\Lambda(j)R_z(j)}j\right)
 =\prod_{\ell\le z}(1-1/\ell)^{-1}+O_H(L^{-H}).
$$
For the last equality, the two sums of $\nu_z(m)/m$ with weights $1,\log m$ are $O_H(L^{-H})$ and $-\prod_{\ell\le z}(1-1/\ell)^{-1}+O_H(L^{-H})$. Use the proof of KC Lemma 8.4 with Dirichlet series $\prod_{\ell\le z}(1-\ell^{-1-s})^{-1}/\zeta_{\rm Riemann}(1+s)$, moving to $-c_*/\log z$ up to height $z$ with small absolute $c_*>0$. Here $\log U_0/\log z=L^C/10$. Equivalently the two coefficients follow from the zero and derivative at $s=0$ with the same truncation error as in that lemma.

Multiplying by $(b/\phi(b))\prod_{\ell\le z}(1-g(\ell))$ gives $S_{ab}$ up to $O_H(L^{-H})$. In particular a common prime contributes $(1-1/\ell)^{-2}$, a divisor of just one multiplier contributes $(1-1/\ell)^{-1}$, and a prime outside $ab$ contributes the ordinary two-root factor or the coincident-root factor according as it misses or divides $D$. The omitted tail is $1+O(L/z)$. This proves (5).

## 3. A square retaining the mass of the rows

For $a\in\mathcal A$, $1\le h\le T$, put
$$
    \mathcal R_{ah}=1_I(T-ah)R(T-ah),\qquad
    Q_{ah}=1_I(T-ah)\Lambda_*(ah-N),
$$
taking the value zero outside the indicated interval. On rows $U\subseteq\mathcal A\cap[Y,2Y]$, $s=\sum_{a\in U}1/a$, and for $|u_a|\le1$, we have
$$
 \left\|\sum_{a\in U}u_a\mathcal R_{a,\cdot}\right\|_2
 \ll \sqrt{NY}\,L^{-1/2-\gamma-\epsilon}
                     \max(s,L^{-2d_1})^{1/4}                     \tag{6}
$$
for some fixed $\epsilon>0$.

To see this, in Proposition 67 (2) take the cell $I$ on $U$ and the singleton $\{T\}$ elsewhere. Give rows outside $U$ zero weight. Their window is $\{0\}$ and is disjoint from every active window. Thus $\upsilon_1$ can be taken to be $\min(1,\max(2^k s,L^{-2d_1}))$ by the formula for $\varpi$, and we can set the upper bound for cell lengths to $T$, giving $\upsilon_2=1$. A scale of the KC partition meeting $[Y,2Y]$ is comparable to $Y$ and there are $O(1)$ such scales. We sum these smooth pieces by the triangle inequality, restoring their bounded normalizing factor.

In one dyadic product box use $\alpha_m=\nu_z(m)1_{(m,T)=1}$ and $\beta_r=R_z(r)c(r)1_{(r,T)=1}/L^{1-C}$, cutting the intervals at $U_0,V_0$. These are the rough coefficients of KC 10.19, with its character hypotheses as in Proposition 67. The terms excluded by the coprimality restrictions cost less than any required power of $L$ in (6). Indeed $T-ah$ then has a prime divisor of $T$ larger than $z$. For each row there are $\ll T L/z$ possible $h$ since $(a,T)=1$. Cauchy and $\sum_{v\le T}\tau^4(v)\ll TL^{15}$ bound the squared row norm of the omitted part by $\ll T L^{10}/\sqrt z$, using $c(r)\le L$. The number of rows is bounded by a fixed power of $L$.

Here $X\asymp T$ in every contributing product box, so there are $O(L)$ such boxes. Taking square roots in Proposition 67 (2), summing and restoring $L^{1-C}$ gives a power $2-C-E/2=-1/2-\gamma-g/4-C$ with $g=(k-6)/4-\gamma>0$. This proves (6).

For (3) the comparable rows fit in one interval $[Y,2Y]$ with $Y\asymp b$. In this range the vector $q_b(h)=\Lambda_*(bh-N)1_{N/4\le bh-N\le4N/5}$ has
$$
       \|q_b\|_2^2\ll N L/\phi(b)\ll (N/Y)L\log L
$$
by the prime number theorem in logarithmic progressions. By (5), $E_{ab}=\langle\mathcal R_{a,\cdot},q_b\rangle+O_H(NL^{-H})$, since $R_z(v)\Lambda(v)$ on $I$ differs from $\Lambda_*(v)$ only on higher powers of primes. Choose the signs in (6) to sum these correlations absolutely and use Cauchy. Summing the error is harmless since $H$ is arbitrary and $|\mathcal A|$ is bounded by a fixed power of $L$. This proves (3). Apply it to the exceptional set itself. If its mass exceeds $L^{-2d_1}$ then $\lambda s\ll L^{-\gamma}s^{1/4}$, giving (4).

Finally $\sum_{\mathcal A}1/a\sim(\log 2)^k$, by Mertens' theorem and the small cost of the primes dividing $T$. Cover the full range by $O(L^\delta\log L)$ multiplicative intervals of relative length at most $L^{-\delta}/100$. One has reciprocal mass $\gg L^{-\delta}/\log L$. Use (4) there with $\lambda=L^{-\eta}$ for $\eta>0$ such that $\delta+\nu<4(\gamma-\eta)/3$, and sum the exceptional masses over columns. Since $S_{ab}$ is bounded below by a positive constant, this proves the asserted simultaneous relative asymptotics. Counting and reciprocal proportions are comparable in this interval.

## 4. A trace condition on any failure of the diagonal

**Proposition 69.** For $U\subseteq\mathcal A$ and real weights $|w_a|\le1$, form the symmetric matrix on the common $h$ space
$$
 Z_U(w)=\tfrac12(\mathcal R_U^{\mathsf T}\operatorname{diag}(w) Q_U
                        + Q_U^{\mathsf T}\operatorname{diag}(w)\mathcal R_U).
$$
With the hypotheses of Proposition 68,
$$
           \|Z_U(w)\|_{\rm HS}\ll N L^{-\gamma}
                            \max(s,L^{-2d_1})^{1/4}.             \tag{7}
$$
The Hilbert–Schmidt norm is the square root of the sum of the squares of all entries. In particular an arbitrary orthogonal projection $P$ of rank $r$, even one selected from the prime and remainder matrices, satisfies
$$
 \sum_{a\in U}|\langle\mathcal R_{a,\cdot},P Q_{a,\cdot}\rangle|
       \ll N L^{-\gamma}\sqrt r\max(s,L^{-2d_1})^{1/4}.          \tag{8}
$$

For a proof, first restrict to $a\in[Y,2Y]$. Let $\xi_h$ be independent random signs. The squared Hilbert–Schmidt norm of the first matrix in the average is
$$
 \mathbb E\left\|\sum_{a\in U}w_a\mathcal R_{a,\cdot}
                          \langle Q_{a,\cdot},\xi\rangle\right\|_2^2.
$$
Apply (6) after dividing the weights by $\max_a|\langle Q_{a,\cdot},\xi\rangle|$ when this is positive. Its expected square is $\ll\log(2|U|)\max_a\|Q_{a,\cdot}\|_2^2$, by the exponential moment bound $\cosh x\le e^{x^2/2}$ and integration of the union bound. Each row norm squared is $\ll(N/Y)L\log L$ by the progression estimate above. Thus the bound after taking square roots has a spare $L^{-\epsilon}$ up to logarithms in $L$. Sum over $O(\log L)$ dyadic ranges, bound each mass by $s$, and take the symmetric part to obtain (7). Pair with $P$ and choose signs of $w_a$ for (8).

If no prime pair $p+q=N$ has $p\in I$, (5) on the diagonal gives, for every $U$,
$$
  \operatorname{tr}Z_U(1)
   =-\frac N3\mathfrak S(N)\sum_{a\in U}\frac1a
                      \prod_{\ell\mid a}\frac{\ell}{\ell-2}
                         +O_H(NL^{-H}).                          \tag{9}
$$
Indeed on that diagonal $D=aN$. For $s\ge L^{-2d_1}$ let $\lambda_j$ be the negative eigenvalues of $Z_U(1)$ with their multiplicities. Equations (7) and (9) imply
$$
   \#\{j\}\ \ge\
        \frac{(\sum_j|\lambda_j|)^2}{\sum_j|\lambda_j|^2}
        \gg \mathfrak S(N)^2 L^{2\gamma}s^{3/2}.                 \tag{10}
$$
For the full family and $k=7$ this exceeds $L^{1/2-\eta}$ for each fixed $\eta>0$ by choosing the parameters appropriately. Moreover, deleting **any** subspace of dimension $\le L^{1/2-\eta}$ still leaves the entire leading negative trace, by (8) with $2\gamma>1/2-\eta$. The same mechanism works on the thin intervals of part 3 with the exponent reduced by $3\delta/2$.

The inference stops here. A trace of order $N$ can be spread over more than $L^{2\gamma}$ directions since the row space is much larger. Neither an estimate tested against every fixed column nor the freedom to select the projected directions after seeing the data proves a sign on the full trace.
