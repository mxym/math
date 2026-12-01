# A three-band height bound for large totient-fibre ratios

This author-checked note improves the height bound of the [prime-support stability and two-band collision manuscript](https://github.com/mxym/math/blob/67df19c63899e42f3ef0c6c32ebda5cab2393cfb/research/euclidean-tensor-geometry/theoretical-cryptography/totient-fibre-additive-window-and-support-stability.md). The first-order result is Liam Price and GPT-5.5 Pro, [*Totient Fibre Extremes*, Theorem 2.1](https://github.com/Shashi456/erdos-formalizations/blob/main/Erdos/P694/proof.tex). The only new claim here is the following unconditional lower bound on the secondary difference, not its limit, not an optimal constant:
\[
 \liminf_{X\to\infty}\bigl(R(X)-e^\gamma\log\log X\bigr)
 \ \ge\ -e^\gamma\log\bigl(2+\log(19/10)\bigr),
 \qquad
 R(X)=\max_{\phi(a)=\phi(b)\le X}b/a .
 \tag{1}
\]
The height constant \(2+\log(19/10)=2.641853\ldots\) improves \(17/5\) in the companion note and \(19/5\) from its one-prime construction with Chang's input. The improvement has two distinct ingredients: count only the correction *radical* outside the large preimage's initial support, and assign an intermediate band of factors using many primes all at a single scale. The support stability and first-order attribution in the companion note remain unchanged.

We use [Chang, Corollary 11](https://arxiv.org/pdf/1201.0299) for the smooth modulus, classical Bombieri–Vinogradov (e.g. [Fouvry–Iwaniec, (1)](https://people.math.ethz.ch/~kowalski/fouvry-iwaniec-on-a-theorem.pdf)), the [Montgomery–Vaughan Brun–Titchmarsh bound](https://doi.org/10.1112/S0025579300004708), and PNT/Mertens. Section 2 gives a self-contained elementary sieve proof of the auxiliary two-linear-forms upper bound; the bound itself is a standard upper-sieve estimate.

## 1. The height only pays for primes outside the support

Use the notation \(P_0=\prod_{p\le y}p,\ A_0=\phi(P_0)\), \(e_r=v_r(A_0)\), with \(r\) prime. As before \(P\) is a subproduct of \(P_0\) after deleting the primes \(p\) such that \(p-1\) is divisible by a bad \(r\); the total reciprocal cost of the omissions is \(o(1/\log y)\), and hence \(\log A=(1+o(1))y\) for \(A=\phi(P)\). The preimage input \(a_0\) is a squarefree product of distinct chosen primes all \(>y\) with \(A\mid\phi(a_0)\) and \((a_0,\phi(a_0))=1\). Let \(t=\phi(a_0)/A\) and \(Q=\prod_{r\mid t,\ r\nmid P}r\). The exact equal-totient construction from the companion note gives \(a=a_0Q,\ b=PtQ\), and
\[
 b/a=(P/A)\bigl(\phi(a_0)/a_0\bigr),\qquad
 n:=\phi(a)=\phi(b)=\phi(a_0)\phi(Q).
 \tag{2}
\]
Previously one used \(\phi(Q)\le t\). Here keep the sharper \(\log\phi(Q)\le\log Q\). Any prime \(\le y\) in \(Q\) is one deliberately omitted from \(P\), so their distinct log-mass is \(o(y)\): its sum is bounded by \(y\log y\) times the reciprocal cost. This remains true irrespective of their exponents in \(t\).

Let \(q_0\equiv1\bmod S\) denote the single Chang prime for the small-factor part \(S\) of \(A_0\). Then the log-mass of all primes \(>y\) contributed to \(Q\) by \(q_0-1\) is at most \(\log(q_0-1)-\log S\), since \(S\) is \(y\)-smooth. Other assigned primes \(q\) contribute nothing from their predecessors if \(q-1\) is \(y\)-smooth. For a large band with \(r\in[T,2T)\) and \(q\in[T^{2+\delta},2T^{2+\delta}]\), \(q-1\) is smooth if \(2T^{1+\delta}\le y\), because it is \(r\) times an integer at most \(2T^{1+\delta}\) and \(r\le y\). If the condition fails then \(r\ge T>(y/2)^{1/(1+\delta)}>y^{1-2\delta}\) for large \(y\). This exceptional top band has little total log-demand:

## 2. A uniform bound for the top band

For fixed \(0<\delta<1/10\),
\[
 \sum_{r>y^{1-2\delta}} e_r\log r \ll \delta y + y/\log y.
 \tag{3}
\]
The absolute constant is independent of \(\delta\) in this range for sufficiently large \(y\). Indeed \(r^2>y\), so \(e_r\) counts prime \(p\le y\) of form \(p=kr+1\). Then \(k\le y^{2\delta}\), and it suffices to use the uniform bound
\[
 \#\{r\le U:\ r,\ kr+1\text{ prime}\}\ll
  \frac{k}{\phi(k)}\,\frac{U}{(\log U)^2}
 \quad(k\ge1,\ U\ge 3)
 \tag{4}
\]
with \(U=y/k\). The result follows from \(\log U\ge(1-2\delta)\log y\) and
\[
 \sum_{k\le K}\frac1{\phi(k)}
 =\sum_{d\le K}\frac{\mu^2(d)}{d\phi(d)}
    \sum_{m\le K/d}\frac1m
 \ll 1+\log K,
\]
using \(k/\phi(k)=\sum_{d\mid k}\mu^2(d)/\phi(d)\) and convergence of the outer positive Euler product.

Here is a proof of (4) with constants independent of \(k\). Use only primes \(3\le p\le z=U^{\eta_0}\) with a small fixed \(\eta_0>0\) chosen below. Apart from \(r\le z\), two prime values imply that none of these primes divides \(r(kr+1)\); the number of forbidden classes at \(p\) is \(\nu_p=2\) if \(p\nmid k\), and \(1\) otherwise, because \(0\) and \(-k^{-1}\) are distinct when both exist. The independent model density
\[
 V=\prod_{3\le p\le z}(1-\nu_p/p)
 \ll \frac{k/\phi(k)}{(\log z)^2}
\]
follows by factoring \((1-2/p)\) for every prime, whose product is \(O(1/\log^2 z)\) via Mertens and convergence of the quadratic error. When \(p\mid k\), the ratio \((1-1/p)/(1-2/p)\) is \(p/(p-1)\) times \(1+1/(p(p-2))\), with the latter giving an absolutely bounded product.

For a self-contained comparison with the arithmetic count, split the primes into \((z^{2^{-i-1}},z^{2^{-i}}]\cap[3,z]\), \(i\ge0\). The sum \(\sum\nu_p/p\) in each block is bounded by an absolute \(C\), by Mertens for \((v,v^2]\) and a fixed bound for the last clipped block. Since \(\nu_p/p\le2/3\), the block survival product is \(\ge e^{-3C}\). In each block use even Bonferroni truncation at order \(K_0+2i\) with \(K_0\) fixed sufficiently large and even. It is a pointwise nonnegative upper polynomial, and its relative expected error is at most
\[
 e^{3C}\frac{C^{K_0+2i+1}}{(K_0+2i+1)!}.
\]
The sum can be made \(\le\log 2\), so the product upper polynomial has expectation at most \(2V\). Its distinct squarefree monomial moduli satisfy \(\log d\le(2K_0+4)\log z\) (each prime subset is unique). Choose \(\eta_0\) sufficiently small that \(d\le U^{1/8}\). Each monomial contributes \(U\prod_{p\mid d}\nu_p/d+O(\prod_{p\mid d}\nu_p)\) by CRT, and \(\prod\nu_p\le d\); summing errors over \(d\le U^{1/8}\) costs \(O(U^{1/4})\). The omitted \(r\le z\) cost \(O(z)\). Both are absorbed in the right side of (4) for large \(U\), and a fixed enlargement handles the finite remainder. This proves (4), hence (3).

Each prime \(q\) in the large band for a factor \(r\) has \(\log q\le(2+\delta)\log r+\log 2\). Thus all requests from the exceptional top band combined can contribute at most \(O(\delta y)+o(y)\) to \(\log Q\), by (3), even when the same correction prime occurs in several predecessors. We conclude
\[
 \log Q\le (\log(q_0-1)-\log S)+O(\delta y)+o(y)
 \tag{5}
\]
if the additional medium-band predecessors are \(y\)-smooth. With the original two bands, \(\log S=(1/2+O(\epsilon))y+o(y)\), \(\log q_0\le(12/5+o(1))\log S\), and \(\sum_{\rm large}\log q\le(1+O(\epsilon))y+o(y)\). Thus (2) and (5) alone improve the height constant to \(29/10\), by sending \(\epsilon,\delta\) to zero after \(y\to\infty\).

## 3. Medium factors handled at one prime scale

Fix a constant \(0<h<1/2\) (later \(h=5/19\)). Choose \(0<\epsilon<1/100\) sufficiently small in terms of \(h\), a large-band parameter \(0<\delta<\epsilon\), and \(\xi=2\epsilon+\delta/4<h\). Use three ranges of factor primes:
\[
 r\le y^h,\qquad y^h<r\le R_0:=y^{1/2+\epsilon},\qquad r>R_0.
\]
For the first range take \(S\) to be the \(y^h\)-smooth part of \(A_0\), then \(\log S=hy+o_h(y)\). This follows by the same weighted Bombieri–Vinogradov sum in the companion note for \(r^j\le y^{1/2-\epsilon}\), since every \(r\le y^h\) is included at \(j=1\) (choose \(\epsilon<1/2-h\)), and the remaining prime powers \(j\ge2\) cost \(o(y)\) from \(\sum \log r/r^j<\infty\). Take \(q_0\equiv1\bmod S,\ \log q_0\le(12/5+o(1))\log S\) by Chang. It is exponential in \(y\). For the third range use the same large-band assignment of the companion note with \(Z=T^{2+\delta}\), avoiding all \(q\mid q_0-1\), and the same bad-factor estimates. Its cost bound depends on the full \(R_0\)-smooth part \(S_0\) of \(A_0\), rather than just \(S\):
\[
 \sum_{\rm large}\log q\le (2+\delta)(\log A_0-\log S_0)+o(y)
 \le(1+O(\epsilon))y+o(y)
\]
because \(\log S_0\ge(1/2-\epsilon)y+o(y)\).

For each medium \(r\), use candidates \(q\in[Z_M,2Z_M]\), where \(Z_M=y^{1+\xi}\), satisfying \(q\equiv1\bmod r\) and \(q\nmid q_0-1\). The modulus range \(r\le R_0\) fits Bombieri–Vinogradov at both endpoints, since \(1/2+\epsilon<(1+\xi)/2\). Apply the BV sum to each dyadic \(r\)-bin \([T,2T)\) in the medium range. As in the previous proof the guaranteed pre-deletion degree is \(\gg Z_M/(T\log y)\), except for \(O_{\epsilon,\delta,M}(T/(\log y)^M)\) bad \(r\) for any fixed \(M\). Every \(q\) in the candidate interval is adjacent to at most \(D_h=O_h(1)\) distinct medium \(r\)'s, as their product divides \(q-1<2y^{1+\xi}\) and each exceeds \(y^h\). Deleting \(q\mid q_0-1\) deletes \(O(y/\log y)\) candidates over the whole interval, costing at most \(D_h\) adjacencies per deleted \(q\). Thus only \(O_h(yT/Z_M)\) further bad \(r\)'s in a given dyadic bin can lose half the guaranteed degree. For nonbad \(r\), the remaining degree exceeds \(D_h e_r\) eventually, since
\[
 e_r=\sum_{j\ge1}\pi(y;r^j,1)\le\sum_{j\ge1} y/r^j
 \le 2y/T
\]
and \(Z_M/y=y^\xi\) dominates \(\log y\). Hall's theorem, applied now *globally across the medium range*, with \(e_r\) requests per \(r\) and candidate overlap \(D_h\), assigns every request a distinct prime. Using independently one Hall matching per medium dyadic bin would not be justified because those bins share the candidate interval.

The bad medium factors add a negligible reciprocal cost for the deleted original primes. Each bad \(r\) costs \(\le(1+\log y)/r\) in reciprocal weight of all \(p\le y,\ p\equiv1\bmod r\), so summing the two bad-factor bounds over \(O(\log y)\) medium bins gives
\[
 O_h\big((\log y)^{2-M}+y^{-\xi}(\log y)^2\big)=o(1/\log y)
\]
for \(M>4\). Add the same \(o(1/\log y)\) cost of the companion note for bad large factors. Use \(P\) with those primes \(p\) removed and \(A=\phi(P)\); as before \(P/A=e^\gamma\log y+o(1)\) and \(\log A=(1+o(1))y\).

To cost the medium assignments, we need their total unweighted demand. For \(y^h<r\le D:=y^{1/2-\epsilon}\), the \(j=1\) terms sum by BV to
\[
 \pi(y)\sum_{y^h<r\le D,\ r\text{ prime}}\frac1{r-1}
 +o(y/\log y)
 =\frac{y}{\log y}\left(\log\frac{1/2-\epsilon}{h}+o(1)\right).
\]
All \(j\ge2\) terms on the whole medium range cost \(O(y^{1-h})=o(y/\log y)\) by the trivial bound and the reciprocal-square integer tail. The remaining \(j=1\) terms \(D<r\le R_0\) cost \(O(\epsilon y/\log y)+o(y/\log y)\) by Brun–Titchmarsh and Mertens on that fixed power-width interval. Each medium prime costs \(\log q\le(1+\xi)\log y+\log 2\), so their total contributes at most
\[
 \left(\log\frac{1/2}{h}+O_h(\epsilon)\right)y+o_{h,\epsilon,\delta}(y).
 \tag{6}
\]
Moreover \(q-1\) is \(y\)-smooth as \(q-1=r k\) with \(k\le 2y^{1+\xi-h}<y\) and \(r\le R_0<y\).

## 4. Cross-divisibility and final constant

Keep all assigned primes distinct. The medium and large candidate intervals are separate for large \(y\), because the least large value is
\(R_0^{2+\delta}=y^{1+2\epsilon+\delta/2+\epsilon\delta}\), which is \(>2Z_M\) as \(\xi=2\epsilon+\delta/4\). The Chang prime \(q_0\) is larger than them all. No selected prime divides \(q_0-1\) by the deletion rule. Within the medium interval, \(q\mid q'-1\) would imply \(q'-1=q\) since \(q'-1<2Z_M\le2q\); this is impossible as \(q\) is odd and \(q'-1\) even. No larger-group prime divides any medium predecessor by size. Conversely a medium prime dividing a large predecessor \(q'-1\) would give \(q\le(q'-1)/r'\le 2y^{1+\delta}\) because its assigned \(r'\le y\) is a distinct prime. This is impossible for \(q\ge Z_M\) since \(\xi>\delta\). Large-to-large division is excluded as before by the same cofactor inequality and their minimum size. Thus for their full product including \(q_0\),
\((a_0,\phi(a_0))=1\). The divisibility \(A\mid\phi(a_0)\) follows separately from full small-part supply via \(S\), full original demands for good medium and large factors, and deletion from \(P\) of all original primes feeding any bad factor. Every selected prime exceeds \(y^{1+c_\epsilon}\) for a fixed \(c_\epsilon>0\) and their total count is \(O_h(y/\log y)\) (each contributes to a request for \(r>y^h\) and \(\sum e_r\log r=\log A_0\)). Therefore \(\phi(a_0)/a_0=1+o(1/\log y)\) as in the companion proof. Equation (2) gives the ratio \(e^\gamma\log y+o(1)\) exactly at the additive scale.

Finally (5) now applies since the medium predecessors are smooth. Using (6) and the large-band cost, we get
\[
 \log n
 \le (19/5+o(1))\log S
      +\sum_{\rm medium}\log q+\sum_{\rm large}\log q
      +O(\delta y)+o(y)
 \le \left[1+\frac{19}{5}h+\log\frac1{2h}+O_h(\epsilon)\right]y
      +o_{h,\epsilon,\delta}(y).
\]
The displayed constant without the \(O_h(\epsilon)\) is minimized at \(h=5/19\), by derivative \(19/5-1/h\) and strictly positive second derivative. It equals \(2+\log(19/10)\). Given a fixed height slack \(\eta>0\), choose sufficiently small fixed \(\epsilon,\delta\) in terms of it, then take \(y=\log X/(2+\log(19/10)+\eta)\). As \(X\to\infty\) the height is at most \(X\), and the ratio is \(e^\gamma\log\log X-e^\gamma\log(2+\log(19/10)+\eta)+o(1)\). Finally \(\eta\downarrow0\) proves (1). No hypothesis about the least prime in any individual large-prime progression beyond BV's average was used; bad classes were explicitly balanced by loss of original support.
