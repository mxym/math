# Averaging reciprocal collisions over the actual moduli

This note improves the product range of [Theorem 32](BeyondProduct.md) and the multiplier range of [Theorem 33](MarkedRigidity.md). The main change is to use a fourth moment averaged over the shorter modulus. The Poisson frequency can be grouped on either side of the fourth moment. The two estimates cover different shapes of the factorization.

**Theorem 39.** The comparison (2) of [Theorem 32](BeyondProduct.md#1-the-weighted-progression-problem) holds for each smooth compactly supported $\Phi(u,v)$ supported in
$$
                              u+v<14/13 .
$$
The error is $O_{w,\Phi,A}(N(\log N)^{-A})$ for every fixed $A$. In particular the limiting residual of [Theorem 30](ShiftRigidity.md) is supported in $[14/13,2]$, and $\rho\le e^{-14/13}$.

In the comparison one may independently replace either Möbius coefficient, or both, by
$$
    c(d)=\sum_{\substack{a\mid d\\a\le N^{.16}}}\lambda_a\mu(d/a),
                      \qquad |\lambda_a|\le1.                        \tag{1}
$$
Make the identical replacement in the main term. The coefficients may depend on $N$. A smooth dependence on the two additional logarithms $T_a=\log a/\log N$ of the marks is allowed, provided the test is fixed and the support restriction on the two full divisor logarithms has a fixed positive margin. Here $1$ is an allowed mark. The weights in (1) need not be supported on primes. In fact one may replace the product of the two mark weights by **any array** $\lambda_{a,b}$ of modulus at most 1, with no separation assumption.

The analytic input on rational sums is [Bloom and Maynard, Theorem 2](https://arxiv.org/pdf/2011.13266#page=2). We use only their fourth-moment case. The numerator multiplier of the Kloosterman fraction in our application can be of order $N$. The bounds below are independent of its size when it is a unit at the modulus.

## 1. Two estimates on a dyadic block

For this section let $q\asymp Q$ run over positive integers, $(q,Z)=1$, $Z$ an integer. Use $k\asymp K$, $l\asymp J$, $1\le h\asymp H$, taking positive variables with the ratio of the upper to lower endpoint bounded by an absolute constant. Write $e_q(t)=\exp(2\pi i t/q)$, and use only $k,l$ coprime to $q$. Suppose $H=o(K)$ and all lengths are polynomially bounded in $N$, with $K$ at least a fixed positive power of $N$. Write
$$
          S_q=\sum_{k,l,h} a_k b_l c_h e_q(Z h\bar k\bar l),
                  \qquad |a_k|,|b_l|,|c_h|\le N^{o(1)}.
$$
The coefficients can depend on $q$ provided the displayed factorization holds at each $q$. We claim
$$
 \begin{split}
 \left(\frac{\sum_q |S_q|}{QKJ}\right)^4
  &\le N^{o(1)} H^4(1+Q/K^2)\left(\frac1{JH}+\frac1Q\right),        \tag{2}\\
 \left(\frac{\sum_q |S_q|}{QKJ}\right)^4
  &\le N^{o(1)} H^4(1+Q/(KH)^2)\left(\frac1J+\frac1Q\right).        \tag{3}
 \end{split}
$$
The denominator is $QKJ$, without an extra factor of $H$.

First consider the multiset of residues $x=\bar k$ in (2), $x=h\bar k$ in (3). Let $R=K$ or $KH$ respectively, and $E_q$ count the ordered quadruples of this multiset with $x_1+x_2=x_3+x_4\bmod q$, retaining all multiplicities. Then
$$
                      \sum_q E_q\ll N^{o(1)}(QR^2+R^4).             \tag{4}
$$
Indeed clear all four denominators in the equation between the rational numbers $1/k$ or $h/k$. If the resulting integer difference is nonzero it is of polynomial size in $N$ and divisible by $q$. Such a quadruple costs $N^{o(1)}$ in the sum over $q$. The zero differences cost $O(Q)$ each. For $1/k$, Bloom–Maynard with at most one reduced numerator per denominator bounds their number by $K^{2+o(1)}$.

For $h/k$, separate the exact common divisor $g=(h,k)$. At fixed $g$, the reduced fractions are distinct as elements of the list, lie in $[0,1]$ for large $N$, have denominator $\ll K/g$, and at most $O(H/g)$ possible numerators at a given denominator. Their rational additive energy is therefore $\ll N^{o(1)}(KH/g^2)^2$. To sum across $g$, multiply all fractions by the same common denominator and form their exponential sums on the unit circle. The fourth power of each $L^4$ norm equals the corresponding rational energy. The triangle inequality bounds the total fourth root by
$$
                 N^{o(1)}(KH)^{1/2}\sum_{g\ll H}1/g.
$$
This proves (4), including repeated values of fractions. The large common denominator used for orthogonality plays no role in the divisor count for nonzero differences.

In (2) group the other side as $y=h\bar l$, and in (3) as $y=\bar l$. Write $B_y$ for the resulting coefficients and $T=JH$ or $J$, respectively. We have
$$
              \sum_y|B_y|\le N^{o(1)}T,\qquad
              \sum_y|B_y|^2\le N^{o(1)}T(1+T/Q).                    \tag{5}
$$
For $h\bar l$ use the congruence $hl'\equiv h'l\bmod q$ as in [Theorem 32, section 5](BeyondProduct.md#5-the-remaining-polynomial-moduli). The two crossed products have $N^{o(1)}$ choices of their factorizations and are $O(T)$. For $\bar l$ just count congruent pairs. These proofs do not require $(h,q)=1$.

If $A_x$ are the coefficients on the first side, Hölder gives
$$
     |S_q|^4\le \left(\sum|B_y|\right)^2 \sum|B_y|^2
                \sum_{y\bmod q}\left|\sum_x A_x e_q(Zxy)\right|^4
              \le N^{o(1)} T^3(1+T/Q)q E_q .
$$
The final step uses $(Z,q)=1$ and bounds each term of the expanded moment in absolute value after orthogonality. Average over $q$ by Hölder and use (4). Since $RT=KJH$, we obtain (2) and (3).

## 2. Reduction to the blocks

We give the ranges explicitly to include the marked extension. Use the notation of [Theorem 32](BeyondProduct.md), with $L=\log N$, $W=w^2$, $Z=N/g$ after opening $(n,N)=1$ with $g\mid N$. The sum to be estimated is
$$
 \sum_{(de,N)=(d,e)=1} c_1(d)c_2(e)\Phi(T_d,T_e)
 \left(\sum_{\substack{d\mid n,\ e\mid N-n\\(n,N)=1}}W(n/N)
                 -\frac{\phi(N)}{de}\int W\right).                    \tag{6}
$$
Use $0<\epsilon<.001$ smaller than half the support margin at $14/13$, and $\xi=\epsilon/1000$. Smooth dependences on mark logarithms separate by Fourier inversion on a fixed compact range, with rapidly decreasing transforms, so the independent coefficients in (1) are sufficient. Terms with $g>N^\xi$ are negligible as before by divisor bounds, also with (1). The dyadic labels have lengths $Q\le D$, with exponents $\alpha,\beta$ and $\Gamma=\alpha+\beta$ to base $N$. Boxes with $\Gamma<1-2\xi$ have a power saving by CRT rounding. In the rest we have, for large $N$,
$$
     1-2\xi\le\Gamma\le14/13-\epsilon,\qquad
                    \beta\ge\Gamma/2>.499.
$$
The long label has the form $r=a d'$ with $a\le N^{.16}$, and $d'$ has the ordinary Möbius weight. The short label costs at most a divisor function. The model on these boxes alone has arbitrary log saving by the Möbius prime number theorem at length $D/a\gg N^{.339}$ with primes dividing $Nq$ removed, then summing with $\sum_{a\le N^{.16}}1/a=O(L)$ and $\sum_{q\asymp Q}\tau(q)/q\ll L$. This is the same harmonic estimate as [Theorem 32, section 1](BeyondProduct.md#1-the-weighted-progression-problem), taking account of the shorter length and $(a,qN)=1$.

For $Q<N^{.17}$, $\beta>.829$. Fix $a$ and the physical cofactor $l_0=(Z-n/g)/r\asymp Z/D$. Then $d'\equiv Z\overline{a l_0}\bmod q$ in a reduced class. Use the maximal-prefix Möbius Bombieri–Vinogradov argument of [Theorem 32, section 2](BeyondProduct.md#2-small-moduli) at length $\asymp D/a$ with $(d',N)=1$. In opening this last restriction the lengths for the BV theorem are $\gg N^{.829-.16-.1}=N^{.569}$, more than sufficient for $Q<N^{.17}$, and the discarded $N$-supported divisors give the same power saving. The factor $\tau(q)$ is allowed in the average. More explicitly, if $E_q'$ is the unweighted maximal error at length $X\asymp D/a$, use
$$
   \sum_{q\asymp Q}\tau(q)E'_q
    \le(\sum E'_q)^{1/2}(\sum\tau(q)^2 E'_q)^{1/2},
     \qquad E'_q\ll X/Q+1.
$$
The second squared factor is $\ll XL^3$ by the divisor second moment, and the first saves arbitrary logs. Sum over $O(Z/D)$ choices of $l_0$ and over the marks with the harmonic loss already noted. This proves the small-modulus estimate.

Otherwise the Poisson and Fourier separation of [Theorem 32, section 3](BeyondProduct.md#3-nonzero-frequencies) applies unchanged, giving a sum over $q\asymp Q,\ r\asymp D,\ h\asymp H$ with phase $e_q(\pm Zh\bar r)$ and
$$
             \nu=\log_N H\le\Gamma-1+4\xi+o(1)<.077.                 \tag{7}
$$
Here $q$ is coprime to $N$, so $Z$ is a unit at $q$. We require a power saving over $QD$. Absolute values of short coefficients may now cost $N^{o(1)}$.

## 3. Splitting the long label and covering all exponents

Write $m_0=\mu{\bf1}_{[1,N^{.10}]}$, and write $\mathbf 1$ for the constant arithmetic function. On every $d'\ll N^{14/13}$ use
$$
 \mu(d')=\sum_{j=1}^{12}(-1)^{j-1}{12\choose j}
                         (m_0^{*j}*\mathbf1^{*(j-1)})(d').          \tag{8}
$$
Indeed $\mu*(\delta_1-m_0*\mathbf1)^{*12}$ vanishes there since each factor in parentheses is supported above $N^{.10}$. Here $\delta_1$ is the convolution identity. Expand by the binomial theorem.

Split every factor including $a$ into dyads. There are $O(L^{24})$ boxes up to an absolute factor. Group the factors by their lengths, keeping the product restriction $r\asymp D$ as in [Theorem 32, section 5](BeyondProduct.md#5-the-remaining-polynomial-moduli). Set $U=N^{.16}$. The following alternatives suffice, with absolute constant factors in sizes.

* If a single factor has length greater than $D/U$ up to the dyadic constants, it must be a free $\mathbf1$ factor. The product of the others is $O(U)$.
* Otherwise one can form two groups of lengths $\gg U$ with product $\asymp D$. Indeed a factor between $U$ and $D/U$ works by itself. If all lengths are less than $U$, multiply until reaching $U$. The resulting length is at most $U^2$ and the remaining length is $\gg D/U^2\gg U$ since $3(.16)<.499$.

One may make this rule exact by using the product of the dyadic lower endpoints instead of $D$ for the grouping decisions. This product is comparable to $D$ on a nonempty box. The mark has length $\le U$ and each short Möbius factor length $\le N^{.10}$, as required.

In the first case use completion of the free variable for each $q$, with the restriction to units of $N$ opened by inclusion-exclusion. This is the Ramanujan and incomplete Kloosterman estimate of [Theorem 32, section 5](BeyondProduct.md#5-the-remaining-polynomial-moduli). The complete periods cost $(h,q)$ each and the incomplete part costs $Q^{1/2+o(1)}(h,q)^{1/2}$. For both use
$$
              \sum_{h\asymp H}(h,q)\ll H\tau(q)
$$
by grouping over divisors of $q$. The bound divided by $D$, at each $q$, is therefore
$$
              \ll N^{o(1)}(H/Q+U Q^{1/2}H/D).
$$
The powers are at most $.077-.17$ and $.16+.077-\beta/2<-.012$. The grouped coefficients are divisor bounded. Partial summation in the free variable costs at most linear growth in the Fourier parameter, which is integrable with the preceding smooth transforms.

In the second case write the two lengths as $K\le J$, $KJ\asymp D$, and their logarithmic exponents as $u\le v$. Thus $u+v=\beta+O(1/L)$ and $u\ge .16-O(1/L)$. The grouped coefficients are bounded by a fixed divisor function and the product restriction separates by the truncated Perron formula of [Theorem 32, section 5](BeyondProduct.md#5-the-remaining-polynomial-moduli), at logarithmic loss and negligible truncation error. The unit conditions factor. In particular $H=o(K)$.

For $.17\le\alpha<.36$ apply the finite Fourier norm estimate (7) of that section. The square of the normalized sum is bounded up to $N^{o(1)}$ by
$$
                        QH/D+H/J+H^2/K+H^2/Q .
$$
The first exponent is $\le2\alpha-1+4\xi+o(1)$, the others at most $.077-.16$, $.154-.16$, $.154-.17$, up to $o(1)$. All are strictly negative.

For $\alpha\ge .36$, take the smaller of (2) and (3). The four exponents in each bound on the fourth power are, up to $o(1)$,
$$
\begin{array}{c|cccc}
  (2)&3\nu-v&4\nu-\alpha&3\nu+\alpha-\beta-u&4\nu-2u\\
  (3)&4\nu-v&4\nu-\alpha&2\nu+\alpha-\beta-u&2\nu-2u .
\end{array}                                                         \tag{9}
$$
When $v\ge4\nu+\epsilon$, use (3). The first exponent is at most $-\epsilon$, the second at most $.308-.36$, the third at most $.154-.16$ since $\alpha\le\beta$, and the last is smaller still. Otherwise use (2). Its first, second and fourth entries have fixed negative margins since $v\ge\beta/2+o(1)>.249$, $\alpha\ge .36$, $u\ge .16+o(1)$. For the third,
$$
 \begin{split}
       u-3\nu &\ge\beta-7\nu-\epsilon+o(1)\\
               &\ge 7-\tfrac{13}2\Gamma-28\xi-\epsilon+o(1)
                       \ge 5\epsilon+o(1).
 \end{split}
$$
Here the upper endpoint $14/13$ occurs at the transition of the two bounds. This proves a power saving in every remaining dyad. Restore the Poisson factor $Z/(QD)$, sum over $g\mid N$ and use $\sum_{g\mid N}1/g\ll L$ as in the earlier argument. This proves (6) with the claimed saving. The distributional conclusions follow by the same Euler product evaluation and support argument as [Theorem 30](ShiftRigidity.md).

### Dependent mark coefficients

On a dyadic block take $q$ to be the short modulus and $r$ the long one. Suppose the mark on $q$ is $b$ and that on $r$ is $a$, interchanging the array indices as needed. Sum out $b$ at fixed $q$. For each $a$ the resulting coefficient is
$$
              \lambda_a(q)=\sum_{\substack{b\mid q\\ b\le N^{.16}}}
                                   \mu(q/b)\lambda_{a,b},
                  \qquad |\lambda_a(q)|\le\tau(q).
$$
Smooth logarithmic factors on the two marks separate before this step. In the large-$g$ discard and CRT rounding the divisor bounds already cover these weights. For the long-label model and small-modulus estimates take the absolute value after the $d'$ sum at fixed $q,a$; these are exactly the estimates with the one factor $\tau(q)$ provided for in section 2. In the completion estimate the free variable is never the marked one. In the two-group case include $\lambda_a(q)$ in the coefficient of the group containing $a$. The Fourier matrix estimate is at fixed $q$, and (2)–(4) allow the two grouped coefficients to depend on $q$: after absolute values in the fourth moment the average is over **all tuples of the dyadic lengths** regardless of their coefficients. This proves the full array assertion.

## 4. A larger range of genuine prime multipliers on both sides

**Corollary 40.** In [Theorem 33](MarkedRigidity.md) the upper exponent $1/19$ can be replaced by $2/13$. More generally, fix $0<\gamma<\beta_0<2/13$ and use all pairs $a,b$ with
$$
     ab\le N^{\beta_0},\quad (ab,N)=1,\quad \mu^2(ab)=1,\quad
                         P^-(ab)>N^\gamma
$$
including 1 as either or both marks. Write
$$
   C_{a,b}=\sum_{\substack{aq+bp=N,\ (aq,N)=1\\q,p\ {\rm prime}}}
                         w(aq/N)^2\frac{\log q\log p}{L^2}.
$$
For $0<\tau<\gamma$ one has
$$
 \begin{split}
       \sum_{a,b}\left|C_{a,b}-
                    (1-(-1)^{\omega(ab)})\frac{M_w}{ab}\right|
 \ll_{\gamma,\beta_0,w}\sqrt{M_w E_\tau(N)}+\tau M_w+o(M_w),           \tag{10}
 \end{split}
$$
where $E_\tau$ counts the squarefree pairs with ranks of the same parity in [Theorem 33](MarkedRigidity.md). The $o(M_w)$ may depend on the fixed exponents. The sum of absolute errors allows any subset of mark pairs, chosen after seeing the counts.

To prove this fix $\beta_0<\beta_1<2/13$. Choose the smooth function $\varphi$ from [Theorem 33, section 1](MarkedRigidity.md#1-a-comparison-with-a-marked-divisor) with $0<\delta<1/13-\beta_1/2$. On $n=am$, $r=bl$ put $s=T_{ab}$ and sum
$$
              \mu(d)\mu(e)\varphi(T_d+T_e+s/2)
                    \qquad(d\mid m,\ e\mid l).
$$
The full modulus labels $ad,be$ have sum of exponents $\le1+\delta+s/2<14/13$ and each mark has exponent below $.16$. Use (6) with the mark array equal to the desired signs on the admissible set and zero elsewhere. Insert a smooth cutoff equal to one through $s=\beta_0$ and zero from $\beta_1$ onwards to preserve a fixed margin on the smooth support. The Euler product calculation of Theorem 33 now changes at primes dividing $a$ or $b$, by a joint relative $1+O_\gamma(N^{-\gamma})$. Its leading value is $2M_w/(ab)$ for each mark pair. The reciprocal weights have bounded total mass since $\prod_{N^\gamma<p\le N^{\beta_1}}(1+1/p)^2\ll_{\gamma,\beta_1}1$.

For odd total mark rank use the signs of $C_{a,b}-2M_w/(ab)$. On opposite-parity squarefree physical pairs, complementing $d,e$ on the remaining two coordinates preserves the Möbius sign. The two arguments sum to $T_n+T_r=2+O(1/L)$. Symmetrizing as in [Theorem 33, section 3](MarkedRigidity.md#3-the-complementary-divisors) gives $\Lambda(m)\Lambda(l)/L^2$ with total error $O_{\gamma,w}(M_w/L)$. The absolute bounds there apply on the original pair: at most $2^{2/\gamma}$ mark pairs can occur, and no selected small prime in the rank estimate is removed if its initial constant is chosen sufficiently large in terms of $\gamma$. Thus the small-prime, square and same-parity costs are $O_{\gamma,\beta_0,w}(\tau M_w+M_w/L+\sqrt{M_w E_\tau})$. For even total mark rank the genuine prime outputs already have equal original parity and their total is bounded by the same Cauchy estimate with the polynomial kernel. Both remaining primes exceed $N^{\beta_0}$, so no mark can be one of them. This proves (10). Keeping just $b=1$ proves the one-leg assertion.

The corollary describes a stringent prediction of the parity-saturated alternative. It gives no contradiction with that alternative at present. In particular the product range $14/13$ still leaves a nonempty interval of possible discrepancies all the way up to 2.
