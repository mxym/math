# Divisor covers by many arithmetic progressions

## 1. Statement

Fix n and a finite list of k nonempty arithmetic progressions
\[
 A_i=\{u_i+jc_i:0\le j<L_i\}\subset\mathbb Z_{>0}.
\]
The terms in different lines may coincide, and the integer steps may differ. A constant progression is treated as a singleton; this can only decrease the listed length. Write \(A=\bigcup_i A_i\), \(L=\sum_i L_i\) for the total length with multiplicity across lines, and \(H=\max A\). Say A is an n-divisor set if every positive integer at most n divides some element of A.

**Theorem.** Along any unbounded sequence of n with such n-divisor sets, if
\[
 k\log H=o(\sqrt n),\qquad k=o(n^{1/4}/\sqrt{\log n}),
\tag{1}
\]
then
\[
 L\ge\left(\sqrt{\frac8{27}}-o(1)\right)\frac{n^{3/4}}{\sqrt{\log n}}. \tag{2}
\]
All logarithms are natural. It is the sum of the line lengths that is bounded in (2), not necessarily the number of distinct values. The theorem below also bounds the proportion of semiprimes in a suitable band that these lines can cover, without assuming all divisors are covered.

## 2. A finite inequality for several linear block families

Let \(V\) be a set of v points. For each \(i=1,\ldots,k\), let \(\mathcal B_i\) be an indexed family in which different blocks intersect in at most one point; between different families there is no restriction. Let \(m_i\) be an upper bound for the size of a block of \(\mathcal B_i\), and \(\Delta_i\) an upper bound for the number of its blocks through one point. For any real \(s>\sqrt v\) the number of distinct ordered pairs of different points occurring together somewhere is at most
\[
 sv\sum_i\Delta_i+\frac{v}{1-v/s^2}\sum_i m_i. \tag{3}
\]

Here is a direct proof. In a single family, blocks of size less than s contribute at most \(s \sum_{B:\,|B|<s}|B|\le sv\Delta_i\) ordered pairs with multiplicity. For the t blocks of size at least s, write \(I=\sum |B|\), so \(t\le I/s\). Let \(\ell_x\) count those blocks through x. Double counting intersections between *ordered* pairs of distinct large blocks, then applying Cauchy–Schwarz, gives
\[
 I^2/v\ \le\ \sum_{x\in V}\ell_x^2
  \ =\ I+\sum_{B\ne B'}|B\cap B'|
 \ \le\ I+t(t-1)
 \ \le\ I+I^2/s^2.
\]
For \(I>0\), divide by I and rearrange to get \(I\le v/(1-v/s^2)\); the conclusion holds also for \(I=0\). Since no large block has more than \(m_i\) points, their total ordered-pair count is at most \(m_i I\). Sum over the families; counting repeated pairs several times is an upper bound for the number of distinct pairs. This is a size-split use of the standard incidence bound underlying Johnson-type bounds for constant-weight codes.

## 3. Application to divisibility

Take fixed \(0<a<b\le1\) and put \(P=\sqrt n\). Use as V the primes in \((aP,bP]\), with \(v=|V|\); assume \(aP>1\) and \(v\ge2\). Write
\[
 m=\left\lfloor\frac{\log H}{\log(aP)}\right\rfloor.
\]
Any positive integer at most H has at most m distinct prime divisors in V. For a nonsingleton \(A_i\), the nonzero step satisfies \(|c_i|\le H-1\) because two successive terms lie in \([1,H]\). Let \(E_i\) be the primes of V dividing \(c_i\), so \(|E_i|\le m\). For a singleton let \(E_i=\varnothing\). The union of these bad sets contains at most km primes, not just those dividing a common step.

For each i take one block per index j, consisting of the primes of \(V\setminus E_i\) dividing \(u_i+jc_i\). Let
\[
  L_i-1<a^2 n \qquad (1\le i\le k). \tag{4}
\]
Under (4) the family for each line is linear: if two distinct retained primes p,q occur at both j,j', then \(pq\mid(j-j')c_i\), hence \(pq\mid j-j'\) since those primes do not divide \(c_i\). This is impossible when \(0<|j-j'|\le L_i-1<a^2 n<pq\). For a singleton, linearity is vacuous. Primes not dividing the step occur on one residue class of indices modulo p, giving \(\Delta_i\le 1+L_i/(aP)\), and the same bound covers a singleton. Block sizes are at most m. Empty or repeated singleton blocks cause no difficulty.

Let C denote the number of distinct ordered pairs \((p,q)\), \(p\ne q\) in V, for which \(pq\) divides at least one member of A. A covered pair is either counted in (3) for some line, or at least one of its primes divides the step of a witnessing line. Pairs of the latter kind account for at most \(2k m v\) ordered pairs, even with arbitrary overlap of the bad sets. Hence the following explicit finite bound holds whenever (4) does:
\[
 C\le s v\left(k+\frac{L}{aP}\right)
          +kmv\left(2+\frac{1}{1-v/s^2}\right)
 \qquad(s>\sqrt v).
\tag{5}
\]
Equivalently, one can delete all the step-dividing band primes at the outset: the resulting set has size \(v'=v-O(km)\sim v\) under (1), and the restricted bound has no exceptional-pair term \(2kmv\). The form (5) keeps C measured on the original prime band and so is useful even for partial covers.

## 4. Limit and consequences

If a line violates (4), then \(L\ge a^2 n\) and (2) is immediate. Otherwise the prime number theorem gives
\[
 v=(b-a+o(1))P/\log P.
\]
The height condition in (1) implies \(km/v=o(1)\). Choose \(s=(1+\varepsilon)\sqrt v\) with \(\varepsilon\) positive, tending to zero slowly enough that \((km/v)/\varepsilon\to0\); for example \(\varepsilon=\sqrt{km/v}+v^{-1/4}\). Since \(1-v/s^2=1-(1+\varepsilon)^{-2}\sim2\varepsilon\), the last term of (5) is \(o(v^2)\). Because \(p,q\le bP\le P\), every such product pq is at most n. The n-divisor property yields \(C=v(v-1)\), so (5) implies
\[
 k+\frac{L}{aP}\ge (1-o(1))\sqrt v.
\]
The second condition in (1) is \(k=o(\sqrt v)\). Substitution gives
\[
 L\ge \bigl(a\sqrt{2(b-a)}-o(1)\bigr)n^{3/4}/\sqrt{\log n}.
\]
Use \(b=1\) and \(a=2/3\) to obtain \(\sqrt{8/27}\). The argument uses coverage of products of two **different** primes only.

As a partial-cover corollary, choose \(s=2\sqrt v\) in (5). The fraction of the band semiprimes covered is
\[
 \frac{C}{v(v-1)}
 \ll_{a,b} \frac{k+L/\sqrt n}{\sqrt v}+\frac{km}{v}.
\]
The unordered fraction is the same. For instance if \(L\le n^{2/3+o(1)}\), \(\log H\le n^{1/3+o(1)}\), and \(k\le n^{1/6-\delta}\) for any fixed \(\delta>0\), this fraction tends to zero. Thus in this representation the failure is not confined to a single exceptional divisor. More generally, (2) excludes \(L\le n^{2\beta+o(1)}\), \(\beta<3/8\), when \(k\le n^{\kappa+o(1)}\), \(\log H\le n^{\alpha+o(1)}\), and \(\kappa<\min(1/4,1/2-\alpha)\).

For a box-presented generalized arithmetic progression with volume \(V_{\rm box}=\prod_j B_j\), fix all index coordinates but one of length B. This gives at most \(V_{\rm box}/B\) arithmetic-progression slices of total length at most \(V_{\rm box}\), whether or not the parametrization is injective. At the proposed one-third scale \(V_{\rm box}\le n^{2/3+o(1)}\), \(\log H\le n^{1/3+o(1)}\), a side of length at least \(n^{1/2+\delta}\) forces \(k\le n^{1/6-\delta+o(1)}\) and is excluded for a divisor cover. In particular the construction in Umans–Wang Lemma 6.1 using a fixed number of scaled AP slices cannot succeed at that scale. A box with many short parallel slices or several substantial axes may not meet (1). Also a difference between two one-dimensional progressions with unequal steps can be genuinely two-dimensional, so a union of APs for S and a union of APs for T do not by themselves allow one to apply the result to all of S−T. No obstruction for the full Strong Conjecture is asserted.
