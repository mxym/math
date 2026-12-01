# Logarithmic asymptotics of radical-fibre moments

This author-checked note studies radical fibres. Here the radical is the largest squarefree divisor, not the odd-valuation squarefree part. This note proves a logarithmic asymptotic for fixed integer moments. As a separate application it sharpens only the stretched-exponential factor in the known count for pointwise radical matching.

## 1. Theorem

For \(X\ge Y\ge1\), write
\[
 F_r(X)=\#\{n\le X:\operatorname{rad}(n)=r\},\qquad
 M_h(X,Y)=\sum_{r\le Y} F_r(X)^h .
\]
Fix an integer \(h\ge1\). Suppose \(X\to\infty\) and \(\log Y/\log X\to\alpha\in(0,1)\), and set \(v=\log(X/Y)\). Then
\[
 \log\frac{M_h(X,Y)}Y
 \ \sim\
 K_h\left(\frac{v}{\log v}\right)^{h/(h+1)},\qquad
 K_h=\frac{(h+1)^{(2h+1)/(h+1)}}{h}.
 \tag{1}
\]
For \(h\ge2\) the same assertion holds if all \(h\) entries in each tuple are required to be distinct. The assertion is only on the displayed log scale, not a relative asymptotic of the moment itself or a claim uniform in \(h\).

For \(h=1\), the constant \(K_1=2\sqrt2\) agrees with the established, stronger first-moment result of [Olivier Robert and Gérald Tenenbaum, *Sur la répartition du noyau d'un entier*](https://tenenb.perso.math.cnrs.fr/PPP/Nxy.pdf), in particular their \(N(x,y)\sim yF(v)\) regime and expansion (2.12). The calculation here gives the fixed-integer higher-moment analogue on the log scale. [Lebowitz-Lockard, *On pairs of consecutive sequences with the same radicals*, Theorems 6 and 9](https://arxiv.org/html/2507.09899v1) already obtains the power \(X^{1/k}\) for matching \(k\) offsets; §5 below refines their subpower factor. The proof below does not use any conjectural radical inequality, Pell exceptional bounds, or an independence assumption about consecutive integer values.

## 2. A joint Euler product

For \(\boldsymbol{\sigma}=(\sigma_1,\ldots,\sigma_h)\) positive define
\[
 Z(\boldsymbol{\sigma})=\sum_{a_1,\ldots,a_h\ge1}
 \frac{a_1^{-\sigma_1}\cdots a_h^{-\sigma_h}}{\operatorname{rad}(a_1\cdots a_h)}
 =\prod_p\left(1+\frac{\prod_{j=1}^h(1-p^{-\sigma_j})^{-1}-1}{p}\right).
 \tag{2}
\]
The Euler product is obtained by summing the vector of nonnegative exponents at each prime; convergence follows because for \(p\) large the numerator of the fraction is \(O_{\boldsymbol{\sigma}}(p^{-\min_j\sigma_j})\). All terms are nonnegative.

For fixed constants \(c_j>0\), with \(s\downarrow0\) and \(B=\log(1/s)\), we claim
\[
 \log Z(c_1s,\ldots,c_hs)
 \sim \frac{s^{-h}B^{-h}}{h^{h+1}\prod_j c_j}.
 \tag{3}
\]
Indeed, put \(b(t)=\prod_j(1-e^{-c_jt})^{-1}-1\). It has \(b(t)\sim (\prod_j c_j)^{-1}t^{-h}\) at \(0\), \(b(t)=O(e^{-c_*t})\) at infinity, and hence \(b(t)\ll t^{-h}\) everywhere, with constants depending only on the fixed \(c_j\). The prime sum in \(\log Z\) has terms \(\log(1+b(s\log p)/p)\).

Fix \(0<\eta<h\). The primes \(p\le s^{-h+\eta}\) contribute \(O(s^{-h+\eta}B)\) because every term is \(O(B)\). This is \(o(s^{-h}B^{-h})\). The primes \(p>\exp(s^{-1/2})\) contribute at most \(O(s^{-h/2})\): bound the logarithm by \(b(s\log p)/p\ll s^{-h}/[p(\log p)^h]\) and apply
\[
 \sum_{p>L}\frac1{p(\log p)^h}\ \sim\ \frac1{h(\log L)^h}
 \tag{4}
\]
as \(L\to\infty\), which follows by partial summation from PNT. For \(p\le\exp(s^{-1/2})\), \(s\log p\le\sqrt{s}\) and the asymptotic for \(b(t)\) at zero is uniform. An upper bound on the remaining logarithms by \(b(s\log p)/p\) then gives the leading coefficient at most \(1/[h(h-\eta)^h\prod_j c_j]\) times \(s^{-h}B^{-h}\). Conversely for \(s^{-h-\eta}<p\le\exp(s^{-1/2})\), the ratio \(b(s\log p)/p\) is at most \(O(s^\eta/B^h)=o(1)\). Here the logarithm is \((1+o(1))b(s\log p)/p\), uniformly. Keeping only this band and using (4) yields lower coefficient \(1/[h(h+\eta)^h\prod_j c_j]\). Letting \(\eta\downarrow0\) proves (3).

## 3. Upper bound and saddle scale

Write \(n_j=r a_j\), so \(\operatorname{rad}(n_j)=r\) if and only if \(r\) is squarefree and \(\operatorname{rad}(a_j)\mid r\). For \(0<hs<1\), Rankin's inequality and a sum over multiples of \(d=\operatorname{rad}(a_1\cdots a_h)\) give
\[
 \begin{split}
 M_h(X,Y)
 &\le X^{hs}\sum_{a_1,\ldots,a_h\ge1}(a_1\cdots a_h)^{-s}
          \sum_{\substack{r\le Y\\ d\mid r}} r^{-hs}\\
 &\le \frac{Y}{1-hs}\exp(hsv)\,Z(s,\ldots,s).
 \end{split} \tag{5}
\]
In the second line use \(\sum_{r\le Y,d\mid r}r^{-hs}\le (1-hs)^{-1}Y^{1-hs}/d\), valid also when \(d>Y\) (the sum is zero). Dropping squarefreeness on the upper bound is harmless here.

Put \(C_h=h^{-h-1}\) and \(Q(s)=C_h s^{-h}(\log(1/s))^{-h}\). The choice
\[
 s_0=\frac{(h+1)^{h/(h+1)}}{h}\,
       v^{-1/(h+1)}(\log v)^{-h/(h+1)}
\]
satisfies \(Q(s_0)\sim v s_0\); this follows by substituting \(\log(1/s_0)\sim(\log v)/(h+1)\). Equations (3) and (5) give \(\log(M_h/Y)\le(h+1+o(1))v s_0\), the upper bound in (1).

## 4. Matching lower bound by joint tilting

For positive \(s\), give each tuple \((a_1,\ldots,a_h)\) probability
\[
 Z(s,\ldots,s)^{-1}(a_1\cdots a_h)^{-s}/\operatorname{rad}(a_1\cdots a_h).
 \tag{6}
\]
Let \(L_j=\log a_j\). For fixed \(-1<t<1\), the log moment generating function of \(sL_j\) under (6) is
\[
 \log\mathbb E_s e^{t s L_j}
 = \log Z(s,\ldots,(1-t)s,\ldots,s)-\log Z(s,\ldots,s)
 = (t/(1-t)+o(1))Q(s)
\]
by (3). It follows that for each fixed \(0<\epsilon<1\), \(sL_j/Q(s)\in[1-\epsilon,1+\epsilon]\) except with probability \(O_\epsilon(e^{-c_\epsilon Q(s)})\), for all sufficiently small \(s\). For the upper side choose a sufficiently small fixed \(t>0\) in Markov's inequality: the coefficient of \(Q(s)\) is at most \(-t\epsilon+t^2/(1-t)+o(1)<0\). For the lower side use parameter \(-t\), giving coefficient \(-t\epsilon+t^2/(1+t)+o(1)<0\). As \(h\) is fixed, this holds simultaneously for all \(j\).

We also need the support \(d=\operatorname{rad}(a_1\cdots a_h)\) not too large for an elementary squarefree-multiple count. The probability that a prime \(p\) appears under (6) is at most \(b(s\log p)/p\) with all \(c_j=1\), by (2). For \(p\le \exp(1/s)\), the contribution to \(\mathbb E_s\log d\) is at most
\[
 O_h\left(s^{-h}\sum_{p\le\exp(1/s)}\frac1{p(\log p)^{h-1}}\right)
 = O_h\big(s^{-h}(1+\log(1/s))\big),
\]
using Mertens for \(h=1\) and convergence for \(h\ge2\). For \(p>\exp(1/s)\), \(b(s\log p)\ll p^{-s}\), and \(\sum_p(\log p)p^{-1-s}=O(1/s)\) by partial summation from \(\vartheta(u)\ll u\). Thus \(\mathbb E_s\log d=O_h(s^{-h}(1+\log(1/s)))\). At a fixed multiple of \(s_0\) this is \(o(v)\) since \(h/(h+1)<1\). As \(\log Y\asymp v\), Markov implies \(d\le Y^{1/10}\) with probability \(1-o(1)\).

Uniformly for squarefree \(d\le Y^{1/10}\), there are
\[
 \#\{Y/2<r\le Y:\mu^2(r)=1,\ d\mid r\}
 =\frac{6}{\pi^2}\prod_{p\mid d}\frac{p}{p+1}\frac{Y}{2d}
     +O\big(\tau(d)\sqrt{Y/d}\big)
 \ \gg\ \frac{Y}{d\log(2Y)}
 \tag{7}
\]
as \(Y\to\infty\). To prove the estimate set \(r=dq\), require both \((q,d)=1\) and \(\mu^2(q)=1\), expand the latter as \(\sum_{\ell^2\mid q}\mu(\ell)\), and use \(\#\{j\le U:(j,d)=1\}=U\phi(d)/d+O(\tau(d))\) for each \(\ell\le\sqrt{Y/d}\) coprime to \(d\). The absolutely convergent \(\ell^{-2}\) sum gives the main coefficient and the truncated tail costs \(O(\sqrt{Y/d})\). For the lower bound on the product in (7), the sum of \(1/p\) over \(p\mid d\) is at most \(\log\log(2d)+O(1)\): split \(p\) at \(\max(2,\log(2d))\), then use the integer harmonic sum below the cutoff and \(\omega(d)\le\log d/\log2\) above it. This yields \(\prod_{p\mid d}p/(p+1)\gg1/\log(2d)\). The error is negligible uniformly by \(\tau(d)\le d\) and \(d\le Y^{1/10}\).

Fix \(0<\epsilon<1/4\) and take \(s=(1-\epsilon)^{-1/(h+1)}s_0\). Then \(Q(s)/s\sim(1-\epsilon)v\). The two probability conclusions imply with probability \(1-o(1)\) under (6) that all \(L_j\in[(1-2\epsilon)v,v]\) and \(d\le Y^{1/10}\). Every tuple in this event has \(a_j\le X/Y\). For each \(r\) counted by (7), all \(r a_j\le X\) and all their radicals equal \(r\). Thus summing first over such tuples and then their squarefree multiples gives
\[
 \frac{M_h(X,Y)}Y
 \gg \frac{1}{\log(2Y)} Z(s,\ldots,s)\exp(hs(1-2\epsilon)v)(1-o(1)).
\]
Indeed removing the probability tilt multiplies each tuple's probability by \(Z(s,\ldots,s)\exp(s\sum L_j)\), leaving the weight \(1/d\) appropriate to (7). Taking logs, \(\log\log(2Y)\) is negligible on the scale \(v s_0\). By (3), \(\log Z(s,\ldots,s)\sim Q(s)\sim(1-\epsilon)v s\). This gives lower coefficient \([h(1-2\epsilon)+(1-\epsilon)](1-\epsilon)^{-1/(h+1)}\) times \(v s_0\); let \(\epsilon\downarrow0\) to prove (1). For distinct tuples, the loss from imposing distinctness is at most \(\binom h2 M_{h-1}\), since any equality merges two positions; this is \(o(M_h)\) by (1) and \(h/(h+1)>(h-1)/h\).

## 5. Sharpening the upper count in Erdős #850

For fixed \(k\ge2\) let \(C_k(X)\) count \(1\le m<n\le X\) such that
\(\operatorname{rad}(m+i)=\operatorname{rad}(n+i)\) for every \(0\le i<k\). Denote each common radical by \(r_i\). Then each \(r_i\mid n-m\); hence \(\operatorname{lcm}_{i<k}r_i\mid n-m\). If a prime divides two different \(n+i\) then it is less than \(k\), since it divides their nonzero difference. Therefore
\[
 \prod_{i<k}r_i\le B_k(n-m)\le B_k X,\qquad
 B_k=\prod_{p<k}p^{k-1}.
\]
In particular some \(r_i\le(B_k X)^{1/k}\). For each fixed \(i\) the map \((m,n)\mapsto(m+i,n+i)\) is injective into the two-coordinate tuples counted by \(M_2(X+k,(B_kX)^{1/k})\). Taking the union over \(i\) and applying (1) gives
\[
 C_k(X)\le X^{1/k}\exp\left[
  \left(\frac{3^{5/3}}2(1-1/k)^{2/3}+o(1)\right)
       \left(\frac{\log X}{\log\log X}\right)^{2/3}
                       \right].
 \tag{8}
\]
For [Erdős #850](https://www.erdosproblems.com/850), \(k=3\), the displayed coefficient is \(3/2^{1/3}\). The older count has the same power \(X^{1/k}\); the new stretched-exponential factor is smaller. Sharpness of (1) does not assert sharpness of (8), since (8) counts with all offset conditions but uses only one for its upper estimate. The theorem neither proves finiteness nor treats equal radicals of *whole products* with unmatched individual coordinates as in #931.

## 6. Finite verification of the tuple transformation

An independent finite comparison used \(X=15,22,33,48,64,80\), \(Y\in\{1,\lfloor\sqrt X\rfloor,\lfloor X/2\rfloor,X\}\) and \(h=1,2,3\). In each of the 72 cases the direct scan of \(n\le X\) by its radical was compared with the swapped sum enumerating \(a_j\) and counting squarefree multiples of \(\operatorname{rad}(a_1\cdots a_h)\) at most \(\min(Y,\lfloor X/\max_j a_j\rfloor)\). Both agreed; the 48 cases \(h\ge2\) also agreed when retaining only distinct entries. These checks do not test the analytic limiting estimate.
