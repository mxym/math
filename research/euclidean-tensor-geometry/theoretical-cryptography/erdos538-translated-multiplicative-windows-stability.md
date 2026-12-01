# Prime-multiple caps in long translated multiplicative windows

**Research note, 1 December 2026. Author-checked; not externally peer-reviewed.**

This note extends the [initial-window Turán–Poisson reduction for Erdős #538](https://github.com/mxym/math/commit/df587bc7904d4839cac15d31d199abd17c797526) to a uniform upper bound on translated multiplicative windows. It also gives a separate quantitative arithmetic stability inequality. The fixed-cap upper constant \(r-1\) on initial windows was already obtained in that note from the known simplex Turán bound, and is not a new result here. We do not determine the optimal fixed-cap constant.

## 1. Statements

An integer set \(A\) is cap-\(r\) if every positive \(m\) has at most \(r\) representations \(m=pa\) with \(p\) prime and \(a\in A\), counting distinct primes, not their valuations. Let \(I=[x,y]\cap\mathbb N\) with arbitrary real \(1\le x<y\), and write
\[
 H=\log(y/x),\quad L=\log H,\quad Z=\sum_{a\in I}1/a,\qquad
 {\cal M}_r(x,y)=\max_{A\subseteq I,\ \mathrm{cap}\text{-}r}\ \sum_{a\in A}1/a.
\]
We let \(H\to\infty\) with no restriction on \(x\). Write \(\pi_{k,r}\) for the limiting maximum edge density of a \(k\)-uniform hypergraph in which every \((k+1)\)-set spans at most \(r\) edges, with the value 1 if \(k<r\); \(K_L\) is Poisson with mean \(L\) and \(\rho=\min(1,(r-1)/L)\).

**Uniform window theorem.** For all \(r\ge2\),
\[
 \frac{{\cal M}_r(x,y)}H
 \le \mathbb E\,\pi_{K_L,r}+O\!\left(\rho\,\frac{\log L}{\sqrt L}\right).
 \tag{1}
\]
The implied constant is absolute and independent of \(x,y,r\). Moreover, if the supremum on the left is taken over all \(x\ge1\) with \(y=xe^H\), there is equality with the same additive error, by the existing initial-window lower bound at \(x=1\). We do not assert a matching lower bound at every specified \(x\).

**Quantitative stability.** Fix \(r\ge2\) and \(0<\eta<1/2\). Put \(k\ge2\) with \(1/(2k)\le\eta\), and set
\[
 z=\exp(H/L^{2k+2}),\quad
 R_z(m)=\#\{p\le z:m/p\in A,\ p\mid m\},\quad
 D_z(u)=\sum_{\substack{p\le z\\up\in A}}1/p.
\]
For a cap-\(r\) subset \(A\) of the window let \(M=\sum_{a\in A}1/a\), \(t=LM/H\) and \(\Delta=(r-1-t)_+\). Then
\[
 \frac1H\sum_{\substack{m\in\mathbb N\\1\le R_z(m)<r}}\frac1m
  +\frac1H\sum_{\substack{u\in\mathbb N\\\max(1,x/z)\le u\le y}}
       \frac{|D_z(u)-t|^2}{u}
 \ \ll_{r,\eta}\ \Delta+L^{-1/2+\eta}.
 \tag{2}
\]
This is a conditional stability estimate at the known upper envelope. It does not claim that any sets approach that envelope. The representation count on the left uses the displayed *truncated prime range*, not all primes. Both the stability error and the window theorem are uniform in the starting point.

## 2. One uniform harmonic fact

For fixed \(x,y\), use the probability law \(\mathbb P_I(a)=1/(aZ)\) for \(a\in I\). For every integer \(d\ge1\),
\[
 Z=H+O(1),\qquad
 \mathbb P_I(d\mid a)=\frac{Z_d}{dZ},\qquad
 Z_d=\sum_{x/d\le b\le y/d,\ b\in\mathbb N}\frac1b\le H+O(1).
 \tag{3}
\]
Also \(Z_d=Z+O(1+\log d)\). All constants here are absolute. To see the last two facts, if \(x/d\ge1\) use the integral comparison for the sum over \([x/d,y/d]\); its endpoints have the same ratio \(e^H\), and the absolute error is bounded even for real endpoints. If \(x/d<1\le y/d\), the sum is \(\log(y/d)+O(1)\), between \(H-\log d+O(1)\) and \(H+O(1)\) since \(x\ge1\) and \(d>x\). If \(y/d<1\) the sum vanishes and \(H<\log d\). These cases also handle a possible empty dilated interval. In particular the one-sided probability bound \((1+O(1/H))/d\) is uniform even for very large \(d\); it is not just an asymptotic for fixed \(d\).

## 3. Upper bound for arbitrary starts

Take \(z_0=\exp(H/L^4)\), \({\cal P}=\{p:L^4<p\le z_0\}\) and \(\Lambda=\sum_{p\in{\cal P}}1/p\). Mertens gives \(\Lambda=L-O(\log L)\) and \(0\le L-\Lambda\ll\log L\) for large \(H\). Let \(T=\lceil2L\rceil\), \(R=z_0^T\), and \(K(a)=\#\{p\in{\cal P}:p\mid a\}\). Under \(\mathbb P_I\), the probability that a middle prime divides \(a\) squared is \(O(L^{-4})\) by (3) and \(\sum_{n>L^4} n^{-2}\ll L^{-4}\). Also \(K(a)>T\) has probability \(O(e^{-cL})\): expand \(2^{K(a)}=\prod_{p\in{\cal P}}(1+\mathbf1_{p\mid a})\) with nonnegative terms and use (3) to bound its expectation by \((1+O(1/H))\prod_{p\in{\cal P}}(1+1/p)\le(1+O(1/H))e^\Lambda\). Markov applies because \(2\log2>1\).

Define
\[
 B=\sum_{\substack{\max(1,x/R)\le b\le y,\ b\in\mathbb N\\p\nmid b\ (p\in{\cal P})}}1/b,
 \qquad C=B e^\Lambda.
\]
For large \(H\) this sum is positive, since the preceding good event has positive probability and each good integer gives a cofactor in this range. Consider the exact product model with \(b\) drawn with probability \(1/(bB)\), and independent \(J_p\sim{\rm Pois}(1/p)\). Put \(a'=b\prod_{p\in{\cal P}}p^{J_p}\) and \(J=\sum J_p\sim{\rm Pois}(\Lambda)\). On the event \(J_p\le1\) for every \(p\) this model gives each attainable integer probability \(1/(Ca')\), by unique factorization. Its complement has probability \(O(L^{-4})\), and \(J>T\) has probability \(O(e^{-cL})\). Good outcomes therefore land in \([\max(1,x/R),yR]\), whose total harmonic mass is at most \(H+2\log R+O(1)=H+O(H/L^3)\). This proves \(C\le Z(1+O(L^{-3}))\). Conversely, all original \(a\in I\) with no middle-prime square and \(K(a)\le T\) are good outcomes with a cofactor in range, so \(C\ge Z(1-O(L^{-4}+e^{-cL}))\). Thus
\[
 C/Z=1+O(L^{-3})
\]
uniformly at every starting point, including \(x/R<1\). The lower cutoff on the cofactors and the removal of \(K>T\) in the original law are both important for this normalization.

Now take a cap-\(r\) \(A\subseteq I\), discarding the same two exceptional events at total harmonic cost \(O(ZL^{-4})\). For each eligible \(b\) and each middle-prime count \(j\), make the \(j\)-graph on \({\cal P}\) with edges the prime supports of the remaining \(a=b\prod_{p\in S}p\in A\). A \((j+1)\)-set with more than \(r\) edges would make \(b\prod_{p\in T'}p\) a single parent with too many prime quotients, so the cap holds. The weighted blow-up inequality in [the initial-window note, §2](https://github.com/mxym/math/commit/df587bc7904d4839cac15d31d199abd17c797526), with weights \((1/p)/\Lambda\), bounds the mass for this \((b,j)\) by
\[
 b^{-1}\frac{\Lambda^j}{j!}\pi_{j,r}.
\]
This is the known simplex blow-up (a repeated-color \((j+1)\)-tuple creates at most two eligible facets, so \(r\ge2\) matters). Summation gives
\[
 {\cal M}_r(x,y)/Z\le \mathbb E \pi_{J,r}+O(L^{-3}).
 \tag{4}
\]
For clarity, the expectation transfer in the mean parameter is short. The sequence \(f(j)=\pi_{j,r}\) is nonincreasing by vertex links, and \(f(j)\le\min(1,(r-1)/j)\) for \(j\ge1\) by the codegree bound, both as in the initial-window note. Clip \(f\) below \(\lfloor L/2\rfloor\) to be constant there. The cost is exponentially small under both Poisson laws and the total variation of the clipped sequence is \(O(\rho)\). Couple \(K_L=J+W\) with independent \(W\sim{\rm Pois}(L-\Lambda)\). With probability \(1-O(L^{-4})\), \(W\le C'\log L\) for sufficiently large absolute \(C'\). At each jump of \(f\), the chance that the jump is crossed is \(O(\log L/\sqrt L)\), by the maximum point mass of \(J\) and the tail for \(W\). Summing against the jumps proves the error in (1); \(Z/H=1+O(1/H)\) is harmless. The supremum lower bound in §1 follows by taking \(x=1,\ y=e^H\) and applying the previous theorem at \(\lfloor e^H\rfloor\), whose Poisson mean \(\log\log\lfloor e^H\rfloor\) differs from \(L\) by \(O(e^{-H}/H)\).

## 4. Direct arithmetic stability

Use the \(z\) of (2) and put \(W_z=\sum_{p\le z}1/p=L-O_k(\log L)\). Let \(\omega_z(a)=\#\{p\le z:p\mid a\}\), \(\Pi_z(a)=\sum_{p\le z,\ p\mid a}1/p\), and
\[
 {\cal U}=[\max(1,x/z),y]\cap\mathbb N,\qquad
 {\cal V}=[x,yz]\cap\mathbb N .
\]
Their harmonic masses are \(Z+O(1+\log z)\). These intervals include every relevant cofactor and parent regardless of the start. Define
\[
 M_1=\sum_{m\in{\cal V}}\frac{R_z(m)}m,\quad
 M_2=\sum_{m\in{\cal V}}\frac{R_z(m)(R_z(m)-1)}m,\quad
 J_A=\sum_{a\in A}\frac{\omega_z(a)}a,\quad
 B_A=\sum_{a\in A}\frac{\Pi_z(a)}a .
\]
The exact incidence identities are
\[
 M_1=W_zM,\qquad
 J_A=\sum_{u\in{\cal U}}\frac{D_z(u)}u,\qquad
 M_2=\sum_{u\in{\cal U}}\frac{D_z(u)^2}u-B_A.
 \tag{5}
\]
For the last, distinct primes counted at one parent give \(m=upq\) with \(up,uq\in A\), and each ordered pair contributes \(1/(upq)\). The diagonal \(p=q\) in \(D_z(u)^2\) contributes \(1/(up^2)=1/(ap)\) with \(a=up\), explaining \(B_A\). Nothing here requires squarefreeness of the inputs. The cap gives \(M_2\le(r-1)M_1\) and already \(M_1\le r(Z+O(1+\log z))\), so \(M/Z\ll_r 1/L\).

### 4.1 Uniform control of the two arithmetic statistics

Let \(\widetilde Y=\sum_{p\le z} B_p\) with independent Bernoulli variables of means \(1/p\). For any \(j\le2k\), expand the raw \(j\)-th moment of \(\omega_z\) into products of divisibility indicators, whose repeated primes are replaced by a single indicator. The product modulus \(d\) satisfies \(\log d\le2k\log z\); (3) shows its probability is \(d^{-1}(1+O_k(L^{-2k-2}))\), uniformly in the start. The raw moment therefore differs from the independent raw moment by \(O_k(L^{-2k-2}(1+W_z)^j)\) (for \(j=0\) the difference is zero). This holds because the independent raw moment is \(O_j((1+W_z)^j)\) by grouping tuples according to distinct primes. On centering at \(W_z\) the total error is \(O_k(L^{-2})\). The independent centered \(2k\)-th moment is \(O_k((1+W_z)^k)\): terms with a prime appearing just once vanish, and the remaining terms have at most \(k\) primes and each factor is bounded by \(2/p\) in absolute expectation. Hence
\[
 \mathbb E_I|\omega_z-W_z|^{2k}\ll_k L^k.
\]
Similarly, \(\mathbb E_I\Pi_z^2\ll1\) directly from the one-sided form of (3): the off-diagonal sum is at most a constant times \((\sum_p p^{-2})^2\) and the diagonal at most a constant times \(\sum_p p^{-3}\). Hölder, then Cauchy on the second statistic, give
\[
 \frac{J_A}{Z}=\frac{W_zM}{Z}+O_{r,k}(L^{-1/2+1/(2k)}),\qquad
 \frac{B_A}{Z}=O_r(L^{-1/2}).
 \tag{6}
\]
The sparse mass \(M/Z\ll_r1/L\) is used in both estimates. This avoids any estimate on the total number of prime divisors of an individual \(a\), which would not be uniform as \(x\) grows.

### 4.2 Defect inequalities

Put \(t_0=W_z M/Z=O_r(1)\) and \(\varepsilon=L^{-1/2+1/(2k)}\). Weighted Cauchy–Schwarz in (5), using the mass of \(\mathcal U\) and (6), gives
\[
 M_2/Z \ \ge t_0^2-O_{r,k}(\varepsilon),
 \qquad M_2/Z\ \le (r-1)t_0.
\]
This independently recovers the familiar leading upper constant (now uniformly in translates). More importantly the gap satisfies
\[
 \frac1Z\sum_{m\in{\cal V}}\frac{R_z(m)(r-R_z(m))}{m}
 \le t_0(r-1-t_0)+O_{r,k}(\varepsilon).
 \tag{7}
\]
For each intermediate positive count, the summand numerator is at least one. Expanding the centered square and using (5), (6) and the harmonic mass of \({\cal U}\) similarly yields
\[
 \frac1Z\sum_{u\in{\cal U}}\frac{(D_z(u)-t_0)^2}{u}
 \le t_0(r-1-t_0)+O_{r,k}(\varepsilon).
 \tag{8}
\]
In particular if \(t_0\to r-1\), the truncated counts have negligible weighted mass away from 0 and \(r\), and \(D_z\) concentrates at \(r-1\) in the stated quadratic mean. Finally \(t_0-t=O_r(\log L/L)\) since \(t=LM/H=O_r(1)\), and \(Z/H=1+O(1/H)\). These replacements in (7), (8) are absorbed by the error. Bounding \(t_0(r-1-t_0)\) above by \(O_r((r-1-t)_++\log L/L)\) proves (2).

## 5. Scope and checks

The prime-multiple first count goes back to [Erdős, printed p. 124, (4.5)](https://www.renyi.hu/~p_erdos/1973-21.pdf#page=8). The common-cofactor second moment is the arithmetic counterpart of the classical codegree bound cited in the [initial-window note](https://github.com/mxym/math/commit/df587bc7904d4839cac15d31d199abd17c797526), which already proves the global \(r-1\) upper constant and the two-sided relation to simplex Turán densities. The finite-cap matching order is due to [Snyder / Star Fleet](https://www.starfleetmath.com/); the fixed-cap leading constant is still undetermined by these estimates. The additions here are the normalization with both multiplicative window boundaries, and the quantitative control of the two actual arithmetic deficit statistics near the known upper envelope.

Exact checks of (5) covered all 4,800 subsets of intervals with (left endpoint, integer length) \((1,6),(4,9),(9,10),(18,10),(36,10),(43,9),(74,7),(99,9)\), using the prime list \(2,3,5,7,11\). The sums on the parent and cofactor sides were computed separately with exact rational weights, including the diagonal term and integers with repeated prime factors. No finite check substitutes for the uniform estimates.
