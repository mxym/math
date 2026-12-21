# What remains when the sum is prescribed exactly

[Theorem 116](ProductVariance.md) controls a family of logarithmic windows. This note calculates the cost of making those windows select a single even sum. The two separate variances can be evaluated asymptotically at this resolution without a zero hypothesis. They do not give a sufficient lower bound by Cauchy–Schwarz.

## 1. An exact pair of functions on the logarithmic scale

Let $N$ be even, $L=\log N$, $I=[N/3,2N/3]\cap\mathbb Z$ and $A(n)=\mathbf1_{n\ {\rm prime}}\log n$. Put $v_n=\log(n/N)$ and let $g$ be any nonzero real continuous function supported in $[-1/2,1/2]$ with $W=\int g>0$ and $V=\int g^2$. Use $J=[\log(1/3)-1/N,\log(2/3)+1/N]$ with measure $dv$. Define
$$
  F(v)=\sum_{n\in I} A(n)g(N(v-v_n)),\qquad
  B(v)=\sum_{n\in I} A(N-n)g(N(v-v_n)).
$$
The second profile locates the points $\log((N-q)/N)$ with $q$ prime. The log spacing of consecutive centers is at least $1/(2N/3+1)>1/N$ for large $N$, so the cells are disjoint. Thus
$$
 \int_J FB\,dv=\frac VN G(N),\qquad
 \int_J F=\int_J B=\frac WN\sum_{n\in I}A(n),\qquad
 \int_J F^2=\int_J B^2=\frac VN\sum_{n\in I}A(n)^2.                  \tag{1}
$$
Here $G(N)$ is the true central ordered logarithmic prime count. Write $\Pi$ for centering on $J$. By the prime number theorem and $|J|\to\log2$,
$$
 \begin{aligned}
 \frac VN G(N)&=\frac{W^2}{9\log2}+o(1)+\langle \Pi F,\Pi B\rangle ,\\
 \|\Pi F\|_2\|\Pi B\|_2&\sim \frac V3 L.
 \end{aligned}                                                       \tag{2}
$$
The ratio of the available Cauchy–Schwarz bound to the positive first term is asymptotic to $3(\log 2)(V/W^2)L$, and $V/W^2\ge1$ by the support condition. Centering with the small-prime model in [Theorem 111](FullIntervalTensor.md) recovers the singular series, but the residual squared norm there also has leading term $L$. These are sizes of norm bounds, not lower bounds on the absolute value of the true signed error.

The frequency shifts $j\log p$ in [OpenAI, *The Riemann hypothesis for elliptic curves over ℚ and their symmetric powers*, Section 1.2, local contributions](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf) connect two restrictions at a prime power. The weights also contain the phase at this prime. A complementary prime $q=N-p$ would have to enter through a further construction, for example through the locations used by $B$. The bound for the triangular trace test in equation (1.2) there is at fixed width and allows its constant to depend on the width. It provides no uniform estimate for (2) with the above $1/N$ resolution.

## 2. Several residue tests at once

Here is a precise limitation for symmetric use of the same linear maps on both sides. Fix $h$ consecutive integer positions in a window. A reflected window is indexed so the desired sum corresponds to the same position. For $q\ge1$ the map $T_q$ sums a vector within each residue class of positions modulo $q$. Then
$$
 (T_q^*T_q)_{ij}=\mathbf1_{q\mid i-j}.
$$
For $q\ge h$ this matrix is already the identity. For $q<h$ it introduces other sums in the reflected product. Consider arbitrary real coefficients $a_q$ with finite support that remove all those other sums exactly, so $\sum_q a_q T_q^*T_q=I_h$. For any vector $u$ one then has
$$
                      \sum_q |a_q|\,\|T_q u\|^2\ge\|u\|^2 .            \tag{3}
$$
The inequality follows by evaluating the signed identity at $u$ before taking absolute values. The same statement holds for any family of maps whose signed sum of Gram matrices is the identity.

In particular take the full symmetric interval $I$ or use a reflection-invariant family of disjoint blocks, with the same maps and coefficients from block to block. Reflection permutes the classes modulo $q$ and hence preserves their total squared norms. With $u$ the centered prime vector and $u'$ its reflection, the price of applying Cauchy–Schwarz to each term and adding absolute bounds is
$$
 \sum_q |a_q|\|T_q u\|\|T_q u'\|
               =\sum_q |a_q|\|T_q u\|^2\ge\|u\|^2.
$$
For a block family the map means the direct sum of the residue maps on the blocks. This also proves the claim for simultaneous residue conditions, by taking their common refinement. The statement leaves open the possibility of estimating the signed correlations across the different moduli before taking absolute values.
