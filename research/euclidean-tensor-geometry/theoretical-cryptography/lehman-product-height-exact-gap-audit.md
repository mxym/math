# The exact normalized gap in Lehman's product-height dissection

This is a mathematical audit of the approximation inequality in R. S. Lehman, [*Factoring large integers*](https://doi.org/10.1090/S0025-5718-1974-0340163-2), §§2–4, particularly (2.1), §3 Lemmas 1–2 and (4.8)–(4.10). The original product-height Farey dissection is Lehman's. The refinements here are the exact uniform constant on his ratio domain, its unique real boundary extremizer, and the distinction between the mediant cut for a squared-error proxy and the cut for the exact gap. No algorithm for finding unknown factors, no new time bound, and no claim about individual inputs follow.

## 1. The model and the result

For an integer $r\ge1$ and a real ratio $x>0$, put
\[
{\cal A}_r=\{(a,b)\in\mathbb Z_{>0}^2:ab\le r\},\qquad
W_{a,b}(x)=(a-bx)^2/x,
\]
\[
G_{a,b}(x)=\sqrt{ab}\bigl(a/\sqrt x+b\sqrt x-2\sqrt{ab}\bigr).
\]
For $N=pq$ and $x=p/q$, the quantity $G$ is the gap $aq+bp-2\sqrt{abN}$ divided by $\sqrt{N/(ab)}$. The domain $1/(r+1)<x\le1$ in the source is exactly its inequality on $p$. Write $w_r(x)=\min_{\cal A_r} W_{a,b}(x)$ and $g_r(x)=\min_{\cal A_r} G_{a,b}(x)$.

**Proposition.** On $[1/(r+1),1]$,
\[
\max_x w_r(x)=\frac1{r+1},\qquad
\max_x g_r(x)=C_r=\sqrt{4r^2+\frac{r}{r+1}}-2r.
\]
The second maximum is attained only at $x=1/(r+1)$, where $(1,r)$ is the unique minimizing pair. Thus on Lehman's strict-left domain the second supremum is unchanged but is not attained. It is also the supremum on the source's odd distinct prime-pair inputs with $r$ **fixed**, $r<\sqrt{pq}$ and $p/q>1/(r+1)$. In particular
\[
 C_r=\frac1{4(r+1)}-\frac1{64r(r+1)^2}+O(r^{-5}),
\]
so the leading constant in the original bound is optimal on that ratio domain.

The exact lower envelope for $G$ on an interior gap between consecutive positive product-height fractions uses only its two adjacent fractions. Its two errors cross once, but **not** at the mediant: the crossing lies strictly between the mediant and the neighbor with the larger product $ab$. In contrast the lower envelope for $W$ crosses exactly at the mediant.

## 2. The squared-error envelope

Nonprimitive pairs may be discarded: replacing $(a,b)$ by $(ja,jb)$ multiplies both errors by $j^2$. Let $S_r$ be the ordered reduced fractions $a/b\in[0,1]$ with $ab\le r$ and $b>0$, including $0/1$. Consecutive $a/b<c/d$ have $bc-ad=1$ and $(a+c)(b+d)>r$. For completeness, mediant insertion starting from $0/1,1/1$ preserves determinant one and reducedness. In a remaining gap any integral pair representing a fraction strictly inside it is $\alpha(a,b)+\beta(c,d)$ with integers $\alpha,\beta\ge1$: this follows from unimodularity and the two determinant signs. Both coordinates are at least those of the mediant. If its product is permitted, the mediant's product is permitted. This proves that the finite insertion process includes exactly the desired reduced fractions.

On a gap with two positive endpoints, let $E=|a-bx|/\sqrt x$, $F=|c-dx|/\sqrt x$. The two signed errors have opposite signs. Any other primitive positive pair with product at most $r$, including one with numerator greater than denominator, has unimodular coordinates of opposite signs: both positive would put it inside the gap, both negative give a negative denominator, and a zero coordinate gives one of the endpoints. Its absolute normalized error is therefore at least $E+F$. It follows that $w_r(x)=\min(E^2,F^2)$. The left endpoint's error increases strictly and the right one's decreases strictly across the gap, so their minimum has a unique maximum where $E=F$, namely $x=(a+c)/(b+d)$. At that point each unnormalized absolute linear error is $1/(b+d)$, and the squared normalized error is exactly $1/((a+c)(b+d))\le1/(r+1)$.

On the first interval $1/(r+1)\le x\le1/r$, every $a-bx$ is nonnegative. The pair $(1,r)$ gives $1-rx$. If $a=1,b<r$ the error is at least $1-rx+x\ge 2(1-rx)$. If $a\ge2$, then $b\le r$ and the error is at least $2-rx\ge2(1-rx)$. Thus $w_r(x)=(1-rx)^2/x$, strictly decreasing to zero from $1/(r+1)$. The case $r=1$ has only this interval. The complete equality set for the first maximum consists of the left boundary and any positive-gap mediants of product exactly $r+1$.

## 3. Transfer to the exact gap, and sharpness

For $k=ab$ the exact algebraic relation is
\[
 W=4G+G^2/k,\qquad
 G=H_k(W)=2k\bigl(\sqrt{1+W/(4k)}-1\bigr).
\]
Indeed $W=(a/\sqrt x+b\sqrt x)^2-4ab$. The nonnegative inverse $H_k$ is increasing in $W$ and strictly increasing in $k$ when $W>0$. If $0<w\le1/2$, then $H_1(4w)=2w/(\sqrt{1+w}+1)>w/4\ge H_r(w)$. Consequently the non-neighbors in an interior positive gap cannot improve the exact $G$ of its better squared-error neighbor. The same argument shows that $(1,r)$ minimizes $G$ throughout the first interval; at $x=1/r$ the zero gap singles out the reduced endpoint. This proves the exact lower envelope description without equating minimizers of $W$ and $G$ in a positive gap.

For all $x$ under consideration a $W$-minimizer gives $g_r(x)\le H_r(1/(r+1))=C_r$. Equality holds at the left boundary by the first-interval formula. Any other equality must be a positive-gap mediant with product $r+1$ by §2. Its two endpoints cannot both have height $r$. In fact, if $ab=cd>0$ and $a/b<c/d$, then $a<c$ and $b>d$, so $bc-ad=(c-a)b+a(b-d)\ge2$, contrary to determinant one. At least one endpoint therefore gives strict inequality under $H_k$. This proves uniqueness. It also shows the two exact endpoint errors differ at their mediant. Each exact error has the same strict monotonic direction as its own squared error, so the crossing shifts toward the endpoint of larger height. For example, for $r=2$ the exact crossing between $1/2$ and $1/1$ lies to the left of $2/3$; their $W$ values at $2/3$ are both $1/6$.

For the prime-pair sharpness take arbitrarily large odd primes $p$ and an odd prime $q<(r+1)p$ with $q/((r+1)p)\to1$. This is existence by the prime number theorem, for fixed $r$: every fixed relative subinterval immediately below $(r+1)p$ contains a prime once $p$ is large enough. Then $q>p$, $r<\sqrt{pq}$ eventually, and the ratios approach the boundary from above. The minimum of finitely many continuous error functions is continuous. No simultaneous asymptotic claim for $r=r(N)$ is needed for this fixed-$r$ sharpness statement.

## 4. Source and arithmetic-cost boundary

- Lehman's pp. 637–638 use a deterministic **elementary-operation** model, counting extraction of a square root as one operation. That arithmetic model is not a bit model. The geometric part for a prime-pair input is existential, and does not assume the existence of a polynomial-time primitive accepting only $N$ and supplying an adjacent ratio cell.
- Hittmeir, [*A time-space tradeoff for Lehman's deterministic integer factorization method*](https://doi.org/10.1090/mcom/3623), uses the strict domain above in Theorem 2.1. His separate Theorem 1.1 is unconditional, deterministic, and for complete prime factorization of general positive $N$ in the multitape bit model; its bound is $O(M_{\rm int}(N^{2/9}\log^{5/3}N)\log N)$. Section 6 explicitly handles the reduction to the prime-or-two-distinct-primes stage. This note changes none of the full theorem, its cost, or its preprocessing.
- Harvey, [*An exponent one-fifth algorithm for deterministic integer factorisation*](https://arxiv.org/html/2010.05450), Lemma 3.3 and Remark 3.4, proves a different version using a denominator bound and the smaller ratio domain $1/r\le p/q<1$, with $1/(4r)$ rather than the original $1/(4(r+1))$. His rationalization of the same gap already implies $W\ge 4G$; the equality term and the product-height extremal analysis above are what distinguish this note. The sharpness here is not claimed for his smaller domain. Hales and Hiary, [*A generalization of Lehman's method*](https://link.springer.com/article/10.1007/s11139-024-00959-7), §2 eq. (2), quotes the Harvey version before extending the mean-gap argument to prime powers. Neither comparison source asserts this exact extremum on Lehman's original domain.
- If the ratio $x=u/v$ and a pair $(a,b)$ are **both given** as integers and $c=C/D\ge0$ is a supplied rational threshold with $D>0$, the comparison $G\le c$ is exactly
  \[
  ab D^2(av-bu)^2\le uv(4abCD+C^2)
  \]
  by $W=4G+G^2/(ab)$. This compares a constant number of products of $O(L)$-bit integers, $L$ the total length of the data; even schoolbook multiplication gives $O(L^2)$ bit operations. The cost refers only to verification of this given-data inequality, not to supplying the ratio, the pair, or a prime factorization from $N$.

**Fixed arithmetic check.** Exhaustive comparison of reduced positive pairs of product $\le r$ for $1\le r\le64$, on reduced rational ratios in the indicated domain of denominator at most 60, checked 66,886 ratios, including 62,593 interiors of positive gaps and 59 exact left boundaries. Separate exact determinant and mediant-error checks covered 3,138 adjacent positive gaps. To compare to the algebraic $C_r$ with integer arithmetic, use $4C_r+C_r^2/r=1/(r+1)$; for $k<r$ the test is $T\ge0$ and $4T+T^2/r\ge1/(r+1)$ with $T=(r/(r+1)-kW)/(4(r-k))$. For $k=r$ it is simply $W\le1/(r+1)$. The enumeration uses only ratios and errors, not integer inputs to a factorization problem.
