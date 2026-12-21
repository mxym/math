# A diffuse character imbalance at the exact reflection

Let $N=2H$ tend to infinity through even integers, $L=\log N$, $S=\mathfrak S(N)$ and $M=SN/L^2$. Fix a smooth symmetric nonnegative weight $W$ of positive integral supported in $(1/3,2/3)$, where symmetry means $W(t)=W(1-t)$. Use the positive sieve weights $U$ of [Proposition 73](DoubleLinear.md), with the same distribution inputs from [Lichtman](https://arxiv.org/pdf/2309.08522#page=20). Write
$$
 n=H+x,\qquad m=H-x,\qquad V(n)=\mathbf1_{n\ \rm prime},\qquad
 R_x=W(n/N)U(n)U(m).
$$
Use $0<|x|\le N/6$ throughout. Omitting $x=0$ costs $O(1)$ in the weighted counts for fixed sieve parameters. Set
$$
 T=\sum_x R_x,\qquad \alpha=T^{-1}\sum_x R_x V(n),\qquad
 f_x=\sqrt{R_x}\,(V(n)-\alpha),\qquad D=\sum_x f_x^2=\alpha(1-\alpha)T.
$$
The ordered count $G_W=\sum_{x\ne0} W(n/N)V(n)V(m)$ uses the same support convention. Since $U$ is one on central primes,
$$
                    \sum_x f_x f_{-x}=G_W-\alpha^2 T.                \tag{1}
$$
Take all primitive Dirichlet characters $\chi$ of conductors $N<q\le4N$, extended by zero on nonunits. Denote this family by $\mathcal X$ and its normalized average by $\mathbb E_*$. Define
$$
 k(x)=\prod_{p\mid x}(1-1/p)(1+1/p)^2,\qquad
 A_\chi=D^{-1/2}\sum_{x\ne0}\sqrt{k(x)} f_x\chi(x).
$$
The factor $k$ compensates for characters vanishing at a prime divisor of $x$.

**Proposition 105.** With the inputs above one can fix the sieve parameters so that $D\asymp M$ and, uniformly at all sufficiently large even targets,
$$
 \begin{split}
  \mathbb E_* |A_\chi|^2 &=1+o(1),\qquad
                         \mathbb E_* |A_\chi|^4<100,\\
  -\mathbb E_* \chi(-1)|A_\chi|^2
              &=\frac{\alpha}{1-\alpha}-\frac{G_W}{D}+o(1),
                     \qquad \frac{\alpha}{1-\alpha}>.373 .           \tag{2}
 \end{split}
$$
In particular if $G_W=o(M)$ on any sequence, eventually on that sequence
$$
  -\mathbb E_* \chi(-1)|A_\chi|^2
          \mathbf1_{\{1/10\le |A_\chi|\le32\}}>.26 .                 \tag{3}
$$
Also, for **any** data-dependent deletion $\mathcal B\subseteq\mathcal X$ of size at most $|\mathcal X|/1000$,
$$
 -\mathbb E_* \chi(-1)|A_\chi|^2
                 \mathbf1_{\{\chi\notin\mathcal B\}}>.05.            \tag{4}
$$
A uniform upper bound of $.26$ in (3) would therefore imply $\liminf G_W/M>0$. We do not have that bound. The comparison is for squared sums at their root mean square scale. No third independent row is averaged into the reflection. In contrast with [Theorem 36](AuxiliaryReflection.md) the fraction of characters one can discard is fixed. Here the variables are **centered prime indicators on weighted rows**, and the family includes composite conductors.

## 1. Size and local weights

By [Proposition 73, equations (2) and (3)](DoubleLinear.md) we may take
$$
 T\asymp M,\qquad .272<\alpha<.33.                                  \tag{5}
$$
Indeed $d$ can be chosen close enough to $6/11$ and the relative sieve errors sufficiently small. We use $.272/(1-.272)>.373$. For fixed parameters $R_x\ll 1$, since the list primes exceed $N^\delta$. Its support is contained in
$$
 \mathcal S=\{0<|x|\le N/6:P^-((H+x)(H-x))>N^\delta\},\qquad
                         |\mathcal S|\ll M.
$$
The last estimate follows by the two-form upper sieve with local factors $1-\nu_p(N)/p$.

We need a constant in the estimate
$$
                      B:=\sum_x k(x)f_x^2\le 2.05 D.                 \tag{6}
$$
Here is the local calculation. For odd squarefree $a\le L^8$ with all primes $\ge5$ and $(a,N)=1$,
$$
   \sum_{a\mid x}R_x \le
           1.01\,T\prod_{p\mid a}\frac1{p-2}.                        \tag{7}
$$
Only the **integer** estimate of Proposition 73, Section 3, needs this extra condition. At $p\mid a$ the prescribed $n\equiv H\bmod p$ misses both excluded classes. Remove these primes from the small sieve and impose this one class modulo $a$ on every progression instead. The principal product changes by $a^{-1}\prod_{p\mid a}(1-2/p)^{-1}$. The large labels are coprime to $a$. The proof splitting into classes modulo the small sieve modulus $c$ now splits modulo $ac$, costing at most an extra log power in the power-saving error. The fundamental-lemma errors stay uniform since removing primes only improves the dimension bound. Choose the relative errors small enough in both sums before fixing $\delta$. This proves (7), absorbing the omitted midpoint in the denominator. If $(a,N)>1$ the left side vanishes.

The local factors of $k$ lie between $1$ and $1+1/p$. Those at 2 and 3 together contribute at most $4/3$. For the others use the majorant $\sum_{a\mid x,\,(a,6)=1}\mu^2(a)/a$. Its tail $a>L^8$ in the sum against $R_x$ costs $O(N/L^8)$ by counting multiples. Thus the part with $a>1$ contributes at most
$$
  1.01\,T\left(\prod_{p\ge5}\left(1+\frac{1}{p(p-2)}\right)-1\right)
     +o(T) \le 1.01\,T(e^{1/6}-1)+o(T) <.185\,T.
$$
Indeed the sum of $1/(j(j-2))$ over all odd $j\ge5$ is $1/6$. Use the exact $D$ for $a=1$ and $f_x^2\le(1-\alpha)^2R_x$ for the other terms. This gives
$$
        B/D\le \tfrac43(1+.185(1-\alpha)/\alpha)<2.05.
$$
We will also use $k(x)\ll\log L$ by the elementary maximal-order bound for $|x|/\phi(|x|)$, or Mertens after splitting at $L^2$.

## 2. Averaging primitive characters at the midpoint

Let $J=|\mathcal X|$ and $\phi^*(q)$ count primitive characters modulo $q$. For $0<|x|\le N/6$ one has uniformly
$$
 \sum_{\substack{N<q\le4N\\(q,x)=1}}\phi^*(q)
          =\frac{15 N^2}{2\zeta(2)^2 k(x)}+O(N^{1+o(1)}),
            \qquad J\sim \frac{15N^2}{2\zeta(2)^2}.                 \tag{8}
$$
Indeed $\phi^*=\mu*\mu*{\rm id}$ by conductor decomposition. In the sum up to $X$ use
$\sum_{j\le Y,(j,x)=1} j=Y^2\phi(|x|)/(2|x|)+O(Y\tau(|x|))$.
The total rounding loss for $X\asymp N$ is $O(X\tau(|x|)\log^2 X)$ and extending the two reciprocal-square sums costs $O(X\log X)$. The product at $p\mid x$ relative to the unrestricted one is $(1-1/p)/(1-1/p^2)^2$ as asserted. Use $x=1$ for $J$.

Write $a_x=\sqrt{k(x)}f_x$. For either $\epsilon=1$ or $-1$, primitive orthogonality gives
$$
 \sum_{\chi\bmod q}^{*}\chi(\epsilon x)\overline{\chi(y)}
 =\mathbf1_{(xy,q)=1}
       \sum_{\substack{d\mid q\\ d\mid \epsilon x-y}}\phi(d)\mu(q/d). \tag{9}
$$
This follows by inversion from ordinary character orthogonality on units. In particular $y=\epsilon x$ gives exactly (8) on summing the moduli. For a nonzero difference $v=\epsilon x-y$, summing the absolute value of the right side over the moduli costs at most $4N\tau(|v|)$.

We record why this crude bound is small enough. With $s=3/2$,
$$
       \sum_{j\le N}\tau(j)^s\ll N L^{2^s-1}.
$$
In fact $\tau(j)^s\le d_{2^s}(j)$ coefficientwise for the coefficients of $\zeta(z)^{2^s}$. Compare successive factors at a prime by convexity, $(1+1/h)^s\le 1+(2^s-1)/h$ for $h\ge1$. Write $d_{2^s}=1*d_{2^s-1}$ and bound the harmonic sum of the latter function by its Euler product through $N$. For fixed $x$, Hölder and the support size now give
$$
 \sum_{\substack{y\in\mathcal S\\y\ne\epsilon x}}\tau(|\epsilon x-y|)
       \ll M^{1/3}(N L^{2\sqrt2-1})^{2/3}
       \ll N(\log L)^{1/3} L^{(4\sqrt2-6)/3}.
$$
The exponent of $L$ is strictly negative. Since $\max |a_x|^2\ll\log L$, the off-diagonal in the quadratic form of (9) summed over moduli is $o(N^2M)$. The diagonal gives $J\sum_x f_x f_{\epsilon x}+o(N^2 M)$ by (8). This proves both second-moment formulas of (2), using (1). In particular the absolute off-diagonal estimate used two rough summands to gain the second log power in $|\mathcal S|$.

## 3. Products of the offsets

Put $b_j=\sum_{xy=j}a_x a_y$ for signed integers $j$. We claim
$$
                       \sum_j b_j^2\le 4B^2+o(M^2).                  \tag{10}
$$
In the expansion $xy=x'y'$, first count the two absolute matchings. For $|x|=|x'|$, $|y|=|y'|$ the sum of absolute weights is $B^2+(\sum_x |a_x a_{-x}|)^2\le2B^2$. The switched matching has the same bound.

For the other solutions parametrize the positive absolute values as
$$
        |x|=gc,\quad |x'|=gd,\quad |y|=hd,\quad |y'|=hc.
$$
Here $c\ne d$ and $g\ne h$. The product of the two maxima is at most $N/6$. Rename the pair of smaller maximum as $c,d$, dropping any coprimality requirement. In a dyad $\max(c,d)\in[Z,2Z)$ we have $O(Z^2)$ choices with $Z\ll\sqrt N$. For each $j=g,h$ require
$$
                 H+cj,\ H-cj,\ H+dj,\ H-dj
                  \quad\text{all free of primes through }N^\delta.
$$
At primes outside $2Hcd(c^2-d^2)$ the four roots are distinct. Omitting the primes dividing that nonzero integer and applying the upper fundamental lemma gives
$$
       \#\{j\}\ll_\delta \frac{N}{Z L^4}(\log L)^{O(1)}.
$$
Indeed one can use the enlarged interval $1\le j\le N/Z$ with level $N^{.1}$ and $\delta$ sufficiently small. The rounding loss is $O(N^{.1}L^{O(1)})$, since a squarefree modulus $r$ has at most $4^{\omega(r)}$ roots. The exceptional-prime factor for primes above 5 is at most a fixed power of the reciprocal totient ratio of an integer of size $N^{O(1)}$. Primes 2 and 3 divide the omitted integer, and 5 can always be omitted. Applying this independently to $g,h$, allowing all signs and summing over $O(L)$ dyads gives $O(N^2 L^{-7}(\log L)^{O(1)})$ even with the weights. This is $o(M^2)$, proving (10).

## 4. The fourth moment and the deletions

By complete multiplicativity of the extended characters,
$$
             D A_\chi^2=\sum_{|j|\le N^2/36} b_j\chi(j).
$$
Apply the [multiplicative large sieve, inequality (1) in Kedlaya's notes](https://kskedlaya.org/18.785/largesieve2.pdf#page=2) to this single interval of signed integers. Its proof by Gauss sums and the additive large sieve works for an arbitrary integer left endpoint. Dropping the factors $q/\phi(q)\ge1$ gives
$$
 \mathbb E_* |A_\chi|^4
   \le \frac{(16+1/18)N^2+O(1)}{J D^2}\sum_j b_j^2
   \le \frac{(16+1/18)\,2\zeta(2)^2}{15}\,4(2.05)^2+o(1)<100.
$$
In (3) the cost of the two removed tails is at most $.01+100/32^2$. In (4) Cauchy bounds the cost by $\sqrt{100/1000}$. Each leaves the stated strict reserve from $.373$ when $G_W=o(M)$. This completes the proof.

## 5. The remaining comparison

The elementary identity (1) alone would allow the negative discrepancy to come from a few very large transform values. The sieve for the four forms $H\pm cj,H\pm dj$ and the character large sieve exclude this. The sign on the retained interval in (3) still involves the actual occurrence of primes on both sides of the midpoint. A bound for an individual $A_\chi$, or a count of the characters of each parity, does not compare the two truncated second moments.
