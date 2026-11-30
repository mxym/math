# Entropy of a sum of two boxed balanced semiprimes

Four uniform independent prime choices in fixed square-root-scale intervals produce a sum of two balanced semiprimes. Its entropy has a geometric term determined by the boxes and an arithmetic term that is independent of the boxes. The arithmetic term is the sum of explicit local information divergences.

## Statement

Fix nondegenerate half-open intervals \(I_1,J_1,I_2,J_2\subset[c,C]\) for some \(0<c<C\), with \(I_i\cap J_i=\varnothing\) for \(i=1,2\). For \(X=H^2\to\infty\), choose primes \(p_i\in H I_i\) and \(q_i\in H J_i\) independently, uniformly within each box. Write \(P_X\) for the law on \(\mathbb Z\) of \(N=p_1q_1+p_2q_2\).

For an independent uniform continuous choice in each of the four unscaled boxes, let \(g\) denote the density of the sum of the two products. Explicitly, put
\[
 g_i(z)=\int_{I_i} \mathbf 1_{J_i}(z/u)\frac{du}{u},
 \qquad V=|I_1||J_1||I_2||J_2|,
 \qquad g=\frac{g_1*g_2}{V}.
\]
Write \(h(g)=-\int g\log g\). For a prime \(\ell\) define
\[
 a_\ell=1+\frac1{\ell-1},\qquad
 b_\ell=1-\frac1{(\ell-1)^2},\qquad
 m_\ell(\alpha)=\frac{a_\ell^\alpha}{\ell}
                 +\left(1-\frac1\ell\right)b_\ell^\alpha .
\]
All logarithms are natural; \(0\log 0=0\).

**Theorem.** For every fixed \(\alpha>0,\ \alpha\ne1\), the Rényi entropy has the asymptotic
\[
 \mathrm H_\alpha(P_X)
 =\log X+\frac{\log\!\int g^\alpha+\sum_\ell\log m_\ell(\alpha)}
                       {1-\alpha}+o(1).
 \tag{1}
\]
The fixed-order Euler product converges absolutely. Directly at order \(1\), the Shannon entropy satisfies
\[
 \mathrm H(P_X)=\log X+h(g)-\kappa+o(1),\qquad
 \kappa=\sum_{\ell\ {\rm prime}}
 D_{\rm KL}\!\left(\mathrm{Bern}\!\left(\frac1{\ell-1}\right)
                 \,\middle\|\,\mathrm{Bern}\!\left(\frac1\ell\right)\right).
 \tag{2}
\]
Here the term at \(2\) is \(\log 2\). For orientation, truncation at primes at most \(200000\) gives the numerical partial sum \(0.76274739248\) nats, not a certified rounding of the full constant.

Let the geometrical lattice baseline be the actual cell mass
\[
 Q_X(n)=\int_{(n-1/2)/X}^{(n+1/2)/X}g(t)\,dt .
\]
Then \(D_{\rm KL}(P_X\|Q_X)\longrightarrow\kappa\). For \(Y\ge2\) fixed and \(M_Y=\prod_{\ell\le Y}\ell\), write \(P_{X,M_Y},Q_{X,M_Y}\) for the laws reduced modulo \(M_Y\). The loss left after keeping the residue is exactly the tail, in the limit:
\[
 \lim_{X\to\infty}
 \left(D_{\rm KL}(P_X\|Q_X)-D_{\rm KL}(P_{X,M_Y}\|Q_{X,M_Y})\right)
 =\sum_{\ell>Y}\kappa_\ell,
 \qquad
 \sum_{\ell>Y}\kappa_\ell\sim\frac1{4Y^2\log Y}.
 \tag{3}
\]
In (3) the limit in \(X\) is for fixed \(Y\), before the tail asymptotic in \(Y\). No relative Rényi-divergence assertion between \(P_X\) and \(Q_X\) is made.

## 1. Approximation in probability mass, including the exceptional set

First use independent prime choices weighted by \(\log p\) in each box, and write \(P_X^{\rm w}\) for the resulting law of \(N\). If \(R_2(n)\) denotes the weighted count, then \(P_X^{\rm w}(n)=R_2(n)/\sum_m R_2(m)\), with normalizer
\[
 \sum_n R_2(n)=X^2 V\bigl(1+O_D((\log X)^{-D})\bigr)
 \quad\text{for every fixed }D>0,
\]
by the prime number theorem with the usual logarithmic savings in each fixed positive-width box. The binary theorem in [Boxed balanced semiprime sums](https://github.com/mxym/math/blob/eaa8b0285cfa3e26b4b7535a24939ac79cce5009/BoxedBalancedSemiprimeSums.md) gives
\[
 R_2(n)=X\, V\, g(n/X)\mathfrak S(n)+O_A(X(\log X)^{-A})
 \tag{4}
\]
outside \(O_A(X(\log X)^{-A})\) integers in the support interval, for every fixed \(A>0\), where
\[
 \mathfrak S(n)=\prod_\ell s_\ell(n),
 \qquad
 s_\ell(n)=
 \begin{cases}a_\ell&\ell\mid n,\\ b_\ell&\ell\nmid n.\end{cases}
\]
The function \(\mathfrak S\) is zero on odd integers. On positive even integers, it is
\[
 2\prod_{\ell>2} b_\ell
 \prod_{\substack{\ell>2\\\ell\mid n}}\frac{\ell-1}{\ell-2}.
 \tag{5}
\]
This gives \(\mathfrak S(n)\ll \log(2n)\): for primes \(3\le \ell\le\log(2n)\), extend the product to all integers in that range, which telescopes; for larger prime divisors there are at most \(\log n/\log 2\) of them, each adding \(O(1/\log(2n))\) to the logarithm of the product.

There is also the pointwise estimate \(R_2(n)\ll X(\log X)^4\) for every \(n\), not only those covered by (4). Indeed the first prime product has at most \(O(X)\) ordered choices, and each fixes the integer value of the second product, whose oriented prime pair is unique if it exists (by the disjointness of its boxes).

Let \(\widetilde P_X(n)=X^{-1}g(n/X)\mathfrak S(n)\), zero off the bounded support interval in the scaled variable. With \(L=\log X\), equation (4) gives an \(O(L^{-A})\) total error on its good set after dividing by \(X^2V\). On the exceptional set, the true mass is \(O(L^4/X)\) at each point and the model mass \(O(L/X)\). There are \(O(XL^{-A})\) of these points. It follows, after taking \(A\) sufficiently large for each \(D\), that
\[
 \|P_X^{\rm w}-\widetilde P_X\|_1=O_D(L^{-D}).
 \tag{6}
\]
Both masses are supported on \(O(X)\) integers, and \(\sum_n\widetilde P_X(n)=:Z_X=1+O_D(L^{-D})\). For the normalized model \(\widehat P_X=\widetilde P_X/Z_X\), (6) persists, and both \(\sup_n XP_X^{\rm w}(n)\) and \(\sup_n X\widehat P_X(n)\) are \(O(L^4)\).

## 2. Weighted means of the singular-series factors

Let \(T_Y(n)=\prod_{\ell\le Y}s_\ell(n)\) and \(B_Y=\prod_{\ell>Y}b_\ell\), \(Y\ge2\). The constant \(B_Y>0\) tends to \(1\), and \(0\le B_Y T_Y(n)\le\mathfrak S(n)\). For a fixed \(a>0\), put
\[
 \tau_a(\ell)=\left(\frac{\ell-1}{\ell-2}\right)^a-1=O_a(\ell^{-1})
 \quad (\ell>2),
\]
and extend it multiplicatively to squarefree odd integers. By (5), \(\mathfrak S(n)^a\) on the even integers expands, with constant prefactor, as \(\sum_{d\mid n,\, d\ {\rm odd\ squarefree}}\tau_a(d)\). The corresponding expansion of \((B_Y T_Y(n))^a\) leaves only \(d\) whose prime factors are at most \(Y\). All terms are nonnegative, and
\[
 \sum_{\substack{d\ {\rm odd}\\d\ {\rm squarefree}}}\frac{\tau_a(d)}d
   =\prod_{\ell>2}(1+\tau_a(\ell)/\ell)<\infty .
 \tag{7}
\]
Using \(\#\{n\le KX:d\mid n\}\le KX/d\), for each fixed \(K>0\) the tail expansion yields
\[
 \lim_{Y\to\infty}\sup_{X\ge 2}\frac1X
   \sum_{1\le n\le KX}\left|\mathfrak S(n)^a-T_Y(n)^a\right|=0 .
 \tag{8}
\]
Here the change from \(B_YT_Y\) to \(T_Y\) is harmless by \(B_Y\to1\) and the uniform boundedness of the \(a\)-th means, which also follows from (7).

The same approximation in averaged absolute value holds for \(\mathfrak S\log\mathfrak S\) by \(T_Y\log T_Y\). To see this without differentiating a moment limit, both arguments are zero on odds and bounded below by the same positive constant on evens. On a bounded range \(x\log x\) is Lipschitz there. Its tails are uniformly negligible: \(T_Y\le B_2^{-1}\mathfrak S\) and the second moment of \(\mathfrak S\) is uniformly bounded in averaged value by (7) with \(a=2\); for \(x\ge U\ge e\) one has \(x\log x\le x^2(\log U)/U\). A bounded-range estimate by (8) with \(a=1\), followed by \(U\to\infty\), proves the log-weight assertion.

For fixed \(Y\), the truncated weights are periodic modulo \(\prod_{\ell\le Y}\ell\). In a uniform period the divisibility events are independent with probabilities \(1/\ell\) by the Chinese remainder theorem. In particular the period mean of \(T_Y^a\) is \(\prod_{\ell\le Y}m_\ell(a)\). Since the mean of each \(s_\ell\) is \(1\), expansion of the logarithm gives the period mean of \(T_Y\log T_Y\) as \(\sum_{\ell\le Y}\mathbf E(s_\ell\log s_\ell)\); the summands with zero mass, at \(\ell=2\), use \(0\log0=0\). For a continuous compactly supported test function \(f\) on \((0,\infty)\), split its Riemann sum into these fixed residue classes and then use (8) and its log analogue to obtain
\[
 \begin{aligned}
 \frac1X\sum_n f(n/X)\mathfrak S(n)^a
   &\longrightarrow \left(\int f\right)\prod_\ell m_\ell(a),\\
 \frac1X\sum_n f(n/X)\mathfrak S(n)\log\mathfrak S(n)
   &\longrightarrow \left(\int f\right)\sum_\ell \mathbf E(s_\ell\log s_\ell).
 \end{aligned}
 \tag{9}
\]
For each fixed \(a>0\) and large \(\ell\), \(m_\ell(a)=1+O_a(\ell^{-3})\): expand \(s_\ell^a\) about \(1\), use \(\mathbf E(s_\ell-1)=0\), and note that \(\mathbf E(s_\ell-1)^2\ll\ell^{-3}\). Thus the product in (9) converges absolutely and is strictly positive, including at \(\ell=2\) where \(m_2(a)=2^{a-1}\).

Under the probability weight \(s_\ell\) the probability of \(\ell\mid n\) is \(a_\ell/\ell=1/(\ell-1)\), instead of \(1/\ell\); the complementary probability is \((1-1/\ell)b_\ell\). Accordingly \(\mathbf E(s_\ell\log s_\ell)=\kappa_\ell\), the Bernoulli divergence in (2). If \(\ell\to\infty\), the difference of the two Bernoulli probabilities is \(1/(\ell(\ell-1))\). Taylor expansion of Bernoulli divergence in its first probability around \(1/\ell\) gives
\(\kappa_\ell=1/(2\ell^3)+O(\ell^{-4})\).
This gives absolute convergence. The elementary inequality \(D_{\rm KL}(\mathrm{Bern}(u)\|\mathrm{Bern}(v))\le (u-v)^2/[v(1-v)]\), from \(\log t\le t-1\), also bounds the omitted prime tail for integer \(Y\ge2\) by \(1/(2(Y-1)^2)\). Partial summation and the prime number theorem give
\(\sum_{\ell>Y}\ell^{-3}\sim 1/(2Y^2\log Y)\), proving the tail asymptotic in (3).

## 3. Entropy transfer and removal of the prime weights

For the Rényi formula, (9) with \(f=g^\alpha\) implies
\[
 X^{\alpha-1}\sum_n\widehat P_X(n)^\alpha
 \longrightarrow \left(\int g^\alpha\right)\prod_\ell m_\ell(\alpha).
\]
For \(\alpha>1\), apply the mean-value bound to \((XP_X^{\rm w})^\alpha\) and \((X\widehat P_X)^\alpha\), using the scaled supremum \(O(L^4)\) and (6). The difference between the two scaled moments is \(O_\alpha(L^{4(\alpha-1)}\|P_X^{\rm w}-\widehat P_X\|_1)=o(1)\). For \(0<\alpha<1\) use \(|x^\alpha-y^\alpha|\le |x-y|^\alpha\) and bound the sum by \(O(\|P_X^{\rm w}-\widehat P_X\|_1^\alpha)\) after scaling, since the support has \(O(X)\) points. This gives (1) for the weighted law.

For the Shannon formula, the entropy continuity bound on a support of size \(O(X)\) gives \(o(1)\) difference between \(P_X^{\rm w}\) and \(\widehat P_X\) by (6). For example, couple the two laws with discrepancy probability their total variation; apply the entropy chain rule to the discrepancy indicator and the bounded support. The Shannon entropy of \(\widehat P_X\) is
\[
 \log X+\log Z_X -
 \frac1{XZ_X}\sum_n g(n/X)\mathfrak S(n)
              \bigl(\log g(n/X)+\log\mathfrak S(n)\bigr),
\]
interpreting the terms with zero weight by continuity. Applying (9) to \(g\log g\) and to \(g\), which are continuous and compactly supported, gives (2) for the weighted law.

On each fixed prime box \(\log p=(\log X)/2+O(1)\), so on their common support \(P_X(n)/P_X^{\rm w}(n)=1+O(1/\log X)\) pointwise. This follows first for tuple probabilities, then for their sums over each \(n\). It immediately preserves the positive-order scaled moments at every fixed \(\alpha\). For Shannon entropy, the factor \(O(1/\log X)\) alone in the support-size continuity bound would only yield \(O(1)\), not \(o(1)\). Instead use the exact identity
\[
 \mathrm H(P_X)-\mathrm H(P_X^{\rm w})
 =-\sum_n(P_X(n)-P_X^{\rm w}(n))\log\!\big(XP_X^{\rm w}(n)\big)
  -D_{\rm KL}(P_X\|P_X^{\rm w}).
\]
The divergence is \(O(1/\log X)\) by the uniform ratio. Also
\(\sum_n P_X^{\rm w}(n)|\log(XP_X^{\rm w}(n))|\) is bounded: the negative part contributes at most \(1/(eX)\) per support point, and the signed mean is \(\log X-\mathrm H(P_X^{\rm w})=O(1)\) by the preceding result. The uniform ratio bound now makes the first term \(O(1/\log X)\) as well. This completes (1)–(2) for uniform prime choices.

## 4. Cell baseline and the residue information

The fixed boxes make each \(g_i\) Lipschitz and positive on its support interior. If its product interval has endpoints \(l_i,r_i\), then near \(l_i\) it equals \(\log(z/l_i)\), and near \(r_i\) it equals \(\log(r_i/z)\): compute the endpoints of the overlap in the integral defining \(g_i\). Thus \(g\) is Lipschitz, is positive on its support interior, and is bounded above and below by constant multiples of the cube of the distance to the edge near each endpoint of its support. The cubic statement follows by convolving two linear endpoint factors. Consequently \(Q_X(n)\gg X^{-4}\) whenever \(n/X\) lies anywhere in the closed support interval of \(g\), including its endpoints, while \(XQ_X(n)=g(n/X)+O(1/X)\) uniformly. The true law and the pointwise model are supported in that closed interval. Cell masses, rather than values at grid points, are needed to avoid a possible zero baseline at an exact discrete endpoint.

It now follows that
\[
 \sum_n P_X^{\rm w}(n)\log(XQ_X(n))\longrightarrow \int g\log g .
 \tag{10}
\]
Indeed one may substitute \(\widehat P_X\) using (6), since \(|\log(XQ_X)|=O(\log X)\) on the common enclosing interval. In the model sum, replacing the logarithm of \(XQ_X(n)\) by the logarithm of \(g(n/X)\) costs at most \(O((\log X)/X)\) after multiplication by \(g(n/X)\), uniformly in \(n\): when \(g(n/X)\) is sufficiently larger than \(1/X\), use the relative-error bound for the logarithm; when it is \(O(1/X)\), use the lower bound on \(Q_X\) and \(x|\log x|=O((\log X)/X)\) there. The remaining average of \(\mathfrak S(n)\) is bounded by (7), and (9) finishes (10). The expectation of \(|\log(XQ_X)|\) under \(P_X^{\rm w}\) is bounded, because the positive part is bounded pointwise and the signed expectation converges in (10). The uniform ratio then permits replacing \(P_X^{\rm w}\) by \(P_X\) in (10) with \(o(1)\) error. Combining (10) with (2) gives the cell-baseline divergence limit.

At each fixed \(M_Y\), the prime number theorem in arithmetic progressions implies that a prime drawn from any of the four boxes tends in distribution to a uniform unit residue. Multiplication of two independent uniform units stays uniform. The sum of two such products has density \(T_Y(r)\) relative to uniform residues by the Chinese remainder theorem and the single-prime-modulus calculation (equivalently the local factors in (4)). The cell baseline has asymptotically uniform residues by Riemann summation. Therefore
\[
 \lim_{X\to\infty}D_{\rm KL}(P_{X,M_Y}\|Q_{X,M_Y})
   = \frac1{M_Y}\sum_{r\bmod M_Y}T_Y(r)\log T_Y(r)
   =\sum_{\ell\le Y}\kappa_\ell.
\]
The relative entropy chain rule identifies the difference in (3) with the average conditional divergence left inside the residue classes. This finishes the proof.

## Relation to prior work

The use of period averages and independent local factors for singular-series moments is classical. In particular, [Kowalski's Euler-product moments](https://doi.org/10.4064/aa148-2-4) concern singular series of prime patterns, whose two-shift case uses the same Euler factors in the shift difference. [Goldston and Suriajaya](https://arxiv.org/abs/2007.16099) study smoothed averages of the Goldbach/two-prime singular series. The moment calculation for that series is not the novelty of this note. The [Goldbach entropy defined by Janardana](https://www.primeopenaccess.com/scholarly-articles/goldbach-entropy-and-analytic-compression-a-structural-theory-of-additive-arithmetic.pdf) concerns the distribution over prime representations after a target is fixed, rather than the law of a randomly generated target. The statement here concerns the actual probability law of a sum of two boxed balanced semiprimes, transferring an almost-all representation theorem to each fixed positive-order entropy, including Shannon and the cell-baseline residue decomposition. It makes no pointwise assertion about every summand target and does not deduce Shannon entropy by differentiating a moment asymptotic.
