# An explicit finite-time bound for the integer-root quotient

## 1. Two precise statements

Write K=2nm and A=n^K, and for t≥0 set
$$
 R_t=((A+1)^t\bmod(A^m-n)),
$$
where the remainder is least nonnegative. If n>2, 2≤m≤floor(log₂ n)+1, and n is not an exact m-th power, then
$$
 \left\lfloor {R_{K+1}\over R_K}-1\right\rfloor=\lfloor n^{1/m}\rfloor. \tag{1}
$$
This is Conjecture 6.1 in both pinned sources, up to their naming of n and m.

The earlier square-root formula in Shunia's Lemma 9 instead uses m=2, K=2n, A=n^K, and the same definition of R_t. It agrees with (1) for every nonsquare n≥3. In its printed domain of all positive nonsquares, n=2 is the unique exception.

## 2. Exact reduction, including the modulus margin

Let x=n^{1/m}, and for 0≤j<m let
$$
 b_{t,j}=\sum_{\substack{0\le i\le t\\ i\equiv j\pmod m}}
       {t\choose i} n^{(i-j)/m}.
$$
The binomial expansion and A^m≡n mod (A^m−n) give
$$
 (A+1)^t\equiv \sum_{j=0}^{m-1} b_{t,j} A^j\pmod{A^m-n}. \tag{2}
$$
Also $b_{t,j} x^j\le (1+x)^t$. We check at both t=K,K+1 that every b_{t,j} is at most A−2. Then the right side of (2) is nonnegative and at most
$$
 (A-2)\sum_{j=0}^{m-1}A^j=A^m-1-\sum_{j=0}^{m-1}A^j < A^m-n
$$
because A≥n and m≥2. Thus (2) is equality with R_t, not just a coefficient-size encoding modulo A^m. Moreover b_{K,0}≥1, so the denominator in (1) is positive.

For n≥4, we have 1+x≤1+√n≤3n/4: the last inequality is equivalent to (3√n+2)(√n−2)≥0. Both formulations have K≥2n. Consequently
$$
 {(1+x)^{K+1}\over A}
 \le {3n\over4}\left({3\over4}\right)^{2n}<\tfrac12 .
$$
Indeed this bound is decreasing along n≥4 since each step's ratio is $(n+1)(3/4)^2/n<1$. At n=4 it is $3(3/4)^8<1/3$, using $(3/4)^4<1/3$. Here A≥4, so the digit bound follows. For n=3 in (1) only m=2 is possible and K=12; use 1+√3<11/4 and $(11/12)^4<71/100$. The ratio is bounded by $(11/4)(71/100)^3<99/100$, which leaves at least two units below A=3^12. For the shorter m=2 formula at n=3, the exact digit vectors at t=6,7 are (208,120) and (568,328); all four are at most A−2=727.

## 3. A finite estimate for the whole ratio

Put p=x/(1+x), let Y_t have the binomial law with t trials and success probability p, and let ζ be a primitive complex m-th root of unity. Then
$$
 {b_{t,j}x^j\over(1+x)^t}=\Pr[Y_t\equiv j\pmod m]
 =\frac1m\sum_{a=0}^{m-1} \zeta^{-aj}(1-p+p\zeta^a)^t.
$$
The last equality follows by averaging the identity for the indicator of a zero residue. The nonconstant terms give
$$
 \left|{m b_{t,j} x^j\over(1+x)^t}-1\right|\le (m-1)\rho^t,
 \qquad
 \rho=\max_{1\le a<m}|1-p+p\zeta^a|.
 \tag{3}
$$
Suppose (3) is bounded at both indicated t by ε<1/2. The weights $(A/x)^j$ are positive and independent of t. By (2) we can write exactly
$$
 R_t=\frac{(1+x)^t}{m}\left(\sum_{j=0}^{m-1}(A/x)^j\right)(1+E_t),
 \qquad |E_t|\le\epsilon ,
$$
where E_t is a weighted mean of the m relative coefficient errors. The entire geometric sum cancels in the ratio. It follows that
$$
 \left|\frac{R_{K+1}}{R_K}-1-x\right|
 \le (1+x)\frac{2\epsilon}{1-\epsilon}<8x\epsilon ,
 \tag{4}
$$
using x>1. There is no approximation by just the leading digit.

We will prove $8m(n+1)\epsilon<1$. This suffices: since n is no m-th power, the lower neighboring integer is at most $(n-1)^{1/m}$ and the upper is at least $(n+1)^{1/m}$. The derivative $u^{1/m-1}/m$ is decreasing on positive u. The two differences from x are therefore at least $x/(mn)$ and $(n+1)^{1/m}/(m(n+1))$, respectively, both at least $x/(m(n+1))$. Equation (4) cannot cross either neighboring integer.

## 4. Checking the inequality over all printed parameters

For m=2, $\rho=(x-1)/(x+1)$, where x=√n. Since $\log((1-v)/(1+v))\le -2v$ for 0<v<1, both formulations have $\rho^t\le e^{-4\sqrt n}$ using t≥K≥2n. We may take ε=e^(−4√n); then $16(n+1)e^{-4\sqrt n}<1$ for n≥3. At n=3, $4\sqrt3>6$ and $e^6>(5/2)^6>64$, and $4\sqrt n-\log(16(n+1))$ increases on n≥3.

Now suppose m≥3, so n≥4, and write M=1+log₂ n≥3. We have x≥n^(1/M)≥2^(2/3)>3/2, so
$$
 p(1-p)=\frac{x}{(1+x)^2}\ge \frac9{25x}.
$$
The largest modulus in (3) satisfies $\rho^2=1-4p(1-p)\sin^2(\pi/m)$. By concavity of sine on [0,π/3], $\sin(\pi/m)\ge3\sqrt3/(2m)$. Using $\sqrt{1-z}\le e^{-z/2}$, and t≥2nm, gives
$$
 \rho^t\le\exp\left(-\frac{243}{25}\frac{n}{mx}\right)
 \le\exp\left(-9\frac{n}{mx}\right).
$$
Take $\epsilon=(m-1)\exp(-9n/(mx))$. For fixed n, the log of $n^{1-1/u}/u$ has derivative $(\log n-u)/u^2$ with respect to u. Over 3≤u≤M its minimum is at an endpoint. Also n^(1/M)<2, so
$$
 \frac{n}{mx}\ge \min\left(\frac{n^{2/3}}3,\frac{n}{2M}\right).
$$
Both $h_1=3n^{2/3}$ and $h_2=9n/(2M)$ exceed $g=\log(8M(M-1)(n+1))$ for all real n≥4. At n=4 the two left values are >6 and 6, respectively, while g=log 240<6 because e>5/2. To see the inequalities persist, with derivatives in n,
$$
 ng'=\frac{1/M+1/(M-1)}{\log 2}+\frac{n}{n+1}<\frac94,;
 nh_1'=2n^{2/3}>4,;
 nh_2'=h_2\left(1-\frac1{M\log 2}\right)>3 .
$$
Here log 2>2/3 by strict convexity of 1/u averaged on [1,2]; hence h₂ increases and stays at least 6. Thus $8m(n+1)\epsilon<1$, as needed. This gives the full uniform floor proof, without a small-input search.

Finally, for the earlier Lemma 9 at n=2 we have K=4, A=16, modulus 254, and remainders R₄=209, R₅=251. The returned value is 0, not floor(√2)=1. All other nonsquares in its original domain were covered above.

The modular-exponential expressions have a fixed number of arithmetic operations in the stipulated term language, where general exponentiation is expressible. Their intermediates are not bounded polynomially in log n. This proof says nothing about efficient integer factoring or any scheme.
