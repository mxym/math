# Growing squarefree-shift patterns around balanced prime products

This is a distribution theorem for a random balanced product of two primes. It treats a growing set of additive shifts, not just a single fixed shifted polynomial, and keeps track of the possible exceptional real character in the prime-distribution input.

## Statement

Fix disjoint nondegenerate half-open intervals \(I_i=(a_i,b_i]\subset(0,\infty)\), \(i=1,2\). For \(X=H^2\to\infty\), choose \(p_i\) independently and uniformly among the primes in \(H I_i\), and put \(N=p_1p_2\). Write \(L=\log X\). Let \(\mathcal H\subset[0,X]\cap\mathbb Z\) be a set of \(k\) distinct shifts. At every prime \(\ell\), let
\[
 \mathcal C_\ell=(\mathbb Z/\ell^2\mathbb Z)^\times
     \setminus\{-h\bmod\ell^2:\ h\in\mathcal H,\ \ell\nmid h\},
 \qquad
 \nu_\ell=\varphi(\ell^2)-|\mathcal C_\ell|.
\]
Say the pattern is *admissible* if \(\mathcal C_\ell\ne\varnothing\) for every \(\ell\). Define its baseline density
\[
 \rho=\prod_{\ell\ {\rm prime}}
       \left(1-\frac{\nu_\ell}{\varphi(\ell^2)}\right).
\]
For each pattern this product converges absolutely and is positive precisely when it is admissible.

Take a sufficiently small fixed positive \(d\) and set \(z=dL/\log L\) and \(W=\prod_{\ell\le z}\ell^2\). If there is no exceptional character for modulus \(W\) in the sense of Thorner–Zaman, define \(\Gamma=0\). If there is one, let \(\chi\) be its nonprincipal real character on the units modulo \(W\), with exceptional zero \(\beta\), and put
\[
 \lambda_i=\frac{1}{H|I_i|}\int_{H I_i}t^{\beta-1}\,dt,\qquad
 \Gamma=\lambda_1\lambda_2\,
 \frac{\displaystyle\sum_{r\in\mathcal C_W}\chi(r)}
      {|\mathcal C_W|},
 \qquad
 \mathcal C_W=\prod_{\ell\le z}\mathcal C_\ell
\]
where the product set is identified with its CRT image. The last expression is used only for admissible patterns. It satisfies \(|\Gamma|\le1\).

**Theorem.** Uniformly in all admissible patterns with \(1\le k\le L\),
\[
 \Pr(N+h\text{ is squarefree for all }h\in\mathcal H)
       =\rho\left(1+\Gamma+O_{I_1,I_2}(k/L)\right).
 \tag{1}
\]
Here \(d\) is fixed once for the estimate. The error is relative to the baseline \(\rho\), **not** to the potentially smaller quantity \(\rho(1+\Gamma)\). In particular it is \(o(\rho)\) whenever \(k=o(\log X)\). If a pattern in the range \(k\le L\) is not admissible, the probability is exactly zero for all sufficiently large \(X\).

For every fixed \(C>0\), the correction can be omitted uniformly in the smaller range
\[
 k\le C(\log\log X)^2:
 \qquad
 \Pr(N+h\text{ is squarefree for all }h\in\mathcal H)
       =\rho(1+o(1))
 \tag{2}
\]
for admissible patterns. No assumption on the absence of exceptional zeros is made in either statement.

## 1. Local density and a uniform prime-product estimate

If \(\rho>0\), then
\[
 \rho\ \ge \exp(-C_1\sqrt k)
 \tag{3}
\]
with an absolute constant \(C_1\). Indeed, for \(\ell\le 3\sqrt k\) every nonzero factor is at least \(1/\varphi(\ell^2)\ge\ell^{-2}\); the logarithmic loss is \(O(\sqrt k)\) by \(\sum_{\ell\le y}\log\ell\ll y\). For the larger primes, \(\nu_\ell\le k\) gives \(\nu_\ell/\varphi(\ell^2)\le 1/2\); the logarithmic loss is \(O(k\sum_{\ell>3\sqrt k}\ell^{-2})=O(\sqrt k)\), even on bounding the sum by the one over all integers. These estimates also show absolute convergence of the product. If one local factor vanishes, then \(\varphi(\ell^2)\le k\), so \(\ell=O(\sqrt k)<z\) in the stated range for large \(X\). The sampled primes are both larger than \(\ell\), so \(N\) is a unit modulo \(\ell^2\), and the local obstruction really does force the event to fail.

Set \(Z=e^z\). For any of the moduli
\[
 q=W
 \quad\text{or}\quad q=W\ell^2,\quad z<\ell\le Z,\quad \ell\text{ prime},
 \tag{4}
\]
one has \(\log q\ll z\) by Chebyshev's estimate. In particular \(q=H^{o(1)}\), smaller than either sampled prime interval's lower endpoint when \(X\) is large. Let \(\chi_q,\beta_q\) denote the exceptional character and zero of that modulus, if present, and let \(\lambda_{i,q}\) be the corresponding analogue of \(\lambda_i\) in the statement.

First sample primes in each interval with probability proportional to \(\log p_i\). Theorem 1.1 of [Thorner–Zaman](https://arxiv.org/html/2108.10878v2) gives the relative-error count for each unit residue \(r\bmod q\):
\[
 \sum_{\substack{p\in HI_i\\p\equiv r\;(\bmod q)}}\log p
 =\frac{H|I_i|}{\varphi(q)}
       \bigl(1-\lambda_{i,q}\chi_q(r)\bigr)
       \bigl(1+O(L^{-3})\bigr).
 \tag{5}
\]
The character term is omitted if none exists. To see the hypotheses and error uniformly, take their endpoint \(x=Hb_i\) and \(h=H|I_i|\), with \(h\asymp x\). In their notation the normalized main factor equals \(\lambda=1-\lambda_{i,q}\chi_q(r)\). Their lower bound (1.7), together with the effective case \(\beta_q\le1-cq^{-1/2}\) of (1.2), gives \(\lambda h/\varphi(q)\gg_{I_i} Hq^{-3/2}=H^{1-o(1)}\), also when the factor is small; when no exceptional zero exists it is immediate. Thus the required \(x^{\theta+\varepsilon}\) threshold holds with one fixed small \(\varepsilon>0\) even for \(\theta=32/37\). The denominator in their error exponent is \(O(z)\), since \(x/h\asymp1\) and \(L^{2/5}(\log L)^{1/5}=o(z)\). Taking \(d\) small enough makes the exponential relative error \(O(L^{-3})\) for all moduli in (4).

In (5) the main weights are nonnegative and average \(1\) on the units: \(0<\lambda_{i,q}<1\) if present, and \(\chi_q\) has zero sum. All primes counted are units. Summing over the units therefore gives the normalization \(H|I_i|(1+O(L^{-3}))\); after division the probability weights are the displayed base weights times \(1+O(L^{-3})\).

Convolve the two weights in the multiplicative group of units. Their positive models allow the same multiplicative error after convolution. In the exceptional case the linear character terms have zero sum, and
\[
 \chi_q(u)\chi_q(r/u)=\chi_q(r),
\]
so the model probability at \(r\) is
\[
 \frac{1+\lambda_{1,q}\lambda_{2,q}\chi_q(r)}{\varphi(q)}.
 \tag{6}
\]
If there is no character it is \(1/\varphi(q)\). Consequently every unit probability is at most \(3/\varphi(q)\) for all large \(X\). No assumption that the character for \(W\ell^2\) agrees with the one for \(W\) is required.

Changing from logarithmic sampling back to uniform prime sampling changes any event probability by a factor \(1+O_{I_1,I_2}(L^{-1})\): \(\log p=(\log X)/2+O_{I_i}(1)\) at every prime in the box, and the normalizations have the same relative comparison. In the remainder of the argument use logarithmic sampling until the final line.

## 2. Small, middle and large square divisors

Let \(A_{\le z}\) denote the event that none of the shifts has a square prime divisor with prime at most \(z\), and let \(\rho_W=|\mathcal C_W|/\varphi(W)\). Formula (6) modulo \(W\), and the relative error from (5), give
\[
 \Pr(A_{\le z})=\rho_W(1+\Gamma+O(L^{-3})).
 \tag{7}
\]

For \(z<\ell\le Z\), look instead modulo \(W\ell^2\). The residue classes that are good at all primes at most \(z\) and bad at \(\ell\) number precisely \(|\mathcal C_W|\nu_\ell\) in the unit group, by CRT. The upper bound after (6) gives
\[
 \Pr(A_{\le z}\ \text{and bad at some }z<\ell\le Z)
  \ll \rho_W\,k\sum_{\ell>z}\frac1{\varphi(\ell^2)}
  \ll \rho_W\,\frac{k}{z\log z}
  \ll \rho_W\,\frac{k}{L}.
 \tag{8}
\]
The sum is over primes and uses the prime-counting upper bound, or dyadic summation from \(\pi(t)\ll t/\log t\). The middle-prime bound is relative to the small-prime *baseline* \(\rho_W\), not to (7)'s biased probability.

For \(\ell>Z\), a direct bound on integers suffices. All the integers \(N+h\) lie in a fixed positive interval of size \(O(X)\), so \(\ell\ll \sqrt X\) if its square divides such an integer. For each \(h,\ell\) there are \(O(X/\ell^2+1)\) integers \(N\) in range with this property. Disjoint prime boxes make the map \((p_1,p_2)\mapsto p_1p_2\) injective: the unordered prime pair is unique and the boxes fix the orientation. Each pair carries logarithmic probability at most \(O(L^2/X)\), by the normalizations in (5). The union bound over all \(h\) and large \(\ell\) therefore gives probability
\[
 O\!\left(kL^2(Z^{-1}+X^{-1/2})\right)
      =O\!\left(\rho\,e^{-z/2}\right)
 \tag{9}
\]
for large \(X\), by (3), \(Z=e^z\), and \(\sqrt k=O(\sqrt L)=o(z)\). Here these large primes need not make \(N\) a unit; (9) counts their integer divisibility without that restriction.

Finally, for \(k\le L\), the local losses at \(\ell>z\) are individually at most \(1/2\) for large \(X\), and their sum is \(O(k/(z\log z))=O(k/L)\). Thus \(\rho_W/\rho=1+O(k/L)\): exponentiate the logarithmic loss, which is bounded in the full stated range. Combining (7)–(9) proves (1) for logarithmic sampling. The comparison factor \(1+O(L^{-1})\) then proves it for uniform choices as well, since \(|1+\Gamma|\le2\) and \(k\ge1\).

## 3. Removing the correction for \(k=O((\log\log X)^2)\)

Suppose \(\chi\) is present modulo \(W\). Write \(\chi=\prod_{\ell\le z}\chi_\ell\) on the product of unit groups. By CRT the mean of \(\chi\) over the good classes factors into the means of \(\chi_\ell\) on \(\mathcal C_\ell\). If \(\chi_\ell\) is nontrivial, its sum over the full unit group is zero; the mean over the good classes is bounded in absolute value by
\[
 \min\left(1,\frac{\nu_\ell}{\varphi(\ell^2)-\nu_\ell}\right).
 \tag{10}
\]

Fix a large number \(B\), independent of \(X\), and put \(U=B(1+\sqrt k)\). If a nontrivial local component occurs at \(\ell>U\), (10) bounds the full character mean by \(O(B^{-2})\). If not, the primitive conductor \(f\) inducing \(\chi\) divides \(\prod_{\ell\le U}\ell^2\) (restrict to factors already in \(W\) if necessary). Thus \(\log f=O(U)\). For \(k\le C(\log\log X)^2\) this means \(f\le L^{D_{B,C}}\) with a fixed exponent. Siegel's lower bound for the primitive character, \(1-\beta\gg_\varepsilon f^{-\varepsilon}\) at any fixed \(\varepsilon>0\), then gives \((1-\beta)\log H\gg_{B,C} L^{1/2}\) after choosing \(\varepsilon\) sufficiently small in terms of \(D_{B,C}\). It follows that each \(\lambda_i\ll_{I_i,B,C}\exp(-c_{B,C} L^{1/2})\). For fixed \(B\) the second case contributes \(o(1)\); then \(B\to\infty\) in the first case. This proves \(\Gamma=o(1)\) uniformly over these patterns and yields (2). The use of Siegel's theorem is at a fixed power of \(L\) after fixing \(B,C\), not a bound uniform in a growing logarithmic exponent.

## Prior work and scope

- [Mirsky, *Arithmetical pattern problems relating to divisibility by \(r\)th powers*](https://doi.org/10.1112/plms/s2-50.7.497), gives the classical local product for power-free shift patterns on integer inputs.
- [Changa, *On the number of primes yielding square-free sums with given numbers*](https://doi.org/10.1070/RM2003v058n03ABEH000637), treats simultaneous fixed shifts of a single prime and already gives the reduced-residue version of the local product.
- [Lapkova–Xiao, *Density of power-free values of polynomials*](https://arxiv.org/abs/1801.04481), treats fixed-degree polynomial values at prime arguments, including the fixed single-shift polynomial \(xy+h\) for squarefreeness.
- [Thorner–Zaman, *Refinements to the prime number theorem for arithmetic progressions*](https://doi.org/10.1007/s00209-023-03414-3), Theorem 1.1 and equations (1.2), (1.7), supply the uniform prime-AP input.

The new scope in this note is a growing pattern around the balanced product, with the uniform baseline-relative error and explicit convolutional exceptional-character correction. Squarefreeness is required for each \(N+h\) separately; two shifts sharing a prime divisor is allowed. The directly compared work does not give the stated growing-pattern uniformity. This is an aggregate count, not a pointwise statement about individual sampled integers.
