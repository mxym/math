# Extending the interval free of divisor discrepancies

Keep the central unit notation from [the real-shift rigidity theorem](ShiftRigidity.md), including the distribution $T_N$ of the sum of the two divisor logarithms. This note improves the interval in its formula (6). The exponents matter here since one must eventually reach 2 for the strongest conclusion in that theorem.

**Theorem 32 (unconditional).** For any fixed smooth $\varphi$ of compact support in $(-\infty,39/38)$ one has
$$
                   T_N(\varphi)=\varphi''(0)+o_\varphi(1).
                                                                    \tag{1}
$$
In particular every limit in Theorem 30 satisfies
$$
              {\rm supp}\,R\subset[39/38,2],\qquad
              \rho\le e^{-39/38}.
$$
The same progression comparison holds for smooth weights of the two divisor logs separately, supported a fixed distance below their sum $39/38$. For this assertion the predicted sum is the CRT model below. The proof upgrades the short extension used in the [coupled product calculation](../coupled_product/Proof.md) by keeping the Poisson frequency in the trilinear bound and combining that frequency with a factor of the larger Möbius variable when the two labels have unequal lengths.

The number $39/38$ is a sufficient open endpoint of the argument. We make no optimality claim. In particular the interval $[39/38,2]$ of possible discrepancies remains too large to apply the endpoint conclusion of Theorem 30.

## 1. The weighted progression problem

Write $W=w^2$. Before normalization the desired comparison, with an arbitrary fixed log saving $A$, is
$$
 \sum_{\substack{d,e\ge1\\(de,N)=(d,e)=1}}
 \mu(d)\mu(e)\Phi(T_d,T_e)
 \left(\sum_{\substack{d\mid n,\ e\mid N-n\\(n,N)=1}}W(n/N)
           -\frac{\phi(N)}{de}\int W\right)\ll_{A,\Phi,w} NL^{-A}.    \tag{2}
$$
Here $T_j=\log j/L$, and $\Phi$ is smooth, compactly supported where $T_d+T_e<39/38-\epsilon$ for a fixed $0<\epsilon<.001$. For (1) use $\Phi(u,v)=\varphi(u+v)$ on the positive quadrant, smoothly cut off outside a fixed neighborhood of the relevant triangle. The calculation of (7)–(8) in Theorem 30 then evaluates the main sum without any requirement that the support stop at 1.

By inclusion-exclusion over $g\mid N$, set $Z=N/g$ and $n=gm$. The inner conditions reduce to $m\equiv0\bmod d,\ m\equiv Z\bmod e$ with weight $W(m/Z)$ and model $Z\int W/(de)$. Summing the model with $\mu(g)$ restores the density in (2). Fix
$$
                 \xi=\epsilon/1000,\qquad \lambda=10\xi .
$$
It suffices to use $g\le N^\xi$. For larger $g$ the physical absolute sum is bounded by $N^{o(1)}\sum_{g\mid N,\ g>N^\xi}N/g$ by the divisor bound on $m,Z-m$, and the model costs at most an additional log power.

Partition $d,e$ into dyadic ranges of scales $Q,D$, interchanging them if necessary so that $Q\le D$ and reflecting the weight. Write
$$
       \alpha=\log_N Q,\qquad \beta=\log_N D,\qquad
       \Gamma=\alpha+\beta .
$$
Constant endpoint factors below are harmless. Use scales starting at 1 with $[Q,2Q)$, etc. If $\Gamma<1-2\xi$, the CRT rounding error summed over the labels for this $g$ is $O(QD)$, more than adequate even summed over $g$. Remove also the vacuous boxes above $39/38-\epsilon$.

On every remaining box the model alone has arbitrary log saving. At fixed short label $q=d\asymp Q$, the larger variable $r=e\asymp D$ has coefficients $\mu(r){\bf1}_{(r,Nq)=1}$, where $D\ge N^{.499}$ and $Nq<N^3$. The uniform prefix Möbius PNT used in [the principal character calculation](CompositeRatios.md#3-the-principal-character), with $Nq$ removed instead of $N$, gives this after partial summation. The model bound is $O_{B,\Phi}(ZL^{-B})$ per box for every $B$. Hence it remains to treat physical sums for the small $Q$ case, and nonzero Poisson frequencies otherwise.

## 2. Small moduli

Suppose $Q<N^{.1}$, so $D\ge N^{.89}$. Put $k=(Z-m)/r$. We have $k\asymp Z/D$ and $(k,q)=1$ since $(q,Z)=1$. For each $k$ the residue of $r$ is $Z\bar k\bmod q$. As functions of $r$ the smooth weights have uniformly bounded variation on the box. We claim, for every $B$,
$$
 \sum_{\substack{q\asymp Q\\(q,N)=1}}
 \max_{(u,q)=1}\max_{J\subset[D,2D]}
     \left|\sum_{\substack{r\in J\\r\equiv u\bmod q\\(r,N)=1}}
                                   \mu(r)\right|\ll_B D L^{-B}.      \tag{3}
$$
Indeed convolve $\mu$ with the indicator of integers $s$ supported on the prime divisors of $N$. For $s\le N^{.1}$ apply the [maximal-prefix Möbius Bombieri–Vinogradov theorem, (3.1)](https://arxiv.org/html/2610.20242v2#S3) at size $2D/s$ and sum reciprocal weights. The modulus 1 case also follows from the Möbius PNT. For larger $s$ the count in each progression is $O(D/(qs)+1)$. The harmonic tail is $N^{-.05}\exp(O(\sqrt L))$ by the half moment. The number of such $s\le2D$ is $N^{o(1)}$ by Rankin at any fixed $\sigma>0$ and $\sum_{p\mid N}p^{-\sigma}=o_\sigma(L)$, then taking $\sigma$ arbitrarily small. This proves (3). The number of contributing $k$ is $O(Z/D)$ (zero when the dyad is too large), so (3) suffices after summing over $g$ since $\sum_{g\mid N}1/g\ll L$.

## 3. Nonzero frequencies

For the remaining $Q\ge N^{.1}$, Poisson on the single CRT progression gives, after taking out the factor $Z/(qr)$, phases
$$
             e(h Z\bar q/r)=e(hZ/(qr))e(-hZ\bar r/q),
                   \qquad e(t)=\exp(2\pi i t).
$$
The zero frequency is exactly the model. The nonzero frequencies have amplitude $\widehat W(hZ/(qr))$ in addition to the previous weights, with Fourier convention $e(-tx)$. Put
$$
           H_0=\left\lceil N^\xi\max(1,QD/Z)\right\rceil .
$$
Beyond $|h|>H_0$ the rapid decay gives any fixed power saving since $\xi>0$. Split positive and negative frequencies into dyads $|h|\asymp H$, so
$$
     \nu=\log_N H\le \Gamma-1+4\xi+o(1),\qquad
     \nu<.027,\qquad
     1+ZH/(QD)\ll N^{4\xi}.                                         \tag{4}
$$
For the first bound use $\Gamma\ge1-2\xi$ when $QD<Z$.

On these dyads remove the common factor $Z/(QD)$. The other smooth weights, including $QD/(qr)$ and the reciprocity phase, have bounded derivatives of any fixed order in $\log(q/Q),\log(r/D),\log(|h|/H)$. For the latter phase this follows after multiplying by the rapidly decaying Fourier transform. Smoothly extend the three logarithmic intervals by fixed amounts and use Fourier inversion. The resulting separated weights cost $O_{\Phi,w}(1)$ in total Fourier $L^1$ norm. Thus we need a power saving relative to $QD$, **not** to $QDH$, in
$$
              \sum_{\substack{q\asymp Q,\ r\asymp D\\(q,r)=1}}
                       u_q v_r \sum_{h\asymp H} c_h
                                e(\pm Z h\bar r/q),                  \tag{5}
$$
where the weights are bounded by one, supported on units of $N$ for $q,r$, and $v_r=\mu(r){\bf1}_{(r,N)=1}r^{it}$ up to a constant of modulus one. The particular shape of $v_r$ matters only in section 5.

## 4. The nearly equal range

If $\alpha\ge1/2-\lambda$, apply [Bettin–Chandee, Theorem 1](https://arxiv.org/pdf/1502.00769#page=2) with numerator multiplier $\pm Z$ and the third sequence on the **full frequency dyad**. The three square norms together supply $(QDH)^{1/2}$ as an upper bound on the product of norms. After division by $QD$ the estimate is
$$
 \ll N^{2\xi+o(1)}
       \left((QD)^{-3/20} H^{17/20} D^{1/4}
                   +(QD)^{-1/8} H D^{1/8}\right).                    \tag{6}
$$
Here the factor involving the numerator was retained by (4). As usual $o(1)$ in an exponent of an upper estimate denotes the availability of arbitrarily small fixed exponent losses.

The two exponents including $2\xi$, up to those losses, are at most
$$
 \frac{19}{20}\Gamma-\frac{17}{20}-\frac\alpha4+6\xi,\qquad
               \Gamma-1-\frac\alpha8+6\xi .
$$
For the first use $(19/20)(39/38)=39/40=17/20+1/8$. Thus the first exponent is at most $-19\epsilon/20+\lambda/4+6\xi<0$. The second is less than $-.03$. This covers the range with no assumption that $Z$ is a small numerator.

## 5. The remaining polynomial moduli

Take $.1\le\alpha<1/2-\lambda$. Fix $q$ and put $U=N^{.06}$, $m_0=\mu{\bf1}_{[1,U]}$. The identity in Dirichlet convolution
$$
          \mu=2m_0-m_0*m_0*1+(\mu-m_0)*(\mu-m_0)*1
$$
follows from $\mu*1$ being the convolution unit. The first term vanishes. For the second put $r=k l$ where $k\le U^2$ carries $m_0*m_0$ and $l$ is free. The factor $r^{it}$ in this term can be removed by partial summation on the $r$ interval with a cost $O(1+|t|)$, absorbed by the rapidly decaying Fourier coefficients of section 3.

At fixed $k,h$ with $(k,Nq)=1$ open $(l,N)=1$ over divisors $v\mid N$. For $l=v j$ the complete periods in $j$ modulo $q$ are Ramanujan sums of size at most $(h,q)$ since $(Z k v,q)=1$. The incomplete period is $O(q^{1/2+o(1)}(h,q)^{1/2})$ by completion and the [complete Kloosterman estimate, (1)](https://arxiv.org/pdf/1103.2879). In fact the normalized Fourier coefficients of one interval modulo $q$ have absolute sum $O(\log(2q))$ and the complete sums have gcd factor at most $(h,q)^{1/2}$. Summing trivially with $(h,q)\ll H$, the cost at this $q$ is
$$
       \ll N^{o(1)}(D H^2/Q+U^2 Q^{1/2}H^{3/2})
                           \ll D N^{-.04}
$$
for sufficiently large $N$, using $\beta\ge .499$, $.1\le\alpha\le.5$, $\nu<.027$.

For the final convolution write $r=k l$ with both factors $>U$, absorbing the final free factor into $l$. Both coefficient sequences are divisor bounded and the unit and twist factors separate. On dyads $k\asymp K$, $l\asymp J$ with $KJ\asymp D$, separate the product restriction $kl\asymp D$ at cost $N^{o(1)}$. For example use truncated Perron at the two half-integer endpoints, with real part $1/L$ and height $N^{10}$. The distance of $kl$ from an endpoint is at least $1/2$, so the error per triple is $O(N^{-8})$ and the total integral norm is $O(L)$. All dyadic partitions may use integer endpoints, with the integer included at an endpoint specified before taking the half-integer cut.

Keep $h$ with $l$. Write $A_x$ for the sum of the $k$ coefficients at $\bar k\equiv x\bmod q$, and $B_y$ for the sum of the $l,h$ product coefficients at $h\bar l\equiv y\bmod q$. All $k,l$ are units mod $q$, but $h$ need not be. The first squared norm is at most $N^{o(1)} K(1+K/q)$. For the second count the congruences
$$
                       h l'\equiv h'l\bmod q .
$$
Each of the two crossed products is a positive integer $\ll HJ$ with $N^{o(1)}$ choices of its two factors. Counting pairs of congruent integers gives
$$
                       \|B\|_2^2\ll N^{o(1)} HJ(1+HJ/q).
$$
No division by a frequency occurs here. Since $Z$ is a unit modulo $q$, the finite Fourier matrix $e(\pm Zxy/q)$ has norm $\sqrt q$. Therefore the square of this sum divided by $D^2$ is at most
$$
  N^{o(1)}\,\frac{Q H}{D}(1+K/Q)(1+HJ/Q)
   \ll N^{o(1)}\left(\frac{Q H}{D}+\frac HJ+\frac{H^2}K+\frac{H^2}Q\right).
                                                                    \tag{7}
$$
The first exponent is at most $2\alpha-1+4\xi+o(1)<-2\lambda+4\xi+o(1)$. The other three are bounded by $.027-.06$, $.054-.06$, $.054-.1$ respectively up to $o(1)$. Thus (7) saves a fixed power for each fixed $\epsilon$. Sum over $q$ and all dyads to obtain the required saving in (5).

Finally restore $Z/(QD)$, sum over $g$ using $\sum_{g\mid N}N/g\ll NL$, and take the arbitrary log savings in the small-modulus and model estimates large enough. This proves (2) and Theorem 32.

## 6. Consequence for the location of the remaining terms

Away from both axes the same proof gives more than the scalar cutoff. In the region
$$
      1\le\alpha+\beta<39/38,\qquad\alpha\le\beta
$$
the two relevant bounds are (6) for the nearly equal range and (7) for the rest, together with (3) for very small $\alpha$. The loss of strength at the stated endpoint comes from the first summand of (6) at $(\alpha,\beta)=(1/2,10/19)$. This is a limitation of the estimates, not an example attaining them.
