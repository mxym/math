# Quantitative uniform divisor windows: the small-density exponent in Erdős #450

Research note, 1 December 2026. Author checked.

For an integer \(n\ge 2\), let \(A_n=\{m\ge1:\text{some }d\mid m\text{ satisfies }n<d<2n\}\). For \(T\ge3\) define
\[
 D_n(T)=\sup_{\substack{x\in\mathbb Z_{\ge0}\\h\in\mathbb Z,\ h\ge Tn}}
 \frac{\#(A_n\cap(x,x+h))}{h}.
\]
Logs are natural. Write
\[
 \delta=1-\frac{1+\log\log2}{\log 2}=0.08607\ldots,\qquad
 \eta=\tfrac12-\delta.
\]
Write \(M=\min(n,T)\). There are absolute constants \(c,C>0\) such that whenever \(M\) is sufficiently large,
\[
 \frac{c}{(\log M)^\delta(\log\log M)^{3/2}}
 \ \le\ D_n(T)\ \le\
 \frac{C}{(\log M)^\delta(\log\log M)^\eta}.
 \tag{1}
\]
The lower bound is a direct use of Ford, not a new divisor-density theorem. The new upper bound is simultaneous in \(n,T\) and is uniform in the translate \(x\), without a restriction relating \(x\) to \(n\) or \(h\).

In particular, let \(Y(\varepsilon,n)\) be the least positive integer \(h_0\) such that every integer \(x\ge0\) and every integer \(h\ge h_0\) give at most \(\varepsilon h\) qualifying integers (or infinity if no such \(h_0\) exists). Put \(L=\log(1/\varepsilon)\). For all sufficiently small \(0<\varepsilon<1\) and \(n\ge\exp(C'\varepsilon^{-1/\delta}L^{-\eta/\delta})\), with an absolute sufficiently large \(C'\) and another absolute \(c'>0\),
\[
 \exp\!\left(c'\varepsilon^{-1/\delta}L^{-3/(2\delta)}\right)
 \ \le\ \frac{Y(\varepsilon,n)}{n}\
 \le\ \exp\!\left(C'\varepsilon^{-1/\delta}L^{-\eta/\delta}\right).
 \tag{2}
\]
In particular both the eventual upper and lower factors have the small-\(\varepsilon\) exponent \(1/\delta\) on the double-log scale:
\[
 \lim_{\varepsilon\downarrow0}
 \frac{\log\log(\limsup_{n\to\infty}Y(\varepsilon,n)/n)}{\log(1/\varepsilon)}
 =
 \lim_{\varepsilon\downarrow0}
 \frac{\log\log(\liminf_{n\to\infty}Y(\varepsilon,n)/n)}{\log(1/\varepsilon)}
 =\frac1\delta.
 \tag{3}
\]
This does not assert that the two inner limits coincide, does not determine the loglog correction in (1), and does not claim (2) when \(n\) is too small compared with the stated function of \(1/\varepsilon\).

**Relation to prior work.** [Erdős Problem 450](https://www.erdosproblems.com/450), from Erdős–Graham, p. 89, does not specify the quantifier on the translate; we use the every-translate, all-larger-length formulation in [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/450.lean). [Colin Snyder's linear-scale argument](https://www.starfleetmath.com/solutions/84485327-f75e-4876-a9de-651a67efe31a), with a [pinned Lean statement and proof](https://github.com/williamjblair/lean-proofs/blob/4f915a323443bfb1709a6805a013812016dca88a/starfleet/erdos-450/Research/TuranAnswer.lean), already gives the sharp order \(\Theta_\varepsilon(n)\) for fixed \(0<\varepsilon<1\) and an upper constant using a full prime-square period with reciprocal prime sum \(>152/\varepsilon\). We retain its two-level divisor/quotient score. The changes are to count *both* low-score factors jointly, dominate each short-window histogram by its independent small-prime model using an upper-bound sieve, use matching tilted tail exponents, and dominate the high-score event by a short-divisor first-crossing decomposition instead of a full prime-square period. The uniform lower bound comes from [Ford, Ann. of Math. 168 (2008), Corollary 2](https://annals.math.princeton.edu/wp-content/uploads/annals-v168-n2-p01.pdf#page=6). Ford's own short-interval theorem is not being applied to arbitrary translates here.

## 1. An upper-bound sieve on a translated interval

For real \(Z\ge3\), any subset \(\mathcal P\) of the primes at most \(Z\), and any real interval \(I\) of length \(R\ge Z^6\), one has
\[
 \#\{v\in I\cap\mathbb Z:\ p\nmid v\text{ for every }p\in\mathcal P\}
 \ll R\prod_{p\in\mathcal P}(1-1/p)
 \tag{4}
\]
with an absolute constant, independent of the position of \(I\) and of the subset \(\mathcal P\). Here and below the formula holds for open intervals; changing one endpoint convention at most changes a counting error by 1.

Here is a short justification of this standard Selberg upper bound. Let \(\mathcal D\) consist of squarefree integers at most \(Z\) with prime factors in \(\mathcal P\), and let \(G=\sum_{d\in\mathcal D}1/\varphi(d)\). For weights \(\lambda_d\) supported on \(\mathcal D\), choose by finite Möbius inversion
\[
 \sum_{\substack{d\in\mathcal D\\a\mid d}}\frac{\lambda_d}{d}
 =\frac{\mu_{\mathrm{Mob}}(a)}{\varphi(a)G}\qquad(a\in\mathcal D).
\]
This gives \(\lambda_1=1\), and for every \(d\in\mathcal D\), inversion and multiplicativity give
\[
 \frac{|\lambda_d|}{d}
 \le \frac{1}{G\varphi(d)}
      \sum_{\substack{b\le Z/d\\(b,d)=1\\b\in\mathcal D}}\frac1{\varphi(b)}
 \le\frac1{\varphi(d)} .
\]
Square the weight sum over divisors \(d\mid v\) to majorize the sifted indicator. The integer count for each \([d,e]\) has error at most 2; the total error is \(O(Z^4)\) since \(|\lambda_d|\le d\). The main term is
\[
 R\sum_{d,e\in\mathcal D}\frac{\lambda_d\lambda_e}{[d,e]}
 =R\sum_{a\in\mathcal D}\varphi(a)
   \left(\sum_{\substack{d\in\mathcal D\\a\mid d}}\frac{\lambda_d}{d}\right)^2
 =R/G,
\]
using \((d,e)=\sum_{a\mid(d,e)}\varphi(a)\). To bound \(G\), for a fixed sufficiently small absolute \(a_0>0\), independently include each prime \(p\in\mathcal P\) with \(p\le Z^{a_0}\) with probability \(1/p\). By the standard bound \(\sum_{p\le v}(\log p)/p\ll\log v\), the expected log of their product is at most \(\tfrac12\log Z\), for all sufficiently large \(Z\). Markov's inequality shows that the product is at most \(Z\) with probability at least \(1/2\). The probability of a given selected product \(d\) is \(\varphi(d)^{-1}\prod_{p\in\mathcal P,\,p\le Z^{a_0}}(1-1/p)\). This lower bounds \(G\) by half the inverse product over those primes. The Mertens product estimate on all primes in \((Z^{a_0},Z]\) gives \(G^{-1}\ll\prod_{p\in\mathcal P}(1-1/p)\), uniformly in \(\mathcal P\). Finally the product is \(\gg 1/\log Z\), so the \(O(Z^4)\) error is absorbed for \(R\ge Z^6\). Bounded \(Z\) can be absorbed in the absolute constant.

## 2. Local score domination with bounded products

Define
\[
 U(v)=\sum_{p\le Z}\mathbf1_{p\mid v},\qquad
 W(v)=\sum_{p\le Z}(\mathbf1_{p\mid v}+\mathbf1_{p^2\mid v}),\qquad
 \mu=\sum_{p\le Z}\frac1p.
\]
Choose
\[
 Z=\exp\!\left(\frac{\log M}{100\log\log M}\right),\qquad
 b=1/\log2,\qquad J=\lfloor b\mu\rfloor.
\]
By Mertens, \(J+2\le 2\log\log M\) for large enough \(M\). In particular \(Z^{J+2}\le M^{1/50}\) and \((M/2)Z^{-(J+2)}\ge Z^6\). Let \(\mathcal U\) have the independent Bernoulli-sum law with parameters \(1/p\) at primes \(p\le Z\). We claim that for every interval \(I\) of length \(R\ge M/2\) and each integer \(0\le j\le J\),
\[
 \#\{v\in I\cap\mathbb Z: U(v)=j\}
 \ll R\,\mathbb P(\mathcal U=j).
 \tag{5}
\]
To prove this, fix the set \(B\) of exactly \(j\) of the primes \(p\le Z\) dividing \(v\) and put \(e=\prod_{p\in B}p\). In \(v=e w\), the remaining primes are exactly the ones to exclude from \(w\). For our range, \(e\le Z^J\), so \(R/e\ge Z^6\). By (4) the contribution is bounded by a constant times
\[
 \frac{R}{e}\prod_{\substack{p\le Z\\p\notin B}}(1-1/p).
\]
Summing over \(B\) gives (5) with the *exact* Bernoulli-sum probabilities times the same absolute constant. This step doesn't claim that the actual integers in the interval satisfy independence.

We can also dominate the high-score event locally, despite the lack of a short period. Let \(\mathcal W\) be the independent sum of contributions at primes \(p\le Z\) taking values \(0,1,2\) with probabilities \(1-1/p,\ 1/p-1/p^2,\ 1/p^2\), respectively. For every interval \(I\) of length \(R\ge M/2\),
\[
 \#\{v\in I\cap\mathbb Z: W(v)>J\}
 \ll R\,\mathbb P(\mathcal W>J).
 \tag{6}
\]
Order the primes increasingly and stop at the first prime where the partial score exceeds \(J\). Each such stopped pattern specifies one value \(s_p\in\{0,1,2\}\) at every prime up to and including that first crossing, with total at most \(J+2\). No value is specified after the crossing. The pattern holds exactly when \(v=e w\), \(e=\prod p^{s_p}\) over the specified primes, and \(w\) avoids divisibility by the specified primes with \(s_p=0\) or \(1\). For \(s_p=1\) the avoidance expresses exact valuation one; at \(s_p=2\) only divisibility by \(p^2\) is required. As \(e\le Z^{J+2}\), the normalizing interval for \(w\) has length at least \(Z^6\). Applying (4), the count is bounded by a constant times
\[
 R\left(\prod_{\text{specified }p}p^{-s_p}\right)
  \prod_{\substack{\text{specified }p\\s_p<2}}(1-1/p).
\]
The product after \(R\) is exactly the independent model's probability for this stopped pattern. The patterns are disjoint in that model, and their union is precisely the upper-tail event. Summation proves (6). In particular, no comparison between the window length and \(\prod_{p\le Z}p^2\) is necessary.

## 3. The two score tails and the divisor count

Two elementary bounds for independent variables will be useful. For any fixed tilt \(t>0\) and integer-valued variable \(V\), write \(\mathbb P_t(V=j)=t^j\mathbb P(V=j)/\mathbb E(t^V)\). Under such a tilt, a sum of independent variables remains a sum of independently tilted variables. If the summands have values in \(\{0,1,2\}\) and the sum of their tilted \(\mathbb P_t(0)\mathbb P_t(1)\) is \(\gg\mu\), then
\[
 \sup_j\mathbb P_t(V=j)\ll \mu^{-1/2}.
 \tag{7}
\]
Indeed their characteristic functions satisfy \(|\mathbb E_t(e^{i\theta V})|\le \exp(-c\mu(1-\cos\theta))\) by multiplying the squared-modulus bounds for the individual variables, and Fourier inversion on \([-\pi,\pi]\) gives (7). Consequently for a fixed \(t<1\), \(\mathbb P(V\le J)\ll\mu^{-1/2}t^{-J}\mathbb E(t^V)\); for fixed \(t>1\), \(\mathbb P(V>J)\ll\mu^{-1/2}t^{-J}\mathbb E(t^V)\). In both cases this follows by summing the appropriate geometric series after the inverse tilt.

Let \(S=\mathcal U_1+\mathcal U_2\) for independent copies of \(\mathcal U\). Taking \(r=b/2<1\), its moment is
\[
 \mathbb E(r^S)=\prod_{p\le Z}(1+(r-1)/p)^2
 =\exp(2(r-1)\mu+O(1)).
\]
Each tilted Bernoulli term has \(\mathbb P_r(0)\mathbb P_r(1)\asymp1/p\), including the small primes after adjustment of the absolute constants. By (7) and the geometric bound,
\[
 \mathbb P(S\le J)\ll \mu^{-1/2}\exp(-\delta\mu).
 \tag{8}
\]
Here \(2-b+b\log(b/2)=\delta\). For the independent law \(\mathcal W\) of (6), take tilt \(b>1\). Its moment is
\[
 \mathbb E(b^{\mathcal W})
 =\prod_{p\le Z}(1+(b-1)/p+(b^2-b)/p^2)
 =\exp((b-1)\mu+O(1)).
\]
Again the tilted products of the probabilities at 0 and 1 are \(\asymp 1/p\). Since \(1-b+b\log b=\delta\), the other geometric bound gives
\[
 \mathbb P(\mathcal W>J)\ll \mu^{-1/2}\exp(-\delta\mu).
 \tag{9}
\]
The two exponents coincide because \(b\log 2=1\); all constants here are absolute. Integer rounding in \(J=\lfloor b\mu\rfloor\) changes tilt factors by at most a fixed factor.

Now consider any window \((x,x+h)\) in the supremum \(D_n(T)\). Using (6) and (9) with interval length \(h\), the count of all \(m\) with \(W(m)>J\) is \(O(h\mu^{-1/2}\exp(-\delta\mu))\).

For every factorization \(m=dk\), each prime \(p\le Z\) that divides both \(d\) and \(k\) contributes twice to \(W(m)\); a prime dividing exactly one contributes at least once. Thus \(U(d)+U(k)\le W(m)\). Any qualifying \(m\) with \(W(m)\le J\) therefore yields a pair \(n<d<2n,\ x/d<k<(x+h)/d,\ U(d)+U(k)\le J\). Overcount by all pairs. For each \(d\) the quotient interval has length \(h/d\ge T/2\), and the divisor interval has length \(n\ge M\). Both lengths are at least \(M/2\). Using (5) first on \(k\), and then on \(d\) with \(1/d\le1/n\), gives
\[
 \begin{split}
 \#\{m\in A_n\cap(x,x+h): W(m)\le J\}
 &\ll h \sum_{j+j'\le J}
        \left(\sum_{\substack{n<d<2n\\ U(d)=j}}\frac1d\right)
        \mathbb P(\mathcal U=j')\\
 &\ll h\,\mathbb P(S\le J).
 \end{split}
\]
This uses only a position-uniform bound on the quotient interval for each separately chosen \(d\), not independence between its actual contents and \(d\). Combining (8)–(9) and using
\(\mu=\log\log Z+O(1)\) proves the upper half of (1), since
\[
 \mu^{-1/2}e^{-\delta\mu}
 \ll (\log M)^{-\delta}(\log\log M)^{\delta-1/2}.
\]

## 4. Lower bound and inversion

Take \(h=\lceil Tn\rceil\), \(x=0\), and use only divisors in \((n,3n/2]\). Ford's notation \(H(X,y,z)\) counts integers \(m\le X\) having some divisor in \((y,z]\). His Corollary 2, at \(X=h-1,\ y=n,\ c=3/2\), gives
\[
 \#(A_n\cap(0,h))\ge H(h-1,n,3n/2)
 \gg \frac{h}{(\log M)^\delta(\log\log M)^{3/2}},
\]
because \((h-1)/n=T+O(1/n)\) and \(\min(n,(h-1)/n)+3\asymp M\). The strict divisor and interval endpoints are respected. If a positive translate is required, shift by a positive multiple of \(\operatorname{lcm}(n+1,\ldots,2n-1)\); all qualifying statuses agree. This proves the lower half of (1).

For any fixed \(\beta\), substitute \(\log T=a\varepsilon^{-1/\delta}L^{-\beta/\delta}\) as \(\varepsilon\downarrow0\). Then
\[
 (\log T)^{-\delta}(\log\log T)^{-\beta}
 = (1+o(1))\,a^{-\delta}\delta^\beta\,\varepsilon .
\]
Take \(\beta=3/2\) with small enough \(a>0\) in the lower bound (1), so there is a window of length at least \(Tn\) violating the threshold. Take \(\beta=\eta\) with large enough \(a\) in the upper bound (1), so every such window meets the threshold. In both applications \(n\ge T\) suffices, so \(M=T\). The integer rounding in \(\lceil Tn\rceil/n\) can be absorbed by enlarging the fixed upper constant. The resulting (2) implies (3).

## Finite bookkeeping checks

For \(p\in\{2,3,5,7\}\), the exact histograms of \(U\) modulo \(210\), \(W\) modulo \(44{,}100\), and \(U_1+U_2\) over the \(210^2\) ordered residue pairs were recomputed directly and compared with the corresponding product-polynomial coefficients. For each of the eight possible nontrivial cutoffs \(0\le J<8\), the total probability and each of the 120 distinct stopped patterns across these cutoffs were independently checked against the whole \(44{,}100\)-residue period. In addition, \(U(d)+U(k)\le W(dk)\) was checked for every \(1\le d,k<500\), all 249,001 ordered pairs. These verify only the finite score and CRT bookkeeping; the uniform estimates and their asymptotic inversion use the proofs above.
