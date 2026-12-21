# Five small prime factors for general moduli, and a smaller exceptional set for seven

We give a sparse version of the dispersion method of [Proposition 95](LogQuotientLower.md). The short side is now a product of **exactly** $k$ distinct primes. A separate concentration argument for the sieve model makes the exceptional set small in powers of $\log x$ even though the prime boxes have only logarithmic-power length.

Use the following preprint results as inputs.

* [F, Karalis–Cleveland, fixed shift, version 4](https://doi.org/10.5281/zenodo.24925514), Corollary 2.4 and Proposition 6.1 under the weaker condition of Theorem 16.3(i).
* [K, Karalis–Cleveland, Goldbach target, version 4](https://doi.org/10.5281/zenodo.24915629), Corollary 10.2 and Proposition 10.10(ii) under the weaker condition of Theorem 17.3. For the sparse-list version use Theorem 16.8(ii) there as well.

F, Theorems 1.9 and 1.17(iii), already give an asymptotic for almost every **prime** cofactor at an even fixed shift with $k=7$, with an exceptional proportion smaller than any fixed inverse power of $\log\log x$. We aim for a power of $\log x$ in the size of the exceptional set and include integer cofactors, for which a smaller $k$ suffices. We keep small boxes of fixed relative width.

## 1. Statement

Take $k\in\{5,6,7\}$, $0<\epsilon<.1$ and a sufficiently large fixed $B$ depending on these parameters and the applicable inputs. Put $0<\xi<1$ fixed with $(1+\xi)^k<5/4$. Use either of the following choices, with $Z_i=2t^{7^{i-1}B}$ and $Y=\prod_i Z_i$.

* For a fixed nonzero integer $b$ take $H\to\infty$, $t=\log H$, $x=4HY$, $s=1$. This uses F and has no zero hypothesis.
* At an even target $N$ take $b=x=N$, $t=\log x$, $H=x/(3Y)$, $s=-1$. This uses K with its fixed zero-free half-plane assumption, or without it on targets avoiding the sparse divisor list of [Proposition 96, Section 5](SubpowerDispersion.md#5-removing-the-zero-hypothesis-away-from-a-sparse-divisor-list).

Write $L=\log x$, $T=\log L$ and
$$
 \mathcal D=\{a=p_1\cdots p_k: Z_i<p_i\le(1+\xi)Z_i,\
                    p_i\ {\rm prime},\ p_i\nmid b\},\qquad M=|\mathcal D|.
$$
Thus $M\asymp Y/T^k$ by the prime number theorem. Each $a$ lies in $(Y,5Y/4)$ and all its primes exceed $L^B$ for large $x$. Extend the two-prime singular series to odd arguments by zero.

**Proposition 97.** For each fixed $A>0$, outside at most
$$
                        O_A(H L^{-(k-4)/2+\epsilon})                 \tag{1}
$$
integers $H<h\le3H/2$ with $(h,b)=1$ we have
$$
         \frac1M\sum_{a\in\mathcal D}\Lambda_*(b+sah)
                     =\mathfrak S(|b|h)+O_A(T^{-A}).                 \tag{2}
$$
All constants can depend on the other fixed parameters. The exponent $B$ and the underlying prime boxes need not depend on $A$.

For $k=5$ and any fixed $b$, (2) gives a prime in the class $b$ above almost every integer modulus $h$ coprime to $b$ with $bh$ even. Its quotient $(p-b)/h$ has exactly five prime factors and is bounded by a fixed power of $\log h$. If $b$ and $h$ are odd, one can instead apply the theorem at $2h$, giving the additional factor 2. For $k=7$ one may restrict to prime $h$ with exceptional proportion $O_A(L^{-1/2+\epsilon})$, since the interval contains $\asymp H/L$ primes. At an even Goldbach target the seven-factor result hence gives many pairs $N=p+ah$ for almost every prime $h$ in the stated range. The five-factor exceptional count does **not** permit this last restriction. No result at $a=1$ follows.

## 2. The Type II term at small $k$

Set $\delta=\epsilon/2$ and choose the parameters of F or K as follows:
$$
   E=k/2+2-\delta,\quad C=\delta/40,\quad
   \zeta_\beta=\zeta=1-C,\quad
   \iota=1-\delta/(4k),\quad \theta_2=\delta/(16k),\quad
   \varrho=1-\delta/(8k).
$$
They satisfy $\theta_2+\iota<\varrho<1-\theta_2$. With $F_0=E+4C-2\zeta=E-2+6C$ we have $F_0>1$ and $\iota k>2F_0$, hence $\iota k>F_0+\varrho$ as well. These are exactly the two inequalities in the weaker condition. Use length exponent $1/20$ and central margin $1/6$ where needed. The boxes are subsets of the admissible bands with $\lambda_i=7^{i-1}B\log L$. The factor 2 in $Z_i$ ensures this also when $t=\log H$, since $\log H/\log x\to1$ and each exponent is fixed.

Use $z=\exp(L^\zeta)$, $U=x^{.06}$, $V=x^{.4}$ in the rough Vaughan decomposition, with $V$ the cutoff for the von Mangoldt index in the short sum, and $R(v)$ its bilinear part. As in Proposition 95, $v=b+sah$ always lies in $[x/5,4x/5]$. The restriction to $(h,b)=1$ gives $(v,b)=1$. For any set $\mathcal X$ of such $h$, write $\alpha=|\mathcal X|/H$. We claim
$$
 \frac1{HM}\sum_{h\in\mathcal X}
          \left|\sum_{a\in\mathcal D}R(b+sah)\right|
          \ll L^{2-E/2+o(1)}(\sqrt\alpha+L^{-1}).                   \tag{3}
$$
Choose the phases in the cofactor coefficient at $h\in\mathcal X$, zero elsewhere. Its norm $\varsigma$ of F, Section 2.1, or K (10.2), is at most $\sqrt\alpha$ since any nonzero initial mean square has denominator at least $H$. Use the subset estimate for $\mathcal D$ and a common position interval containing all these arguments. There are $O(L)$ contributing dyadic pairs for the two factors in $R$, since their product is comparable to $x$. Normalize the second coefficient $c(n)=\sum_{j\mid n,\ j>V}\Lambda(j)$ by dividing by $L$. Both coefficients now have the required $L^C$ bound and the second is supported on rough units. Each dyadic sum before restoring this factor is
$$
                       \ll x L^{-E/2}(\sqrt\alpha+L^{-1})(\log L)^2.
$$
The number of multiplier scales is $O(\log L)$ and the reciprocal normalization is bounded. These estimates are precisely the interval and subset conclusions cited above. For the sparse-list variant the second length exceeds $x^{.39}$, and the parameters of K, Theorem 16.8(ii) can be chosen as in Section 5 of Proposition 96 with the weaker-condition values from K, Section 17. The dyads, the restored $L$ and $x/(HM)\ll T^k$ give (3).

Take $\mathcal X$ where the absolute normalized row exceeds $T^{-A}$. With $\gamma=E/2-2=(k-4)/4-\delta/2<1$, (3) gives
$$
       \alpha\ll L^{-2\gamma+o(1)}+L^{-1-\gamma+o(1)}
                            \ll L^{-(k-4)/2+\epsilon}.
$$
The averaged cost of replacing the rough von Mangoldt weight by $\Lambda_*$ is negligible even at this precision. There are $O(\sqrt x\log x)$ proper powers, each arising at most once per $a$, and $H=x^{1-o(1)}$.

## 3. Dispersion and concentration of the sieve model

Take $w=L^{4000}$ and $B>10^5$ as well as meeting the preceding requirements. With $B_1$ the short sum of the same decomposition, the proof of [(6) in Proposition 95](LogQuotientLower.md#3-dispersion-of-the-short-sum-in-the-long-variable) gives
$$
 \frac1H\sum_{H<h\le3H/2}
    \left|\frac1M\sum_{a\in\mathcal D}(B_1(b+sah)-F_w(b+sah))\right|^2
                            \ll L^{-100}.
$$
In fact the diagonal costs $O(L^6/M)$ and the off-diagonal calculation there uses $D=40$ with $x^{.92+o(1)}$ rounding for the two unequal cutoffs. We still have $Y<z$, $a$ coprime to $b$, and $\log U/\log z=.06 L^{1-\zeta}$ a positive power of $L$. Thus it suffices to evaluate the average of $F_w$ with error $O_A(T^{-A})$ and exceptional proportion $O_A(L^{-3})$.

Set
$$
     R_0=T^{4A+4k+40},\qquad
     D(u)=\prod_{\ell\le u}(1-1/\ell)^{-1},
     \qquad
     Z_u(h)=\frac1M\sum_{a\in\mathcal D}
                \prod_{\ell\le u,\,\ell\nmid b}1_{\ell\nmid b+sah}.
$$
Only primes $\ell$ are used. When $(h,b)=1$ the desired average is $D(w) Z_w(h)$, since every $a$ is prime to the primes through $w$. We omit the prime divisors of $b$ in both products even when studying unrestricted $h$. Put
$$
             P_0=\prod_{R_0<\ell\le w,\,\ell\nmid b}(1-1/\ell).
$$
For all but $O_A(H L^{-3})$ integers in the interval we claim
$$
                |Z_w(h)-P_0 Z_{R_0}(h)|\le T^{-A-3}.                \tag{4}
$$

First use a probability space in which the residue of $h$ at every prime through $w$ is uniform and independent. Conditional on the residues through $R_0$, the mean of $Z_w$ is $P_0 Z_{R_0}$. Resampling one larger prime $\ell\nmid b$ changes $Z_w$ by at most
$$
                 2(2Y/\ell+1)/M\ll T^k/\ell.
$$
Only two possible classes of the **integers** $a$ can be affected. The sum of squared bounds is $O(T^{2k}/R_0)$. Revealing the larger primes successively gives a martingale with increments of conditional mean zero and conditional range at most the respective bounds. By convexity of the exponential, a centered variable of range $d$ has exponential moment at parameter $u$ at most $\exp(u^2d^2/8)$ (bound by the chord and differentiate its log twice). Iteration and integration of the two Gaussian tails give for $j=\lceil T\rceil$
$$
        \mathbb E |Z_w-P_0 Z_{R_0}|^{2j}
                 \le (C j T^{2k}/R_0)^j.                            \tag{5}
$$

We transfer this one moment to actual integers. Expand the even power. Each term after the normalized sums over the $a$'s is a simultaneous avoidance of at most $2j$ residue classes per prime, with the bound on the sum of the absolute coefficients over all terms at most $2^{2j}$. At a prime take the **union** of the forbidden classes before using inclusion-exclusion. The sum of the local densities is $O(T\log T)$ by Mertens. Truncate at adjacent orders near $J_0=\lceil T^3\rceil$. The Bonferroni error for the product model is at most $(C T\log T)^{J_0}/J_0!\le\exp(-2T^2)$ for large $x$. For each retained order the CRT count on $H<h\le3H/2$, divided by the number of integers there, differs from the product density by at most the number of allowed classes in that intersection times $O(1/H)$. The total rounding before the binomial factor is at most $O((2jw)^{J_0+2}/H)=H^{-1+o(1)}$. Thus the integer moment satisfies (5) with additive error $O(\exp(-T^2))$. Markov at $T^{-A-3}$ proves (4).

## 4. Evaluation at the smaller sieve limit

When $bh$ is odd, $b+sah$ is even and (2) holds trivially. Otherwise fix $h$ coprime to $b$ and fix all but the first prime of $a$. For the first prime in its box each $\ell\le R_0$ outside $bh$ forbids one **unit** residue class. At primes of $bh$ there is no forbidden class, and 2 is in this second set. The ordinary prime Bombieri–Vinogradov theorem and the dimension-one fundamental lemma give, uniformly in these choices,
$$
              Z_{R_0}(h)
          =\prod_{\ell\le R_0,\,\ell\nmid bh}(1-1/(\ell-1))
                      +O_F(T^{-F})                                  \tag{6}
$$
for any fixed $F$. Explicitly, on the first prime variable use level $Z_1^{1/3}$ and sieve limit $R_0$, so the ratio of their logs is $\gg_A T/\log T$. The dimension bound follows from Mertens with the prime 2 omitted. A squarefree product of sieving primes gives one unit class. The summed progression errors on the box save arbitrary powers of $\log Z_1\asymp T$ relative to the number of primes there. The prime divisors of $b$ can simply be removed from the final first-prime count and its denominator, with relative cost $O(L T/Z_1)=o(T^{-F})$. This also justifies the estimate when $b=N$ varies. The same formula survives averaging over the other primes.

By (4), (6) and $D(w)\ll T$ the remaining expression is
$$
       \prod_{\ell\le R_0}
         \frac{1-1_{\ell\nmid bh}/(\ell-1)}{1-1/\ell}
        \prod_{\substack{R_0<\ell\le w\\\ell\mid b}}(1-1/\ell)^{-1}
                       +O_A(T^{-A-1}).
$$
The second product has to be kept for a large target. The primes of $b$ beyond $w$ cost $O(L/w)$ in relative terms. The tail of the ordinary two-root factors costs $O(1/R_0)$. It remains to exclude integers with unusually many large prime divisors of $h$ in harmonic measure. We have
$$
    \frac1H\sum_{H<h\le3H/2}
             \exp\left(R_0\sum_{\ell\mid h,\,\ell>R_0}1/\ell\right)
      \ll\prod_{\ell>R_0}\left(1+\frac{e^{R_0/\ell}-1}{\ell}\right)
      \ll 1
$$
by expanding in nonnegative divisor weights and counting all multiples up to $2H$. Thus outside $O(H L^{-3})$ exceptions their reciprocal sum is at most $T^{-A-3}$. Since $\mathfrak S(|b|h)\ll T$, the expression is $\mathfrak S(|b|h)+O_A(T^{-A})$. This finishes the proof of (2).
