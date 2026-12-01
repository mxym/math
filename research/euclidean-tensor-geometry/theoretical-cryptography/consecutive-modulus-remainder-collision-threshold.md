# A repeated-remainder threshold for a random consecutive-modulus window

Mathematical note, 2026-12-01.

**Abstract.** Choose a starting modulus parameter \(K\) uniformly in \([X,2X]\), and then choose one shared integer residue uniformly over the full least-common-multiple period of the \(H\) consecutive moduli. The probability of a repeated ordinary remainder tends to zero or one according as \(H/\sqrt{X/\log X}\) tends to zero or infinity. We obtain concentration for supercritical windows of length at most \(\sqrt X\) and second-moment bounds, but not a distributional limit, at the critical scale. A transfer to uniform sampling from integer intervals of length \(T\) with \(T/X^4\to\infty\) is also given.

### Statement

For integer \(X\to\infty\), choose the integer \(K\) uniformly from \([X,2X]\). For a window length \(H=H(X)\ge1\), conditionally on \(K\) choose \(N\) uniformly modulo \(\operatorname{lcm}(K+1,\dots,K+H)\). Observe the ordinary nonnegative remainders \(\{N\bmod a:K<a\le K+H\}\), with multiplicities. Let \(Z\) count unordered colliding pairs of distinct moduli, and \(W\) count the **distinct remainder values** that occur at least twice. Put
\[
h_X=\sqrt{X/\log X}.
\]
Then \(\Pr(W>0)\to0\) if \(H/h_X\to0\), and \(\Pr(W>0)\to1\) if \(H/h_X\to\infty\).

For \(H\to\infty\), \(H\le\sqrt X\), the conditional pair intensity has the uniform asymptotic
\[
\lambda_K:=\mathbb E[Z\mid K]
=\left(\frac3{\pi^2}+o(1)\right)\frac{H^2\log H}{K}.
\tag{1}
\]
If \(H/h_X\to\infty\) and \(H\le\sqrt X\), then \(W/\lambda_K\to1\) in joint \(L^2\), and \(Z/\lambda_K\to1\) in joint \(L^1\). At \(H\sim c h_X\) with fixed \(c>0\), for all but \(o(X)\) choices of \(K\),
\[
(1-o(1))\frac{\lambda_K}{1+\lambda_K}
\ \le\ \Pr(W>0\mid K)\ \le\ \min(1,\lambda_K),
\qquad
\lambda_K=\left(\frac{3c^2}{2\pi^2}+o(1)\right)\frac{X}{K}.
\tag{2}
\]
The critical bounds are not an asserted Poisson law.

### 1. First moment for every consecutive interval

Let \(\mathcal I_K=\{K+1,\ldots,K+H\}\). For \(a<b\) in this set the collision means \(N\equiv r\pmod{[a,b]}\) for one of \(a\) distinct \(r\in[0,a)\). In particular \(p_{ab}=\Pr(N\bmod a=N\bmod b\mid K)=(a,b)/b\). Using \((a,b)=\sum_{d\mid (a,b)}\varphi(d)\), with \(N_d=\#\{a\in\mathcal I_K:d\mid a\}=H/d+O(1)\), gives exactly
\[
\sum_{a<b}(a,b)=\sum_{d\le H}\varphi(d)\binom{N_d}{2}
=\frac{H^2}{2}\sum_{d\le H}\frac{\varphi(d)}{d^2}+O(H^2).
\tag{3}
\]
Here \(d>H\) cannot divide two distinct moduli, and the errors sum as \(\sum_{d\le H}\varphi(d)O(H/d+1)=O(H^2)\). The standard identity \(\varphi(d)/d=\sum_{j\mid d}\mu(j)/j\), followed by the estimate for harmonic sums and absolute convergence of \(\sum_j(1+\log j)/j^2\), gives \(\sum_{d\le H}\varphi(d)/d^2=(6/\pi^2)\log H+O(1)\). Since the denominator \(b\) is \(K(1+O(H/X))\), this gives (1), and the bound \(O(H^2\log(H+1)/X)\) suffices for the subcritical conclusion for every \(K\).

### 2. Bound repeated collisions at the same value by a triple statistic

Let \(m_r\) be the number of moduli with remainder \(r\), and let \(U=\sum_r\binom{m_r}{3}\), a nonnegative random variable. For every \(m\ge3\), \(\binom m2-1\le3\binom m3\), so
\[
0\le Z-W\le 3U.
\tag{4}
\]
A triple \(a<b<c\) occupies a common remainder with probability \(a/[a,b,c]\) conditional on \(K\), because all three congruences use the same residue \(0\le r<a\). We show, for any fixed \(\varepsilon>0\) and \(H\le\sqrt X\),
\[
\mathbb E_{K,N}U\ll_\varepsilon
\frac{H^{3+\varepsilon}}{X^2}+\frac{H^6}{X^3}.
\tag{5}
\]
A fixed triple with span \(c-a\le H\) belongs to at most \(H\) of the windows. As all three moduli are \(\asymp X\), we have \(a/[a,b,c]\ll (abc/[a,b,c])/X^2\). Thus the left side of (5) is bounded by \(O(H/X^3)\) times the sum of \(abc/[a,b,c]\) over \(X<a<b<c\le2X+H,\ c-a\le H\).

Let \(d=(a,b,c)\), \(a=dt,\ b=d(t+u),\ c=d(t+v)\) with \(1\le u<v\le H/d\). The reduced triple has common gcd 1, so its pairwise gcds \(A=(t,t+u)\), \(B=(t,t+v)\), \(C=(t+u,t+v)\) are pairwise coprime. Also \(A\mid u,B\mid v,C\mid v-u\), and a primewise comparison gives \(abc/[a,b,c]=d^2ABC\). For fixed \(d,u,v,A,B,C\) of this kind, \(t\) is in one residue class mod \(ABC\) (zero mod \(AB\), \(-u\) mod \(C\)), so there are \(O(X/(dABC)+1)\) possible \(t\), even on dropping the exact gcd requirements. After multiplying by \(d^2ABC\) and summing the permissible gcds we obtain, for each fixed \(d,u,v\), the upper bound
\[
O\bigl(Xd\,\tau(u)\tau(v)\tau(v-u)+d^2\sigma(u)\sigma(v)\sigma(v-u)\bigr).
\]
For \(u<v\le J\), the sum of the first product of three \(\tau\)'s is \(O_\varepsilon(J^{2+\varepsilon})\), from \(\tau(n)\ll_\eta n^\eta\) with \(\eta=\varepsilon/3\). The sum of the second product is \(O(J^5)\): by Hölder each cubed factor totals at most \(J\sum_{\ell\le J}\sigma(\ell)^3\ll J^5\). For this last bound \(\sigma(\ell)/\ell\le \prod_{p\mid\ell}(1-1/p)^{-1}\); assigning \(g(p)=(1-1/p)^{-3}-1=O(1/p)\) and extending \(g\) multiplicatively to squarefree numbers, its cube is bounded by \(\sum_{m\mid\ell}g(m)\). The mean of this divisor sum is at most \(\prod_p(1+g(p)/p)<\infty\). Summing terms over \(d\le H\) gives \(O_\varepsilon(XH^{2+\varepsilon}+H^5)\) for the triple sum: the \(d\) weights are \(d^{-1-\varepsilon}\) and \(d^{-3}\), respectively. This proves (5), without requiring a pointwise bound for a fixed \(K\).

### 3. Different-remainder pairs of collisions have asymptotically the product upper bound

The factorial second moment of \(W\) is at most the sum of joint probabilities over ordered pairs of **disjoint** collision edges whose common remainders differ. In each outcome we can choose one edge for every repeated value, and edges for different values cannot share a modulus. First remove from the product-intensity sum the pairs that share a modulus: for a fixed \(a\) we have
\[
\sum_{b\in\mathcal I_K\setminus\{a\}}p_{ab}
\ll \frac{H}{X}\tau(a).
\tag{6}
\]
Indeed a shared divisor \(d\) with \(b\ne a\) must satisfy \(d\le H\), and for \(d\mid a\), at most \(2H/d\) other moduli are multiples of \(d\). Apply the totient expansion. The total product intensity of overlapping ordered edge pairs is then \(O(H^3 X^{-2+o(1)})=o(\lambda_K^2)\) uniformly if \(H\ge X^{1/3}\) and \(H\le\sqrt X\).

For disjoint edges \(e=(a,b)\) and \(f=(c,d)\), use their period moduli \(L_1=[a,b]\), \(L_2=[c,d]\), and \(G=(L_1,L_2)\). The marginal numbers of residues are \(s_1=\min(a,b),s_2=\min(c,d)\), and their joint residue choices \(r_i\in[0,s_i)\) must satisfy \(r_1\equiv r_2\bmod G\). Each compatible pair is one distinct class mod \([L_1,L_2]\), by CRT. If \(G\le o(X)\), counting all compatible pairs by first fixing \(r_1\), and then subtracting at most \(\min(s_1,s_2)\) choices with equal residues, gives
\[
\Pr(e,f\text{ collide at different remainders}\mid K)
=p_e p_f\bigl(1+O(G/X)\bigr).
\tag{7}
\]
For arbitrary \(G\) the probability is at most \(3p_e p_f\). If \(G\ge\max(s_1,s_2)\), no two different remainders in the displayed ranges can be congruent mod \(G\); otherwise the upper bound \(s_1(s_2/G+1)\) for the number of compatible pairs gives ratio \(1+G/s_2\le3\) for large \(X\).

Fix \(Y=X^{1/10}\). The degree bound (6) and the count of pairs of distinct moduli having gcd \(>Y\) give product intensity \(O(H^4 X^{-2+o(1)}/Y)=o(\lambda_K^2)\) for disjoint ordered edge pairs with at least one cross gcd \(>Y\). The needed count is at most \(\sum_{Y<g\le H}O((H/g)^2)\ll H^2/Y\): both moduli being divisible by \(g\) and distinct forces the range length to be at least \(g\). Each such pair of cross endpoints \(a,c\) can be weighted by the product of their degree bounds from (6), and there are only four choices for which cross endpoints are used. For all remaining pairs, use
\[
G=\operatorname{lcm}\bigl((a,c),(a,d),(b,c),(b,d)\bigr)\le Y^4,
\]
verified prime by prime. Equation (7) is then uniform. Thus the complete sum of joint probabilities for disjoint edges colliding at different remainders is \((1+o(1))\lambda_K^2\), uniformly over \(K\) for \(X^{1/3}\le H\le\sqrt X\). Only the **upper** bound on \(\mathbb E[W(W-1)\mid K]\) follows from this; the number of choices of witnessing edges can exceed one if three or more moduli share a residue. We do not use an equality for that factorial moment.

### 4. Deductions and ranges

At \(H\sim ch_X\), (5) gives \(\mathbb E U=o(1)\). Therefore for all but \(o(X)\) choices of \(K\), \(\mathbb E[U\mid K]=o(1)\) (e.g. use the square root of the averaged bound as threshold). On such \(K\), \(\mathbb E[W\mid K]=\lambda_K-o(1)\) by (4), with \(\lambda_K\) uniformly bounded above and below away from zero; by §3, \(\mathbb E[W^2\mid K]\le\lambda_K+(1+o(1))\lambda_K^2\). Cauchy–Schwarz and \(\Pr(W>0\mid K)\le\mathbb E Z\) give (2).

Suppose \(H/h_X\to\infty\) and initially \(H\le\sqrt X\). We have \(\lambda_K\asymp H^2\log X/X\to\infty\) uniformly. By (5), \(\mathbb E[U/\lambda_K]\ll_\varepsilon H^{1+\varepsilon}/(X\log X)+H^4/(X^2\log X)=o(1)\), using some fixed \(0<\varepsilon<1\). Equation (4) therefore gives \(\mathbb E[W/\lambda_K]=1-o(1)\), while §3 yields \(\mathbb E[(W/\lambda_K)^2]\le1+o(1)\). Thus \(W/\lambda_K\to1\) in \(L^2\); using (4) again gives \(Z/\lambda_K\to1\) in \(L^1\), and \(\Pr(W>0)\to1\). If \(H>\sqrt X\), restrict to the shortened window of size \(\lfloor\sqrt X\rfloor\). Uniform residues mod the full lcm project to uniform residues mod the shorter lcm, and a collision in the shorter window is still a collision in the full one. This proves the unconditional-in-H supercritical assertion. The individual-\(K\) threshold in the supercritical case is guaranteed in probability over \(K\), not for every starting \(K\).

**Optional finite integer interval version (same mathematics).** Replace the full-period distribution by a uniform integer from any interval of \(T\) consecutive integers, with a common length \(T\) such that \(T/X^4\to\infty\), allowing the starting position to depend on \(K\). In an event involving a single collision pair or a triple at a common remainder there are \(O(X)\) relevant residue classes; replacing uniform residue weights by interval frequencies therefore costs \(O(X/T)\) per event by floors. For disjoint edges at different common remainders there are at most \(O(X^2)\) relevant classes, costing \(O(X^2/T)\). In the range \(H\le\sqrt X\), aggregate errors are respectively \(O(H^2X/T)\), \(O(H^3X/T)\), \(O(H^4X^2/T)\), all \(o(1)\). These vanish at the pair/triple/second-moment scales used above. The shorter subwindow again gives the supercritical result for larger \(H\). This requires no assertion about the period itself or an efficient simulation of it, and does not cover uniform \(N\) in intervals of length comparable to \(X\).

As a finite check, the pair and triple formulas, different-remainder CRT count, and factorial-moment domination were compared with exact full-period enumeration in 76 small windows (1,520 arithmetic checks). Those computations are not used by the proof.

**Nearest literature located:** The elementary totient divisor identity and gcd-sum sums are classical (see L. Tóth, [A survey of gcd-sum functions](https://cs.uwaterloo.ca/journals/JIS/VOL13/Toth/toth10.pdf), JIS 13 (2010), Article 10.8.1). On distinct asymptotic settings, see Bordellès, [An asymptotic formula for short sums of gcd-sum functions](https://cs.uwaterloo.ca/journals/JIS/VOL15/Bordelles/bordelles11.html), JIS 15 (2012), Article 12.6.8, and J. L. Fernández–P. Fernández, [On the probability distribution of the gcd and lcm of r-tuples of integers](https://arxiv.org/abs/1305.0536), for random \(r\)-tuples. Their settings differ from a single common N in consecutive dependent modulus windows. No direct identical theorem was found in the targeted searches; no claim of comprehensive priority.
