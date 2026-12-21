# A prime quotient in a prescribed dyad of multipliers

Set $L=\log N$, $P=\exp(L^\alpha)$, $0<\alpha<1$. Use the hypotheses and analytic inputs of [Proposition 75](ShortCofactors.md), together with the Type I argument in [K, Section 8.3](https://doi.org/10.5281/zenodo.24915629). Put
$$
 S(N)=2\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
                 \prod_{\ell\mid N,\ \ell>2}\frac{\ell-1}{\ell-2},
 \qquad S_b(N)=S(N)\prod_{\ell\mid b}\frac{\ell-1}{\ell-2}
           \quad((b,N)=1).
$$
Products over $\ell$ are prime products. Let $\mathcal A$ consist of products of one prime not dividing $N$ from each of $k$ bands $(e^{\lambda_i},e^{2\lambda_i}]$, with $B_0\log L\le\lambda_1$, $\lambda_{i+1}\ge7\lambda_i$ and $\lambda_k\le L^{\alpha/4}$. One option is $\lambda_i=7^{i-1}B_0\log L$, giving $a\le L^{B_0(7^k-1)/3}$.

**Proposition 80.** Fix $D>0$. For all sufficiently large fixed $k$, then $B_0$, depending on $D,\alpha$ and the input estimates, for every large even $N$ and $1/2\le Q\le N/P$,
$$
 \sum_{\substack{Q<q\le2Q\\(q,N)=1}}\ \sup_{I\subset[0,N]}
 \left|\sum_{a\in\mathcal A}
   \left(\sum_{\substack{p+qar=N,\ p\in I\\p,r\ {\rm prime}}}
                \log p\log r-\frac{|I|}{qa}S_{qa}(N)\right)\right|
                              \ll_D NL^{-D}.                         \tag{1}
$$
Here $I$ denotes an interval. The same conclusion holds with $a$ restricted to $(a,q)=1$, and with $(r,qa)=1$ imposed in the prime sum. The sum over $a$ is **inside** the absolute value. In particular we do not infer a uniform estimate for an individual $qa$.

At $q=1$ related and sharper results on individual $a$ are given by K, Theorems 1.8 and 1.20, and [Proposition 67](SevenShort.md). The point of (1) is the extra variable $q$, possibly almost as large as $N$, with both the sign of the error and the testing interval chosen separately at each $q$. In contrast to [Proposition 79](ShortParity.md) we now prescribe an exact number of prime factors of the quotient $(N-p)/q$.

## 1. Two preliminary reductions

Write $K=N/Q$. First work with a common interval $I\subset [NL^{-C},N-NL^{-C}]$, aiming for any fixed absolute saving $H$ in (1) without the supremum. Both $C$ and $H$ are fixed in advance. Here
$$
               r\ge K L^{-C}/(2a)\ge P^{1-o(1)} .
$$
Use the rough Vaughan identity on $v=N-qar$ with $z=\exp(L^{3\alpha/4})$, cutoffs $U,V$ powers of two in $(P^{1/10}/2,P^{1/10}]$ and $R_z(v)=1_{P^-(v)>z}$. Source prime powers have total weight $O(N^{1/2+o(1)})$ after summing over their factorizations of $N-v$.

We record a bound used for deleting terms. For $w=N-v$, $0<v<N$, the number of triples $(q,a,r)$ is at most $\tau(w)^2$. The sums of absolute Vaughan weights for one $v$ are $\ll L\tau(v)^2$ before the factor $\log r$. Thus restricting to $v$ in a set of size $M$ costs $\ll (NM)^{1/2}L^{O(1)}$ by Cauchy, Hölder and fixed divisor moments. If $(v,N)>1$, then $r\mid N$, so there are $\ll Q|\mathcal A|L\le NP^{-1+o(1)}$ such $v$. This deletion therefore costs less than $NL^{-H}$, and the same holds for $r\mid q$ by counting multiples of $r^2$ above the indicated threshold in $w$. The case $r\mid a$ is impossible in this interval. Also, the repeated prime in the second Vaughan term in K, Step 1 costs $\ll N z^{-1/2} L^{O(1)}$ by this bound.

A common factor of $a$ and $q$ forces $w$ to have a prime square divisor with prime $>L^{B_0}$. Hence its cost can be made $\ll NL^{-H}$ by the same argument. In the main terms, the cost is also negligible. Indeed $S_{qa}(N)\ll (\log L)^{O(1)}$, and for each mark $\ell$,
$$
  \sum_{\substack{q\sim Q\\\ell\mid q}}\frac1q\ll1/\ell,\qquad
  \sum_{\substack{a\in\mathcal A\\\ell\mid a}}\frac1a\ll_k1/\ell .
$$
Use $\sum_{\ell>L^{B_0}}\ell^{-2}\ll L^{-B_0}$. We prove the formula with all $a$ and delete these terms only at the end.

## 2. The Type II terms

Take arbitrary phases $|\xi_q|\le1$. On putting $y=w/a$, the coefficient required in (5) of Proposition 75 is
$$
 c(y)=L^{-1}\sum_{\substack{q\sim Q,\ (q,N)=1\\qr=y,\ r\ {\rm prime}}}
                           \xi_q\log r \qquad(1\le y\le N).
$$
It can be set to zero elsewhere. Its modulus is at most $\log y/L\le1$, since each prime divisor $r$ of $y$ gives at most one $q$. No upper bound for the divisor function of a particular $y$ is needed. The other coefficient, on the second variable of the Vaughan product, is bounded by $L$ and supported on rough integers prime to $N$ as in K, Proposition 10.4. Cutting the dyads at the cutoffs is allowed in (5), by the $I_1$ restriction of K, Proposition 10.3(ii), or by the choice of powers of two. The dyads exceed $P^{1/11}$, with product between $NL^{-C}/4$ and $N$. The proof in Proposition 75 applies with minimum length $P^{1/11}$, as explained in [Proposition 79, part 2](ShortParity.md#2-cancellation-on-the-typical-part). We can absorb the $O(L^2)$ dyads and the factor $L$ by taking its saving $D_0>H+5$. This proves the desired bound for these terms simultaneously against all choices of phases.

## 3. Type I on the prime $r$

For fixed $q,a$ put $b=qa$, $X=N/b\ge P^{1-o(1)}$. In both Type I terms of K, (8.1), the rough divisor $h$ of $v$ is at most $UV\le P^{1/5}$. Keep $(h,bN)=1$ and in the second term keep the condition that the two factors of $h$ be relatively prime. Once $(v,N)=1$, both conditions on $h$ are necessary after the square deletion. The restriction $(v,N)=1$ may now be dropped with the same total cost as before. We can sieve $v$ only at the primes up to $z$ not dividing $bN$, since at primes dividing $b$ the value $v$ is a unit and at primes dividing $N$ the only possible problem is $r\mid N$, with $r>z$.

Follow K, Steps 2–3, using the weighted prime count $\sum\log r$ in place of $\pi$. Each Bonferroni divisor $e$ has prime factors $\le z$ prime to $bN$, and order at most $\lceil C_1\log L\rceil+1$ for a sufficiently large $C_1$. Thus
$$
           he\le P^{1/5+o(1)}\le X^{1/4},
              \qquad r\equiv N\overline b\bmod he .
$$
Here $\overline b$ is the inverse modulo $he$. The class is a unit. The modulus determines both $h$ and $e$ by roughness, and the total weight of factorizations of $h$ is $O(L)$ by $\sum_{\ell\mid h}\Lambda(\ell)=\log h$ with integer $\ell$. The maximal Bombieri–Vinogradov estimate on $X$ with the weight $\log r$, followed by partial summation for $\log(v/h)$, costs $O(XL^{-H-3})$ after summing over these moduli. Indeed $\log X\gg L^\alpha$, so we may increase the fixed saving in that theorem. The Bonferroni error is bounded by
$$
 \ll X L^{O(1)}
       \frac{(\log\log z+O(1))^{m+1}}{(m+1)!}
                  +P^{1/5+o(1)},\qquad m=\lceil C_1\log L\rceil ,
$$
by counting integers in the remaining classes. This also suffices. We have $\sum_{q,a}X\ll_k N$.

For clarity, after the small sieve the factor for the primes through $z$ is
$$
       V_b=\prod_{\ell\le z,\ \ell\nmid bN}(1-1/(\ell-1)).
$$
The Vaughan sums in K, (8.3) now use $f(d)=\mu(d)R_z(d)1_{(d,bN)=1}/\phi(d)$ and the restriction $(\ell,dbN)=1$ in the inner prime-power sum. K, Lemma 8.4 and Step 5 give the value
$$
 E_b=
 \prod_{\ell\le z}(1-1/\ell)^{-1}
 \prod_{\ell>z,\ \ell\mid bN}(1-1/\ell)^{-1}
 \prod_{\ell>z,\ \ell\nmid bN}
             (1-1/(\ell-1))(1-1/\ell)^{-1}
$$
up to any inverse power of $L$. In that proof the primes of $bN$ above $z$ give $O(L z^{-1/2})$ in the absolute product estimate, and all required summation endpoints are at least $U^{1/2}\ge P^{1/21}$. The exponential saving $\exp(-c\log U/\log z)$ dominates any fixed power of $L^{-1}$. In particular no dependence on the number of divisors of $q$ is needed. The factors above $z$ dividing $b$ are included here, since unlike the case $b=a$ in K they need not be absent. Multiplying yields $V_b E_b=S_b(N)$ exactly. The remaining sum over prime $r$ with $N-br\in I$ weighted by $\log r$ equals $|I|/b+O(XL^{-H-4})$ by the prime number theorem. This proves the common-interval bound.

## 4. Uniformity and a consequence

Use a grid with $O(L^C)$ points and maximum mesh $NL^{-C}$ in the trimmed range, with both ends included. Sum the common-interval bound over pairs of grid points, with $H>D+2C+5$. For the omitted pieces, summing the elementary bound
$$
       \ll L^2\left(\frac{N}{qaL^C}+1\right)
$$
over $q,a$ costs $\ll_k NL^{2-C}+NL^2P^{-1+o(1)}$, and dominates the cost for the main terms as well. Take $C>D+5$. This also justifies the optional restrictions on the untrimmed intervals. The proof of (1) is complete. $\square$

For fixed $A,B,c>0$ choose $D>A+B+c+3$ and increase the band parameters accordingly. Except for $O(QL^{-A})$ eligible $q$, for every $|I|\ge N/L^B$ the number of distinct primes $p$ so obtained with $(a,q)=(r,qa)=1$ satisfies
$$
 \#\{p\}\ \ge\ (1-O(L^{-c}))\,
            \frac{S_q(N)|I|}{q L\log K}
         \sum_{\substack{a\in\mathcal A\\(a,q)=1}}
                  \frac1a\prod_{\ell\mid a}\frac{\ell-1}{\ell-2}.
                                                                    \tag{2}
$$
Indeed the sum on the right is bounded below uniformly by a positive constant depending on $k$ by Mertens and $\sum_{\ell\mid q,\,\ell>L^{B_0}}1/\ell\ll L^{1-B_0}$. Use the trimmed range, where $r$ is larger than every mark, so a single $p$ determines $r$ and $a$ uniquely. Apply Markov to (1), absorb the trimmed ends into the relative error, and use $\log p\log r\le L\log K$. Here $\kappa=ar$ is squarefree with exactly $k+1$ prime factors, one outside the bands. When $q$ is prime one can also take the marks distinct from $q$ as already imposed. This conclusion still requires $k$ large. Neither throwing away the marks nor replacing $q$ by 1 in the **same** representation preserves the equation.
