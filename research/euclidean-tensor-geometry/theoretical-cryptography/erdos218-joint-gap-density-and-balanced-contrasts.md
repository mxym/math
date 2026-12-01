# Joint upper densities and balanced contrasts of consecutive prime gaps

Research note, 1 December 2026. Author checked. Let \(p_n\) be the \(n\)-th prime, \(d_n=p_{n+1}-p_n\), and fix an integer \(r\ge2\). Sample uniformly over indices with \(X<p_n\le X+H\), where
\[
 X^{0.525}\le H\le X.
\]
Let \(\mu_{X,H}\) be the law on \([0,\infty)^r\) of
\(G=(d_n,\ldots,d_{n+r-1})/\log X\). Then uniformly in this range:

1. Every subsequential weak limit of \(\mu_{X,H}\) as \(X\to\infty\) has density at most a constant \(C_r\) with respect to \(r\)-dimensional Lebesgue measure. In fact, for every fixed bounded open axis-parallel box \(B\) in \([0,\infty)^r\),
\[
 \limsup_{X\to\infty}\ \sup_{X^{0.525}\le H\le X}\ \mu_{X,H}(B)
       \le C_r\,\operatorname{vol}(B).
 \tag{1}
\]
2. Fix real \(c_0,\ldots,c_{r-1}\), not all zero, with sum zero. Let \(\Phi:(0,\infty)\to\mathbb R\) be continuous and strictly monotone, and suppose
\[
 |\Phi(t)|\ll 1+t^\gamma+t^{-\gamma}\qquad(0<t<\infty)
 \tag{2}
\]
for some fixed \(\gamma<1\), \(\gamma\ge0\). There are constants \(\eta,\rho>0\) depending on this data such that for every sufficiently large \(X\) and every \(H\) in the stated range, each of the two events
\[
 \sum_{j=0}^{r-1} c_j\Phi(d_{n+j}/\log X)\ge\eta,\qquad
 \sum_{j=0}^{r-1} c_j\Phi(d_{n+j}/\log X)\le-\eta
 \tag{3}
\]
holds for at least a \(\rho\)-fraction of the primes in the window.

For \(\Phi(t)=\log t\) and \(c=(-1,1)\), this implies a positive lower proportion of cases of each of \(d_{n+1}/d_n\ge e^\eta\) and \(d_{n+1}/d_n\le e^{-\eta}\), in every such window and among all prime indices. More generally it also treats log convexity and log concavity of three successive gaps by \(c=(1,-2,1)\), and fractional powers \(0<\gamma<1\) by taking \(\Phi(t)=t^\gamma\). It does not establish the \(1/2\) densities asked in [Erdős Problem 218](https://www.erdosproblems.com/218), the existence of a unique joint limit, or arbitrary linear combinations of the untransformed gaps.

The adjacent-ratio conclusion for initial segments of all prime indices is already [Erdős (1948), Theorem 1, p. 885](https://www.renyi.hu/~p_erdos/1948-07.pdf#page=1): the upper and lower ratios separated from 1 each occur on a positive lower proportion. Erdős also uses a Brun three-prime estimate in his near-equality argument (Lemma 1). The distinction in (1)–(3) is uniform localization to every stated window, control of the full fixed-dimensional joint law, and balanced nonlinear contrasts in arbitrary fixed dimension. [Pintz (2014)](https://arxiv.org/abs/1406.2658) proves infinitely many arbitrarily small and arbitrarily large adjacent ratios; [Pintz (2015)](https://arxiv.org/abs/1504.06860) treats infinitude of both signs for fixed mixed-sign coefficients of the untransformed gaps. [Banks (2023), Conjecture 1](https://math.colgate.edu/~integers/x50/x50.pdf) concerns the conjectural full adjacent-gap ratio law. The affine singular-series averaging device has a general precedent in [Lichtman–Teräväinen, Lemmas 2.4–2.5 and Corollary 2.6](https://doi.org/10.1017/fms.2022.54); [Chojecki (2026), Lemmas 2–4](https://www.ulam.ai/research/erdos852.pdf) uses it for runs of distinct gaps. The local translated-interval estimate below is given directly to make the box-volume dependence explicit. The input from short-interval prime counts is [Baker–Harman–Pintz (2001), p. 562, final inequality](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=31), which explicitly gives at least \(0.09 X^{0.525}/\log X\) primes in the forward interval of that length for all large \(X\). Only its lower count, not an asymptotic at that length, is used.

## 1. Uniform prime-tuple upper bound

For fixed \(s\ge1\), distinct shifts \(0=b_0<b_1<\cdots<b_{s-1}\le B\log X\) for any fixed \(B\), \(\Delta=\prod_{i<j}(b_j-b_i)\) (empty product \(1\)), and an interval \(J\subseteq[X,3X]\) of length \(\asymp H\), the upper-bound sieve gives
\[
 \#\{m\in J:\ m+b_i\text{ all prime}\}
  \ll_s \frac{H}{(\log X)^s}F_s(\Delta),\qquad
 F_s(v)=\prod_{\ell\mid v}(1+C_s'/\ell),
 \tag{4}
\]
where \(C_s'\) is large enough and the constants are independent of the shifts. Here is a direct justification. Sift by primes \(2s<\ell\le z=X^{1/100}\), excluding \(\rho(\ell)\) residue classes of the product, with \(1\le\rho(\ell)\le s\). At squarefree \(d\) made of these primes the count of zeros is \(|J|\rho(d)/d+O(\rho(d))\), and \(\rho\) is multiplicative there. Put \(g(d)=\rho(d)/d\), \(W(d)=\prod_{\ell\mid d}(1/g(\ell)-1)\), and \(Z=\sum_{d\le z}W(d)^{-1}\) over the same support. Take weights \(\lambda_d\) supported on those \(d\le z\) and satisfying
\(\sum_{d:\,l\mid d}g(d)\lambda_d=\mu(l)/(W(l)Z)\) for each allowed \(l\). Finite Möbius inversion gives \(\lambda_1=1\), \(|\lambda_d|\le 1/(g(d)W(d))\le d\). Squaring the weight sum over the supported divisors of \(\prod_i (m+b_i)\) bounds the sifted count; its main quadratic value is \(1/Z\) using
\(g([d,e])=g(d)g(e)\sum_{l\mid(d,e)}W(l)\). Its total rounding error is \(O(z^6)\) because \(\rho([d,e])\le de\).

To see \(1/Z\ll_s \prod_{2s<\ell\le z}(1-g(\ell))\), include every sifting prime up to \(z^a\) independently with probability \(g(\ell)\). For fixed sufficiently small \(a=a(s)>0\), the expected log of the product of included primes is at most \(\tfrac12\log z\), by \(\sum_{\ell\le z^a}(\log\ell)/\ell=O(a\log z)\). Thus at least half the weight is on \(d\le z\); compare the products at \(z^a\) and \(z\) by Mertens and \(g(\ell)\le s/\ell\). Finally \(\rho(\ell)=s\) for \(\ell\nmid\Delta\). Dividing each factor by \((1-1/\ell)^s\) costs only \(1+O_s(\ell^{-2})\) there and at most \(1+C_s'/\ell\) at exceptional primes. This proves (4), since \(O(z^6)\) is absorbed by \(H/(\log X)^s\) uniformly and the desired prime values exceed \(z\).

## 2. Uniform moment bounds on gap boxes

For each fixed \(j>0\), there is \(A_{s,j}\) with \(F_s(v)^j\le\prod_{\ell\mid v}(1+A_{s,j}/\ell)\). By expanding in squarefree divisors, for any positive-integer interval \(I\) of length \(D\) lying in \([1,T]\),
\[
 \sum_{v\in I} F_s(v)^j
 \ll_{s,j} D+(\log(2T))^{A_{s,j}}.
 \tag{5}
\]
Indeed, the \(D/d\) part of the divisor count is bounded by \(D\prod_\ell(1+A_{s,j}/\ell^2)\); the rounding part is bounded by \(\prod_{\ell\le T}(1+A_{s,j}/\ell)\).

Fix a bounded box \(B=\prod[U_i,V_i]\) with all \(V_i>U_i\ge0\), allowing open or half-open endpoints. The possible integer gaps \(a_i\ge1\) with \(a_i/\log X\in[U_i,V_i]\) range independently in intervals \(I_i\) of length \((V_i-U_i)\log X+O(1)\). A tuple of \(r\) such gaps gives shifts \(0,a_1,a_1+a_2,\ldots,\sum_i a_i\). The factor \(F_s(\Delta)\) with \(s=r+1\) is at most the product of \(F_s\) evaluated at the \(r(r+1)/2\) nonempty consecutive sums of the \(a_i\). Apply Hölder with the number of those sums as exponent. For each one, fix all variables except a coordinate it involves. Its argument then varies through a translated integer interval of length \(|I_i|\), with \(T=O_B(\log X)\). By (5) its required moment sum is
\[
 O_r\bigl(|I_i|+O_B((\log\log X)^{A_r})\bigr)=O_r(|I_i|)
\]
for large enough \(X\) depending on the fixed box. Summing over other coordinates and applying Hölder bounds the total majorant by \(O_r(\prod_i|I_i|)\), with no dependence of the final constant on the box.

Count such consecutive-prime blocks by ordinary prime tuples and use (4). The numerator of the empirical mass is \(O_r(H(\log X)^{-(r+1)}\prod_i|I_i|)\). The denominator is \(\gg H/\log X\) uniformly by the cited Baker–Harman–Pintz lower bound: use the first forward block of length \(X^{0.525}\) if \(H\le4X^{0.525}\); for larger \(H\), greedily pack such forward blocks with lengths \(t^{0.525}\) at their successive starts \(t\), discarding at most \((2X)^{0.525}\) at the end. This proves (1) with uniform \(C_r\). Open-box Portmanteau and coverings of open sets by countably many boxes give domination of every weak limit by \(C_r\) times Lebesgue measure, including no mass on coordinate planes (use boxes touching zero, or the marginal estimate below).

## 3. Tightness, balance, and the two signs

Uniformly for each coordinate \(G_j=d_{n+j}/\log X\) and real \(t\ge1\), one has
\[
 \mathbb P(G_j>t)\ll_r t^{-1},\qquad
 \mathbb P(G_j<t^{-1})\ll_r t^{-1}.
 \tag{6}
\]
For the first, the sum of the shifted gaps over the starting indices telescopes and is \(O_r(H)\). At the window end the next \(r\) primes are at distance \(O_r(X^{0.525})\), by repeatedly using forward intervals from the same quantitative prime bound. Thus the denominator \(\gg H/\log X\) gives the claim. For the second, shift the index by \(j\), so the candidate starting prime is in an interval of length \(O_r(H)\). Apply (4) for \(s=2\) and sum over integer shifts \(1\le a<(\log X)/t\). Here \(\sum_{a\le M} F_2(a)\ll M\) for every real \(M\ge1\) directly from the nonnegative divisor expansion, using \(\lfloor M/d\rfloor\le M/d\) without rounding. There are no shifts if \(M<1\). This proves (6).

The upper-tail bound in (6) gives tightness of the laws. The two tails together imply uniformly bounded \(\gamma'\)-moments of \(G_j\) and \(G_j^{-1}\) for each \(\gamma'<1\). Taking a fixed \(\gamma'\) strictly between \(\gamma\) and \(1\), assumption (2) gives uniform integrability of each \(\Phi(G_j)\), as well as of \(S=\sum_j c_j\Phi(G_j)\). Under any weak subsequential limit, \(\Phi\) and \(S\) are continuous off the coordinate planes, which have zero limit mass. Expectations of \(S\) therefore converge along that subsequence by truncation.

The empirical expectation of \(S\) tends to zero uniformly. To see this, shift the sum of \(\Phi(d_n/\log X)\) by \(j\) indices. The difference from the original sum is at most \(2j\) boundary terms. Every boundary gap is between \(1\) and \(O_r(X^{0.525})\): for the last this follows as above, and for any near the start one can use the same forward prime bound locally. By (2) the total boundary contribution is \(O_{r,c,\Phi}(1+X^{0.525\gamma}+(\log X)^\gamma)\). After dividing by the prime count \(\gg H/\log X\), this is \(o(1)\) since \(\gamma<1\) and \(H\ge X^{0.525}\). The main sums cancel because \(\sum c_j=0\). Hence every subsequential weak limit has \(\mathbb E S=0\).

For any such limit, the level set \(S=0\) has Lebesgue measure zero. Fix all coordinates except one with \(c_j\ne0\); strict monotonicity gives at most one solution in that coordinate, and Fubini applies. By (1) the limit has no probability on this set, and its zero expectation therefore forces strictly positive probability for each sign. This conclusion is uniform in the quantitative sense (3). If no common \(\eta,\rho\) existed for, say, the positive sign, there would be windows with \(X\to\infty\) and \(\mathbb P(S\ge 1/m)<1/m\), \(m\to\infty\). Tightness gives a further weak limit. For every fixed \(\varepsilon>0\), Portmanteau on the open set \(\{G_j>0\ \forall j,\ S>\varepsilon\}\) forces it to have zero mass under the limit. Thus \(S\le0\) almost surely, contrary to the preceding paragraph. The same argument for the negative sign, then the smaller of the two constants, proves (3).

For the ratio example, \(\log\log X\) cancels. Take the window \((X/2,X]\) for the positive lower proportion among all prime indices, using the ordinary prime number theorem (or compare the total counts by it). There is no claim of symmetry between signs; stationarity or a vanishing signed mean by itself does not imply equal sign frequencies.

## Finite checks

As an indexing cross-check separate from the proof, all 28,767 contiguous blocks of \(r=2,3,4\) gaps from the 9,592 primes at most \(10^5\) were checked: the list of positive pairwise prime differences agrees, in pair order, with the corresponding consecutive partial sums. The balance identity for logarithms was checked as an exact integer product identity on each of the four block lengths \(1,2,43,88\), for starts \(7+73k\) with \(0\le k\) and start \(<9,491\) in zero-based gap indexing, and shifts \(0\le j<r\): the shifted product times the first \(j\) unshifted terms equals the unshifted product times the first \(j\) newly included terms. These checks address the bookkeeping, not the limiting estimates.
