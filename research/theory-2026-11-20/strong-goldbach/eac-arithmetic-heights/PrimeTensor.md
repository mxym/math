# A three-leg test for prime labels in the mixed-row equations

**Research draft.** One fixed $8\times8\times8$ format suffices to distinguish all-prime labels from pairwise coprime integer labels containing a composite. The test reads the local functionals, with the prime of each local term retained. It does not prove that a Goldbach component must contain a composite label. In fact the global height inequality for the tensors below has slack at every scale.

We use the [placed tensor rules](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L130-L203), [simultaneous comparison theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L242) and [wire and ordinary sum bounds](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L277-L315) of OpenAI. The inequalities below are pointwise for every functional obeying the stated rules. The preprint supplies the common choices and laws. No $abc$ estimate is used.

## 1. Statement

Let $x_1,\ldots,x_k>1$ be pairwise coprime odd integers and suppose
$$
 U_i=N-x_i=\prod_{j=1}^k x_j^{A_{ij}},\qquad
 A_{ij}\in\mathbb Z_{\ge0}.
$$
Assume every column is used, as holds in a strongly connected component of size at least two. Set $X=\prod_j x_j$ and $Y=\prod_i U_i$. For the test one can use any positive $Y$ with the same prime support as $X$, including $X$ itself. All logarithms are natural.

**Theorem 6.** With the same equilateral placement, scale $\lambda=27$ and two tensors $T_Y,T_0$ from Section 2 at every prime, the score $S$ of (5) satisfies
$$
 \begin{aligned}
 0\le S<1/16 &\quad\text{if all labels are prime},\\
 S\ge\#\{j:x_j\text{ is composite}\}&\quad\text{in general}.
 \end{aligned}
$$
The threshold $1/2$ therefore separates the two cases, uniformly in $k$, $N$ and all multiplicities. The test also works for each row separately by taking the labels actually used there, ignoring their multiplicities in $X$ and retaining them in $Y=U_i$.

## 2. A tensor with no single-leg rank loss

Use three points at mutual distance 2. The three-point width is $w=3$, while a pair has width 2. Write $[ijk]=e_i\otimes e_j\otimes e_k$ in bases numbered from 0 to 7, and define
$$
 T_z=\sum_{i=0}^7[0ii]+\sum_{i=1}^7[i0i]+z\sum_{i=1}^7[iii].
 \tag{1}
$$
Equivalently this records multiplication with unit $e_0$, $e_i^2=z e_i$ and $e_i e_j=0$ for distinct positive indices. At $z=0$ the span of the last seven basis vectors has zero product with itself.

Each of the three $8\times64$ matrix flattenings contains an identity minor over $\mathbb Z$ for every $z$. For the first leg fix the second index at 0, for the second or third leg fix the first index at 0. In particular all nonzero Smith factors of each flattening equal 1. Matrix rank tests on these flattenings cannot tell $T_z$ from $T_0$.

For $z\ne0$ there is an exact diagonal decomposition
$$
 T_z=e_0\otimes e_0\otimes\left(e_0-\sum_{i=1}^7 e_i/z\right)
      +\sum_{i=1}^7(e_0+z e_i)\otimes(e_0+z e_i)\otimes(e_i/z).
 \tag{2}
$$
Each of the three lists of eight vectors is a basis. The determinants of the changes are $z^7,z^7,z^{-7}$. Hence for the geometric functional $H(T_z)=3\log 8$. For $p\nmid z$ the changes and their inverses are integral at $p$, so $P_\lambda(T_z)=3\log 8$ for every scale there.

## 3. Reading a prime divisor at one fixed scale

Fix a prime $p$ and a single realization of the local functional. Put
$$
 Z_p(z)=\exp\big(P_{27}(T_z)/3\big).
$$
All occurrences of $Z_p$ at this prime use that same realization. Direct sums on all three sites become sums in these coordinates, and ordinary addition is subadditive by folding the three block inclusions. The first two terms of (1) are wires of lengths 2 and dimensions 8 and 7. A coordinate fixed at the third site contributes zero to their logarithmic values. Therefore
$$
 4\le Z_p(0)\le 4+7^{2/3}<77/10.
 \tag{3}
$$
The lower bound uses projection onto the first index 0. For the last bound use $(37/10)^3>49$.

In fact $P_\lambda(T_0)\le P_\lambda(T_z)$ at every scale. To see this, in a tensor power of order $n$ partition the basis on each of the three legs by the count $a,b,c$ of nonzero indices. Each term of $T_0^{\otimes n}$ has $a+b=c$. In the expansion of $T_z^{\otimes n}$ the difference $a+b-c$ counts precisely the uses of $[iii]$ with $i>0$. Thus the blocks with $a+b=c$ of the two powers agree, and each is obtained by integral projections from $T_z^{\otimes n}$. Summing at most $(n+1)^3$ blocks by the ordinary sum bound costs at most $9\log(n+1)$. Divide by $n$ and let $n$ grow, using additivity under tensor products.

For $p\mid z$, $z\ne0$, apply subadditivity to $T_z=T_0+z\sum_{i>0}[iii]$. This gives
$$
 0\le Z_p(z)-Z_p(0)\le 7\,|z|_p^9\le 7p^{-9}.
$$
Use the fixed reference $T_0$ to define
$$
 \rho_p(z)=\frac{8-Z_p(z)}{8-Z_p(0)},\qquad
 \begin{cases}
 \rho_p(z)=0 & (p\nmid z),\\
 0\le 1-\rho_p(z)\le 24p^{-9} & (p\mid z).
 \end{cases}                                                        \tag{4}
$$
Indeed $8-Z_p(0)>3/10$ by (3), and $70/3<24$. This estimate makes $\rho_p$ positive at every divisor. The reference exploits simultaneity at one prime. We take the ratio *before* any expectation, and never assume independent laws for the two tensors.

## 4. A uniform score for a whole component

Use expectation under the common local law, or any one supported realization at each prime. Define
$$
 S=\log X-k+\sum_p(1-\log p)\,\mathbb E[\rho_p(Y)].                   \tag{5}
$$
Only primes dividing $Y$ contribute. This is a new statistic of local values. The comparison theorem does not directly bound this weighted sum of ratios.

Let $\omega(n)$ count distinct prime divisors and $\operatorname{rad}(n)$ be their product. Replacing $\rho_p(Y)$ in (5) by $\mathbf 1_{p\mid Y}$ gives the elementary quantity
$$
 \begin{aligned}
 D &= \log X-k+\omega(Y)-\log\operatorname{rad}(Y)\\
   &=\sum_{j=1}^k\left(\omega(x_j)-1+
                   \log\frac{x_j}{\operatorname{rad}(x_j)}\right).
 \end{aligned}                                                       \tag{6}
$$
Here $\operatorname{rad}(Y)=\operatorname{rad}(X)$ uses the nonempty columns, and the second line uses pairwise coprimality. Each prime label contributes zero. A label with two or more distinct primes contributes at least one. An odd composite prime power contributes at least $\log 3>1$. This deals with prime powers that a distinct-divisor count alone misses.

The error has one sign because $p\ge3$ on the support. With (4) and $\log n\le n/2$ for $n\ge2$,
$$
 0\le S-D
 \le 24\sum_{p\mid Y}\frac{\log p-1}{p^9}
 \le 12\sum_{n=2}^{\infty}n^{-8}
 \le 12\left(2^{-8}+\frac{2^{-7}}7\right)
 =\frac{27}{448}<\frac1{16}.                                        \tag{7}
$$
This proves Theorem 6. One tensor $T_Y$ collects the support of all rows. Adding the estimates separately for every row would have lost the uniform error bound.

**Examples.** On the six prime components in [Bożek's Table 1](https://arxiv.org/pdf/1909.09900), (6) vanishes, including the all-mixed cases at 1928 and 6142. On the [16-label integer construction](CoprimeModels.md) all eight outside labels have explicit proper divisors. Its score is at least 8. More generally, the infinite models constructed there have $S\ge k/2$. These are certified intervals, independent of which simultaneous law is used.

## 5. Why the height comparison does not force a composite here

For every integer $z\ne0$, at every scale $\lambda>0$ and prime $p$, a second use of tensor powers gives
$$
 P_\lambda(T_z)\ \ge\ 3\log(1+7|z|_p^{\lambda/3}).                  \tag{8}
$$
Project $T_z^{\otimes n}$ on each leg to strings with exactly $h$ positive indices. In this block $2c-a-b=0$. A term $[0ii]$ or $[i0i]$ with $i>0$ contributes 1 to that difference, and every other term contributes zero. Thus only $[000]$ and the weighted $[iii]$ survive. The resulting tensor is a diagonal of size $\binom nh 7^h$ with constant coefficient $z^h$. Integral monotonicity gives
$$
 \exp(nP_\lambda(T_z)/3)\ge \binom nh 7^h |z|_p^{h\lambda/3}.
$$
Sum the $n+1$ inequalities, divide by $n+1$ and take $n$th roots to get (8).

The arithmetic-geometric mean inequality on 1 and seven copies of $|z|_p^{\lambda/3}$ now gives
$$
 \begin{aligned}
 \sum_p\mathbb E[H(T_z)-P_\lambda(T_z)]
 &\le \frac78\lambda\log|z|\\
 &<\lambda\,h_\infty(T_z)
 =\frac{\lambda}{2}\log(15+7z^2).
 \end{aligned}                                                       \tag{9}
$$
The first line already fits inside the comparison budget, for primes and composites alike. Products of such tensors also obey the corresponding additive bound. Other constructions relating different tensors may have additional content. This calculation applies only to the displayed family and its products.

There is a distinction between reading the local terms in (5) and having just the upper bound in (9). Formula (6) describes exactly the arithmetic information recovered up to the one-sided error (7). Even the simpler rule $Z_p(z)<8$ detects $p\mid z$ by (4). Access to that whole indexed list already includes prime-support information. The result gives neither a faster primality algorithm nor a proof of nonexistence of large all-prime components. To exclude such a component through this score would require a new inference from the coupled row equations forcing $S\ge1/2$ in the relevant range. The global comparison bound here cannot supply that inference.

## 6. Two tests directly on sums of local losses

These variants do not use the reference $T_0$ or the score (5). Use (1) with indices $0,\ldots,m-1$ and $m=1000$, still at mutual distances 2. The sparse tensor $T_{m,x}$ has only $3m-2$ nonzero entries for $x>1$. For a scale $\lambda$ put
$$
 L_{p,\lambda}(x)=3\log m-P_\lambda(T_{m,x}),\qquad
 b_{p,\lambda}(x)=\exp(-L_{p,\lambda}(x)/3).
$$
For $a=\nu_p(x)$, $u=p^{-a\lambda/3}$, the proof of (8), projection to the first wire, and the ordinary sum bound give
$$
 \max\left\{\frac1{10},\frac{1+999u}{1000}\right\}
 \le b_{p,\lambda}(x)
 \le \min\left\{1,\frac{100+999^{2/3}+999u}{1000}\right\}.          \tag{10}
$$
The value is exactly 1 at $a=0$. Bounds hold before expectations. In particular a lower or upper bound for $b$ also bounds $\exp(-\mathbb E L/3)$ in the same direction.

**One common scale, using exactly the sum from simultaneous comparison.** At $\lambda=12$ and $a\ge1$, $u\le1/16$. Hence $b_{p,12}<1/5+1/16=21/80$. Define $B_{12}(x)=\exp(-\sum_p\mathbb E L_{p,12}(x)/3)$. Then
$$
 B_{12}(x)\ge 1/10\quad\text{for a prime power},\qquad
 B_{12}(x)<(21/80)^2<1/10\quad\text{for two or more distinct primes}.
$$
This distinguishes every outside label in the explicit 16-label example from a prime. Each exhibited proper divisor $d$ also satisfies $\gcd(d,R_p/d)=1$, as checked below. The common-scale test by itself groups prime powers together.

**All composites, using the simultaneous scales.** For every prime fix $\lambda_p=3\log 2/\log p$, so $u=2^{-a}$, and put
$$
 B_*(x)=\exp\left(-\tfrac13\sum_p\mathbb E L_{p,\lambda_p}(x)\right).
$$
The scales depend only on the places and are the same for every label. By (10),
$$
 \begin{array}{c|c}
 x & \text{bound}\\ \hline
 \text{prime} & B_*(x)\ge 1001/2000>1/2\\
 p^a,\ a\ge2 & B_*(x)<1/5+1/4=9/20\\
 \omega(x)\ge2 & B_*(x)<(1/5+1/2)^2=49/100 .
 \end{array}
$$
Thus $\min_j B_*(x_j)>1/2$ if and only if all labels are prime. This version also works on even labels and requires no coprimality between labels. The theorem gives a common law at all these scales. Its fixed-scale height inequality cannot be applied to this sum with a different scale at each prime. As in (5), evaluating the local terms is a separate issue from having an upper bound.

## Reproduction

Run `python3 -B -O check_prime_tensor.py`. The checker works with exact rational and finite combinatorial data. It verifies the tensor identities, identity minors, projections, numerical margins and example certificates. It never samples the nonconstructively supplied laws or claims numerical measurements of the unknown functionals.
