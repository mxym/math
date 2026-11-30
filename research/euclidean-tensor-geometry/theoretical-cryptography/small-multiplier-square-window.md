# Coverage of the small-multiplier square window

## Result and scope

Let $Y\to\infty$, let $K=K(Y)\to\infty$, and let $T=T(Y)\ge 1$. Suppose
\[
K^{3/2}T=o(Y).
\]
For ordered distinct primes $p,q\in[Y,2Y]$, consider the purely arithmetic property
\[
\exists a,b\in\mathbb Z_{>0},\quad ab\le K,\qquad
a p+b q-2\sqrt{abpq}\le T. \tag{1}
\]
The number of ordered pairs with (1) is
\[
\left(\frac{128}{27\zeta(2)}(2^{3/4}-1)^2+o(1)\right)
\frac{K^{3/4}Y^{3/2}\sqrt{T}}{(\log Y)^2}. \tag{2}
\]
In particular the density among these balanced pairs is asymptotic to the same constant times $K^{3/4}\sqrt{T/Y}$. The fraction of distinct products is the same, because the property is symmetric in the primes and each such product has exactly two ordered pairs.

The assertion is a coverage statement about the weighted-square identity, not an algorithm for generating factors or a runtime lower bound for integer factorization. It bounds even the union over *all* multipliers in the stated envelope, so choosing a subset adaptively cannot increase that coverage. If $L$ is the input bit length and $K,T$ are polynomial in $L$, the covered fraction is exponentially small in $L$. The bound on coverage alone says nothing about other representations or larger numeric multipliers.

The square-window connection is the classical identity
\[
(ap+bq)^2-4abpq=(ap-bq)^2.
\]
On supplied integers, checking an equality of this form and checking the window are exact operations on numbers of $O(L+\log K+\log T)$ bits when $T$ is an integer. For instance the inequality in (1) reduces to comparing $(ap+bq-T)^2$ and $4abpq$ if $ap+bq>T$. This does not produce an appropriate witness from the product alone.

## 1. Reduction to disjoint strips

Write $E_{a,b}(p,q)=(\sqrt{ap}-\sqrt{bq})^2$. Removing a common multiplier cannot hurt: $E_{da,db}=dE_{a,b}$. Thus only coprime $a,b$ are needed. From $E_{a,b}\le T=o(Y)$ and $ap,bq\ge Y$, the ratio of their square roots is $1+o(1)$ uniformly. As $p,q\in[Y,2Y]$, for large $Y$ this forces $r=a/b\in[1/4,4]$, hence $a,b\le 2\sqrt K$. For a fixed $p$, the allowed $q$ lie in
\[
I_{a,b}(p)=
\left[
rp+\frac{T}{b}-\frac{2\sqrt{apT}}{b},\
rp+\frac{T}{b}+\frac{2\sqrt{apT}}{b}
\right]\cap[Y,2Y]. \tag{3}
\]
Here $\sqrt{ap}>\sqrt T$ for large $Y$. The endpoints before clipping are at distance $O(\sqrt{YT/b})$ from $rp$.

For two distinct reduced ratios with denominators $b_1,b_2$, the centers are separated by at least $Y/(b_1b_2)$. The ratio of the sum of their radii to this distance is at most
\[
O\!\left(\sqrt{T/Y}\,(\sqrt{b_1}b_2+b_1\sqrt{b_2})\right)
=O\!\left(K^{3/4}\sqrt{T/Y}\right)=o(1).
\]
The strips are consequently disjoint for each fixed $p$ once $Y$ is sufficiently large. This uses the whole envelope, not a coprimality assumption on selected primes.

For $0<\delta<1$, the contribution of $b<\delta\sqrt K$ is
\[
O\!\left(\delta^{3/2}\frac{K^{3/4}Y^{3/2}\sqrt T}{(\log Y)^2}\right). \tag{4}
\]
Indeed there are $O(b)$ choices of $a$ per $b$, and for any $p$ the prime count in (3) is $O(\sqrt{YT/b}/\log Y)$ by the short-interval Brun–Titchmarsh bound. For the upper bound use the unclipped interval, whose length is comparable to $\sqrt{YT/b}$, hence at least a constant times $Y^{1/3}$: $T\ge1$ and $K\le Y^{2/3}$ for large $Y$. Sum over $b<\delta\sqrt K$ and over the $O(Y/\log Y)$ prime choices of $p$. The same bound with $\delta$ omitted holds for the full panel independently of disjointness.

## 2. Uniform prime-pair estimate

Put $W=\sqrt{YT}\,K^{-1/4}$; then $W\gg Y^{1/3}$ and $W=o(Y)$. For $b\ge\delta\sqrt K$, lengths before clipping are between fixed positive multiples of $W$ (constants may depend on $\delta$). We first handle constant-length intervals with centers $rp$. Uniformly for $r\in[1/4,4]$, a real interval $J\subset[Y,2Y]$, and fixed offsets $H_{\pm}\ge0$ with sum $h=H_-+H_+\asymp_{\delta}W$,
\[
\sum_{\substack{p\in J\\p\ \mathrm{prime}}}
 \big(\pi(rp+H_+)-\pi(rp-H_-)\big)
 =\frac{|J|\,h}{(\log Y)^2}
 +o_{\delta}\!\left(\frac{Y W}{(\log Y)^2}\right). \tag{5}
\]
Here the error is uniform also in the offsets, with the stated bounds on $h$.

To prove (5), apply Zaccagnini's additive Selberg-integral theorem (p. 225, with its function $\varepsilon(x)=0$) on a bounded number of dyadic intervals covering all right endpoints, which lie at constant multiples of $Y$. It gives
\[
\int \left|\pi(t)-\pi(t-h)-h/\log t\right|^2dt
 \ll_{\delta} Yh^2(\log\log Y)^2/(\log Y)^4.
\]
This use is allowed since $h\gg_{\delta}Y^{1/3}$ and $h=o(Y)$. Take relative error tolerance $\rho=(\log Y)^{-1/8}$. Right endpoints $t_p=rp+H_+$ for distinct integers $p$ are at least $1/4$ apart. Moving such an endpoint by at most $1/16$ changes the difference of the prime counts by at most two and the smooth main term by $o(1)$. An endpoint with discrepancy at least $2\rho h/\log Y$ therefore gives a disjoint interval of fixed positive length with discrepancy at least $\rho h/\log Y$ for large $Y$. The number of exceptional integer endpoints is
\[
O_{\delta}\!\left(\frac{Y(\log\log Y)^2}{\rho^2(\log Y)^2}\right)
=o_{\delta}(Y/\log Y).
\]
On these endpoints Brun–Titchmarsh bounds the inner count by $O_{\delta}(W/\log Y)$. On the other endpoints the count equals $h/\log Y+O_{\delta}(\rho W/\log Y)$. The prime number theorem, used by subtracting its cumulative estimates at the endpoints of $J$, gives $\#\{p\text{ prime in }J\}=|J|/\log Y+o(Y/\log Y)$ uniformly. This proves (5). Either choice of open or closed endpoints modifies the total by at most $O(Y/\log Y)=o(YW/(\log Y)^2)$.

For the actual variable-length strips, (5) and a finite partition of the $p/Y$ interval give, uniformly for $b\ge\delta\sqrt K$,
\[
\sum_{\substack{Y\le p\le2Y\\p\ \mathrm{prime}}}
 \#\{q\text{ prime}:q\in I_{a,b}(p)\}
=
\frac{1}{(\log Y)^2}
 \int_Y^{2Y}\frac{4\sqrt{apT}}{b}\,\mathbf 1_{\{Y\le rp\le2Y\}}\,dp
+o_{\delta}\!\left(\frac{YW}{(\log Y)^2}\right). \tag{6}
\]
Here are the truncation details. On bins of width at most $\eta Y$, the offsets $2\sqrt{apT}/b$ change by $O_{\delta}(\eta W)$. The displacement $T/b$ in (3) is $o_{\delta}(W)$, uniformly, because its ratio to the main half-width is $O(\sqrt{T/(aY)})$. For $rp$ within $O(\eta Y)$ of either boundary there are at most two $p$-intervals of total length $O(\eta Y)$. For fixed $\eta>0$, their contribution is $O_{\delta}(\eta YW/(\log Y)^2)$, applying Brun–Titchmarsh to the $p$- and $q$-intervals. The boundary integral has the same bound. Off the boundary, squeeze each allowable interval using its maximum and minimum constant offsets on each bin, and apply (5) to those bins. First let $Y\to\infty$ with $\delta,\eta$ fixed, then $\eta\downarrow0$. This proves (6) with the claimed uniformity.

## 3. Reduced-ratio count and the constant

There are $O(K)$ slopes under consideration, so summing the uniform error in (6) gives $o_\delta(KYW/(\log Y)^2)$. The diagonal $p=q$ has at most $O(Y/\log Y)$ occurrences, because the strips are disjoint, and is negligible.

Scale $p=Yx$, $a=\sqrt K\,\alpha$, and $b=\sqrt K\,\beta$. Primitive points $(a,b)$ have limiting planar density $1/\zeta(2)$ on the bounded scaled region. With $\beta\ge\delta$, this follows directly by Möbius inversion and Riemann sums: points with both coordinates divisible by $d$ are at most $O(K/d^2)$, so the tails tend to zero uniformly, and each fixed $d$ gives density $d^{-2}$. The integrand is bounded away from $\beta=0$ and has only measure-zero discontinuity sets. The region with $\beta<\delta$ is controlled by (4); its limiting integral is likewise $O(\delta^{3/2})$. Thus, upon dividing by $K^{3/4}Y^{3/2}\sqrt T/(\log Y)^2$, the main term tends to
\[
\frac4{\zeta(2)}\int_1^2\!\sqrt x
 \iint_{\substack{\alpha\beta\le1\\1\le\alpha x/\beta\le2}}
 \frac{\sqrt\alpha}{\beta}\,d\alpha\,d\beta\,dx.
\]
Use $r=\alpha/\beta$ and $d\alpha\,d\beta=\beta\,dr\,d\beta$. The inner integral over $0<\beta\le r^{-1/2}$ gives $(2/3)r^{-1/4}$. The two remaining integrations give
\[
\frac{8}{3\zeta(2)}
  \int_1^2\sqrt x\int_{1/x}^{2/x}r^{-1/4}\,dr\,dx
=\frac{128}{27\zeta(2)}(2^{3/4}-1)^2.
\]
This completes (2).

## Checks

As an exact endpoint check, 35,561 small integer tests near strip endpoints and range boundaries compared the cleared-square criterion with the interval in (3); 5,649 were inside strips. No two primitive strips overlapped in the tested small-envelope ranges. A separate numerical sum of the exact scaled integral weights of the primitive slopes at $K=100,10^4,10^6,10^7$ gave about 1.37257, 1.34162, 1.33972, and 1.33967, compared with the limiting constant 1.3396846. These checks are not evidence replacing the asymptotic argument.

## Source and comparison

- [Lehman, *Factoring large integers*, Math. Comp. 28 (1974), 637–646](https://doi.org/10.1090/S0025-5718-1974-0340163-2) introduced the classical square-multiplier method. [Hales–Hiary, *A generalization of Lehman’s method*](https://doi.org/10.1007/s11139-024-00959-7) analyze algorithmic numeric ranges through approximation to factor ratios. [Hittmeir, *Integer factorization as subset-sum problem*, §4](https://arxiv.org/abs/2205.10074v2) refines the cost of searching a given window; that is distinct from the fraction with a witness in a given envelope. The present statement instead estimates the fraction of prime pairs *admitting* a witness when all multipliers and the window are restricted; it is not their worst-case algorithm or a claim about their runtime.
- [Zaccagnini, *Primes in almost all short intervals*, Acta Arith. 84 (1998), 225–244, p. 225](https://matwbn.icm.edu.pl/ksiazki/aa/aa84/aa8432.pdf) is the quantitative prime-count input. It gives the additive varying-endpoint integral used here with a constant interval length. Prime pairs on shifted strips with many reduced slopes are obtained by (5)–(6), rather than by assuming independently distributed primes.
- The short-interval upper bound used is the standard Brun–Titchmarsh bound at modulus one, as also noted on p. 225 of the preceding source. No stronger lower bound for unrestricted algorithms follows.
