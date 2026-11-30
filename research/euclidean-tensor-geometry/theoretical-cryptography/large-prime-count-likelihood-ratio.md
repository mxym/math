# Likelihood-ratio ordering of large-prime counts and the two-prime majority threshold

This is a result on natural densities of ordinary integers, not an integer-factorization algorithm or a result about moduli selected in any application. A large prime is counted once even if its exponent exceeds one.

## 1. Results and meaning of “majority”

For real \(u\ge 1\), define \(K_u(n)=\#\{p\mid n:p>n^{1/u}\}\). Let \(P_k(u)\) and \(T_k(u)\) be the limiting proportions, among \(1\le n\le X\), of \(K_u(n)=k\) and \(K_u(n)\ge k\), respectively, as \(X\to\infty\). All proportions in this note are with respect to ordinary uniform counting of integers. The limits have an \(O_U(1/\log X)\) absolute error uniformly for \(1\le u\le U<\infty\) and for all \(k\). In particular one must not apply this estimate with an unbounded \(U\) without further work.

**Likelihood-ratio ordering.** For every integer \(k\ge0\), the adjacent ratio \(P_{k+1}(u)/P_k(u)\) is nondecreasing where the denominator is positive, and strictly increasing on \(u>k+1\). In particular, the kernel \((u,k)\mapsto P_k(u)\) is totally positive of order two in the nonnegative-minor sense: for \(u_1<u_2\) and \(k<l\),
\[
P_k(u_1)P_l(u_2)\ \ge\ P_k(u_2)P_l(u_1).
\]
For each \(k\ge1\), \(T_{k+1}(u)/T_k(u)\) is zero on \(k<u\le k+1\), then strictly increases to one. Thus there is a unique half-majority boundary at which precisely \(k\) and at least \(k+1\) are equally frequent among the integers having at least \(k\) such primes.

**The two-prime boundary.** For the threshold \(n^\alpha\), \(0<\alpha<1/2\), exactly two different large prime divisors have a majority **among integers with at least two** if and only if \(\alpha>\alpha_*\), where
\[
 \alpha_* = 1/u_*,\qquad 2T_3(u_*)=T_2(u_*),\qquad
 10.3660<u_*<10.3662 .
\]
At equality the limiting proportions are both \(1/2\). In particular, \(\alpha=1/11\) gives a minority and \(\alpha=1/10\) gives a majority; for \(1/3\le\alpha<1/2\) there cannot be three such primes. At \(\alpha\ge1/2\) the conditional event is empty. In contrast, over **all** integers, the limiting exactly-two proportion \(P_2(1/\alpha)\) has a unique maximum and is always less than \(0.487\). These are distinct notions of majority, and neither is a statement that a specified factor count is always the largest single category.

**Subpower cutoffs.** For an arbitrary cutoff \(y(n)=n^{o(1)}\), the integers having at most two distinct prime divisors above \(y(n)\) have natural density zero. For an explicit quantification, fix \(0<\varepsilon<1\), put \(L=\log X\) and \(M(y)=\prod_{p\le y}(1-1/p)^{-1}\). Uniformly for real \(2\le y\le \exp(L^{1-\varepsilon})\),
\[
\#\{n\le X:\#\{p\mid n:p>y\}=2\}
 =(1+o_\varepsilon(1))\,\frac{X}{L}\,M(y)\log\frac{L}{\log y}.
\]
In particular, for \(y(n)=(\log n)^A\) the count is
\[
 (1+o(1))\,e^\gamma A\,\frac{X(\log\log X)^2}{\log X},
\]
uniformly for \(A\) in any compact subinterval of \((0,\infty)\); \(\gamma\) is Euler's constant. Here exactly two accounts for a vanishing proportion even **conditional on at least two**. This statement uses no claim about an exact count of two along cutoffs lying between the stated uniform range and a fixed power.

## 2. Factorial moments and the finite-height formula

Write \(\phi(v)=\mathbf 1_{v\ge 1}/v\) on \([0,\infty)\), \(h_j=\phi^{*j}/j!\) for \(j\ge1\), and
\[
 A_0(u)=1,\qquad
 A_j(u)=\int_0^u h_j(v)\,dv
 =\frac1{j!}\int_{\substack{v_i\ge1\\\sum_i v_i\le u}}\prod_{i=1}^j\frac{dv_i}{v_i},
\]
with each \(A_j\) extended by zero to negative arguments. The \(j\)th binomial moment of the limiting count is \(A_j(u)\). To see this, first use the common threshold \(X^{1/u}\) for \(n\le X\). The moment is \(1/X\) times the sum of \(\lfloor X/(p_1\cdots p_j)\rfloor\) over distinct increasing primes \(p_i>X^{1/u}\) with product at most \(X\). Put \(a=1/U\). The number of ordered tuples is \(O_{a,j}(X/\log X)\): fix the first \(j-1\) primes and apply \(\pi(Z)\ll Z/\log Z\) to the possible last prime, whose upper endpoint \(Z\) must be at least \(X^a\); \(\sum_{X^a<p\le X}1/p=O_a(1)\) bounds the resulting harmonic product. Thus dropping the floors after division by \(X\) costs \(O_U(1/\log X)\). Repeated primes have reciprocal weight \(O_U(X^{-a})\) when \(j\ge2\), using \(\sum_{m>X^a} m^{-2}\); for \(j=1\) there is no repetition term.

Mertens' reciprocal-prime estimate shows that, on \([a,1]\), the measure assigning mass \(1/p\) at \(\log p/\log X\) differs from \(dt/t\) on each interval by \(O_a(1/\log X)\) (open or closed ends only add \(O(X^{-a})\)). Replace these measures one coordinate at a time in the product over the simplex \(t_i>1/u\), \(\sum t_i\le1\): for fixed other coordinates the remaining slice is an interval. The other coordinates have uniformly bounded measures. This gives error \(O_U(1/\log X)\). The substitution \(v_i=ut_i\) gives the displayed moment. This is a finite argument since the count is at most \(\lfloor U\rfloor\).

Replacing \(X^{1/u}\) by \(n^{1/u}\) changes the statistic for \(O_U(X/\log X)\) integers, uniformly. Partition \(n>\sqrt X\) in intervals \((Xe^{-(j+1)},Xe^{-j}]\). The two possible cutoffs lie in \(((Xe^{-(j+1)})^{1/u},X^{1/u}]\). An integer in this interval for \(n\) can change its count only if divisible by a prime in that band. Its total possible count is at most \(Xe^{-j}\) times the reciprocal-prime sum over the band. By Mertens this sum is \(O_U((j+1)/\log X)\) for the intervals meeting \(n>\sqrt X\), since both endpoints have logarithm \(\gg_U\log X\) and \(-\log(1-(j+1)/\log X)\ll (j+1)/\log X\). Summing against \(e^{-j}\) and discarding \(n\le\sqrt X\) proves the assertion.

Binomial inversion, with all sums locally finite, now gives
\[
 P_k(u)=\sum_{j\ge k}(-1)^{j-k}{j\choose k} A_j(u).
\]
In particular these functions are probabilities. Differentiating the simplex integral at the boundary \(\sum v_i=u\) gives
\[
 u A_j'(u)=A_{j-1}(u-1),\qquad j\ge1,\quad u>1.
\]
Indeed on the boundary multiply the integrand by \(\sum v_i=u\); each of the \(j\) equal integrals cancels one reciprocal coordinate, leaving the simplex of the other \(j-1\) coordinates. Continuity or one-sided derivatives apply at the knots. The formula for \(j=1\) is simply \(u(\log u)'=1\). Consequently
\[
 uP_k'(u)=P_{k-1}(u-1)-P_k(u-1),\qquad
 uT_k'(u)=P_{k-1}(u-1)\quad(k\ge1);
\]
here \(P_{-1}=0\), \(T_0=1\), and \(P_0=1\), \(T_k=0\) for \(0\le u\le1\), \(k\ge1\). Thus \(P_0=\rho\), the Dickman function. Expanding the convolution using \(A_j=1*h_j\) for \(j\ge1\) (and a mass at zero for \(j=0\)) also gives
\[
 P_k=\rho*h_k\quad(k\ge1).
\]
Indeed \((\sum_{j\ge0}(-1)^j A_j)*h_k\) expands to the same binomial inversion. All convolutions are locally finite. These formulas also identify the range where there is positive mass: \(P_0>0\), and \(P_k(u)>0\) for \(k\ge1\) exactly when \(u>k\).

## 3. Likelihood ratios and crossings

We first recall Dickman's log-concavity, attributed to Hildebrand, and provide a short verification so its strictness and the endpoint used here are clear. The delay equation gives \(u\rho(u)=\int_{u-1}^{u}\rho(t)\,dt\) for \(u\ge1\), by differentiation and the value at one. This also rules out a first zero. Put \(r(t)=-\rho'(t)/\rho(t)\), extended by zero for \(0<t<1\). On \(1<t<2\), \(r(t)=1/[t(1-\log t)]\) is strictly increasing. For \(u\ge2\),
\[
 \frac1{r(u)}=\int_0^1 \exp\!\left(-\int_{u-1}^{u-1+s}r(t)\,dt\right)ds .
\]
At \(u=2^+\) the derivative of the right side is strictly negative, since \(r(1+s)>r(1^+)\) for \(0<s<1\). On \(u>2\), \(r'\) is continuous, by the delay expression for \(r\) and continuity of \(r\) on \((1,\infty)\). At any first point where \(r'\) would cease to be positive, differentiation of the integral still gives a strictly negative derivative, since \(r(u-1+s)>r(u-1)\) for \(0<s<1\). This is a contradiction. At one \(r\) jumps from zero to one, in the required direction. Hence \(\rho\) is positive and log-concave on \([0,\infty)\).

Next \(h_2(v)/h_1(v)=\log(v-1)\) for \(v>2\) and is zero for \(1<v\le2\). For \(k\ge2\), on \(v>k\) one has
\[
 \frac{h_{k+1}(v)}{h_k(v)}=\frac{A_k(v-1)}{A_{k-1}(v-1)}.
\]
The right side averages \(h_k/h_{k-1}\) with the positive weight \(h_{k-1}\) up to \(v-1\). This proves inductively that every such density ratio is nondecreasing on its denominator's support and strictly increases once the numerator has positive support. To transfer this to \(P_{k+1}/P_k\) for \(k\ge1\), average \(h_{k+1}/h_k\) on \(k<v<u\) under the probability density proportional to \(\rho(u-v)h_k(v)\). Increasing \(u\) multiplies the density on the old support by a nondecreasing function of \(v\), namely \(\rho(u_{\rm new}-v)/\rho(u_{\rm old}-v)\), by log-concavity, and adds mass to the right. Weighting by a nondecreasing multiplier increases the expectation of a nondecreasing function: this is the nonnegative covariance identity obtained by using two independent draws and multiplying their two function differences. Strictness for \(u>k+1\) follows from positive new mass where the averaged function exceeds its old average. For \(k=0\), the formula \(\int_1^u\phi(v)\rho(u-v)/\rho(u)\,dv\) for \(P_1/P_0\) is strictly increasing on \(u>1\), again by log-concavity and the additional interval. Multiplication of adjacent ratios gives every order-two minor inequality wherever the earlier larger index has positive mass; all other cases follow from the nested supports.

On \(u>k+1\), the sum \(\sum_{l>k}P_l/P_k\) is strictly increasing by these inequalities and the strict adjacent term. This equals \(T_{k+1}/P_k\), and applying \(x\mapsto x/(1+x)\) gives \(T_{k+1}/T_k\). Its limit is one: the mean is \(A_1(u)=\log u\) and the variance is \(A_1+2A_2-A_1^2\le\log u\), since the two-dimensional simplex is contained in the full product \([1,u]^2\). Chebyshev's inequality therefore gives \(T_k(u)\to1\) for each fixed \(k\). Continuity and the zero at \(k+1\) give the unique conditional crossings. Also \(uP_2'(u)=P_1(u-1)-P_2(u-1)\) has exactly one sign change on \(u>2\), by the strict ratio and the certified opposite signs below. This proves the shape of the unconditional probability.

## 4. Certified numerical comparisons

The following fixed calculation uses no integer-factorization input and no floating-point arithmetic in its decisions. Integrate \(F_j(u)=(T_{j-1}(u-1)-T_j(u-1))/u\), \(j=1,2,3\), by the trapezoid rule on a grid \(1/K\), with \(K=100000\) and fixed-point denominator \(Q=10^{18}\). Within each interval between integer knots \(T_j\) is smooth by the delay equations. We have \(|T_j'|\le1\), \(|T_j''|\le3\) there; \(T_0\) is constant. It follows that \(|F_j''|\le6+4+2=12\) on each open unit interval. Every quadrature cell lies within one such interval, so its local quadrature error is at most \(K^{-3}\), and rounding contributes at most \(Q^{-1}\). For the maximum coordinate error \(E_i\) over all previous grid values, a new grid step satisfies \(E_{i+1}\le(1+2/i)E_i+K^{-3}+Q^{-1}\) for \(i\ge K\). The product of the amplification factors up to \(i\le UK\) is at most \((U+2)^2\), by telescoping \((i+2)/i\). For \(U=11\) the bound \(e=UK(U+2)^2(K^{-3}+Q^{-1})\) is \(1860859/10^{13}\). Opposite signs of \(2T_3-T_2\) at \(10.3660,10.3662\) certify the conditional threshold. Opposite signs of \(P_1(u-1)-P_2(u-1)\) at \(5.989,5.991\) bracket the unconditional maximum, and \(|P_2'(u)|\le1/u\) there gives the upper bound \(0.487\).

Here is a standard-library exact replay of these four sign checks and of the upper bound:

```python
from fractions import Fraction as F
K,Q,U=100000,10**18,11
W=K+1
A=[[0]*W for _ in range(4)]
keys=[498900,499100,598900,599100,1000000,1036600,1036620,1100000]
res={}
for i in range(K,U*K):
  cur=i%W; a=(i-K)%W; b=(i+1-K)%W
  D=lambda j,s: (Q if j==1 else A[j-1][s])-A[j][s]
  nxt=[A[j][cur]+(D(j,a)*(i+1)+D(j,b)*i)//(2*i*(i+1)) for j in (1,2,3)]
  for j in (1,2,3):A[j][(i+1)%W]=nxt[j-1]
  if i+1 in keys:res[i+1]=nxt
e=U*K*(U+2)**2*(F(1,K**3)+F(1,Q))
print(e, float(e))
for i in keys:print(i,*(res[i]))
D=lambda i:F(2*res[i][2]-res[i][1],Q)
S=lambda i:F(res[i][0]-2*res[i][1]+res[i][2],Q)
assert D(1036600)<-3*e and D(1036620)>3*e
assert S(498900)>4*e and S(499100)<-4*e
p2=F(res[599100][1]-res[599100][2],Q)
assert p2+2*e+F(2,5989)<F(487,1000)
assert p2-2*e>F(485,1000)
print("threshold and global peak certified",float(F(100000,1036620)),float(F(100000,1036600)))

```

## 5. Shrinking power exponents and the uniform exactly-two count

The subpower density statement follows from the fixed-\(u\) laws. Given a fixed large \(U\), eventually \(y(n)<n^{1/U}\), so the proportion with at most two primes above \(y(n)\) is bounded above in the limit by \(1-T_3(U)\), which tends to zero.

For the more precise count set \(L=\log X\), \(D=\exp(L^{1-\varepsilon/2})\), and \(\delta=1/\max(4,\log y)\), with \(2\le y\le\exp(L^{1-\varepsilon})\). Every \(n\) is uniquely \(sr\), with \(s\) having only primes at most \(y\), and \(r\) only primes greater than \(y\), all multiplicities included. A Rankin bound gives
\[
 \sum_{\substack{s>D\\s\ {\rm has\ no\ prime}>y}}s^{-1}
 \le D^{-\delta}\prod_{p\le y}(1-p^{-1+\delta})^{-1}
 \ll L^{O(1)}\exp(-L^{\varepsilon/2}).
\]
For the last estimate, \(p^\delta\le e\) and \(\delta\le1/4\), so the logarithm of the product is \(O(1+\sum_{p\le y}1/p)\). The tail contributes at most \(X\) times this bound even if all \(r\) are counted. The contribution \(r=1\) is also negligible: it is at most \(D\) for the truncated \(s\) interval plus the same tail.

Now let \(Z=X/s\) with \(1\le s\le D\), so \(\log Z=(1+o_\varepsilon(1))L\) uniformly. For distinct prime products \(p q\le Z\), \(y<p<q\), sum \(\pi(Z/p)-\pi(p)\) over \(y<p\le\sqrt Z\). Set \(B=\exp(L/\log L)\), which is larger than the permitted \(y\) for large \(X\) and smaller than \(\sqrt Z\). For \(p\le B\), the prime number theorem is uniform here and gives \(\pi(Z/p)=(1+o_\varepsilon(1))Z/(pL)\), while the sum of \(\pi(p)\) is at most \(B^2=o(Z/L)\). The reciprocal-prime sum is \(\log(L/\log y)-\log\log L+O(1)\). This differs from \(\log(L/\log y)\) by a relative \(o_\varepsilon(1)\), since the latter is at least \(\varepsilon\log L\). For \(B<p\le\sqrt Z\), the prime upper bound gives \(O(Z\log\log L/L)\), negligible by the same comparison.

Allowing repeated prime factors in \(r\) does not change that main term. Count \(p^a q^b\le Z\) when \(a\ge2\), \(b\ge1\), dropping the cutoff and distinctness for an upper bound. The number of prime powers not exceeding \(W\ge2\) is \(O(W/\log W)\). For \(p^a\le \sqrt Z\), sum this bound for \(W=Z/p^a\), using \(\sum_{p,a\ge2}p^{-a}<\infty\), to obtain \(O(Z/\log Z)\). For \(p^a>\sqrt Z\), use at most \(Z/p^a\) choices, with \(\sum_{p^a>\sqrt Z,\ 2\le a\le\log_2 Z}p^{-a}\ll Z^{-1/4}\log Z\) by comparison to the corresponding integer-power integral (and the geometric bound when \(Z^{1/(2a)}<2\)). This is again negligible. These bounds include the case both primes are repeated.

Finally sum over \(s\le D\) with the smoothness condition: its reciprocal sum is \(M(y)\) minus the negligible harmonic tail. This proves the stated uniform estimate for exactly two distinct large primes. In the polylogarithmic example, apply monotonicity in the cutoff to the condition “at most two,” sandwiching \(n>\sqrt X\) between the fixed cutoffs \((\tfrac12\log X)^A\) and \((\log X)^A\). Both have the same main term by Mertens' product theorem. The case of at most one large prime is \(O(M(y)X/L)\) by the prime-power upper bound in the same sum, so subtracting it gives the adaptive exactly-two asymptotic as well. This argument does not assert monotonicity for the exact-count event itself.

## Sources and distinction from earlier results

- [P. Billingsley, *On the distribution of large prime divisors* (1972)](https://doi.org/10.1007/BF02018667), equations (1)–(5), already gives the joint limiting law of the ordered logarithms of distinct prime divisors. [Donnelly and Grimmett (1993)](https://doi.org/10.1112/jlms/s2-47.3.395) identifies the standard size-biased Poisson–Dirichlet picture; [Haddad, §2](https://haddadt.github.io/papers/poisson-dirichlet-approx.pdf) gives a modern treatment for related counting questions. The existence of the fixed-power limit and its Dickman formulas are not claims of novelty here.
- [A. Hildebrand (1986), proof of Lemma 1](https://doi.org/10.1016/0022-314X(86)90013-2) is the log-concavity precedent, stated explicitly as [Balister–Bollobás–Morris, Theorem 3.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v188-n1-p02-p.pdf). [Rosser and Schoenfeld (1962)](https://doi.org/10.1215/ijm/1255631807) gives the reciprocal-prime and product estimates used above; the two-prime asymptotic uses the prime number theorem and the ordinary Landau counting argument with separate lower and upper cutoff control.
- The increment here is the likelihood-ratio ordering over the entire powered-cutoff count family, its strict conditional majority thresholds, the bounded unconditional exactly-two peak, and the separately uniform exactly-two estimate in the stated subpower regime. A bounded source check found the classical limiting distributions and their numerical study, not the likelihood-ratio conclusion. No global first-priority claim is made. Within this repository, the related smooth-part cofactor-budget result treats different input classes, not likelihood-ratio order; the coloured Poisson–Dirichlet polynomial-gcd result concerns a conditioned profinite law, not this natural-density statistic.
