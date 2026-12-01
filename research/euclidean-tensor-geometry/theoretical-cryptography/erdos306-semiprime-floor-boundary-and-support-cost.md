# Boundary and support-cost estimates for semiprime unit fractions

**Research note, 1 December 2026. Author-checked; not externally peer-reviewed.**

This supplements the [finite-prefix gap-free-floor theorem](https://github.com/mxym/math/blob/a67b7d6d91ce229477dc6f7241f76ac32aae3837/research/euclidean-tensor-geometry/theoretical-cryptography/erdos306-semiprime-gap-free-floor.md). Unit fractions here have distinct denominators of the form \(pq\) with \(p\ne q\) prime. Let \(\gamma_N\) be the floor in that theorem: every multiple of \(1/P_N\) in \([\gamma_N,B_N-\gamma_N]\), up to the choice of infimum, is representable with primes at most \(p_N\). Here \(P_N=\prod_{p\le p_N}p\) and \(B_N=\sum_{q<p\le p_N}1/(pq)\). Write \(B_1^{\mathrm{pr}}\) for the constant in Mertens' prime reciprocal formula, not for the first value of the sequence \(B_N\).

We give a necessary scale at the bottom edge and a small logarithmic improvement of the known upper bound. There is still a large gap between them:
\[
 \frac{\log\log p_N+B_1^{\mathrm{pr}}+o(1)}{p_N}
 \ \le \gamma_N \ \ll\
 \left(\frac{\log\log p_N}{p_N}\right)^{1/4}.
 \tag{1}
\]
We then show that vanishing of the floor determines a second-order term in the double logarithm of three support-cost measures for representations of a large integer.

## 1. Complete-denominator obstruction

Take \(Y=p_N\), and suppose \(t=a/P_N>0\), with \(\gcd(a,P_N)=1\), has an allowed representation. Think of its denominators as edges of a simple graph on primes at most \(Y\). Every prime \(p\le Y\) must occur in some chosen edge: otherwise all summands, and hence their sum, have denominator prime to \(p\). For every edge,
\[
 \frac1{pq}\ \ge\ \frac1Y\sum_{\substack{v\in\{p,q\}\\v\le Y/2}}\frac1v.
\]
If both endpoints are at most \(Y/2\), this follows from \(p+q\le Y\); with one such endpoint it follows because the other endpoint is at most \(Y\); with none the right side is zero. Summing over all chosen edges gives the necessary bound \(t\ge H_Y=Y^{-1}\sum_{p\le Y/2}1/p\).

There is a full-denominator grid point in \([H_Y-2/Y^2,H_Y-1/Y^2]\) for all large \(Y\). Inclusion–exclusion counts the permitted numerators in the corresponding interval of length \(P_N/Y^2\) as
\(\varphi(P_N)/Y^2+O(2^{\pi(Y)})\). The main term is \(\exp((1+o(1))Y)\) by the prime number theorem and Mertens' product estimate, whereas \(2^{\pi(Y)}=\exp(o(Y))\). This point is unrepresentable and below \(B_N/2\), so the definition of the floor gives \(\gamma_N\ge H_Y-O(Y^{-2})\). Mertens' prime reciprocal formula now gives the lower bound in (1).

## 2. A logarithmic change of scale on the upper side

Use the notation of the [main proof, §§1–3](https://github.com/mxym/math/blob/a67b7d6d91ce229477dc6f7241f76ac32aae3837/research/euclidean-tensor-geometry/theoretical-cryptography/erdos306-semiprime-gap-free-floor.md#1-near-prime-edges-remove-the-large-denominator-primes). Let \(S=y^2\), take \(X=\lfloor S/2\rfloor\), \(d=D/X\), and put \(T=A S^4\log\log S\) for a sufficiently large fixed \(A\). Keep the same small graph side, primes at most \(X\) together with primes in \((S,2S]\), and replace the large side by the primes in \((T,2T]\). Denote the small-side reciprocal sum by \(H_V\), and the small-side prime product by \(L_V\). We still have \(H_V\ll \log\log S\), \(\log L_V\le C_0S\), and \((T,2T]\subseteq (y^8,y^9]\) for large \(y\). The large-side prime reciprocal mass is \(\asymp1/\log S\), since \(\log T\sim4\log S\). In particular the reserved graph's total mass is \(o(1)\), and its mean can still be tuned to every \(\tau\in[d,3d]\) from below, with error at most \(H_V/(2T)=o(d)\).

After tuning, at least \(\tau T/H_V\) columns are used. In the [two-scale Fourier argument of Li, §§8–9](https://arxiv.org/html/2609.32140v1#S8), all test-prime and single-column estimates remain valid in the original range \((y^8,y^9]\). The sole changed power estimate for incoherent rows is now
\[
 L_V\exp(-|U_\tau|/(64S^2))
 \ \le\ \exp\!\left(C_0S-\frac{\tau T}{64H_VS^2}\right)
 \ \le\ \exp\!\left(C_0S-\frac{DA}{32 C_H}S\right),
\]
where \(H_V\le C_H\log\log S\) and \(\tau\ge D/X\ge 2D/S\). Choose \(A\) so that the last exponent is at most \(-S\). The other minor-arc and major-arc arguments keep their stated bounds, with the tuning error no larger. This gives the same common graph for all \(\tau\in[d,3d]\cap P(X)^{-1}\mathbb Z\).

For \(Y=p_N\), set \(y=\lfloor (Y/(4A\log\log Y))^{1/8}\rfloor\). Then \(2T\le Y\) and \(S\asymp(Y/\log\log Y)^{1/4}\). The near-prime correction edges still have endpoint ratio \(<2\), so they do not meet the reserved graph above. The small free atoms used in the main proof have their larger endpoints \(\le X^2\ll T\) and endpoint ratios \(>2\), so they remain free. The greedy fill and complement argument therefore gives \(\gamma_N\le2d\), proving the upper bound in (1). This is a change of scales in the preceding proof, not a new Fourier estimate or an optimality claim.

## 3. A consequence of the vanishing floor for large integer targets

For a positive integer \(m\), consider all finite simple graphs on primes with edge-reciprocal sum \(m\). Write \(d(m)\) for the least possible maximum vertex degree, \(v(m)\) for the least possible number of participating primes, and \(k(m)\) for the least index of an initial prime prefix on which one can represent \(m\). Then for each of \(c(m)=d(m),v(m),k(m)\),
\[
 \bigl(\log\log c(m)+B_1^{\mathrm{pr}}\bigr)^2
    = 2m+\sum_p p^{-2}+o(1)
    \qquad (m\to\infty).
 \tag{2}
\]
The quantities are finite by the existence theorem of [Tang](https://doi.org/10.5281/zenodo.20767390)/[Li](https://arxiv.org/abs/2609.32140v1) (or by the finite-prefix theorem for large \(m\)). The minima are over representations, separately for each cost.

The lower bound for maximum degree applies to arbitrary prime support. For a graph of maximum degree at most \(D\), split its vertices into the first \(D+1\) primes and the rest, with cutoff \(Y_D=p_{D+1}\). The mass of its internal edges in the first part is at most \(B_{D+1}\). The mass of crossing edges is at most
\[
 \frac{D}{Y_D}\sum_{p\le Y_D}\frac1p
 \ll \frac{\log\log D}{\log D}.
\]
For edges in the second part, \(1/(pq)\le(p^{-2}+q^{-2})/2\) gives a total at most
\[
 \frac{D}{2}\sum_{p>Y_D}p^{-2}
 \ll\frac{D}{Y_D\log Y_D}\ll\frac1{(\log D)^2}.
\]
These bounds use \(Y_D\sim D\log D\) and the prime-counting upper bound on dyadic intervals. In particular no bounded-degree graph can represent arbitrarily large \(m\), and \(m\le B_{d(m)+1}+o(1)\) as \(m\to\infty\). Also \(d(m)+1\le v(m)\le k(m)\), by restricting any vertex-count or prime-prefix witness to its participating vertices.

For the upper bound put \(\delta(m)=1/m+\sup_{N:B_N\ge m}\gamma_N\). This tends to zero since a prefix with \(B_N\ge m\) must go to infinity with \(m\), and the floor tends to zero. Let \(n(m)\) be the first \(N\) with \(B_N\ge m+\delta(m)\). The prime increment \(B_N-B_{N-1}=(\sum_{p<p_N}1/p)/p_N=o(1)\), so \(B_{n(m)}=m+o(1)\). The integer \(m\) lies on the primorial grid and strictly inside the floor band, since \(\gamma_{n(m)}<\delta(m)\). Thus \(k(m)\le n(m)\). We have proved
\[
 B_{d(m)+1}\ge m-o(1),\qquad B_{n(m)}=m+o(1),
 \qquad d(m)+1\le v(m)\le k(m)\le n(m).
\]
Finally, Mertens' prime reciprocal formula with error \(O(1/\log p_N)\) and \(p_N\sim N\log N\) show
\[
 B_N=\frac12\left[\left(\log\log N+B_1^{\mathrm{pr}}\right)^2
                    -\sum_p p^{-2}\right]+o(1).
\]
The error in replacing \(\log\log p_N\) by \(\log\log N\) is \(O(\log\log N/\log N)\) before squaring, hence still \(o(1)\) after squaring. Replacing \(d(m)+1\) by \(d(m)\) is harmless on this scale. The two bounds now give (2).

The total mass formula for the complete graph is already present in [Li's June preprint, §2](https://arxiv.org/html/2606.15159v2#S2). The upper side at the precision in (2) uses the shrinking rather than a fixed positive gap-free floor. This conclusion does not optimize the number of unit fractions, and (1) does not determine the true scale of the floor.
