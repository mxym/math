# Fixed-determinant expansion at the hard edge of semiprime Farey gaps

Research draft. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

Let $\mathcal F_X=\{a/q\bmod1:0\le a<q\le X,\ (a,q)=1,\ \Omega(q)=2\}$; prime squares are included. Points are distinct because denominators are reduced. Define $P_X(\lambda)$ to be the number of ordered pairs of points whose positively oriented circular difference is in $(0,\lambda/X^2]$, and $G_X(\lambda)$ to count such pairs only when the second point is the immediate positive successor of the first. The orientation counts every small circular interval once; no factor of two is inserted.

Put $B_X=\log\log X$, let $M$ be the prime Meissel–Mertens constant, $J(t)=1-t+t\log t$ on $0<t\le1$ (thus $J(1)=0$), and define for positive integers $h$
$$
 a_h=\sum_{p\mid h}p^{-1},\qquad
 b_h=-\sum_p p^{-2}+\sum_{p\mid h}\frac{p-1+\mathbf1_{p^2\mid h}}{p^2}.
$$
**Theorem.** For every fixed $\Lambda>0$, uniformly for $0\le\lambda\le\Lambda$, both $C_X=P_X$ and $C_X=G_X$ satisfy
$$
 \frac{(\log X)^2}{X^2} C_X(\lambda)
  =\sum_{1\le h\le\lambda}J(h/\lambda)
      \big((B_X+M-a_h)^2+b_h\big)+o_\Lambda(1).
 \tag{1}
$$
An empty sum is zero. For $0\le\lambda<1$ there are exactly no such gaps, for all $X$ sufficiently large compared to $\Lambda$, by the elementary Farey determinant inequality. In particular for $1<\lambda<2$ the constant-order correction after the displayed square is $-J(1/\lambda)\sum_p p^{-2}$. Formula (1) is at the $X^{-2}$ hard edge, below the mean-spacing scale, and is not a Poisson law or a claim for growing $\lambda$.

## 1. Pair determinants and the common-prime correction

For denominators $q,r\le X$ the positive circular difference is $h/(qr)$ with $h\in\{1,\ldots,qr-1\}$, determined by $ar-bq\equiv h\pmod{qr}$ with $a\bmod q,\ b\bmod r$. On the indicated short scale the conditions are $1\le h\le\lambda$, $qr\ge X^2 h/\lambda$; in particular both denominators are at least $X/\Lambda$. For all sufficiently large $X$, $qr>h$. The map from the two residues to $ar-bq\bmod qr$ has image the multiples of $g=(q,r)$ and exactly $g$ preimages for each compatible value. Ignoring reduction thus bounds the count for a fixed determinant by $h$. Equal denominators contribute nothing, as $q>X/\Lambda-1>h$. Changing all pairs with a prime-square denominator costs at most $O_\Lambda(X^{3/2})=o(X^2/(\log X)^2)$, by the bound on the number of numerators per denominator pair and determinant. We can omit squares in these determinant considerations.

For $g=1$, reduction of the two residues is possible precisely when $(qr,h)=1$, as is seen by reducing the determinant equation modulo $q$ and $r$. If possible the weight for that denominator pair is one. Thus the coprime contribution at $t=h/\lambda$ equals the count of all ordered pairs $q,r$ coprime to $h$ in the region $qr\ge X^2t$, minus the pairs with a shared prime not dividing $h$, and minus the diagonal. Each pair of distinct squarefree semiprimes can share at most one prime, so the subtraction is without multiplicity.

If $g>1$, then necessarily $g=p$ is a prime dividing $h$. Write $q=pu,r=pv$ with $u,v$ distinct primes not equal to $p$, and with $u,v>h$ for all sufficiently large $X$, since $p\le h$ and $q,r\ge X/\Lambda$. The equation becomes
$$
 av-bu\equiv h/p\pmod{puv}.
$$
Modulo $u$ and $v$, respectively, it determines $a$ and $b$ as nonzero residues. Modulo $p$ it imposes one linear relation on $a,b$ both nonzero, with coefficients $u,v$ units. This admits exactly $p-2+\mathbf1_{p^2\mid h}$ choices. CRT lifts each choice uniquely to compatible residues modulo $q,r$. This includes the exceptional zero count for $p=2$ and $v_2(h)=1$.

## 2. Counts in the denominator region

We present the estimates uniformly for $t\in[1/\Lambda,1]$ and bounded $h$; if $\Lambda<1$ there is nothing to estimate. Write $D_h(Y)=\#\{q\le Y:\Omega(q)=2,\ (q,h)=1\}$, with or without the squares, at an error at most $\sqrt Y$. The semiprime expansion [Crișan–Erban, Eq. (1.5), Theorem 2.5](https://people.maths.ox.ac.uk/erban/papers/paperDCRE.pdf) gives, uniformly for $u\in[1/\Lambda,1]$,
$$
 D_h(Xu)=\frac{Xu}{\log X}(B_X+M-a_h)
             +O_\Lambda\left(\frac{X B_X}{(\log X)^2}\right).
 \tag{2}
$$
Indeed exclusion of $p\mid h$ removes $\pi(Xu/p)$ products with that factor; overlaps among these finitely many exclusions cost $O_\Lambda(1)$. The endpoint variation from $\log(Xu)$ to $\log X$, and the prime number theorem with its classical logarithmic remainder, give the error shown.

The area of $\{(u,v)\in[0,1]^2:uv\ge t\}$ is $J(t)$. In the denominator pair count for the coprime-to-$h$ condition, sum over $q\ge Xt$ the quantity $D_h(X)-D_h((X^2t/q)^-)$, where the superscript includes equality in the original region. By (2) the main function inside the sum is proportional to $1-Xt/q$. Shifting the endpoint contributes $O(1)$ to the local count, and partial summation on $q$ uses this monotone bounded-variation function. Thus the count is
$$
 \frac{X^2}{(\log X)^2}J(t)(B_X+M-a_h)^2
     +O_\Lambda\left(\frac{X^2 B_X^2}{(\log X)^3}\right).
 \tag{3}
$$
The diagonal contributes at most $O(D_1(X))$, negligible at absolute scale $X^2/(\log X)^2$.

For any fixed prime $p$, the number of ordered distinct denominator pairs sharing $p$ in this region is
$$
 \frac{X^2}{p^2(\log X)^2}J(t)+o_{\Lambda,p}(X^2/(\log X)^2)
 \tag{4}
$$
uniformly in $t$, by the same partial summation with prime counts for $q/p,r/p\le X/p$. The off-diagonal condition and removing square denominators affect the count by $O(\pi(X/p))$. To sum (4) over primes $p\nmid h$, the tail from $R<p\le\sqrt X$ is bounded by $O(X^2/(\log X)^2)\sum_{p>R}p^{-2}$ since $\pi(X/p)\ll X/(p\log X)$ there. For $p>\sqrt X$, even the all-integer bound yields $X^2\sum_{m>\sqrt X}m^{-2}=O(X^{3/2})$. Therefore first $X\to\infty$ and then $R\to\infty$ are valid, uniformly in $t$. Combining (3), the shared-prime subtraction, and (4) with the positive weights in §1 yields $b_h$, and proves (1) for $P_X$.

## 3. There are too few short triples to affect the expansion

A pair counted by $P_X$ but not by $G_X$ admits a point strictly inside its positive circular arc. Lift the three points to increasing real representatives within distance $\lambda/X^2$. Their pair determinants $u=h_{12},v=h_{23},w=h_{13}$ are positive integers bounded by $\Lambda$, and the denominators satisfy
$$
                       u q_3=wq_2-vq_1.
 \tag{5}
$$
This follows by adding the two directed differences and clearing denominators. Every $q_i$ is between $X/\Lambda$ and $X$, and all are semiprimes. For fixed denominators and determinants, there are at most $u$ numerator pairs for the first two by §1; once the first fraction, $w$, and $q_3$ are fixed, the third point modulo 1 is unique. It suffices to show an upper bound
$$
 O_\Lambda\big(X^2(\log\log X)^3/(\log X)^3\big)
 \tag{6}
$$
for the number of denominator triples in (5), uniformly over the finitely many coefficient triples.

Here is a self-contained upper-bound sieve for (6). Set $z=X^{1/1000}$, $R=X^{1/20}$, and exclude the finitely many bad primes dividing $2uvw$. On $(q_1,q_2)$ use the three forms $L_1=q_1,L_2=q_2,L_3=wq_2-vq_1$. Each form has at most one eligible prime divisor at most $z$, because $q_i\ge X/\Lambda>z^2$ and $\Omega(q_i)=2$; for $L_3=u q_3$ the excluded primes cover $u$. Choose $d_i$ to be that prime, or 1 if absent. For counting purposes allow all such tuples. Let $d=[d_1,d_2,d_3]\le z^3$, and impose the congruences $L_i\equiv0\pmod{d_i}$. Over every eligible field the three linear forms are pairwise nonproportional, so the density of these congruences modulo $d$ is
$\delta=\prod_{p\mid d}p^{-\min(2,k_p)}$, where $k_p=\#\{i:d_i=p\}$. Drop the lower and shape restrictions in (5), just retaining the integer square $[1,X]^2$. All surviving points must avoid divisibility of $L_1L_2L_3$ by every eligible prime $p\le z$ not dividing $d$. For those primes the union of the three zero lines has density $g(p)=(3p-2)/p^2$. If $l$ is a squarefree product of these new sieve primes, joint counts of the fixed $d$-congruences and $l\mid L_1L_2L_3$ are
$$
 X^2\delta\,g(l)+O(Xdl+d^2l^2),\qquad
 g(l)=\prod_{p\mid l}g(p).
 \tag{7}
$$
This follows by CRT and counting each two-dimensional class in the square with error $O(X/(dl)+1)$, bounding the number of classes by $(dl)^2$.

For completeness, use the standard squared Selberg weights supported on such squarefree $r\le R$. Write $h(p)=g(p)/(1-g(p))$, multiplicatively on squarefree integers, and $H=\sum_{s\le R} h(s)$ over the same allowed squarefree support. Choose weights by $\sum_{r:s\mid r}\lambda_r g(r)=\mu(s)h(s)/H$. Möbius inversion gives $\lambda_1=1$, and $|\lambda_r|\le \prod_{p\mid r}(1-g(p))^{-1}\le r^2$ since the complementary inner sum of $h(s)$ in the inversion is at most $H$, and each $p\ge3$. The square $(\sum_{r\mid L_1L_2L_3}\lambda_r)^2$ majorizes the survival indicator. Expanding $g([r,s])=g(r)g(s)\sum_{a\mid r,s}1/h(a)$ yields main quadratic form $1/H$ under these weights. Applied to (7), the count is
$$
 \le X^2\delta/H+O(X d R^8+d^2R^{10}),
$$
since there are at most $R^2$ pairs of weights, each product at most $R^4$, with lcm at most $R^2$.

To lower-bound $H$, sample each allowed prime $p\le z$ independently with probability $g(p)$ and take their product. The mass on a product $a$ is $h(a)/\prod_{p\ {\rm allowed}}(1+h(p))$. Its expected log size is $\sum_{p\le z}g(p)\log p\le(3+o(1))\log z$ by the ordinary prime number theorem and partial summation. Since $\log R=50\log z$, Markov gives probability at least $1/2$ of size at most $R$. Also $\prod_{p\ {\rm allowed}}(1+h(p))\gg_\Lambda(\log z)^3$ by Mertens and $1-g(p)=(1-1/p)(1-2/p)$ for $p\ge3$; excluding the bad primes and at most three primes of $d$ costs only a constant factor. Hence $H\gg_\Lambda(\log X)^3$.

Finally $\sum_{\mathbf d}\delta\ll (1+\sum_{p\le z}p^{-1})^3\ll(\log\log X)^3$: each distinct prime assigned once contributes $1/p$, and every group of two or three equal assigned primes contributes $1/p^2$, whose sum converges. There are $O(z^3)$ tuples, so their total error from (7) and the weights is $O(X z^6 R^8+z^9 R^{10})=O(X^{1.406}+X^{0.509})$. This proves (6). The number of nonconsecutive positive close pairs is bounded by this triple count, with constants from the finite determinants and numerator counts. Since (6) is $o(X^2/(\log X)^2)$, it proves (1) for $G_X$ as well.

As an independent finite sanity check, direct reduced-numerator enumeration and the local determinant counts agreed for 35 choices of cutoff and window; the finite test retains the cofactor-coprimality checks which are automatic in the asymptotic range. No part of the proof depends on the test.

## 4. Primary-source comparison and limitations

- [Xiong–Zaharescu, Pair correlation of rationals with prime denominators, JNT 128 (2008), 2795–2807](https://www.math.hkust.edu.hk/~mamsxiong/xz5.pdf) proves Poisson pair correlation also for distinct-semiprime denominators at *mean spacing*: Theorem 2 and its proof, especially the split into coprime and common-prime denominator pairs in the authors' PDF, pp. 10–14. Common-prime contributions are bounded there. This note instead retains fixed determinants at the strictly smaller $X^{-2}$ scale, evaluates their separate constant-order common-prime effects, and proves that through this order the short ordered-pair count already equals the consecutive-gap count.
- [Meijie Lu, Correlations of fractions whose denominators are products of primes, Math. Nachr. 298 (2025), 2263–2281](https://doi.org/10.1002/mana.12027) concerns a fixed number of distinct prime factors and pair correlations on spatial subintervals at cardinality normalization. The publicly accessible publisher preview and abstract give this scope; the full article was not accessible in this check, so no categorical absence of a closer calculation is asserted.
- [Boca–Zaharescu, The correlations of Farey fractions](https://arxiv.org/abs/math/0404114) is the classical reference for the unrestricted Farey correlations. The determinant mechanism and Selberg upper-bound sieve are standard; the coefficients and the sufficiency of the triple bound are the particular claims of this note. There is no assertion for moving $\lambda$, general local intervals at the smaller scale, or all three-point correlations.
