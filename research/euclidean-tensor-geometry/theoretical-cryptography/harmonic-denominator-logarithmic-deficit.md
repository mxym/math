# A mean bound for the logarithmic shortfall of harmonic denominators

This is a bound on the size of a deficit, not on how frequently that deficit vanishes.

## Statement

Write \(H_n=\sum_{j=1}^n 1/j=A_n/d_n\) in lowest terms with positive numerator and denominator, \(L_n=\operatorname{lcm}(1,\dots,n)\), and \(q_n=L_n/d_n\). Then, unconditionally as \(X\to\infty\),
\[
 \frac1X\sum_{X\le n\le2X}\log q_n
 \ll X^{2/5}(\log X)^{1/10}.
\]
Separately there is the elementary pointwise bound \(\log q_n\ll n^{2/3}\). The average estimate does not assert \(\log q_n \ll n^{2/5}(\log n)^{1/10}\) pointwise, nor an asymptotic for the mean, nor density or infinitude of the equality \(q_n=1\).

## Local criterion and numerator budget

For a prime \(p\le n\), let \(a\) be the unique positive integer with \(p^a\le n<p^{a+1}\) and \(m=\lfloor n/p^a\rfloor\), so \(1\le m<p\). In \(\mathbb{Z}_{(p)}\), multiplying \(H_n\) by \(p^a\) and reducing mod \(p\) leaves only the terms with indices divisible by \(p^a\); the result is \(H_m\bmod p\). In particular \(p\mid q_n\) exactly when \(p\mid A_m\). This is Shiu's leading-digit criterion. Then
\[
 0\le v_p(q_n)\log p\le a\log p\cdot 1_{\{p\mid A_m\}};
\]
at \(a=1\) this is an equality for every \(n,p\). At \(a\ge2\) no further valuation information is assumed.

The known Chebyshev estimates \(\log L_m=\psi(m)=O(m)\), \(\theta(y)=O(y)\), \(\pi(y)=O(y/\log(2y))\) suffice throughout. From \(A_m\le L_m H_m\), one has \(\log A_m=O(m)\), including \(A_1=1\). In particular \(\sum_{p\mid A_m}\log p\ll m\), with each prime counted once.

## Pointwise estimate (separate from the mean)

The sum of the contributions of primes \(p\le n^{2/3}\) is bounded by \(\pi(n^{2/3})\log n=O(n^{2/3})\), since \(a\log p\le\log n\). For \(p>n^{2/3}\) one has \(a=1\) and \(m\le n^{1/3}\), so these contribute at most \(\sum_{m\le n^{1/3}}\log A_m=O(n^{2/3})\).

## Valuations \(a\ge2\) and small leading digits in the mean

For any fixed \((p,a,m)\), possible indices lie in \([mp^a,(m+1)p^a)\); requiring \(X\le n\le2X\) and the correct top exponent only reduces the number of such indices. There are at most \(p^a\) integers, irrespective of whether \(X\) is real. If the bin contributes at all, then \(p^a\le2X/m\). The part of the normalized mean from primes \(p\le(2X)^{1/3}\), even summed over all \(a\), is pointwise at most \(\pi((2X)^{1/3})\log(2X)=O(X^{1/3})\). If \(p>(2X)^{1/3}\) and \(a\ge2\), then \(a=2\) and \(m\le(2X)^{1/3}\). Bounding each bin by \(p^2/X\le2/m\) gives total
\[
 \ll\sum_{m\le(2X)^{1/3}}\frac{\log A_m}{m}\ll X^{1/3}.
\]
Likewise the part of the \(a=1\) mean with \(m\le K\) is \(O(K)\), by grouping bins by \(m\) and using the weight \(p/X\le2/m\). These bounds may harmlessly count a given prime at different \(m\), since the bins for a fixed \(p,a\) do not intersect. No local cost for an individual \(n,p\) is omitted: the top power and its leading digit are unique.

## Resultant accounting for clustered zeros

Set
\[
 G_\ell(T)=\prod_{j=1}^{\ell}(T+j), \qquad F_\ell(T)=G'_\ell(T) .
\]
For positive gap lengths \(u,v\), consider \(F_u(T)\) and \(F_v(T+u)\). If \(u,v\ge2\), their roots are all simple and real, strictly in \((-u,-1)\) and \((-u-v,-u-1)\), respectively. In fact Rolle's theorem puts one root in each interval between adjacent roots of \(G_u(T)\) and \(G_v(T+u)\); the number of intervals is the degree of the corresponding derivative. Thus their root sets are disjoint, including their endpoints. If one of \(u,v\) is \(1\), its derivative is the constant \(1\); the resultant is \(1\) by convention and the polynomials have no common root over any field. This also directly rules out a gap of \(1\) between two zeros of the harmonic sequence before the first \(p\)-pole.

Consequently \(R_{u,v}=\left|\operatorname{Res}(F_u(T),F_v(T+u))\right|\) is a positive integer. For \(1\le u,v\le D\), the product formula and the leading coefficients \(u,v\) imply
\[
 \log R_{u,v}
 \le (v-1)\log u+(u-1)\log v+(u-1)(v-1)\log(u+v)
 \ll uv\log(2D).
\]
The root differences in the product have absolute value at most \(u+v\); the bound also covers the constant case. Summing over \(u,v\le D\) gives \(O(D^4\log(2D))\).

For \(p>D\), let \(c_{p,u,v}\) be the number of distinct common roots in \(\mathbb F_p\) of the two polynomials. Then \(c_{p,u,v}\le v_p(R_{u,v})\), not just \(1_{\{c_{p,u,v}>0\}}\le v_p(R_{u,v})\). To see this for \(u,v\ge2\), the degrees \(d=u-1,e=v-1\) are unchanged mod \(p\). The Sylvester map sends pairs of polynomials of degrees \(<e,<d\) to \(UF_u+VF_v(T+u)\) of degree \(<d+e\); its determinant is the signed resultant. Each distinct common root imposes a vanishing condition on its image modulo \(p\); the \(c_{p,u,v}\) conditions are independent by Lagrange interpolation on polynomials of degree \(\le c_{p,u,v}-1<d+e\). So the image has codimension at least \(c_{p,u,v}\). Row operations over \(\mathbb F_p\) may put at least that many zero rows in the matrix. Lift the invertible row transformation to an integer matrix with determinant not divisible by \(p\); the resulting rows are each divisible by \(p\), proving the valuation statement. If one derivative is \(1\), both sides are zero. Summing valuations,
\[
 \sum_{p>D}(\log p)c_{p,u,v}\le\log R_{u,v}.
\]

For \(m,m+u,m+u+v\) all in \([1,p-1]\), if these are zero positions of \(H_\bullet\bmod p\), subtracting the first pair of sums gives \(F_u(m)/G_u(m)=0\), and subtracting the second pair gives \(F_v(m+u)/G_v(m+u)=0\). The denominators are units because all their integer factors are in \([1,p-1]\). Thus \(m\bmod p\) is a simultaneous root.

Write \(Z_p(Y)\) for the count of zero positions in \([1,Y]\) for integer \(Y<p\). Divide into consecutive blocks of at most \(D\) positions. If a block contains \(z\) zeros, every zero after its first two is the last point of exactly one consecutive triple from its ordered zeros. Each triple has \(1\le u,v\le D\). For fixed \(p,u,v\), two distinct charged triples have distinct starting positions (since the start and the gaps determine the triple), hence distinct residues because all starts lie in \([1,p-1]\). This yields the bound
\[
 Z_p(Y)\le 2\lceil Y/D\rceil+\sum_{1\le u,v\le D}c_{p,u,v}.
\]
Including common roots which do not actually come from zero triples only increases the right hand side. A prime is counted once per pair in the resultant budget, with its full root count charged there; pairs are separately budgeted. This is the step not provided by fixed-prime bounds for the number of zeros.

## Large leading digits at \(a=1\)

For the remaining terms \(a=1,\ m>K\) in the average, \(p^2>n\ge X\), and \(p\le2X/K\). Use \(Y_p=\min(p-1,\lfloor2X/p\rfloor)\); counting all \(Z_p(Y_p)\) rather than only large digits is an upper bound. Every bin contributes at most \(p\) indices. Assume \(1\le D\le K\) and \(D<\sqrt X\), as in the choice below, so all involved primes exceed \(D\). Then the normalized large-digit contribution is at most
\[
 \sum_{\sqrt X<p\le2X/K}\frac{p\log p}{X}
 \left(2\lceil Y_p/D\rceil+\sum_{1\le u,v\le D}c_{p,u,v}\right)
 \ll \frac{X}{KD}+\frac{D^4\log(2D)}{K}.
\]
For the first bound, \(p\lceil Y_p/D\rceil/X\le 2/D+p/X\ll1/D\) and Chebyshev controls the sum of \(\log p\). For the second, \(p/X\le2/K\), then use the valuation budget and the sum over the gap pairs. This interchange is an upper bound on an additive sum over \((n,p)\), not a probabilistic independence argument or an identification of roots across different primes. The finite block charges and the per-bin length bounds enter at different stages and do not multiply the number of actual charged zeros beyond the displayed factor \(p\).

Taking \(D=\lfloor(X/\log X)^{1/5}\rfloor\) and \(K=\lceil X^{2/5}(\log X)^{1/10}\rceil\) for sufficiently large \(X\), the normalized mean is \(O(X^{1/3}+K+(X/D+D^4\log(2D))/K)\), which is the claimed bound. Constants here are absolute, and replacing a normalized dyadic sum by \(X^{-1}\sum_{n\le X}\) also follows via summing dyadic blocks; the displayed theorem is stated on one block.

## Precedents and explicit scope

- [Peter Shiu, *The denominators of harmonic numbers*, arXiv:1607.02863v2](https://arxiv.org/abs/1607.02863), Theorems 2–3: leading-digit criterion and the logarithmic density of the support of a fixed prime. Not a mean of the logarithm of the full deficit.
- [Bing-Ling Wu and Yong-Gao Chen, *On certain properties of harmonic numbers*](https://doi.org/10.1016/j.jnt.2016.11.027), §1, and [Wu–Chen, *On the denominators of harmonic numbers*](https://doi.org/10.1016/j.crma.2018.01.005): fixed-prime counting results for harmonic zeros and local denominators.
- [Bing-Ling Wu and Xiao-Hui Yan, *On the denominators of harmonic numbers IV*](https://doi.org/10.5802/crmath.282), conditional upper asymptotic density one for \(q_n>1\) under a linear-independence hypothesis; that question is different from the logarithmic mean.
- [Wouter van Doorn, *On the non-monotonicity of the denominator of generalized harmonic sums*](https://arxiv.org/abs/2411.03073), denominator decreases, including short block methods; not the logarithmic mean here. [Leonardo Carofiglio, Giacomo Cherubini, and Alessandro Gambini, *On Eswarathasan–Levine and Boyd's conjectures for harmonic numbers*](https://arxiv.org/abs/2503.15714), survey and experiments for the harmonic zero sets before and after the first pole.

The argument uses no assumption about primes behaving independently and makes no assertion about the frequency of \(q_n=1\) (Erdős #291). The limit applies to the ordinary harmonic series, not to arbitrary reciprocal powers or varying coefficients.

## Finite checks

Exact rational arithmetic for \(n\le450\) checked the local criterion and \(q_n=L_n/d_n\) in 21,505 \((n,p)\) cases, with 421 prime cancellations and 63 losses of exponent at least two. For example \(q_{21}=45\) and the cutoff exponent \(a=2\) for \(p=3\) is entirely lost. All 400 resultants for gaps \(1\le u,v\le20\) were computed as nonzero integers. For primes in (20,1000), 64,000 prime-gap-pair cases were checked by comparing congruences between three partial sums with no requirement that the common value be zero; allowed starts were positive and the three positions were less than p. Among these there were 436 cases with one common residue, seven cases with two distinct common residues (for example \(p=31,u=v=8\) with distinct starting positions \(3,11\) and \(v_{31}(R_{8,8})=2\)), and none with more. In every case p to the number of distinct actual common residues divided the exact resultant. Specializing to common value zero gave ten real positive-start triples. A further 9,240 finite (prime, prefix, block length) cases independently checked block charging, including D = 1 and small partial final blocks.
