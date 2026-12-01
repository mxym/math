# A critical lower bound for integers without close divisors

Research note, December 2026. Unconditional, internally checked, not externally refereed. The claim concerns a lower bound; it does not settle the density-zero question in Erdős Problem 536.

Let
\[
\mathcal E=\{n\ge1:\ d'<2d\ \text{never holds for distinct divisors }d<d'\text{ of }n\},
\quad
a=\frac{1}{\log 3},
\quad
\beta=1-a+a\log a=0.00415475149\ldots .
\]
All logarithms are natural. We prove that for every sufficiently large real \(X\),
\[
\#\{n\in (X/2,X]\cap\mathcal E:n\ \text{squarefree}\}
\gg
\frac{X}{(\log X)^\beta(\log\log X)^3}.                                   \tag{1}
\]
In fact the proof supplies the slightly stronger denominator
\((\log X)^\beta(\log\log X)^{3-3\beta/2}
(\log\log\log X)^{2(1-\beta)}\).
Consequently the extremal function \(F(3,X)\) of [Erdős Problem 536](https://www.erdosproblems.com/536) satisfies the same lower bound. The constructed subfamily has a common number of prime factors at each \(X\); the displayed lower bound is not an asymptotic formula.

## 1. Comparison with the preceding results

Erdős, [*Some Extremal Problems in Combinatorial Number Theory*](https://combinatorica.hu/~p_erdos/1970-21.pdf#page=5), pp. 124–127, uses comparability of pairwise coprime divisors to give the positive-density construction for four equal pairwise least common multiples. He counts three close factors and a residual factor in the proof of his Theorem 1. For three equal least common multiples, the analogous exceptional-set construction uses two close factors, as in section 5 below.

The exponent \(\beta\) is not new. André Stef's [1992 doctoral thesis](https://docnum.univ-lorraine.fr/public/SCD_T_1992_0130_STEF.pdf) concerns precisely this exceptional set. Tenenbaum's survey [*Some of Erdős' unconventional problems in number theory, thirty-four years later*](https://arxiv.org/pdf/1908.00488), equation (8), and Stef–Tenenbaum's [*Inversion de Laplace effective*](https://tenenb.perso.math.cnrs.fr/PPP/ILE.pdf), (2.6), record the global lower bound \(X/(\log X)^{\beta+o(1)}\). The latter identifies the relevant count of prime factors near \(\log\log X/\log 3\). The university copy of Stef's dissertation is a scan; the comparison to the stated \(o(1)\) bound here is to those accessible published formulations. No priority claim is made about any sharper version that may occur in the full thesis. The explicit power of \(\log\log X\), last-half interval, and squarefree condition are the precision addressed here. The separate question about averages of unit fractions in [Sawin, arXiv:2607.15419](https://arxiv.org/abs/2607.15419) also begins from this exceptional set but eventually uses a different condition.

On #536 itself, Abbott–Gardner's [*An extremal problem in number theory*](https://doi.org/10.4153/CMB-1967-015-8) (1967), display (11), pp. 176–177, treats the lower bound via products of a small and a large prime. A more recent randomized rainbow construction and an announcement of a smaller exponent appear in the [problem discussion](https://www.erdosproblems.com/forum/thread/536?order=oldest). The proof here does not use those sketches; it also makes no claim on upper bounds for #536.

## 2. The critical product probability and a ballot estimate

Put \(L=\log X\), \(T=\log L\), and \(B=\log T\). Fix a sufficiently large absolute constant \(C_0\) (chosen after the absolute constants in the proof), and let
\[
Y=\exp(L/(100B)),\qquad Y_0=Y^{1/T},
\qquad M=\exp(C_0T^{3/2}B).
\]
For fixed \(C_0\) and large enough \(X\), \(2<M<Y_0<Y\).
For \(M\le z\le Y\) set
\[
A(z)=\sum_{M<p\le z}\log(1+a/p),\qquad U=A(Y),\qquad K=\lfloor U\rfloor .
\]
Mertens' prime sum and \(\sum_p p^{-2}<\infty\) give, uniformly for these endpoints,
\[
A(z)=a\log\frac{\log z}{\log M}+O(1),\qquad
U-A(z)=a\log\frac{\log Y}{\log z}+O(1),\qquad U\sim aT.                  \tag{2}
\]
The bounded errors are absolute; the lower threshold for \(X\) in the final equivalent can depend on the fixed \(C_0\).

Let \(N(t)\) be a homogeneous Poisson process of rate one on \([0,U]\). In ascending prime order, partition its time interval into consecutive half-open intervals of lengths \(\lambda_p=\log(1+a/p)\) for \(M<p\le Y\). Include \(p\) in \(m\) if its interval contains at least one point. Endpoint conventions on the intervals have no effect, since there are almost surely no points at any deterministic endpoint. Then \(m\) is squarefree with independent prime inclusions of probability \(a/(p+a)\); its exact mass at an integer \(m\) with this support restriction is \(e^{-U}a^{\omega(m)}/m\).

Consider
\[
\mathscr B=\{N(U)=K,\quad N(t)\le t+1\text{ for all }0\le t\le U\}.
\]
We have \(\mathbb P(\mathscr B)\gg T^{-3/2}\). Indeed \(\mathbb P(N(U)=K)\gg U^{-1/2}\) by Stirling's formula. Given that total, split \([0,U]\) into \(K\) equal time slots. Their counts \(c_1,\ldots,c_K\) are exchangeable and sum to \(K\). In every realization, some cyclic shift has \(\sum_{i=1}^j c_i\le j\) for all \(j\): start after a maximum partial sum of \(c_i-1\) and use the zero sum. Each shift has the same distribution, so the probability in the original order is at least \(1/K\). In slot \(j\), the count is at most \(j\) and the time is at least \((j-1)U/K\ge j-1\), which implies the continuous-time barrier. Thus for large \(X\) we may fix an absolute \(c_1>0\) with \(\mathbb P(\mathscr B)\ge c_1T^{-3/2}\).

We need one upper bound that keeps the condition on the endpoint. If a prefix is fixed through a time \(u\in[0,U]\), then **uniformly over the prefix**,
\[
\mathbb P(\mathscr B\mid \text{prefix through }u)\ll (1+U-u)^{-1}.          \tag{3}
\]
To see this, let \(V=U-u\). On \(\mathscr B\) the final count is prescribed, and for each integer \(1\le j\le V\), the last \(j\) units have at least \(j-1\) points: \(K-N(U-j)\ge j-1-\{U\}\), and the count is integer. For \(V\ge4\), use only \(j\le n=\lfloor V/2\rfloor\). Read the last \(n\) unit-slot counts \(C_i\) in reverse; they are independent \(\mathrm{Pois}(1)\), independent of the fixed prefix. The barrier implies \(\sum_{i\le j}(C_i-1)\ge-1\) for \(j\le n\). The probability of this is \(O(n^{-1/2})\). One short proof starts a Poisson(1) branching queue with two particles and explores one particle per slot, its independent children numbered \(C_i\). The first time that the queue empties is the first hit of \(-2\) by the sum. Extinction is almost sure since the equation \(q=e^{q-1}\) for the extinction probability has the unique solution \(1\) in \([0,1]\). If \(F(z)\) is the total-progeny generating function from one initial particle, \(F=ze^{F-1}\); Lagrange inversion applied to \(F^2\) gives the first-hit probabilities
\[
[z^h]F^2=\frac2h e^{-h}\frac{h^{h-2}}{(h-2)!}\ll h^{-3/2}\quad(h\ge2).
\]
Summing over \(h>n\) proves the asserted survival bound. Conditional on the last \(n\) slots, the still-unused \(V-n\) units of the suffix must have a particular point count for \(N(U)=K\). Their maximum Poisson mass is \(O(V^{-1/2})\), again by Stirling's formula. Multiplying proves (3); for \(V<4\) the claim follows by enlarging the absolute constant. No independence of the full ballot event and the prefix is assumed.

Two events can now be discarded from \(\mathscr B\) at total cost \(o(T^{-3/2})\). The chance that any prime interval has two or more points is \(O(\sum_{p>M}p^{-2})=O(1/M)\). The number of points in the prime intervals for \(Y_0<p\le Y\) is Poisson of mean at most \(2B\) for large \(X\), by (2). The chance this exceeds \(20B\) is \(O(T^{-3})\), by the usual Poisson tail bound \(\mathbb P(Z\ge h)\le(e\,\mathbb E Z/h)^h\) for \(h\ge\mathbb E Z\). Off these events, the product has \(\omega(m)=K\le2T\) and
\[
\log m\le K\log Y_0+(20B)\log Y\le L/4                                   \tag{4}
\]
for large \(X\).

## 3. The close-divisor loss

A pair of close distinct divisors exists if and only if there is a pair of close distinct **coprime** divisors: divide any witness pair by its gcd. With ratio strictly between \(1\) and \(2\), the smaller coprime divisor is not \(1\).

For each integer \(j\ge1\), write \(Z=2^j\) and \(z_j=\min(Y,4Z)\). A coprime pair \(b,c\mid m\) with \(Z\le b<2Z,\ b<c<2b\) consists of two integers in \([Z,4Z]\) whose primes all lie in \((M,z_j]\). Thus \(z_j>M\), and \(bc\) divides the prefix product \(m_j=\prod_{M<p\le z_j,\ p\mid m}p\). On \(\mathscr B\), \(\omega(m_j)\le A(z_j)+1\), including when the intervals have repeated points. Let \(D_j\) be the event that \(m_j\) has such a witness and satisfies this prefix-count inequality. This event depends only on the prefix through time \(A(z_j)\).

Here is the elementary weighted bound used for this event. For \(w=a/3\) let \(g(v)\) be \(w^{\omega(v)}\) on squarefree integers supported in \((M,z_j]\), and zero otherwise (with \(g(1)=1\)). Put \(Q=\prod_{M<p\le z_j}(1+w/p)\). Then
\[
\sum_{v\in[Z,4Z]}\frac{g(v)}v\ll Q/\log Z,\qquad
\sum_v g(v)/v=Q.                                                         \tag{5}
\]
For the inequality, expand \(g(v)\log v=\sum_{p\mid v}g(v)\log p\). Whenever \(g(v)>0\) we may write \(v=up\), then \(g(v)=wg(u)\). Dropping the restrictions on \(p\) only increases the resulting nonnegative sum; the prime Chebyshev bound \(\sum_{p\le t}\log p\ll t\) gives
\[
\sum_{v\le4Z}g(v)\log v\le w\sum_{u\le4Z}g(u)\sum_{p\le4Z/u}\log p
\ll ZQ.
\]
Since \(v\log v\ge Z\log Z\) in the target interval, this proves (5), with a constant independent of the growing cutoffs.

For a witnessing prefix \(m_j=bct\), the exact mass is \(a^{\omega(m_j)}/(m_j e^{A(z_j)})\), and \(a^{\omega(m_j)}\le 3^{A(z_j)+1}w^{\omega(m_j)}\) on \(D_j\). The factors \(b,c,t\) are pairwise coprime because \(m_j\) is squarefree. Sum over all possible witnesses and then drop the restrictions between the factors. By (5) this gives
\[
\mathbb P(D_j)\ll
\frac{3^{A(z_j)+1}}{j^2}
\frac{\prod_{M<p\le z_j}(1+a/(3p))^3}
     {\prod_{M<p\le z_j}(1+a/p)}
\ll \frac{3^{A(z_j)+1}}{j^2}.                                             \tag{6}
\]
The Euler ratio is uniformly bounded since each factor is \(1+O(p^{-2})\). This is the exact first-order cancellation between the two close factors and the unused factor; no constant depending on the number of primes is introduced. Also, \(3^{A(z_j)+1}\ll \log z_j/\log M\ll j/\log M\) by (2) and \(a\log3=1\).

Combining the prefix event with the independent-suffix estimate (3), instead of treating it as independent of the ballot event, gives
\[
\mathbb P(D_j\cap\mathscr B)
\ll \frac{1}{j\log M\, (1+U-A(z_j))}.                                     \tag{7}
\]
For (4) it suffices to exclude witnesses with \(j\le L/\log2\). Those with \(4Z\le M\) cannot occur. For the indices with \(M<4Z\le Y\), (2) gives
\(1+U-A(z_j)\gg 1+\log((\log Y)/((j+2)\log2))\): this follows directly when the logarithm is large, and when bounded one uses \(1+U-A(z_j)\ge1\). Comparing the resulting sum with the integral of
\(\bigl(x[1+\log(H/x)]\bigr)^{-1}\), where \(H=\log Y/\log2\), gives \(O(\log(2+T))\) after removing the \(1/\log M\) factor. Indeed the change of variable \(v=\log(H/x)\) gives an integral of \((1+v)^{-1}\) over \(0\le v\le O(T)\), with the shift of \(j\) by \(2\) and endpoint terms bounded. For the remaining indices \(4Z>Y\), the same sum without the \(1/\log M\) factor is \(O(1+\log(L/\log Y))=O(\log(2+T))\), by a harmonic sum. Thus
\[
\mathbb P\left(\mathscr B\cap
 \bigcup_{j\le L/\log2}D_j\right)
\ll\frac{\log(2+T)}{\log M}\ll C_0^{-1}T^{-3/2}.                           \tag{8}
\]
All constants here are independent of fixed \(C_0\). Choose it large enough that this last loss is at most \((c_1/4)T^{-3/2}\).

## 4. Removing the tilt and counting the final integers

It follows from (4), (8), and the two discarded Poisson events that with probability \(\gg T^{-3/2}\), the random \(m\) is in \(\mathcal E\), satisfies \(m\le X^{1/4}\), and has \(\omega(m)=K\). Write \(\mathcal M\) for the finite family of integers with these properties and prime support in \((M,Y]\). Since the tilt at each \(m\in\mathcal M\) is exactly \(e^{-U}a^K/m\),
\[
\sum_{m\in\mathcal M}\frac1m\gg T^{-3/2}e^U a^{-K}
\asymp T^{-3/2}\left(\frac{\log Y}{\log M}\right)^{1-\beta}.               \tag{9}
\]
The last step uses \(K=U+O(1)\), (2), and \(a(1-\log a)=1-\beta\).

For each such \(m\), append a prime \(p\in (X/(2m),X/m]\). The prime number theorem gives \(\gg X/(m\log X)\) choices uniformly here, since \(X/m\ge X^{3/4}\) and this is a fixed-ratio interval. In particular \(p>2m\) for large \(X\). The product \(mp\) is squarefree because \(p>m\); representations from different \(m,p\) are distinct since \(p\) is the unique largest prime. Every ratio between a divisor containing \(p\) and one not containing \(p\) is at least \(p/m>2\), in the indicated order. Within either class, the ratios are ratios between divisors of \(m\). Hence \(mp\in\mathcal E\cap(X/2,X]\).

Combining this count with (9) and using \(\log Y/\log M=L/(100C_0T^{3/2}B^2)\) gives
\[
\#\{n\in\mathcal E\cap(X/2,X]:n\text{ squarefree}\}
\gg
\frac{X}{L^\beta T^{3-3\beta/2}B^{2(1-\beta)}}.
\]
Since \(0<\beta<1\), the last factor \(B^{2(1-\beta)}\) is \(O(T^{3\beta/2})\), proving (1). Every integer in the constructed family has \(K+1\) prime factors.

## 5. The least-common-multiple consequence

Suppose \(n_1,n_2,n_3\) are distinct elements of \((X/2,X]\) with common pairwise least common multiple \(R\). Set \(b_i=R/n_i\). For any \(i\ne j\), \(b_j\mid n_i\): at any prime with a positive valuation in \(b_j\), the valuation in \(n_j\) is strictly less than that of \(R\), so \(n_i\) has the full valuation by \([n_i,n_j]=R\). The two divisors \(b_j,b_k\) of \(n_i\) for \(j,k\ne i\) are distinct and have larger-to-smaller ratio less than \(2\) because the \(n_j\)'s lie in the half-open last-half interval. Thus none of the three integers can belong to \(\mathcal E\). The family counted by (1) is therefore admissible for #536. The proof gives no matching upper bound and does not decide whether \(F(3,X)=o(X)\).
