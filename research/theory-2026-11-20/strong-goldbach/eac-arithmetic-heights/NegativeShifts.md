# A two-sided parity estimate on the negative real shifts and a vertical segment

Use the notation $W=w^2$, $M_w=(SN/L^2)\int W$, $Z_z$, $F_N$, $g_N$ of [Theorem 37](MovingRealShifts.md), with $W$ smooth, symmetric, nonnegative, supported on $[1/3,2/3]$ and not identically zero. Write $V_N$ for its bounded functional on $C^4[1,8]$ and $U_N(z)=V_N(x^z)$ as in [Theorem 56](MissingEndpoint.md). In particular
$$
 U_N(0)=g_N-1+O_A(L^{-A}),\qquad U_N(j)=D_N(j)+O_A(L^{-A})\quad(j\ge1),
$$
uniformly in the positive integer. The negative arguments below use the **truncated** Euler distribution in the definition of $V_N$. There is no use of a divergent Euler product.

Let K denote [Karalis and Cleveland, v4](https://doi.org/10.5281/zenodo.24915629). The analytic input is K, Corollary 10.2, with arbitrary logarithmic saving, its first variable at least $N^{.05}$ and its second at least $N^{.39}$. We use it in the following cases, retaining the indicated dependencies on that preprint.

* For all even targets under a fixed zero-free half-plane $\Re s>\beta_0$, $\beta_0<1$, for Dirichlet $L$-functions.
* Without a zero hypothesis if $\operatorname{rad}(N)\le L^{H}$ for fixed $H$, using K, Theorem 11.2(ii).
* Without a zero hypothesis in $[X,2X]$ outside multiples of at most $(\log X)^C$ integers exceeding $(\log X)^B$, for any fixed $B$. Here $C$ depends on the fixed parameters of the estimate, by K, Theorem 16.8(ii), Definition 16.4 and Lemma 16.5. Increase $\Upsilon$ beyond $B+A_0+1$ in that lemma.

**Proposition 84.** Fix $0<\nu<1/2$ and $0<\epsilon<1-2\nu$. Put $T=L^{1-\nu}$. With the preceding input, for each sufficiently large even target in the stated cases,
$$
    \sup_{|v|\le L^{\epsilon/32}}
              \left|U_N\big(-T(1+iv)\big)\right|
                      \ll L^{-1+2\nu+\epsilon}.                       \tag{1}
$$
Consequently for **every** family of complex functions $h_N\in C_c^\infty([-C_0,C_0])$ with $C_0$ fixed and with all fixed derivatives bounded uniformly,
$$
                V_N\big(h_N(T\log x)\big)\ll L^{-1+2\nu+\epsilon}.     \tag{2}
$$
Thus a window next to $x=1$ of width a constant times $L^{-1/2-\delta}$ can be removed from the functional with an $o(1)$ cost for smooth profiles, for any fixed $0<\delta<1/2$. The exponent does not include $\delta=0$.

## 1. Exact reflection

Put $\sigma=L^{-\nu}$, $s=\sigma(1+iv)$ and
$$
 f_s(n)=(\mu * {\rm id}^{-s})(n)
   =\prod_{p^a\parallel n}\big[-(1-p^{-s})p^{-(a-1)s}\big].
$$
We have $|f_s|\le\tau$, and $Z_{-Ls}(n)=n^s f_s(n)$ exactly, including at prime powers. From the double primitive in Theorem 37, for every fixed $A$,
$$
 U_N(-Ls)=\frac1{(Ls)^2 M_w}
 \sum_{\substack{n+r=N\\(n,N)=1}}
         W(n/N) \left(\frac{nr}{N^2}\right)^s f_s(n) f_s(r)
                      +O_A(L^{-A}).                                   \tag{3}
$$
Indeed the two affine subtractions in the primitive have negligible moments. Against the Euler distribution restricted to $t\le2$, the test $\exp(-Ls(2-t))$ is exponentially small for $t\le1$, with the absolute harmonic coefficient sum there polynomial in $L$. For $1\le t\le2$ use (6) of Theorem 37 by partial summation, as the test has polynomially bounded variation. The remaining sum is $e^{-2Ls} F_N(-Ls)$. It suffices to bound the numerator in (3) by $O(SN L^{-1+\epsilon})$, since $|Ls|\ge T$.

## 2. Selecting the marks on either input

Set
$$
   \xi=\nu+\epsilon/8,\qquad \theta=1/2-\epsilon/8,\qquad
   \zeta=5/6,\qquad z=\exp(L^\zeta).
$$
Use consecutive disjoint bands $e^{\lambda_j}<p\le e^{2\lambda_j}$, $p\nmid N$, with $\lambda_j=2^j L^\xi$, $j\ge0$, $2\lambda_j\le L^\theta$. Use a sufficiently large fixed $k$ as specified below. An integer is typical if at least $3k$ bands contain a prime divisor, and exceptional otherwise. Write $P$ and $E$ for these indicators. All these tests depend only on prime factors up to $z$. The band primes that occur twice in an integer have total exceptional cost $O_A(N L^{-A})$ in any of the sums with fixed divisor weights below. Indeed the number of multiples of their squares up to $N$ is $O(N e^{-L^\xi})$, and one can use Cauchy and fixed divisor moments.

The three parts of the sum are given by
$$
           1=P(r)+E(r)P(n)+E(r)E(n).
$$
By symmetry the first two are covered by the sums with mask $B(n)P(r)$ for $B=1,E$. We prove an $O_A(NL^{-A})$ bound for these sums for any required fixed $A$ by choosing $k$ large enough. All weights in $n/N$ occurring in (3) are bounded with total variation $O(1+|s|)$, so it suffices here to treat unweighted sums on arbitrary subintervals of the central third, increasing the saving. In particular both sums permit the other input to be exceptional.

## 3. A rough Möbius factor with a short coefficient

Let $R_z(n)=1_{P^-(n)>z}$, $\mu_z=\mu R_z$. Then
$$
      B(n)f_s(n)=(h_B*\mu_z)(n),\qquad
      h_B(d)=B(d) f_s(d_{\le z}) d_{>z}^{-s},                        \tag{4}
$$
where $d_{\le z}$ is the full part of $d$ on primes up to $z$ and $d_{>z}=d/d_{\le z}$. This follows at the large primes by convolution and at the small primes because the entire small part goes into $h_B$. The identity holds for $P$ as well.

Truncate the $h_B$ part at $d\le N^{.005}$. We record the tail argument since the coefficients need not have bounded support. For $\lambda=1/\log z$,
$$
   \sum_{d\ge1}\frac{|h_B(d)|}{d^{1-\lambda}}\ll L^{O(1)}.
$$
Use $|f_s(p^a)|\le2$ at the small primes, $p^\lambda\le e$ there, and $\sigma-\lambda\ge\sigma/2$ at the remaining primes, whose contribution is at most $\zeta_{\rm Riemann}(1+\sigma/2)$. Thus the sum over $n\le N$ of the absolute discarded divisor sum is $O(NL^{O(1)}\exp(-.005 L^{1-\zeta}))$. Its pointwise bound by a fixed divisor function, Hölder's inequality and the fixed divisor moments give arbitrary log savings also against any fixed divisor weights of $n$ and $N-n$. We will use this argument for each short convolution below.

On the remaining input $n/d$ use $U=N^{.06},\,V=N^{.40}$ and the identity
$$
 \mu_z=(\mu_z)_{\le U}+(\mu_z)_{\le V}
     -(\mu_z)_{\le U}*(\mu_z)_{\le V}*R_z
     +(\mu_z)_{>U}*(\mu_z)_{>V}*R_z .                                 \tag{5}
$$
It follows from $\mu_z*R_z=1_{\{1\}}$. The first two summands vanish since $n/d>V$.

## 4. Type I on reduced progressions

In the third summand of (5) we have $n=d u v' j$, $u\le U$, $v'\le V$, with $R_z(j)$ imposed. Replace this last indicator by the Bonferroni sum of $\mu(b)$ over squarefree $b\mid j$ with primes $\le z$ and $\omega(b)\le m=\lceil C_1\log L\rceil$. The discarded absolute error is bounded by the number of such divisors with exactly $m+1$ primes. Their mean on $n$ is at most
$$
     \frac{(\sum_{p\le z}1/p)^{m+1}}{(m+1)!}
$$
since $j\mid n$. This saves any prescribed log power with $C_1$ large. The pointwise error majorant is at most $\tau(n)$, so the same Hölder argument covers the other divisor weights. We have $b\le z^m=N^{o(1)}$.

With $q=d u v' b\le N^{.466}$, keep $(q,N)=1$ and impose $(r,N)=1$ on the other side. These suffice for all unit conditions since $n=N-r$. The resulting restriction is $r\equiv N\bmod q$ and the coefficients of $q$ are bounded by a fixed divisor function. On that progression expand by (4)
$$
   P(r) f_s(r)1_{(r,N)=1}
         = \big(h_P 1_{(\cdot,N)=1}\big)*1_{\mathcal S}*\mu(r),
$$
where the right side means the convolution evaluated at $r$, and $\mathcal S$ consists of integers supported on primes $\le z$ or dividing $N$. Indeed $\mu*1_{\mathcal S}=\mu_z 1_{(\cdot,N)=1}$. The coefficient of the first two factors combined may again be truncated at $l\le N^{.005}$ by the same tail proof. The extra Rankin product over $p\mid N$, $p>z$, is bounded as there are at most $2L$ such primes. The tail is discarded in the full integer sum, with $\sum_{q\mid n}\tau_j(q)=\tau_{j+1}(n)$ accounting for multiplicities.

For fixed $l$ only $(l,q)=1$ contributes. Apply [maximal Möbius Bombieri–Vinogradov, equation (3.1)](https://arxiv.org/html/2610.20242v2#S3) at $X=N/l\ge N^{.995}$, with residue $N\bar l$ and moduli through $N^{.466}$. The fixed divisor weight on $q$ is harmless by Cauchy, the trivial bound $2X/q$ and the harmonic divisor moments. The coefficient of $l$ has bounded-by-logarithms harmonic sum. This proves the Type I claim without any zero hypothesis.

## 5. Type II and the typical input

The last term of (5) gives $n=m j$ with first coefficient $\mu_z(m)1_{m>U}1_{(m,N)=1}$ and second coefficient
$$
 \beta(j)=1_{(j,N)=1}
       \sum_{\substack{d v' l=j\\d\le N^{.005},\ v'>V}}
                         h_B(d)\mu_z(v')R_z(l).
$$
Thus $|\beta(j)|\le\tau_4(j)$ and $j>V$. In particular every contributing dyad has first and second lengths at least $N^{.05}$ and $N^{.39}$ respectively. It is permissible for the second coefficient to have small prime factors.

On $r=N-mj$, split according to the first $3k$ hit bands, using the first, fourth and so on through the $(3k-2)$th as active. Their logarithmic parameters are separated by a factor of at least eight. Let $\mathcal A$ consist of the products of one prime in each active band. Outside the square error the contribution of a fixed pattern is, up to a negligible error,
$$
      \sum_{\substack{a\mid r\\a\in\mathcal A}}
           (-1)^k f_s(r/a)\,g(r/a).                                 \tag{6}
$$
Here $g(y)$ requires all the prescribed inactive hits and misses through the last specified band, places no restriction on the later bands, and divides by the product over active bands of $1+$ the number of their distinct prime divisors of $y$. Indeed every choice of $a$ restores the hit pattern, the weights add to one, and replacing each $f_s(p)$ by $-1$ costs $O_k(\exp(-L^{\xi-\nu}))$. This use of the small primes is valid for the entire vertical segment. The number of patterns is $(\log L)^{O_k(1)}$.

Truncate $\beta(j)$ and the coefficient $f_s(y)g(y)$ at $L^{C_2}$ in modulus. In the latter case the sum of the absolute discarded terms in (6) is at most
$$
             L^{-C_2}\sum_{a\mid r}\tau(r/a)^2
                         \le L^{-C_2}\tau(r)^3 .
$$
The former costs at most $L^{-C_2}\sum_{j\mid n}\tau_4(j)^2$, times the other weights. This gives any prescribed log saving for sufficiently large $C_2$, chosen independently of $k$. The fixed powers of divisor functions in these estimates do not grow with $k$.

Use K, Corollary 10.2 with $\zeta_\beta=0$ and the second coefficient bounded as above. Normalize the cofactor coefficient by $L^{C_2}$ and restore it afterwards. For clarity one may take $\theta_2=\theta$, $\iota=(1-2\theta)/4$, $\varrho=1/2$, and any fixed $\eta<1/3$ small enough for the central intervals. The parameters satisfy $\theta_2+\iota<\varrho<1-\theta_2$. The number of multiplier scales is $O(L)$ and the conversion from K's normalized cofactor sum costs $O_k(1)$, by Mertens. Choose the square saving parameter in K large enough for all the losses including the two dyadic decompositions, then $k$ large enough for that parameter. The starting mark logarithm $L^\xi$ eventually exceeds any required constant times $\log L$. In the other target classes use the same corollary via K, Theorem 11.2(ii) or 16.8(ii). This proves the asserted arbitrary log saving for the two typical parts. Only a fixed saving is needed in (3).

## 6. When both sides miss the bands

There are at most $6k$ hit bands in their union. Sum over all permitted lists of these bands, at cost $L^{o(1)}$. On each list use the nonnegative weights
$$
       g_p=\begin{cases}
         0 & p\text{ in a forbidden band},\\
         |1-p^{-s}| & \text{otherwise}.
       \end{cases}
$$
Then $0\le g_p\le2$, and on central unit pairs with the stated misses,
$|f_s(n)f_s(r)|\le\prod_{p\mid nr} g_p$ since $(n,r)=1$. By [Theorem 30, (3)](ShiftRigidity.md#1-a-fourier-bound-below-cubic-growth) the total in absolute value is
$$
                 \ll \frac{SN}{L^2}\exp\left(2\sum_{p\le N}g_p/p\right).
$$
For $\log p\le L^\xi$ use $g_p\le\min(2,|s|\log p)$, splitting at $1/|s|$. The contribution to the prime sum is at most
$$
       2(\xi-\nu+\epsilon/32)\log L+O(1)
$$
by Mertens, also if $1/|s|<\log 2$. For $\log p>L^\xi$ we have $g_p\le 1+e^{-L^{\xi-\nu}}$ outside the omitted bands. The allowed bands cost $O_k(1)$ and the unmarked tail costs $(1-\theta)\log L+O(1)$ because the last band ends at a prime logarithm at least $L^\theta/2$. The omitted factors of $N$ in those bands contribute $o(1)$. We conclude that the doubly exceptional sum is
$$
       \ll SN L^{-2\theta+4(\xi-\nu+\epsilon/32)+o(1)}
          = SN L^{-1+7\epsilon/8+o(1)} .
$$
Together with (3) and the typical estimate, this proves (1).

## 7. Local profiles

Fourier invert $e^u h_N(u)$ in $u=T\log x$ with angular frequencies $v$, then multiply by $e^{-u}$. This writes the left side of (2) as an integral of $U_N(-T(1+iv))$ against a uniformly rapidly decreasing function of $v$, changing the sign of $v$ if needed. In the omitted tails use the bound
$$
       |U_N(-T(1+iv))|\ll (1+T(1+|v|))^4
$$
from the $C^4$ norm of $V_N$ and $x\ge1$. This proves (2). $\square$

The smallness in (2) is local in the reflected coordinate. At $z=0$ the test is constant on the entire interval, so (1) alone gives no lower bound on $g_N$.
