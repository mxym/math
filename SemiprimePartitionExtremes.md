# A marked Poisson limit for the largest parts of semiprime partitions

Let \(\mathcal S=\{pq:p,q\ {\rm prime},\ p\le q\}\) be the set of ordinary semiprimes, with an integer included only once and prime squares allowed. A partition may use any part size in \(\mathcal S\) any number of times. Let \(P(n)\) be the number of such partitions and select a partition of \(n\) uniformly. (All sufficiently large integers have such partitions, already using the coprime allowed sizes 4 and 9.) Write \(C_s\) for the multiplicity of \(s\in\mathcal S\), and \(p_-(s)\) for its smaller prime.

For large \(n\), let \(H=H_n\) be the unique positive solution of
\[
 n=\sum_{s\in\mathcal S}\frac{s}{e^{s/H}-1}.
\]
Write \(L=\log H\), \(U=\log L\), and put
\[
 b_H=\log(HU/L)=L-U+\log U,\qquad
 x_H(s)=s/H-b_H,\qquad
 u_H(s)=\max\left(0,\min\left(1,\frac{\log\log p_-(s)}{U}\right)\right).
\]
The scale \(H\) in these formulas is the exact saddle scale, not merely a first-order equivalent.

**Theorem.** The random locally finite point measure
\[
 \Xi_n=\sum_{s\in\mathcal S} C_s\,\delta_{(x_H(s),\,u_H(s))}
\]
converges in distribution, for the vague topology on \(\mathbb R\times[0,1]\), to the Poisson point process of intensity
\[
 e^{-x}\,dx\,du .
\]
Moreover the points do not escape to the right: uniformly in fixed \(R\ge0\),
\[
 \limsup_{n\to\infty}\Pr\{\Xi_n((R,\infty)\times[0,1])>0\}
   \ll e^{-R}.
\]
If \(M_n\) is the largest part, then \((M_n/H-b_H,u_H(M_n))\) converges jointly to a standard Gumbel variable and an independent uniform variable on \([0,1]\). Thus for \(x\in\mathbb R\), \(0\le y\le1\) its limiting joint distribution function is \(y\exp(-e^{-x})\).

We use the accurate semiprime partition asymptotic of [Das, Robles, Zaharescu and Zeindler, *Partitions into semiprimes*](https://arxiv.org/abs/2212.12489), Theorem 7.1 of version 2. The arithmetic marking, local window calculation, and deduction for extreme parts below are not consequences of a macroscopic counting asymptotic alone.

## 1. The exact saddle and a uniform ratio

Put
\[
 K(t)=\sum_{s\in\mathcal S}\log(1-e^{-ts})^{-1},\qquad
 m(t)=-K'(t),\qquad B(t)=K''(t).
\]
All these derivatives converge for \(t>0\). The map \(m(t)\) is continuous and strictly decreasing, with limits \(+\infty\) at \(0+\) and \(0\) at \(+\infty\). Thus for real \(v>0\) there is a unique smooth \(t_v\) with \(m(t_v)=v\). We use \(t_n=1/H\). For integer \(n\), Das–Robles–Zaharescu–Zeindler's Theorem 7.1, with \(\rho=e^{-t_n}\) and \(\lambda=\mu=1/2\) as in their (3.2), reads
\[
 P(n)=\frac{\exp(K(t_n)+nt_n)}{\sqrt{2\pi B(t_n)}}(1+O(n^{-1/6})).
                                                                    \tag{1}
\]
The weighted generating series in their notation counts an off-diagonal product twice before applying weight \(1/2\); the positive diagonal correction \(1/2\) makes the weight on a square also equal to one. Equation (1) is the true saddle formula, not the less precise explicit exponential approximation in that paper's introduction.

For clarity, the estimates for the real saddle derivatives also follow directly from Landau's counting asymptotic
\[
 \#(\mathcal S\cap[1,z])\sim z\frac{\log\log z}{\log z},
\]
as in [Crişan and Erban, *On the counting function of semiprimes*](https://arxiv.org/abs/2006.16491). In fact, as \(H\to\infty\),
\[
 m(1/H)\sim \zeta(2) H^2 U/L,\qquad
 B(1/H)\sim 2\zeta(2) H^3 U/L.                                   \tag{2}
\]
To see this, the normalized counting measures of \(s/H\), with mass \(1/(HU/L)\) per semiprime, converge on bounded intervals to Lebesgue measure. The test functions for the two quantities, after pulling out \(H\) and \(H^2\) respectively, are \(x/(e^x-1)\) and \(x^2 e^{-x}/(1-e^{-x})^2\). They are bounded near zero and decay exponentially at infinity. The normalized count below any fixed \(\epsilon>0\) tends to \(\epsilon\). Beyond any large fixed bound the count up to \(Hx\) is \(O(HxU/L)\), uniformly in \(x\ge1\), since \((\log\log z)/\log z\) is eventually decreasing. Summing over unit intervals justifies the tail passages. The integrals of the two test functions are \(\zeta(2)\) and \(2\zeta(2)\) by expanding the geometric kernels. In particular
\[
 H\sim\sqrt{n\log n/(2\zeta(2)\log\log n)} ,
\]
which describes the order of the scale but is not substituted in the centering.

For every fixed \(D>0\), uniformly over integers \(0\le h\le D H L\), one has
\[
 \frac{P(n-h)}{P(n)}
   =e^{-h/H}(1+o(1)).                                         \tag{3}
\]
Indeed \(HL=o(n)\), and (2), monotonicity, and comparison with fixed multiples of \(H\) show \(t_v/t_n\to1\) uniformly for \(v\in[n-DHL,n]\). It follows also that \(B(t_v)/B(t_n)\to1\) uniformly there. For \(\mathcal F(v)=K(t_v)+vt_v\) we have \(\mathcal F'(v)=t_v\) and \(\mathcal F''(v)=-1/B(t_v)\) by implicit differentiation. Consequently
\[
 \mathcal F(n-h)-\mathcal F(n)
   =-h/H+O_D(h^2/B(t_n))=-h/H+o(1),
\]
because \(H^2L^2/B(t_n)=O(L^3/(HU))=o(1)\). Applying (1) at both integer endpoints proves (3). Nothing here is a claim of uniformity for orders of moments increasing with \(n\).

A coarser ratio is useful beyond this range. Nonnegativity of the generating-series coefficients gives \(P(n-h)e^{-(n-h)t_n}\le e^{K(t_n)}\) if \(0\le h\le n\). Combining with (1), and setting \(P(j)=0\) for \(j<0\), gives
\[
 \frac{P(n-h)}{P(n)}\ll \sqrt{B(t_n)}e^{-h/H}
 \qquad(h\text{ a nonnegative integer}).                      \tag{4}
\]

## 2. Local windows and the smaller-prime mark

Fix a real \(\Delta>0\). Uniformly in \(z\in[\frac12 HL,3HL]\), one has
\[
 \#\{s\in\mathcal S:z<s\le z+\Delta H\}
       \sim \Delta H U/L .                                    \tag{5}
\]
For any fixed \(0<y<1\), uniformly in the same range,
\[
 \#\{s\in\mathcal S:z<s\le z+\Delta H,\ u_H(s)\le y\}
       \sim y\,\Delta H U/L .                                 \tag{6}
\]
At \(y=0\) the latter count is \(O_\Delta(H/L)=o(HU/L)\); at \(y=1\) it equals (5).

To prove (5), write \(s=pq\) with \(p\le q\). For each \(p\le\sqrt z\), the range \(z/p<q\le(z+\Delta H)/p\) already makes \(q\ge p\), and the prime number theorem gives, uniformly in such \(p,z\),
\[
 \pi((z+\Delta H)/p)-\pi(z/p)
   =\frac{\Delta H}{p\log(z/p)}(1+O_\Delta(L^{-2}))
        +O_\Delta\!\left(\frac{z}{pL^3}\right).
\]
Here \(\log (z/p)\asymp L\), and the two endpoints differ by a relative \(O_\Delta(1/L)\); one may use \(\pi(v)=\operatorname{Li}(v)+O(v/(\log v)^3)\). The extra pairs coming from \(p>\sqrt z\) lie in a triangle contained in a square of side \(O_\Delta(H/\sqrt z+1)\): then \(p\le\sqrt{z+\Delta H}\) and \(\sqrt z<q\le(z+\Delta H)/\sqrt z\). Its lattice point bound is \(O_\Delta(H/L)\), regardless of primes. Thus repetitions at \(p=q\) are allowed and never counted twice. The accumulated prime number theorem error is \(O_\Delta(HU/L^2)\). Moreover
\[
 \sum_{p\le\sqrt z}\frac{1}{p\log(z/p)}
  =\frac{1}{L}\sum_{p\le\sqrt z}\frac1p+
       O\!\left(\frac{U\sum_{p\le\sqrt z}1/p+
                           \sum_{p\le\sqrt z}(\log p)/p}{L^2}\right)
  =\frac{U+O(1)}{L}.
\]
We used \(\log z=L+U+O(1)\), the Mertens prime reciprocal sum, and \(\sum_{p\le\sqrt z}(\log p)/p=O(L)\). This proves (5).

For \(0<y<1\), the mark condition is exactly \(p\le\exp(L^y)\), and this threshold is \(o(\sqrt z)\) for the windows in question. In that range \(\log(z/p)=L(1+o(1))\) uniformly, and \(\sum_{p\le\exp(L^y)}1/p=yU+O(1)\), so the same sum gives (6). The only prime hitting the lower clipped endpoint is 2, which contributes \(O_\Delta(H/L)\). The upper clipped endpoint causes no extra atom in bounded transformed windows since \(p\le\sqrt{z+\Delta H}<H\); the contribution from the strip of marks in \((1-\epsilon,1]\) has limiting relative weight \(\epsilon\) by subtracting (6) from (5). Similarly there is no atom at any interior mark in the limiting measure. These statements are for fixed mark thresholds and do not require an estimate uniform as \(y\) moves with \(H\).

Equations (5)–(6), followed by step approximation of the factor \(e^{-x}\) on a bounded \(x\)-interval, imply
\[
 \sum_{\substack{s\in\mathcal S\\(x_H(s),u_H(s))\in I\times J}}e^{-s/H}
    \ \longrightarrow\
       \left(\int_I e^{-x}\,dx\right)|J|                     \tag{7}
\]
for every bounded location interval \(I\) and mark interval \(J\subseteq[0,1]\). The normalization is \(e^{-b_H}HU/L=1\). The add-or-remove effect of a fixed location endpoint is at most one integer \(s\), of vanishing weight; all limiting rectangle boundaries have zero intensity. The estimate (5) with \(\Delta=1\) also gives a single constant upper bound \(O(HU/L)\) throughout the displayed \(z\)-range.

## 3. Factorial moments for occurrence and control of multiplicities

For any finite set of distinct allowed sizes \(s_1,\ldots,s_r\),
\[
 \Pr\{C_{s_i}\ge1,\ 1\le i\le r\}
    =\frac{P(n-\sum_i s_i)}{P(n)}.                           \tag{8}
\]
The bijection subtracts **one** copy of each specified size and leaves every other copy or part unrestricted. Likewise \(\Pr\{C_s\ge2\}=P(n-2s)/P(n)\) by subtracting two copies. It is important that \(C_s\) itself is not a Bernoulli variable.

Let \(Z_j\) count distinct part sizes present in finitely many pairwise disjoint bounded rectangles \(I_j\times J_j\). Expanding any joint falling factorial moment of the \(Z_j\)'s gives a sum over ordered selections of distinct part sizes in each rectangle, with different rectangles already having disjoint sizes. The total number \(r\) selected is fixed, and their total is \(O_r(HL)\). By (3) and (8) the summand is \(1+o(1)\) times \(\prod_i e^{-s_i/H}\), uniformly. Replacing distinct selections by all selections changes the sum by \(o(1)\): the largest individual weight on the bounded windows is \(O(e^{-b_H})=o(1)\), and the total weights are bounded by (7), so each diagonal of a fixed order costs \(o(1)\). Hence the joint falling factorial moments converge to the products of the corresponding powers of the means in (7). The independent Poisson vector is moment-determinate (it has exponential moments), so the joint rectangle counts converge to that vector.

For every fixed \(a\in\mathbb R\), the probability that an extreme size \(s\) with \(x_H(s)\ge a\) and \(s\le 3HL\) appears at least twice is at most
\[
 \sum_{\substack{s\in\mathcal S\\H(b_H+a)\le s\le 3HL}}
       \frac{P(n-2s)}{P(n)}
 \ll \sum_{H(b_H+a)\le s\le 3HL,\ s\in\mathcal S} e^{-2s/H}
       =o(1).                                                \tag{9}
\]
Indeed (3) applies to \(2s\) here, and by summing the uniform interval bound (5) over intervals of length \(H\), the last sum is \(O(e^{-2(b_H+a)}HU/L)=o(1)\). Thus the limiting rectangle counts are unchanged if the genuine multiplicities are counted. This gives vague convergence of the process, for example by approximating a nonnegative continuous compactly supported test function by step functions on a fine grid of these rectangles and using their joint count convergence. The expected local counts for the distinct-size process stay bounded by (3) and (7); the multiplicity process coincides with it on any fixed compact set with probability tending to one by (9). This suffices for the approximation of Laplace functionals.

## 4. Right tail and the top point

For fixed \(R\ge0\) and \(H(b_H+R)\le s\le3HL\), the expected number of corresponding occupied sizes is at most a constant times
\[
 \sum_{H(b_H+R)\le s\le3HL,\ s\in\mathcal S}e^{-s/H}
   \ll e^{-(b_H+R)}HU/L=e^{-R},
\]
by (3) and the length-\(H\) interval bound from (5). The constants are independent of fixed \(R\), and an empty range gives zero. Beyond \(3HL\), apply (4) and even sum over all integers to obtain
\[
 \sum_{s>3HL,\ s\in\mathcal S}\Pr(C_s\ge1)
    \ll \sqrt{B(t_n)} H e^{-3L}=o(1)
\]
by (2). This proves right-tail tightness and also makes multiplicity beyond \(3HL\) immaterial for (9).

Taking a bounded interval \((x,R]\) first and then sending \(R\to\infty\) shows \(\Pr(M_n/H-b_H\le x)\to\exp(-e^{-x})\). The limiting process has a unique highest point almost surely. On each bounded truncation, the highest point and its mark are a continuous statistic at configurations with a unique highest point and no points on the truncation boundary (and with the maximum defined arbitrarily for an empty truncation). Right-tail tightness and the now-proved Gumbel limit control the discarded ends. Finally, an intensity \(e^{-x}\,dx\,du\) is a location process with independent uniform marks, so the top mark is uniform and independent of the top location. This proves the joint assertion.

## 5. Relation to prior work

[Fristedt, *The structure of random partitions of large integers*](https://doi.org/10.1090/S0002-9947-1993-1094553-1) proves Poisson limits for extreme parts of unrestricted uniform integer partitions. [Mutafchiev, *The size of the largest part of random weighted partitions of large integers*](https://arxiv.org/abs/1107.4754) obtains Gumbel laws under Meinardus hypotheses, whose stated simple-pole assumption does not directly cover the semiprime Dirichlet weight. Those works give the general probabilistic precedent, not the arithmetic mark or the normalization used here. The close analytic input is the accurate coefficient theorem for semiprime partitions of Das, Robles, Zaharescu and Zeindler cited above. [Granville's work on prime divisors of integers with a restricted number of prime factors](https://dms.umontreal.ca/~andrew/PDF/primedivisors.pdf), with its [corrigendum](https://dms.umontreal.ca/~andrew/PDF/primedivcorr.pdf), concerns the distribution inside a single sampled integer; the sampling here is by extreme positions in a random partition, with the short-window marked count checked separately. No matching marked extreme-part statement for semiprime partitions was found in the sources checked.
