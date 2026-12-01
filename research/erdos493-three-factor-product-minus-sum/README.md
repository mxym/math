# Three-factor product-minus-sum representations: a prime-bank tail and an exceptional-set bound

Let
$$
\mathcal R_3=\{abc-a-b-c:\ a,b,c\in\mathbb Z,\ a,b,c\ge2\}.
$$
The three variables need not be distinct. [Erdős's 1961 statement, p. 238](https://renyi.hu/~p_erdos/1961-22.pdf#page=18) attributes to Schinzel the question with *some* number of factors, now [Erdős Problem 493](https://www.erdosproblems.com/493). The original question is already answered by two factors: $2(n+2)-(2+n+2)=n$. This note treats the stronger three-factor case and does not establish eventual coverage.

Write
$$
C=\frac{\zeta(2)\zeta(3)}{\zeta(6)},\qquad
D=2C\left(\gamma-\sum_{\ell\ {\rm prime}}\frac{\log\ell}{\ell^2-\ell+1}\right),
\qquad \kappa=\frac C2 .
$$

**Theorem.** Let $E_3(X)=\#([1,X]\cap\mathbb Z\setminus\mathcal R_3)$. Unconditionally, for each $\varepsilon>0$,
$$
E_3(X)\ll_\varepsilon
X\exp\!\left[-\big(\sqrt C-\varepsilon\big)\sqrt{\log X}\right].
\tag{1}
$$
For each fixed $y$, let $\delta(y)$ be the natural density of integers having no representation with $ab-1$ a prime at most $y$. Then, for some constant $K_0>0$,
$$
\delta(y)=\prod_{p\le y}\left(1-\frac{\nu(p)}p\right)
\sim K_0\,y^{-\kappa}(\log y)^{\,1-D/2},
\quad
\nu(p)=\frac{\tau(p+1)-2+\mathbf1_{p=3}}2 .
\tag{2}
$$
The density in (2) is for the restricted bank of prime moduli, not a density formula for actual exceptions in (1).

**Finite-bank obstruction.** No finite set of fixed pairs $(a,b)$ provides a congruence cover of all sufficiently large integers. In fact, there are infinitely many *represented* integers $n$ for which
$$
\min_{\substack{a,b,c\ge2\\n=abc-a-b-c}}(ab-1)\sim\log n
\tag{3}
$$
along the constructed sequence.

## 1. Prime-modulus residues

The representation can be rewritten
$$
n=(ab-1)c-(a+b).
\tag{4}
$$
Thus for a fixed $a,b$, the congruence $n\equiv-a-b\bmod (ab-1)$ suffices when $n$ is large enough to give $c\ge2$. This congruence reformulation is already in [Adenwalla's discussion of the three-factor question](https://www.erdosproblems.com/forum/thread/493) (27 December 2025).

For a prime $p$ let $\Omega_p$ be the residue set $-a-b\bmod p$ from unordered pairs $a,b\ge2$ with $ab=p+1$. These residues are all distinct. Indeed, if two pairs have the same sum modulo $p$, then they are the same multiset of roots of the monic quadratic over $\mathbb F_p$ having that sum and product $1$. Each integer factor of a permitted pair lies between $2$ and $(p+1)/2<p$ for $p\ge3$, so equality in $\mathbb F_p$ is equality for the integer pair. There are no pairs at $p=2$. Removing the two trivial ordered factors and correcting for a repeated factor gives exactly $\nu(p)$ as in (2): the only prime $p$ for which $p+1$ is a square is $p=3$.

Also $\nu(p)<p$ (indeed the number of smaller factors is at most $\lfloor\sqrt{p+1}\rfloor-1$ for odd $p$), and for every $\eta>0$ the divisor bound gives $\nu(p)\ll_\eta p^\eta$. If $n\ge2y$, membership in any class of $\Omega_p$ with $p\le y$ gives $c=(n+a+b)/p\ge2$. Conversely any such representation lies in one of the classes. This proves the exact product expression for $\delta(y)$ by the Chinese remainder theorem, with at most a finite initial exception that does not affect natural density.

## 2. Evaluating the periodic tail

We use the two-term Titchmarsh divisor formula at shift $+1$. In its prime-weighted form, [Bombieri–Friedlander–Iwaniec, Corollary 1, p. 208](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6385-11511_2006_Article_BF02399204.pdf#page=6), independently [Fouvry, Corollaire 2](https://doi.org/10.1515/crll.1985.357.51), yields the main terms $C x\log x+(D-C)x$ for $\sum_{m\le x}\Lambda(m)\tau(m+1)$, with error $O_A(x/\log^A x)$ for any fixed $A>0$. Equivalently, one can use [Assing–Blomer–Li, Theorem 1.1](https://arxiv.org/abs/2005.13915) at $\sigma=+1,f=1$; its derivative of the Euler product at zero is $-C\sum_\ell\log\ell/(\ell^2-\ell+1)$. The displayed sum defining $D$ converges absolutely.

Prime powers of exponent at least two contribute $O_\eta(x^{1/2+\eta}\log^2 x)$ by the divisor bound, negligible here. Partial summation of the weighted-prime formula gives
$$
\sum_{p\le x}\tau(p+1)
=Cx+D\operatorname{Li}(x)+O(x/\log^2 x),
\qquad \operatorname{Li}(x)=\int_2^x\frac{dt}{\log t}.
\tag{5}
$$
In detail, the operation $T(x)\mapsto T(x)/\log x+\int_2^x T(t)/(t\log^2 t)\,dt$ sends the weighted term $Cx\log x$ to $Cx+C\operatorname{Li}(x)$ and sends $(D-C)x$ to $(D-C)\operatorname{Li}(x)$ up to a constant. The arbitrary log saving makes the error harmless.

Applying Abel summation to (5) with factor $1/x$, and using the prime harmonic sum, gives a real $b$ such that
$$
\sum_{p\le y}\frac{\nu(p)}p
=\kappa\log y+(D/2-1)\log\log y+b+o(1).
\tag{6}
$$
Here the Li contribution uses $\operatorname{Li}(y)/y+\int_2^y\operatorname{Li}(t)t^{-2}\,dt=\log\log y-\log\log 2$. The integrated error in (5) converges and hence only enters $b$. Finally $\sum_p(\nu(p)/p)^2<\infty$. The difference between $\log\delta(y)$ and $-\sum_{p\le y}\nu(p)/p$ therefore has a finite limit. This yields (2) with $K_0>0$.

## 3. A finite-interval large sieve bound

For a prime $p$ put $g(p)=\nu(p)/(p-\nu(p))$, and extend $g$ multiplicatively to squarefree integers with $g(1)=1$ and $g(d)=0$ for nonsquarefree $d$. Set $J(Q)=\sum_{d\le Q}g(d)$.

If a set $S$ in an interval of $L$ consecutive integers avoids $\Omega_p$ for every prime $p\le Q$, then
$$
|S|\,J(Q)\le L+Q^2.
\tag{7}
$$
To see this directly, for $\nu(p)>0$ let $\beta_p$ have value $1$ off $\Omega_p$ and $-(p-\nu(p))/\nu(p)$ on it. Its mean is zero and its mean square modulo $p$ is $1/g(p)$. For squarefree $d$ with $g(d)>0$, the product $\beta_d=\prod_{p\mid d}\beta_p$ is $1$ on $S$. Its Fourier support modulo $d$ is on the primitive frequencies $(r,d)=1$: by the Chinese remainder theorem any frequency with a zero local coordinate has zero coefficient. Its Fourier coefficients have total squared mass $1/g(d)$ by Parseval. The empty product gives the frequency zero at $d=1$. Cauchy–Schwarz thus gives
$$
g(d)|S|^2\ \le
\sum_{\substack{r\bmod d\\(r,d)=1}}\left|\sum_{n\in S}e(rn/d)\right|^2 ,
\qquad e(t)=\exp(2\pi i t).
$$
The distinct reduced fractions of denominators at most $Q$ are separated modulo $1$ by at least $Q^{-2}$. Sum over $d\le Q$ and apply the [Montgomery–Vaughan additive large sieve, Theorem 1](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=1) with coefficients $\mathbf1_S$. It bounds the sum by $(L+Q^2)|S|$, proving (7) (trivial if $S$ is empty).

## 4. The sieve denominator with growing local multiplicity

The specific $g$ here satisfies
$$
\log J(Q)=(2\sqrt\kappa+o(1))\sqrt{\log Q}.
\tag{8}
$$
We give the proof because a fixed-dimensional sieve estimate would not give this scale. By the divisor bound and (6), $\sum_p|g(p)-\nu(p)/p|<\infty$ and $\sum_p g(p)^2(\log p)^j<\infty$ for every fixed $j\ge0$. Consequently
$$
A(t):=\sum_{p\le e^t}g(p)=\kappa t+O(\log(t+2)).
$$
For $s>0$ let
$$
F(s)=\sum_{d\ge1}g(d)d^{-s}=\prod_p(1+g(p)p^{-s}).
$$
The series and product converge absolutely. Stieltjes integration against $A(t)$ yields, for $j=0,1,2$,
$$
\sum_p g(p)p^{-s}(\log p)^j
=\kappa j!s^{-j-1}+O_j\big(s^{-j}\log(2/s)\big)
\qquad(s\downarrow0).
$$
Indeed, integrate $t^j e^{-st}$ against the linear main term and integrate by parts against the $O(\log(t+2))$ remainder. The boundary at zero vanishes since $A(0)=0$, and the boundary at infinity vanishes exponentially. The quadratic summability above gives
$$
\log F(s)=\kappa/s+O(\log(2/s)).
\tag{9}
$$

For the upper bound in (8) use $J(Q)\le Q^sF(s)$ and take $s=\sqrt{\kappa/\log Q}$. For the reverse bound, give each squarefree $d$ the probability $g(d)d^{-s}/F(s)$. Its prime indicators are independent Bernoulli variables of means $g(p)p^{-s}/(1+g(p)p^{-s})$, by the Euler product; their sum is almost surely finite for each fixed $s>0$. The displayed moment estimates and the quadratic summability imply
$$
\mathbb E_s(\log d)\sim \frac{\kappa}{s^2},\qquad
\operatorname{Var}_s(\log d)\sim \frac{2\kappa}{s^3}.
$$
For example, replacing the Bernoulli mean or variance at $p$ by $g(p)p^{-s}$ introduces an aggregate $O(1)$ error after multiplying by $(\log p)^j$, for $j=1,2$ respectively. Fix $0<\eta<1/3$ and take $s=\sqrt{\kappa/((1-\eta)\log Q)}$. The mean is $(1-\eta+o(1))\log Q$ and the variance is $O((\log Q)^{3/2})$, so Chebyshev gives
$$
\mathbb P_s\big((1-2\eta)\log Q\le\log d\le\log Q\big)=1-o(1).
$$
Undoing the tilt in this window gives
$$
J(Q)\ge(1-o(1))\,F(s)\,Q^{(1-2\eta)s}.
$$
At fixed $\eta$, its log divided by $\sqrt{\kappa\log Q}$ has lower limit at least $\sqrt{1-\eta}+(1-2\eta)/\sqrt{1-\eta}$. Let $\eta\downarrow0$ after $Q\to\infty$. This proves (8) with both sides.

For $n$ in a dyadic interval $(x,2x]$, any prime-modulus hit with $p\le\lfloor\sqrt x\rfloor$ gives $c\ge x/p\ge\sqrt x$ in (4), so for large $x$ all exceptions avoid those classes. Apply (7) with $Q=\lfloor\sqrt x\rfloor$, then (8). The numerator is $O(x)$ and $\log J(Q)=(\sqrt{2\kappa}+o(1))\sqrt{\log x}$. This gives the bound of (1) on each dyadic interval for $0<\varepsilon<\sqrt C$ (larger $\varepsilon$ are trivial). The sum of the dyadic bounds has the same order: for any fixed $a>0$, the logarithmic derivative of $x e^{-a\sqrt{\log x}}$ with respect to $\log x$ exceeds $1/2$ for large $x$, so previous dyads contribute a convergent geometric factor. This proves (1).

## 5. A finite cover cannot suffice

Every progression in (4) misses $n=-2$, because
$$
0<a+b-2<ab-1,\qquad
(ab-1)-(a+b-2)=(a-1)(b-1)>0 .
$$
For finitely many $(a,b)$ the progression $-2$ modulo the least common multiple of their moduli therefore avoids the entire bank and contains arbitrarily large positive integers. This rules out the proposed finite covering route, not the possibility of eventual representation by varying $(a,b)$.

To prove (3), for integer $y\to\infty$ set $M_y=\operatorname{lcm}(1,\ldots,y)$, and let $p_y$ be the least prime greater than $y$. By the prime number theorem, $\log M_y\sim y$ and $p_y\sim y$. The modulus $p_y$ is coprime to $M_y$. Take the representative $1\le m\le p_y-1$ of the residue satisfying
$$
M_y m\equiv -b\bmod p_y,\qquad b=(p_y+1)/2 ,
$$
which is nonzero. Then $n=M_y m-2$ is congruent to $-2-b\bmod p_y$. For large $y$ this gives an actual representation via $a=2$, the displayed $b$, and $c=(n+2+b)/p_y\ge2$. On the other hand every possible pair with $ab-1\le y$ has modulus dividing $M_y$ and is excluded by $n\equiv -2$. Hence the minimum in (3) is between $y$ (strictly) and $p_y$ (inclusively), and $\log n\sim y$. In particular the sequence is infinite and the lower-bound phenomenon can occur even among represented integers.

**Finite check and scope.** The local residue multiplicities and missing class $-2$ were checked by direct unordered-pair enumeration for all 9,592 primes through $10^5$. At $y=13$, enumerating the full period gives $10,368$ unhit residues out of $30,030$, or $1728/5005$, confirming the product in (2). These finite checks are not used by the proofs. This is a research note, not an assertion that the true exceptional set has the same order as the upper bound in (1).
