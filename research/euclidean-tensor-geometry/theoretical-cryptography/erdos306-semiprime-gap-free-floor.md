# The gap-free floor of the semiprime unit-fraction sums tends to zero

**Research note, 1 December 2026. Independently checked internally; not externally peer-reviewed.**

Let \(p_N\) be the \(N\)-th prime, \(P_N=\prod_{p\le p_N}p\), and
\[
 B_N=\sum_{q<p\le p_N}\frac{1}{pq},\qquad
 {\cal S}_N=\left\{\sum_{\{p,q\}\in E}\frac1{pq}:E\subseteq\binom{\{p:p\le p_N\}}2\right\}.
\]
The gap-free floor is
\[
 \gamma_N=\inf\left\{\gamma\ge0:
 [\gamma,B_N-\gamma]\cap P_N^{-1}\mathbb Z\ \subseteq {\cal S}_N\right\}.
\]
The normalization is absolute, in reciprocal units, not a proportion of \(B_N\).

**Theorem.** For all sufficiently large \(N\),
\[
 \gamma_N\ll \frac{\log\log p_N}{p_N^{1/4}},
 \tag{1}
\]
with an absolute implied constant. This proves [Shisheng Li's June 2026 Conjecture 9.1](https://arxiv.org/html/2606.15159v2#S9), which asks that \(\gamma_N\to0\). The conclusion is a simultaneous statement for every point of the full \(P_N^{-1}\)-grid in the displayed band, at every sufficiently large \(N\).

This is not a new proof of the original existence statement of Erdős Problem #306. Yuren Tang's [June 2026 Lean development](https://doi.org/10.5281/zenodo.20767390) and Shisheng Li's [September 2026 preprint](https://arxiv.org/abs/2609.32140v1) already prove that each positive rational of squarefree denominator has some finite semiprime representation. The September paper's two-scale Fourier construction is an essential input here. The additional step is to reserve another, disjoint set of edges to eliminate the primes above a cutoff at very small total reciprocal cost. We track the parameter dependence in the Fourier step to keep *all* prime support below \(p_N\).

## 1. Near-prime edges remove the large denominator primes

For a real cutoff \(X\) let \(P(X)=\prod_{p\le X}p\). For each prime \(p>X\), reserve all edges joining \(p\) to a prime \(q\) in \((p/2,p)\). The following holds for every sufficiently large \(X\), uniformly in \(Y\ge X\). Given any \(s\in P(Y)^{-1}\mathbb Z\), some subset \(E_1\) of these edges, with both endpoints at most \(Y\), satisfies
\[
 s-\sum_{\{q,p\}\in E_1}\frac1{pq}\in P(X)^{-1}\mathbb Z,\qquad
 0\le \sum_{\{q,p\}\in E_1}\frac1{pq}\le \frac D X
 \tag{2}
\]
for an absolute \(D\ge1\).

Indeed, for each sufficiently large \(p\) the set \(A_p=\{q^{-1}\bmod p:p/2<q<p,\ q\ {\rm prime}\}\) has \(m_p\gg p/\log p\) distinct elements. For \(h=\lceil C\log p\rceil\) and a large fixed \(C\), one has \(h\le m_p\) and \(h(m_p-h)+1\ge p\). The [Dias da Silva–Hamidoune restricted sumset theorem](https://doi.org/10.1112/blms/26.2.140) says that sums of \(h\) distinct elements of an \(m\)-element subset of \(\mathbb Z/p\mathbb Z\) have cardinality at least \(\min(p,h(m-h)+1)\). Thus each residue modulo \(p\) is a sum of \(h\) distinct elements of \(A_p\).

Process the primes in \((X,Y]\) from largest to smallest. For the current residual \(r\) at prime \(p\), its reduced denominator divides \(P(p)\); hence \(pr\) has denominator prime to \(p\) and has a well-defined residue modulo \(p\). Choose \(h\) distinct \(q\)'s so that \(\sum 1/q\equiv pr\bmod p\), and subtract \(\sum 1/(pq)\) from \(r\). If \(P^-=P(p)/p\), the new residual is \(a/(pP^-)\) with \(a/P^-\equiv0\bmod p\), so it has denominator dividing \(P^-\). This proves the invariant even if \(p\) was absent from the old denominator. Edges chosen at different stages have different larger endpoints. The mass subtracted at a stage is at most \(2h/p^2\ll\log p/p^2\). Since
\[
 \sum_{p>X}\frac{\log p}{p^2}\ll X^{-1}
\]
by the prime bound \(\pi(t)\ll t/\log t\) on dyadic ranges, increasing \(D\) if necessary proves (2).

The *whole reserved set*, not just the selected edges, has mass
\[
 \sum_{p>X}\sum_{p/2<q<p}\frac1{pq}
 \ll \sum_{p>X}\frac{1}{p\log p}\ll\frac1{\log X}.
 \tag{3}
\]
Here \(\#\{q:p/2<q<p\}\ll p/\log p\), and the last prime sum follows by the same dyadic estimate. The inner sum is always over primes.

## 2. A common two-scale graph for the bottom band

Let \(y\) be a large integer, put \(S=y^2\), fix a large absolute \(K\) to be chosen, and set
\[
 X=\left\lfloor\frac{S}{K\log\log S}\right\rfloor,\qquad d=D/X,\qquad
 V=\{p:p\le X\}\ \cup\ \{p:S<p\le2S\},\qquad
 U=\{p:S^4<p\le2S^4\}.
 \tag{4}
\]
Here and below the displayed vertices are primes. For **each**
\(\tau\in[d,3d]\cap P(X)^{-1}\mathbb Z\), some subset \(E_2\) of the common graph \(V\times U\) sums exactly to \(\tau\).

We give the uniform specialization of Li's [September preprint, Theorem 3.1 and §§4–9](https://arxiv.org/html/2609.32140v1#S3), making explicit the bounds that involve the variable target or denominator. Its small side contains \(2\), the denominator primes and a test-prime set \(W\); here these roles are fulfilled by \(V\), with \(W=\{p:y^2<p\le2y^2\}\). In Li's notation \(b\) can be taken to be \(P(X)\) for the bound on the row labels (integrality only needs the actual reduced denominator to divide this). Li's inequalities involving the small side require disjointness of the prescribed small primes and \(W\), containment in \([2,2y^2]\), and the presence of \(2\), not \(p<y\) for the prescribed small primes. Our \(X<S=y^2\) ensures these. Write \(H_V=\sum_{v\in V}1/v\). The bounds
\[
 \tfrac12\le H_V\le C_H\log\log S,\qquad
 \log\prod_{v\in V}v\le C_0 S
 \tag{5}
\]
hold with absolute constants by the prime reciprocal sum bound and the Chebyshev bound for the prime product. 

Tune the large side to \(U_\tau\), the longest initial prime segment of \(U\) with
\(\mu=\tfrac12H_V\sum_{u\in U_\tau}1/u\le\tau\).
By the prime number theorem, \(U\) contributes \(\gg1/\log S\) in prime reciprocal mass. This is enough since \(3d=O_K(\log\log S/S)\), and one prime changes \(\mu\) by at most \(H_V/(2S^4)=o(d)\). Therefore
\[
 0\le\tau-\mu\le H_V/(2S^4),\quad
 \mu\ge \tau/2,\quad |U_\tau|\ge\tau S^4/H_V.
 \tag{6}
\]
Each sum from \(V\times U_\tau\) has mass in \([0,2\tau]\), so congruence to \(\tau\) modulo \(1\) implies equality for large \(y\). The congruence is encoded by the product of the primes on these two sides, which is a multiple of \(P(X)\).

For clarity, here is the remaining dependence in Li's Fourier estimate ([§8](https://arxiv.org/html/2609.32140v1#S8) and [§9](https://arxiv.org/html/2609.32140v1#S9)). For a frequency \(h\), reduced modulo that prime product \(L\), write
\(\phi(h)=\prod_{v,u}(1+\exp(2\pi i h/(vu)))/2\).
Fourier inversion counts the desired congruence as \(2^{|V||U_\tau|} L^{-1}\) times the sum of \(\exp(-2\pi i h\tau)\phi(h)\). In Chinese remainder coordinates the frequency divides into a vector of residues at \(v\)'s (rows) and one residue per \(u\) (column label). Li calls a row vector coherent if it comes from an integer \(M\) with \(|M|\le y^7\); such an \(M\) is unique because the product of the test primes alone exceeds \(2y^7+1\).

* If the rows and all columns match the same \(M\), then \(h=M\bmod L\). Its conjugate pair contributes nonnegatively by Li's Proposition 7.1: \(v\ge2,\ u>S^4=y^8\) make all cosine factors positive, and \(|M(\tau-\mu)|\le H_V/(2y)=o(1)\) by (6). The zero frequency supplies 1 in the unnormalized sum.
* With coherent rows and at least one mismatched column, Li's Lemmas 8.2–8.3 and Proposition 9.1 give total absolute contribution at most \(3y^{25}\varepsilon\exp(y^{18}\varepsilon)\), where \(\varepsilon=\exp(-c y^2/(\log y)^3)\) for some fixed \(c>0\). All ingredients here depend only on the test primes, \(u\in(y^8,y^9]\) and \(v\le2y^2\), or on the number of possible \(M\)'s. Our interval satisfies \(2y^8\le y^9\). Thus this is \(o(1)\) uniformly.
* With incoherent rows, the no-wrap-around argument (Li's Lemma 8.4) says every column label has a phase at distance greater than \(\delta_a=1/(8S)\) from the nearest integer. Indeed, if all balanced phase numerators \(J_v\) had \(|J_v|\le\delta_a uv\le u/4\), their congruence modulo \(u\) would force them all to be the same integer; at \(v=2\) this integer satisfies \(|J_2|\le u/(4S)\le y^7/4\). By Lemma 8.3 there is at most one heavy label (column weight \(>\varepsilon\)); all others have weight \(\le\varepsilon\). Li's bound on the column sum is then \(\exp(-2\delta_a^2)+u\varepsilon\le\exp(-\delta_a^2)\) for all large \(y\). As columns are independent once the rows are fixed in this absolute-value sum, the total is bounded by
\[
 \left(\prod_{v\in V}v\right)\exp(-|U_\tau|/(64S^2))
 \le \exp\!\left(C_0S-\frac{\tau S^2}{64H_V}\right).
\]
By \(\tau\ge D/X\), (4) and (5), the exponent is at most \(C_0 S-DK S/(64C_H)\). Choose \(K\) so that this is at most \(-S\).

These are the major-arc and two minor-arc estimates of the cited proof. The last inequality is what replaces an unspecified largeness condition in terms of the reduced denominator: the bound uses \(\log P(X)=O(X)\), not \(P(X)\), and the actual minimum target is \(D/X\), not \(1/P(X)\). Hence their uniform combination is positive, proving the assertion for the common graph. The whole reserved graph \(V\times U\), before tuning, has mass \(H_V\sum_{u\in U}1/u=O(\log\log S/\log S)=o(1)\), by the prime upper bound in the dyadic interval.

## 3. Fill every grid point with disjoint sets of atoms

Fix \(Y=p_N\) and take \(y=\lfloor(Y/2)^{1/8}\rfloor\). Then \(S=y^2\asymp Y^{1/4}\), \(2S^4\le Y\), and every edge used above is in the allowed prime prefix. Reserve the two sets from §§1–2. The near-prime edges have larger-to-smaller ratio strictly less than \(2\); the second set has ratio larger than \(S^4/(2S)>2\). Thus the sets are disjoint. By (3) and the end of §2, both combined have mass \(o(1)\).

Call all other edges free. Their total mass is \(B_N-o(1)>B_N/2\) for large \(N\), since \(B_N\to\infty\). Among the free edges, the mass of atoms of size at most \(d\) tends to infinity. For example take any primes \(p\le\sqrt X\) and \(X<q\le X^2\). These edges are free: \(q/p>\sqrt X>2\) and \(q\le X^2<S^4\). Each atom is at most \(1/(2X)\le d\), and their total mass is
\[
 \left(\sum_{p\le\sqrt X}\frac1p\right)
 \left(\sum_{X<q\le X^2}\frac1q\right)\longrightarrow\infty
\]
by Mertens' theorem for prime reciprocals (the second factor tends to \(\log2\)).

Let \(t\in[2d,B_N/2]\cap P_N^{-1}\mathbb Z\). Process the free atoms larger than \(d\), in any order, including each if it fits in the current remaining budget of \(t-2d\). If any is skipped, the remaining budget is less than that atom, hence at most \(1/6\), the largest possible semiprime reciprocal. It cannot increase through the subsequent steps. The free atoms of size \(\le d\) have total mass \(>1/6\), so have sufficient mass to meet that remaining budget. If none was skipped, the same sufficiency follows because all free atoms together have mass \(>B_N/2\). Now take the longest initial segment of the free atoms of size \(\le d\) whose sum does not exceed the remaining budget; the last remainder is less than \(d\) (or zero if all those atoms are used and the budget is exactly filled). The residual \(s\) after both steps lies in \([2d,3d]\cap P_N^{-1}\mathbb Z\). 

Apply (2) to \(s\) using only the reserved near-prime edges. The new residual \(\tau\) lies in \([d,3d]\cap P(X)^{-1}\mathbb Z\), and §2 represents \(\tau\) using only the reserved two-scale graph. These three sets of edges do not intersect, so their combined sum represents \(t\) with no repetitions. Since \(B_N-t\) is on the same grid, complement of subsets of the entire allowed atom set handles \(t\in[B_N/2,B_N-2d]\). We have proved \(\gamma_N\le2d\), and \(d=D/X\ll\log\log Y/Y^{1/4}\) gives (1).

## 4. Scope

The conjecture and its normalization are from [Li, arXiv:2606.15159v2, Conjecture 9.1](https://arxiv.org/html/2606.15159v2#S9.SS2). That work's Lemma 7.3 and Theorem 7.4 already use a bounded-cost modulus transition and obtain a uniform constant bound for the floor. The new use of local corrections is not to propagate a fixed positive floor, but to reserve a disjoint family that leaves the remaining small-grid rational for the two-scale graph. We do not claim the exponent \(1/4\) is optimal. The proof uses the published restricted sumset theorem, standard prime estimates and the explicitly cited September Fourier argument. It does not infer full finite-prefix coverage directly from individual existence.

An exact finite bookkeeping check independently verified the restricted-cardinality modular sums at all 29 prime levels \(1300<p\le1511\), 120 rational descending eliminations, and 3,670 greedy-budget instances. These are checks of the combinatorial bookkeeping, not of the asymptotic Fourier input.
