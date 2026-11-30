# Digit-sum statistics of primes and their balanced multiples

This note records a statistical corollary of existing exponential-sum and prime-counting results. Its two features are a multiplier of the same order as the primes and one exceptional set valid for every prime subinterval.

Let \(s_b(n)\) be the sum of the base-\(b\) digits of \(n\), and set \(\pi(I)=\#(\mathbb P\cap I)\). Fix integers \(b,r\ge 2\) with \(\gcd(r,b-1)=1\). Interval endpoints may be included or excluded as specified by \(I\).

**Proposition.** There is a constant \(\delta=\delta_{b,r}>0\) such that, for every real \(H\ge 2\), there is a set \(E_H\subset[H,2H]\cap\mathbb Z\) of cardinality \(O_{b,r}(H^{1-2\delta})\) with the following property. For every \(m\in([H,2H]\cap\mathbb Z)\setminus E_H\), every interval \(I\subset[H,2H]\) and every \(a,c\in\mathbb Z/r\mathbb Z\), one has
\[
 \#\{p\in I\cap\mathbb P:s_b(p)\equiv a,\ s_b(mp)\equiv c\pmod r\}
 =\frac{\pi(I)}{r^2}+O_{b,r}(H^{1-2\delta}).
 \tag{1}
\]
In particular, if \(|I|\ge H^{1-\delta}\), the empirical proportion for each pair of residues is \(1/r^2+O_{b,r}(H^{-\delta}\log H)\) as \(H\to\infty\), uniformly in \(m,I,a,c\) subject to these conditions. The exceptional multipliers also comprise \(o(1)\) of the primes in \([H,2H]\).

## Proof

Write \(e(t)=\exp(2\pi i t)\) and \(J=[H,2H]\cap\mathbb Z\). For \(1\le j<r\), define \(F_j(n)=e(js_b(n)/r)\). Since \((b-1)j/r\notin\mathbb Z\), Proposition 1, equation (13), of Mauduit–Rivat [MR] gives the following rectangle estimate for some \(\eta_0=\eta_0(b,r)>0\):
\[
 \sum_{m\in J}\Big|\sum_{n\in J}u_n F_j(mn)\Big|\ll_{b,r} H^{2-\eta_0}
 \quad (|u_n|\le 1).
 \tag{2}
\]
Indeed, partition both copies of \(J\) into their intersections with blocks \((b^{\mu-1},b^\mu]\) and \((b^{\nu-1},b^\nu]\), respectively. Only \(O_b(1)\) blocks meet each interval. For each pair, \(\mu,\nu=\log_b H+O_b(1)\), so \(\mu/(\mu+\nu)=1/2+O_b(1/\log H)\); the allowed exponent interval in [MR, Proposition 1] contains \(1/2\) in its interior. Extend the inner weights by zero outside \(J\) and enlarge the outer sum after taking the absolute value. Choose the \(\varepsilon\) in equation (13) smaller than its saving for each \(j\), and take the minimum positive saving over the finitely many \(j\). The triangle inequality then yields (2), with a uniform constant. Bounded \(H\) can be absorbed into that constant.

Complete the inner sum using the elementary Fourier argument of [MR, Lemma 2 and proof of Lemma 3]. In the present application the bound will be independent of the ends of \(I\). If \(A=I\cap\mathbb Z\), the finite kernel \(K_A(t)=\sum_{k\in A}e(-kt)\) satisfies
\[
 |K_A(t)|\le B_H(t):=\min\big(2H,|\sin\pi t|^{-1}\big)
 \quad(-1/2\le t\le 1/2),
\]
with \(B_H(0)=2H\). This follows from the geometric series since \(A\) is empty or an interval of consecutive integers. Orthogonality on the circle yields
\[
 \Big|\sum_{n\in I\cap J}u_nF_j(mn)\Big|
 \le
 \int_{-1/2}^{1/2}B_H(t)\Big|\sum_{n\in J}u_ne(tn)F_j(mn)\Big|\,dt.
\]
The right side does not depend on \(I\). Since \(\int B_H(t)\,dt=O(\log H)\) and (2) applies to the twisted weights for every \(t\), first taking the maximum over \(I\) and then summing over \(m\) gives
\[
 \sum_{m\in J}\max_{I\subset[H,2H]\ \mathrm{interval}}
 \Big|\sum_{n\in I\cap J}u_nF_j(mn)\Big|
 \ll_{b,r}H^{2-\eta}
 \tag{3}
\]
with, for example, \(\eta=\eta_0/2>0\).

By [MR, Theorem 3, equation (4)], the number of primes up to a real endpoint \(x\) in digit-sum class \(a\bmod r\) is \(\pi(x)/r+O_{b,r}(x^{1-\sigma})\) for some \(\sigma=\sigma_{b,r}>0\). Therefore the difference of the endpoint counts gives the uniform bound
\[
 \#\{p\in I\cap\mathbb P:s_b(p)\equiv a\pmod r\}
 =\pi(I)/r+O_{b,r}(H^{1-\sigma})
 \tag{4}
\]
for all \(I\subset[H,2H]\); changes of endpoint conventions contribute at most two. We may decrease \(\sigma\) to be less than \(1\).

Choose \(0<\delta<\min(\eta/4,\sigma/3,(1-21/40)/3)\). For each \(a\), take the fixed weights \(u_n=1_{\mathbb P}(n)1_{s_b(n)\equiv a\bmod r}\) in (3) for all \(1\le j<r\). Let \(E_H\) be the union, over \(a,j\), of those \(m\in J\) for which the maximum in (3) exceeds \(H^{1-2\delta}\). Then \(|E_H|\ll_{b,r}H^{1-\eta+2\delta}\ll_{b,r}H^{1-2\delta}\). For \(m\notin E_H\), finite Fourier inversion of \(1_{s_b(mp)\equiv c\bmod r}\) now gives the count in (1) as \(1/r\) times the count in (4), plus \(O_{b,r}(H^{1-2\delta})\). Since \(\sigma>2\delta\), this establishes (1).

To normalize (1), the quantitative end of the Baker–Harman–Pintz proof [BHP, p. 561] gives \(\pi(x+x^{21/40})-\pi(x)\gg x^{21/40}/\log x\) for every sufficiently large \(x\). If \(|I|\ge H^{1-\delta}\), fit disjoint blocks of length \(\lceil(3H)^{21/40}\rceil\) into its interior. There are \(\gg |I|/H^{21/40}\) such blocks, and each, by the cited estimate at its left endpoint \(x\in[H,2H]\), contains \(\gg H^{21/40}/\log H\) primes. Thus \(\pi(I)\gg |I|/\log H\); dividing the error in (1) by this lower bound yields the stated relative error. The same lower bound on the full interval shows that \(|E_H\cap\mathbb P|/\pi([H,2H])\ll_{b,r}H^{-2\delta}\log H=o(1)\).

## Scope and relation to prior work

The base and residue modulus are fixed. This is an almost-all assertion at each scale, not a claim for every multiplier. For example, when a power of \(b\) lies in the multiplier interval it preserves the digit sum exactly. The size condition on \(I\) is only for the normalized statement; (1) supplies an absolute error even for smaller intervals.

The analytic inputs and the completion method are due to [MR] and [BHP]; the note only puts them together to make the simultaneous-interval quantifier and the prime marginal explicit. Fouvry–Mauduit's almost-prime lower bound [FM] concerns the digit sum of the almost-prime itself. Dartyge–Tenenbaum [DT] study joint digital phases of multiples, with uniform unweighted estimates and applications to almost primes; their multiplicative-weight estimate in Theorem 2.12 considers polylogarithmic multipliers. Drmota–Mauduit–Rivat [DMR] study joint digital properties of primes in two coprime bases, rather than a single base evaluated on a prime and its balanced multiple. We did not find the precise formulation (1) in these comparisons and make no priority claim.

- [MR] C. Mauduit and J. Rivat, [Sur un problème de Gelfond : la somme des chiffres des nombres premiers](https://doi.org/10.4007/annals.2010.171.1591), *Ann. of Math.* **171** (2010), 1591–1646, especially Theorem 3, Lemma 2 and Proposition 1.
- [BHP] R. C. Baker, G. Harman and J. Pintz, [The difference between consecutive primes, II](https://doi.org/10.1112/plms/83.3.532), *Proc. Lond. Math. Soc.* **83** (2001), 532–562, especially p. 561.
- [FM] E. Fouvry and C. Mauduit, [Sommes des chiffres et nombres presque premiers](https://doi.org/10.1007/BF01444238), *Math. Ann.* **305** (1996), 571–599.
- [DT] C. Dartyge and G. Tenenbaum, [Sommes des chiffres de multiples d'entiers](https://doi.org/10.5802/aif.2166), *Ann. Inst. Fourier* **55** (2005), 2423–2474.
- [DMR] M. Drmota, C. Mauduit and J. Rivat, [Prime numbers in two bases](https://doi.org/10.1215/00127094-2019-0083), *Duke Math. J.* **169** (2020), 1809–1876.
