# A sharp common-window bound for linear multiplier geometry

This note concerns the size of a restricted geometric representation, not a lower bound on integer factorization. A single bank of positive rational multipliers is chosen for a product window, and all multipliers share one additive error bound about their own arithmetic–geometric mean center. The bank is allowed to depend arbitrarily on that product window, but not on the exact product within it. The centers themselves use the exact product.

## 1. Continuous covering problem

Fix a closed interval \(J\subset(0,1)\) with positive length. For \(0<t<1\), associate the interval
\[
 \left|\lambda-\frac ab\right|\le \frac{t}{\sqrt b}
 \tag{1}
\]
to a reduced positive rational \(a/b\). Covering \(J\) needs \(\gg_J t^{-4/3}\) distinct rational centers. Moreover, some denominator must be \(\gg_J t^{-1}\). Both orders are attainable simultaneously.

For the cardinality lower bound, centers whose intervals meet \(J\) have \(a/b\) in a fixed bounded interval. There are \(O_J(d^2)\) possible centers with denominator at most \(d\), by summing \(O_J(b)\) choices of numerator for each \(b\le d\). Thus if \(M\) centers are chosen, their ordered denominators \(b_{(j)}\) satisfy \(b_{(j)}\gg_J\sqrt j\), and
\[
 \sum_{j\le M} b_{(j)}^{-1/2}\ll_J M^{3/4}.
 \tag{2}
\]
The total covered length is at most \(O_J(tM^{3/4})\). For the height bound, choose a fixed rational \(a_0/b_0\) in the interior of \(J\), and consider the point \(a_0/b_0+2t/\sqrt{b_0}\). For small \(t\) it belongs to \(J\) but not to the interval centered at \(a_0/b_0\). Its covering center is distinct from \(a_0/b_0\) and is within \(O_J(t)\) of it. The determinant inequality \(|a/b-a_0/b_0|\ge 1/(bb_0)\) gives \(b\gg_J t^{-1}\).

For the upper bound start with the Farey sequence of order \(Q\). In each adjacent gap, label its endpoints \(a/b\) and \(c/d\) so \(b\le d\), irrespective of their numerical order. The identities \(|ad-bc|=1\), \(b+d>Q\) give \(d>Q/2\). From the second endpoint toward the first insert successive fractions
\[
 \frac{ka+c}{kb+d},\qquad k=1,2,\ldots,
\]
until the denominator \(n=kb+d\) first satisfies \(n\ge Q^{3/2}/\sqrt b\); if the starting endpoint already satisfies it, no insertion is necessary. These fractions are reduced by the determinant identity. Consecutive points in the inserted chain have gap \(1/[n(n+b)]\le 3Q^{-3/2}/\sqrt n\), since \(n\ge Q/2\). The gap from the last point to \(a/b\) is \(1/(bn)\le Q^{-3/2}/\sqrt b\). Hence all gaps are covered by (1) with \(t=3Q^{-3/2}\). There are \(O(1+Q^{3/2}b^{-3/2})\) points contributed per gap. At most \(O(b)\) Farey fractions have denominator \(b\), each touching at most two gaps, so the total is
\[
 O\!\left(Q^2+Q^{3/2}\sum_{b\le Q}b^{-1/2}\right)=O(Q^2).
\]
Every denominator is at most \(O(Q^{3/2})\). The endpoint \(0/1\) can be omitted for \(J\) strictly inside \((0,1)\) and sufficiently large \(Q\). Taking \(Q\asymp t^{-2/3}\) with a suitable constant proves the upper bounds at any small \(t\).

## 2. Actual prime pairs in a short product window

Let \(H\) be large. For specificity take prime factors in
\[
 H\le p\le \tfrac65 H,\qquad
 \tfrac32 H\le q\le\tfrac85 H.
\]
Let the product window \(I=[U,U+W]\) lie within \([\tfrac{33}{20}H^2,\tfrac74H^2]\), with \(W\ge C_0 H^{1+\theta}\), \(\theta=21/40=0.525\), and \(C_0\) an absolute sufficiently large constant. The intervals for \(p\) permit every product \(N\in I\) for every \(q\) in its stated interval, as a condition on real \(p=N/q\).

For a bank of \(M\) positive integer pairs \((a,b)\), say an ordered prime pair is covered if some entry has
\[
 0\le D_{a,b}(p,q):=aq+bp-2\sqrt{abpq}\le B+1 .
 \tag{3}
\]
Here \(B\ge0\); the slack of one accommodates distinctions between a real center and its integer flooring. Assume every such \(p,q\) with \(pq\in I\) is covered. Then, uniformly in the window and bank,
\[
 (B+1)M^{3/2}\gg H,\qquad M+B+1\gg H^{2/5}.
 \tag{4}
\]

**Supply.** For each allowed \(q\), the corresponding \(p\)-interval has length \(W/q\asymp W/H\). The quantitative forward short-interval bound of [Baker–Harman–Pintz, p. 561](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf) gives \(\gg x^\theta/\log x\) primes in \((x,x+x^\theta]\) uniformly for sufficiently large \(x\). Subdivide the permitted \(p\)-interval into blocks of length \(\lceil(2H)^\theta\rceil\), each containing a short interval of the required form. The constant \(C_0\) ensures enough complete blocks, including when \(W\) is near its lower limit. The result is \(\gg W/(H\log H)\) primes per \(q\). There are \(\gg H/\log H\) possible prime \(q\) by the prime number theorem. Thus there are \(\gg W/\log^2 H\) ordered pairs, corresponding to distinct products.

**Per-entry capacity.** Let \(\lambda=p/q\), in a fixed compact subinterval of \((0,1)\). The exact identity
\[
 D_{a,b}(p,q)=q\bigl(\sqrt a-\sqrt{b\lambda}\bigr)^2
 \tag{5}
\]
shows that dividing \(a,b\) by their gcd can only increase coverage. After reducing and dropping repetitions, there are at most \(M\) centers. If \(B+1\ge H\), (4) is immediate. Otherwise, any entry covering a pair has \(a/b\) bounded above by a constant from (5) and \(b\ge1\). On multiplying \(|\sqrt{a/b}-\sqrt\lambda|\) by \(\sqrt{a/b}+\sqrt\lambda\), (5) implies
\[
 \left|\lambda-\frac ab\right|\le \delta_b,\qquad
 \delta_b=C\sqrt{\frac{B+1}{Hb}},
 \tag{6}
\]
for an absolute constant \(C\).

For any ratio interval of radius \(\delta_b\) meeting the allowable compact interval, the possible \(q=\sqrt{N/\lambda}\) lie in an interval of length \(O(W/H+H\delta_b)\), as its derivatives in \(N,\lambda\) are \(O(1/H)\) and \(O(H)\). For any such \(q\), the corresponding \(p\) must be in an interval of length \(O(\min(W/H,H\delta_b))\), by intersecting its product and ratio restrictions. Fix \(\varepsilon=1/8\). When \(H\delta_b\ge H^\varepsilon\), apply [Montgomery–Vaughan's Brun–Titchmarsh bound, modulus one](https://doi.org/10.1112/S0025579300004708) to containing intervals at both stages. Their padded lengths are at least of order \(H^\varepsilon\), so their logarithms are \(\gg\log H\). The pair count per entry is then
\[
 O\!\left(
 \frac{(W/H+H\delta_b)\min(W/H,H\delta_b)}{\log^2 H}
 \right)
 =O\!\left(\frac{W\delta_b}{\log^2 H}\right).
\]
When \(H\delta_b<H^\varepsilon\), Brun–Titchmarsh for \(q\) and a trivial integer count for \(p\) give \(O(W H^\varepsilon/(H\log H))\) pairs per entry. If \(M>H^{2/3}\), the first bound in (4) is immediate from \(B+1\ge1\). Otherwise the small-interval contributions summed over \(M\) are \(o(W/\log^2H)\). Comparing the remaining total with the supply yields \(\sum_b\delta_b\gg1\), where the sum is over retained centers and counts repeated denominators with their distinct numerators. By (2) and (6), this is possible only if (4) holds.

## 3. Matching exponents and scope

For the above factor ranges, the entire real ratio range lies in a fixed compact \(J\subset(0,1)\). The construction in §1 covers it with \(M=O(Q^2)\), \(t=O(Q^{-3/2})\), and \(b=O(Q^{3/2})\). For the matching center, (5) and the positive lower bound on \(\lambda\) give \(D_{a,b}(p,q)\ll Hb|\lambda-a/b|^2\ll H/Q^3\). Thus \(M=O(Q^2)\), \(B+1=O(1+H/Q^3)\) suffice. In particular \(Q\asymp H^{1/5}\) gives the matching order \(M+B+1=O(H^{2/5})\), i.e. \(O(N^{1/5})\) for \(N\asymp H^2\), for these two geometric parameters only.

The lower bound applies separately to every eligible product window, even when the banks for different windows are unrelated. For a fixed leading-bit bucket wholly contained in the displayed interior product range, the window assumption allows leading-bit information of length up to \((1-\theta)\log_2 H-O(1)=0.2375\log_2 N-O(1)\) to choose the bank. The lower bound need not apply to smaller buckets or to any selection that uses the exact \(N\) to choose the multipliers. It concerns one common zero-anchored residual window and does not bound the complexity of accessing implicitly generated candidates, variable-window methods with different cost accounting, or non-linear or lattice-generated candidates.

The linear expression and rational approximation are classical Lehman geometry. [Harvey (2021), Lemma 3.3](https://arxiv.org/abs/2010.05450) and [Hales–Hiary (2024)](https://doi.org/10.1007/s11139-024-00959-7) give multiplier-dependent error bounds using Dirichlet/Farey approximation. [Gao–Feng–Hu–Pan](https://arxiv.org/abs/2512.19076) use a different rank-three lattice source for candidates, outside this geometric representation. The present comparison is for the simultaneous uniform-window cover, including true prime pairs inside short product windows, and does not claim priority or exclude a faster general algorithm.

An exact rational audit checked all 2,271,946 consecutive gaps of the constructed banks for orders 2 through 160. The proof and prime-pair lower count do not rely on this finite audit.
