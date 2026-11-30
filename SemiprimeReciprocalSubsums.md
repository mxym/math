# Distinct subsums of reciprocal semiprimes

Let \(X\) tend to infinity, and let
\[
 \mathcal D_X=\{pq\le X:p<q,\ p,q\text{ prime}\},\qquad E_X=|\mathcal D_X|.
\]
We use distinct prime factors; prime squares are not included. Let \(A_X\) be the number of distinct rational values taken by
\[
 s(F)=\sum_{n\in F}1/n,\qquad F\subseteq\mathcal D_X,
\]
including the empty sum. Let \(M_X=\max_s|\{F\subseteq\mathcal D_X:s(F)=s\}|\) be the largest multiplicity over **all** targets \(s\), which may vary with \(X\). Set \(L=\log X\), \(U=\log L\), \(V=\log U\), with natural logarithms unless a base is displayed. Let \(B_1=\lim_{y\to\infty}(\sum_{p\le y}1/p-\log\log y)\), the prime reciprocal Mertens constant.

**Theorem.** Unconditionally,
\[
 \log_2 A_X
   =\frac{X}{L}\left(V+B_1+\frac{V-\log(\log 2)}{U}
                              +o(1/U)\right).                \tag{1}
\]
For
\[
 Z_X=\frac{LU}{X}\bigl(E_X-\log_2 M_X\bigr)-U(V+B_1)-V ,
\]
one has
\[
 -\log(\log 3)\ \le\ \liminf_{X\to\infty}Z_X\
 \le\ \limsup_{X\to\infty}Z_X\ \le\ -\log(\log 2).              \tag{2}
\]
In particular \(\log_2 A_X\) and \(E_X-\log_2 M_X\) *each* equal \((X/L)(V+B_1+o(1))\); these are separate asymptotics, not an identity between the two quantities. The result does not estimate multiplicity at any prescribed fixed target.

## 1. Large-prime columns and rational reduction

Regard the allowed denominators as edges with vertices the primes, and put \(P_X=\prod_{p\le X}p\). For a prime \(q\le X\), the reduction of \(qs(F)\) modulo \(q\) is well defined, since its reduced denominator is coprime to \(q\). Equivalently, for the integer \(P_Xs(F)\),
\[
 \rho_q(F)=
  (P_X/q)^{-1}\bigl(P_Xs(F)\bmod q\bigr)\pmod q
  =\sum_{\{pq\in F\}}p^{-1}\pmod q .                         \tag{3}
\]
Here every \(p^{-1}\) is in \(\mathbb F_q\) and the inverse of \(P_X/q\) exists. Edges not incident to \(q\) vanish after this normalization because \(P_X/(ab)\) is divisible by \(q\) when \(q\nmid ab\). For \(q>\sqrt X\), all incident primes lie in
\[
 B_q=\{p\text{ prime}:p\le X/q\},\qquad d_q=|B_q| .
\]
In fact \(p<q\), and the columns of any two such \(q\) are disjoint: two primes greater than \(\sqrt X\) cannot have product at most \(X\).

The full vector of residues (3) determines \(P_Xs(F)\bmod P_X\) by the Chinese remainder theorem and hence determines \(s(F)\bmod 1\). Its integer part has \(O(\log X)\) possibilities, since \(0\le s(F)\le \sum_{n\le X}1/n\). The small primes \(q\le\sqrt X\) together contribute at most \(O(\sqrt X)\) bits (\(\sum_{q\le\sqrt X}\log q=O(\sqrt X)\)). Each large \(q\) contributes no more than \(\min(d_q,\log_2 q)\) bits. Thus
\[
 \log_2 A_X\ \le\
 \sum_{\sqrt X<q\le X}\min(d_q,\log_2 q) +
 O(\sqrt X+\log\log X),                                       \tag{4}
\]
where sums over \(q\) are over primes.

Conversely, take any local allowed subset of the neighbours \(B_q\) for each large \(q\), and let \(R_q\) be the number of locally attained residues. The local choices across large primes are independent combinatorially: choosing one realizing subset per residue and taking their union gives the prescribed vector. Distinct vectors come from distinct rational sums. Therefore \(A_X\ge\prod_{\sqrt X<q\le X}R_q\) for any such truncation. We do not require control of the accompanying small-prime coordinates.

## 2. The sharp expansion for \(A_X\)

For \(b=2,3\) define
\[
 d^{(b)}=\left\lfloor\frac{L-10U}{\log b}\right\rfloor,\qquad
 Y_b=p_{d^{(b)}},\qquad Q_b=X/Y_b ,
\]
where \(p_j\) is the \(j\)-th prime. These quantities are used for large enough \(X\) that \(d^{(b)}\ge1\). By the prime number theorem, \(Y_b\sim LU/\log b\); in particular \(Y_b<\sqrt X<Q_b\) for large \(X\). For \(q>\sqrt X\) truncate its neighbours to \(B'_q=B_q\cap\{p:p\le Y_b\}\), of size \(k_q=\min(d_q,d^{(b)})\).

We begin with \(b=2\). Let \(B=\{p:p\le Y_2\}\), \(d=d^{(2)}\), and \(P_B=\prod_{p\in B}p\). For distinct subsets \(S,T\subseteq B\), the integer
\[
 D(S,T)=P_B\left(\sum_{p\in S}1/p-\sum_{p\in T}1/p\right)     \tag{5}
\]
is nonzero. Indeed, modulo any prime in the symmetric difference exactly one summand survives, with coefficient \(+1\) or \(-1\) and a product of primes different from that prime. Also \(\log\max(2,|D(S,T)|)=O(Y_2)\), by the prime sum \(\sum_{p\le y}\log p=O(y)\) and \(\sum_{p\le y}1/p\le 1+\log y\). So a fixed nonzero \(D(S,T)\) has at most \(O(Y_2/L)\) distinct prime divisors \(q>\sqrt X\). For these \(q\), \(P_B\) is invertible modulo \(q\), so equality of the two reciprocal sums modulo \(q\) implies \(q\mid D(S,T)\).

Let \(K_q(B)\) be the number of **ordered distinct** pairs \(S,T\subseteq B\) with equal reciprocal sums modulo \(q\), and \(K_q(B'_q)\) the local version. Counting the incidences \((q,S,T)\) first by pairs gives
\[
 \sum_{\sqrt X<q\le X}K_q(B)\ll 4^dY_2/L .
\]
Each local collision extends to \(2^{d-k_q}\) distinct full collisions, by choosing an arbitrary common subset of \(B\setminus B'_q\) and adjoining it to each side. Knowing a full ordered pair determines both its local pair and the shared extra subset, so this padding is injective. Hence
\[
 \sum_{\sqrt X<q\le X}\frac{K_q(B'_q)}{2^{k_q}}
  \ \le\ 2^{-d}\sum_{\sqrt X<q\le X}K_q(B)
  \ \ll\ 2^dY_2/L =o(X/(LU)).                               \tag{6}
\]
For the last comparison use \(2^d\le X/L^{10}\) and \(Y_2=O(LU)\).

The local partition of \(2^{k_q}\) subsets into \(R_q\) residue fibres has second moment \(2^{k_q}+K_q(B'_q)\). Cauchy–Schwarz yields
\[
 \log_2 R_q\ \ge\ k_q-\log_2(1+2^{-k_q}K_q(B'_q)).
\]
Apply the product lower bound from §1 and (6), using \(\log_2(1+t)\ll t\) for \(t\ge0\):
\[
 \log_2 A_X\ \ge\ \sum_{\sqrt X<q\le X} \min(d_q,d)
                           -o(X/(LU)).                      \tag{7}
\]
This uses average collision weight, not a claim of injectivity at every \(q\).

In the upper bound (4), a prime \(q>Q_2\) has \(d_q\le d\), and causes no excess over \(\min(d_q,d)\). For \(\sqrt X<q\le Q_2\), the excess is at most \(\log_2 X-d=O(U)\). There are \(O(Q_2/L)\) such primes, by the prime number theorem and \(\log Q_2\sim L\). The total excess is \(O(UQ_2/L)=o(X/(LU))\); the remainder in (4) is also smaller. Consequently,
\[
 \log_2 A_X=\sum_{\sqrt X<q\le X}\min(d_q,d^{(2)})
                                  +o(X/(LU)).               \tag{8}
\]

## 3. Largest multiplicity

For a pointwise bound on every fibre, use \(b=3\) and let \(B=\{p:p\le Y_3\}\), \(d=d^{(3)}\). Instead of counting ordered pairs, take all nonzero signed differences
\[
 D_\epsilon=\left(\prod_{p\in B}p\right)
                       \sum_{p\in B}\frac{\epsilon_p}{p},
 \qquad \epsilon\in\{-1,0,1\}^{B}\setminus\{0\}.
\]
They are nonzero, and have the same prime-divisor bound as (5). At most \(O(3^dY_3/L)\) primes \(q>\sqrt X\) divide any such difference. On each remaining prime the subset map of the full \(B\), and hence also of its truncation \(B'_q\), is injective modulo \(q\). The sum of the truncated column sizes lost to the exceptional primes is
\[
 O(d\,3^dY_3/L)=o(X/(LU)).
\]

For any target \(s\), fix the status of every edge except those in the good truncated columns. In each such column, (3) after subtracting the fixed contributions specifies a unique possible subset of its truncated neighbours. There is thus at most one completion in the fibre for each fixing of the remaining edges. This holds whether or not a given fixing is realized, and yields
\[
 E_X-\log_2 M_X \ \ge\
 \sum_{\sqrt X<q\le X}\min(d_q,d^{(3)})-o(X/(LU)).             \tag{9}
\]
Pigeonholing among all \(A_X\) targets gives \(M_X\ge 2^{E_X}/A_X\), hence \(E_X-\log_2 M_X\le\log_2 A_X\). The average-collision bound in §2 controls only the support and has not been used as a pointwise multiplicity bound.

## 4. Evaluating both cutoff sums

For either fixed \(b=2\) or \(3\), double counting the truncated columns gives
\[
 \sum_{\sqrt X<q\le X}\min(d_q,d^{(b)})
   =\sum_{p\le Y_b}\bigl(\pi(X/p)-\pi(\sqrt X)\bigr).
\]
There is no ordering duplication: \(p\le Y_b<\sqrt X<q\). The subtracted term is \(O(\sqrt X)\). The uniform prime number estimate
\(\pi(X/p)=X/(pL)(1+O(U/L))\) for \(p\le Y_b\) follows from \(\pi(t)=t/\log t+O(t/(\log t)^2)\). Summing the error gives \(o(X/(LU))\). For the prime reciprocal sum, the classical quantitative prime number theorem followed by partial summation gives
\[
 \sum_{p\le y}1/p=\log\log y+B_1+o(1/\log y).
\]
For example, integrating \(\pi(t)-\operatorname{Li}(t)=O(t e^{-c\sqrt{\log t}})\) yields a tail decreasing faster than \(1/\log y\), and the \(\operatorname{Li}\) part integrates exactly to \(\log\log y\) plus a constant. Since \(\log Y_b=U+V-\log(\log b)+o(1)\), we obtain
\[
 \sum_{\sqrt X<q\le X}\min(d_q,d^{(b)})
  =\frac{X}{L}\left(V+B_1+
           \frac{V-\log(\log b)}{U}+o(1/U)\right).           \tag{10}
\]
Both cutoffs yield the same \(B_1\) term. The difference at the finer scale \(X/(LU)\) is genuine in the two proofs: the support estimate counts ordered pairs with a normalization by \(2^d\), whereas the bound on every fibre needs all nonzero signed differences to be excluded on each good column. Combining (8)–(10) proves (1)–(2).

## 5. Related work and scope

[Bleicher and Erdős, *The number of distinct subsums of the first N unit fractions*](https://www.renyi.hu/~p_erdos/1975-45.pdf) and [*Denominators of Egyptian fractions II*](https://www.renyi.hu/~p_erdos/1976-10.pdf) are direct predecessors for the unrestricted denominator set. In particular, their arguments already use sufficiently separated prime factors and reduce at a largest prime to distinguish reciprocal subsums. More recently the [Kominers–Neu working paper and formalization](https://github.com/joachimneu/distinct-reciprocal-subset-sums) address the unrestricted support asymptotic, and [Chen, *Rényi entropies of reciprocal subset sums*, draft of November 2026](https://hexagonmath.org/pdf/2611.01227v1), compares support and fibre measures for the full interval: see Proposition 2.1 for exact large-prime block decomposition and Theorem 1.3 for modular collisions and a common exceptional set. The modular decomposition and prime-divisor exceptional-set principle are therefore not new. The distinction of (1) is the fine expansion for the prime-pair denominator set, retaining the average weighted collision loss through the cutoff \(d^{(2)}\); (2) separately controls the extreme fibre.

The work of [Li, *Unit fractions with semiprime denominators: an elementary proof of Erdős Problem #306*](https://arxiv.org/abs/2609.32140), citing Tang's prior formal development, already uses a graph of products of two distinct primes and corresponding Chinese remainder coordinates to represent any one positive rational with squarefree denominator, without a fixed bound \(X\). It addresses existence rather than the size of the complete bounded-denominator image. [Conlon, Fox, He, Mubayi, Pham, Suk and Verstraëte](https://arxiv.org/abs/2404.16016) count representations at a fixed target for the full set of integer denominators, a different extremum. No matching fine expansion for these restricted denominators was found in the sources checked. No unrestricted-denominator result, fixed-target count or exact limiting constant for (2) is asserted.
