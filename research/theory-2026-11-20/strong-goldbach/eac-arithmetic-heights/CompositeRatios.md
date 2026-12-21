# Removing the prime values exactly with positive real shifts

Use $L=\log N$, $I=[N/3,2N/3]$, $S=\mathfrak S(N)$, $U_N=SN/L^2$ and central unit pairs as in [Theorem 20](BothComposite.md). Fix a nonzero nonnegative $w\in C_c^\infty((1/3,2/3))$ symmetric about $1/2$. Let $h=\int w(x)\,dx$, and
$$
 G_w(N)=\sum_{\substack{n+r=N,\ (n,N)=1\\ n,r\ {\rm prime}}} w(n/N)w(r/N).
$$
For a real shift $a>0$, put
$$
 Z_a(n)=\sum_{d\mid n}\mu(d)d^{-a/L}
             =\prod_{p\mid n}(1-p^{-a/L}),\qquad T_n=\log n/L.
$$
For any Dirichlet character $\chi$ write $\mathcal L(s,\chi)$ for its Dirichlet $L$-function. In $\Re s>1$,
$$
  \sum_{n\ge1}\frac{\chi(n)n^{-b/L} Z_a(n)}{n^s}
      =\frac{\mathcal L(s+b/L,\chi)}{\mathcal L(s+(b+a)/L,\chi)}.     \tag{1}
$$
We use only real $a>0$ and $b\ge0$. The identity follows by absolute convergence. For comparison, [Gou, Wang and Xu, sections 1 and 3](https://arxiv.org/html/2611.18825v1#S3) use a parity projection and a conjecture on averages of ratios. We use the elementary projection too. We do **not** assume or obtain that conjecture.

## 1. A finite combination which vanishes on every prime

Choose the smooth nonincreasing $f$ of [Theorem 20, section 1](BothComposite.md#1-producing-the-kernels), with $0<\gamma<\theta<1/2$. Define $g(y)=f(-\log y)$ on $(0,1]$, $g(0)=0$. For $m\ge1$ put
$$
 f_m(t)=\sum_{j=0}^m g(j/m){m\choose j}e^{-jt}(1-e^{-t})^{m-j},
 \qquad
 F_m(n)=\sum_{d\mid n}\mu(d)f_m(T_d).
$$
In particular $f_m(0)=1$, $0\le f_m\le1$ and $f_m'(0)=0$ for all sufficiently large $m$. The latter holds because $g$ is constant in a neighborhood of 1. Define
$$
 W_m(n)=m(1-n^{-1/(mL)})F_m(n)
                   -m\big(1-f_m(T_n)\big)Z_{1/m}(n).                 \tag{2}
$$
This weight is supported away from the primes. Indeed $F_m(p)=1-f_m(T_p)$ and $Z_{1/m}(p)=1-p^{-1/(mL)}$. It is a finite real linear combination of the coefficients in (1), with shifts independent of $N$. To see this, expand $f_m(t)=\sum_{a=1}^m c_a e^{-at}$, using $g(0)=0$. Then $F_m=\sum_a c_a Z_a$. No prime indicator, test for primality, or division by a function of $n$ is needed in (2).

**Theorem 27 (unconditional).** Write $A_m(\chi)=\sum_n w(n/N)W_m(n)\chi(n)$ for $\chi\bmod N$, including the principal character $\chi_0$. Then
$$
 \lim_{m\to\infty}\ \limsup_{\substack{N\to\infty\\2\mid N}}
 \frac1{U_N}\left|
  \frac1{\phi(N)}\sum_{\chi\bmod N}\chi(-1)|A_m(\chi)|^2-G_w(N)
                         \right|=0.                                  \tag{3}
$$
For sufficiently large fixed $m$, with $\beta_m=1-f_m(1)\to1$,
$$
 A_m(\chi_0)=-(\beta_m h+o_m(1))\,N/L.                                 \tag{4}
$$
In (4) the error tends to zero with $N$ for fixed $m$. In particular there is a **single fixed** $m$ for which, if a sufficiently large even $N$ has no central unit prime pair, then
$$
 \sum_{\chi(-1)=-1}|A_m(\chi)|^2-
     \sum_{\substack{\chi\ne\chi_0\\ \chi(-1)=1}}|A_m(\chi)|^2
                \ \ge\ \frac{h^2N^2}{2L^2}.                         \tag{5}
$$
One strict upper bound below this threshold would suffice to exclude large exceptions. The distinction between all even characters and **nonprincipal** even characters is essential.

## 2. Uniform control of the approximation

Here are details for passing from a compactly supported cutoff to polynomials. Uniform approximation in sup norm alone would leave uncontrolled divisor multiplicities.

For $s\ge1$ the derivatives of $g$ satisfy a bound $C^{s+1}s!\log^{2s}(2s+2)$ with a new constant. Indeed where $y<e^{-\theta}$ they vanish. Elsewhere the Taylor coefficients of $-\log(y+z)+\log y$ of order $i\ge1$ have size at most $e^{i\theta}$, so that composition in the degree-$s$ Taylor polynomial costs at most $e^{s\theta}{s-1\choose j-1}$ times $|f^{(j)}|/j!$ at each order $1\le j\le s$, before multiplying by $s!$. The same reasoning works for composition with $e^{-t}$ on $[0,1]$. Only finite jets are used here.

The derivative of order $s\le m$ of the Bernstein polynomial of $g$ is a Bernstein average of degree $m-s$ of
$$
       m(m-1)\cdots(m-s+1)\Delta_{1/m}^s g(j/m)
$$
with forward differences. By iterated integration its norm is at most $\|g^{(s)}\|_\infty$. Derivatives of higher order vanish. For fixed $s$ this formula gives uniform convergence to $g^{(s)}$ by uniform continuity and the variance bound $O(1/m)$ for the scaled binomial variable. After composing with $e^{-t}$ we obtain both uniform derivative bounds of the displayed type for $f_m$ and $f_m\to f$ in every fixed $C^s([0,1])$ norm.

For any such kernel $k$ write $S_k(n)=\sum_{d\mid n}\mu(d)k(T_d)$. The **absolute** estimates in [Theorem 20, sections 3–5](BothComposite.md#3-uniform-sieve-after-fixing-some-factors) use only the sup and derivative bounds on $[0,1]$, with no flatness or support condition. They apply uniformly to $f_m,f$ and to
$$
      k_m(t)=m(e^{-t/m}-1),\qquad k_\infty(t)=-t .
$$
For $n>1$ we have $S_{k_m}(n)=m Z_{1/m}(n)$ and $S_{k_\infty}(n)=\Lambda(n)/L$. If $k_m-k_\infty$ or $f_m-f$ is used in either slot, the absolute sum of score products divided by $U_N$ tends to zero as $m\to\infty$, uniformly for large $N$. Indeed truncate the maximum rank at any fixed $R_0$. The constants in the finite-difference bound of that proof for the differing slot now tend to zero for all orders $0\le s\le R_0$. The discarded absolute tail tends to zero with $R_0$, uniformly in $m$. Bounded multipliers depending on the whole integer can be inserted in these absolute estimates.

On $I$, $m(1-n^{-1/(mL)})=1+O(1/m+1/L)$. Thus on composite pairs one may replace (2) in both slots by $S_f$, up to an error $o(U_N)$ in the successive limits of (3). The possible term with $\Lambda(n)/L$ on composites is supported on proper prime powers. There are $O(\sqrt N\log N)$ such integers and the opposite score is $N^{o(1)}$ uniformly by the divisor bound. The prime pairs and mixed pairs give zero for the original weights by (2).

The unrestricted moment proof in section 2 of Theorem 20 gives
$$
 \sum_{\substack{\text{central unit pairs}\\ n,r\ {\rm composite}}}
           w(n/N)w(r/N)S_f(n)S_f(r)=G_w(N)+O_{w,f,B}(NL^{-B})
$$
for each fixed $B$. In that proof insert the smooth weight by partial summation in the mixed sums, and by integrating it with bounded variation error in the CRT count. Finally character orthogonality detects $n\equiv-r\bmod N$ on units. Since $0<n,r<N$ on the support, this detects exactly $n+r=N$. This proves (3).

## 3. The principal character

For fixed $a>0,b\ge0$ one has
$$
  \sum_{(n,N)=1} w(n/N)n^{-b/L} Z_a(n)
                       =(a e^{-b}h+o_{a,b,w}(1))N/L.                 \tag{6}
$$
Open the divisor $d$ of $Z_a$ and first keep $d\le\sqrt N$. For $(d,N)=1$ the weighted count of its multiples that are units equals
$$
   \frac{\phi(N)}{Nd}\int w(x/N)x^{-b/L}\,dx+O_{b,w}(\tau(N)).
$$
The integral is $N(e^{-b}h+O(1/L))$. Summing the errors costs $N^{1/2+o(1)}$. The omitted $d>\sqrt N$ in the original sum give $O_B(NL^{-B})$ for any fixed $B$ by fixing the complementary factor $k\le\sqrt N$ and applying partial summation to $\mu(d){\bf1}_{(d,N)=1}$, then summing $N/k$ over $k$. To justify uniformity, its prefix sum for $y\ge\sqrt N$ is $O_A(y(\log y)^{-A})$ by convolving $\mu$ with the indicator of integers supported on primes of $N$. The harmonic mass of the latter is at most a fixed log power, and its harmonic tail above $y^{1/2}$ is at most $y^{-1/4}\exp(O(\sqrt L))$ by the half moment as in Theorem 20. Apply the ordinary Möbius PNT below that cutoff.

The truncated main harmonic sum extends to infinity to the same arbitrary log precision by the same bound. After multiplication by $\phi(N)/N$ it becomes
$$
 \frac{1}{\zeta(1+a/L)}
             \prod_{p\mid N}\frac{1-1/p}{1-p^{-1-a/L}}
                           =(a+o(1))/L .
$$
Indeed the logarithm of the finite product is $O_a(L^{-1}\sum_{p\mid N}(\log p)/(p-1))=o(1)$ by splitting at $L^2$. This proves (6). Apply it to (2). Since $\sum_a a c_a=-f_m'(0)=0$, the first term contributes $o_m(N/L)$. The second gives exactly (4) to the indicated accuracy.

As $S\le N/\phi(N)$, choose $m$ so $\beta_m^2>7/8$ and the limsup in (3) is below $h^2/8$. Then for large $N$ the errors in (3),(4) leave (5) whenever $G_w(N)=0$. In more detail, (3) gives absolute signed energy at most $h^2 N^2/(4L^2)$ after multiplication by $\phi(N)$, and (4) gives principal energy at least $3h^2N^2/(4L^2)$.

## 4. Uniform size of every nonprincipal term and a spread consequence

**Proposition 28 (under Dirichlet GRH).** Suppose the primitive nonprincipal Dirichlet $L$-functions of conductors dividing $N$ have no zeros in $\Re s>1/2$. For fixed $w,m$ and all sufficiently large $N$ one has
$$
            |A_m(\chi)|\le C_{m,w}\sqrt N,\qquad\chi\ne\chi_0 .       \tag{7}
$$
In particular, if $G_w(N)=0$, for the single $m$ in (5) at least $c_{m,w} N/L^2$ **odd** characters must simultaneously satisfy
$$
     |A_m(\chi)|\ge \frac{h N}{2L\sqrt{\phi(N)}}.                     \tag{8}
$$
Write $\ell=\log L$ and $D=\exp(4\ell^2/\log\ell)$. One may discard all characters of conductor $\le N/D$ while retaining $\gg_{m,w} N/L^2$ of them. This is a spread condition, not a contradiction. The condition on zeros is kept explicit. The [OpenAI formalization manifest](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/ExtendedRiemannHypothesis.json) lists Dirichlet GRH among its targets. This note does not replay that proof.

**Proof.** It suffices to bound the weighted sum for a single $(a,b)$ in (1). With $\widehat w(s)=\int_0^\infty w(x)x^{s-1}dx$ use Mellin inversion, starting on $\Re s=2$, and move the contour to
$$
       \Re s=\frac12-\frac{b+a/2}{L}.
$$
The denominator is zero-free on and to the right of this line by the stated assumption. There is no pole in the numerator. For each **fixed** $N$, the shift is justified by polynomial growth in the strip for the numerator and reciprocal denominator and rapid decay of $\widehat w$. For the reciprocal apply the disk argument of [section 2 of the determinant computation](MovingDeterminant.md#2-a-precise-inverse-statement-that-would-suffice) to a logarithm in the zero-free open half-plane with the fixed positive margin $a/(2L)$, allowing constants depending on $N$. Only the estimate on the new vertical line has to be uniform.

Let $\chi^*$ induce $\chi$ with conductor $q$, let $\kappa\in\{0,1\}$ be its parity and put $\delta=a/(2L)$. On the new line the two arguments are $1/2\mp\delta+it$. By the primitive functional equation and conjugation, the absolute value of their ratio for $\chi^*$ is
$$
 \left(\frac q\pi\right)^\delta
 \left|\frac{\Gamma((1/2+\delta+\kappa+it)/2)}
              {\Gamma((1/2-\delta+\kappa+it)/2)}\right|
                     \ll q^\delta(1+|t|)^\delta.
$$
The logarithm of the extra absolute ratio for omitted Euler factors is bounded by
$$
       O_a\left(\frac1L\sum_{p\mid N}\frac{\log p}{\sqrt p}\right)=o_a(1).
$$
Indeed $p^\delta\le e^{a/2}$, the local denominators stay bounded away from zero for large $N$, and one can split the sum at $L$ and use $\sum_{p\mid N}\log p\le L$. Consequently the full Mellin integral is
$$
        \ll_w \sqrt N\,e^{-b}(q/N)^\delta
$$
for all sufficiently large $N$ for fixed $a,b$. This proves (7) by the finite expansion. No estimate for an average of ratios was used.

In (5) the total of the odd terms below the threshold (8) is at most $h^2N^2/(4L^2)$. Apply (7) to the rest. Lastly take $\alpha=3\log\ell/(4\ell)$. The number of characters of conductor $\le N/D$ is at most
$$
 \sum_{\substack{q\mid N\\q\le N/D}}\phi(q)
 \le N D^{-\alpha}\sum_{d\mid N}d^{-1+\alpha}
 \le N L^{-3}\prod_{p\mid N}(1-p^{-1+\alpha})^{-1}
                  \le N L^{-3+o(1)}.
$$
For the last step, $p\le L$ contributes $O(\ell^{3/4}\log\ell)$ to the logarithm of the product by Mertens, and the $O(L/\ell)$ larger primes contribute $O(\ell^{-1/4})$. This proves the conductor assertion.
