# Many power-full integers in many windows between consecutive powers

Author-checked research note, 1 December 2026.

**Abstract.** For fixed \(r\ge2\), let \(g_r(n)\) count \(r\)-full integers strictly between \(n^r\) and \((n+1)^r\). Unequal pigeonhole boxes for the directions \(b^{-1-1/r}\), with \(b\) squarefree, give
\[
\max_{n\le X} g_r(n)\ \ge\
 \left(\frac{r}{2(r+1)}-o(1)\right)\frac{\log X}{\log\log X}.
\]
Counting collisions and bounding the multiplicity of each difference also give \(X^{1-o(1)}\) such windows with \(g_r(n)\ge k\) whenever \(k=o(\log X/\log\log X)\), and a power lower bound on the count even at fixed subcritical multiples of this scale. For Erdős Problem 942 (\(r=2\)), the leading lower-bound constant is \(1/3\); the open and half-open conventions differ by one. The previous Dirichlet constructions of De Koninck–Luca–Shparlinski and the Hughes optimization are credited below. The change here is to use the canonical directions directly, with no common multiplier or rational-independence estimate.

## 1. Exact box-count theorem

A positive integer is \(r\)-full if every prime dividing it has exponent at least \(r\). Let \(2=b_1<b_2<\cdots\) be the positive squarefree integers greater than one, and put
\[
\rho=1+\frac1r,\qquad B_{r,m}=\prod_{j=1}^{m}\lceil b_j^\rho\rceil
\qquad(r\ge2,\ m\ge1).
\]
For every real \(X\ge 2B_{r,m}\),
\[
\#\{q\in\mathbb N:2\le q\le X,\ g_r(q-1)+g_r(q)\ge m\}
   \ \ge\ \frac{X}{4B_{r,m}}. \tag{1}
\]
If only existence of one such \(q\) is required, \(X\ge B_{r,m}\) suffices.

In particular, for every integer \(k\ge1\) and \(X\ge 2B_{r,2k}\),
\[
\#\{n\in\mathbb N:n\le X,\ g_r(n)\ge k\}
  \ \ge\ \frac{X}{8B_{r,2k}}. \tag{2}
\]
Existence of one such \(n\) already holds at \(X\ge B_{r,2k}\).

### Proof

Set \(H=\lfloor X\rfloor\). Put the \(H+1\) points
\[
\left(\left\{\frac{t}{b_1^\rho}\right\},\ldots,
      \left\{\frac{t}{b_m^\rho}\right\}\right),\qquad 0\le t\le H,
\]
into the \(B_{r,m}\) half-open boxes obtained by dividing coordinate \(j\) into \(\lceil b_j^\rho\rceil\) equal pieces. Points are counted by their indices, even if a vector repeats.

For two indices \(t'<t\) in the same box, let \(q=t-t'>0\) and \(a_j=\lfloor t/b_j^\rho\rfloor-\lfloor t'/b_j^\rho\rfloor\). Their fractional parts differ strictly by less than one piece in coordinate \(j\). Thus
\[
|q-a_jb_j^\rho|<\frac{b_j^\rho}{\lceil b_j^\rho\rceil}\le1.
\]
Because \(q\) is a positive integer, the strict inequality forces \(a_j\ge1\), and then \(q>b_j^\rho-1>1\). Each \(M_j=a_j^r b_j^{r+1}\) is \(r\)-full. The \(M_j\) are pairwise distinct: the primes whose exponents are \(1\bmod r\) in \(M_j\) are exactly the primes of the squarefree \(b_j\), even when \(a_j\) and \(b_j\) share primes. In particular no \(M_j\) is an \(r\)-th power. Since \(M_j^{1/r}=a_jb_j^\rho\), every \(M_j\) lies in one of the two open windows counted by \(g_r(q-1)+g_r(q)\). This proves the desired property of every collision difference \(q\), with no assumption about its sign pattern.

For the quantitative count write \(B=B_{r,m}\) and let \(u_1,\ldots,u_B\) be the box occupancies. Cauchy–Schwarz gives
\[
\sum_{\ell=1}^B\binom{u_\ell}{2}
 \ge \frac{(H+1)^2}{2B}-\frac{H+1}{2}
 \ge \frac{(H+1)^2}{4B}\qquad(H\ge2B).
\]
Each positive difference \(q\) can come from at most \(H+1-q\le H+1\) pairs of indices, independently of the boxes. Thus there are at least \((H+1)/(4B)\ge X/(4B)\) different such \(q\), giving (1). For \(m=2k\), at least one of \(q-1,q\) has \(g_r\ge k\); choose one per qualifying \(q\). Each \(n\) can be selected by at most the two choices \(q=n,n+1\), proving (2). When \(H\ge B\), two indices already lie in the same box by the pigeonhole principle, yielding the existence assertions.

## 2. Reading the exponent and the uniform range

The elementary squarefree count is
\[
\sum_{n\le t}\mu^2(n)=
\sum_{d\le\sqrt t}\mu(d)\lfloor t/d^2\rfloor
=t/\zeta(2)+O(\sqrt t).
\]
Inverting it shows \(b_j=\zeta(2)j+O(\sqrt j)\), since omitting \(1\) changes the index by only one. Hence \(\log b_j=\log j+\log\zeta(2)+O(j^{-1/2})\). Replacing \(b_j^\rho\) by its ceiling contributes \(O_r(1)\) to the logarithm of the product because \(\rho>1\). Stirling's formula gives
\[
\log B_{r,m}
  =\rho m\bigl(\log m+\log\zeta(2)-1\bigr)+O_r(\sqrt m). \tag{3}
\]
Consequently \(\log B_{r,2k}=2\rho k\log k+O_r(k)\). For every fixed \(0<c<1/(2\rho)\), taking \(k=\lfloor c\log X/\log\log X\rfloor\) in (2) is admissible for all sufficiently large \(X\) and gives
\[
\#\{n\le X:g_r(n)\ge\lfloor c\log X/\log\log X\rfloor\}
  \ge X^{1-2\rho c-o(1)}. \tag{4}
\]
For every \(k=k(X)\ge1\) with \(k=o(\log X/\log\log X)\), the same finite product formula gives \(X^{1-o(1)}\) qualifying \(n\). More precisely, this latter conclusion is uniform over \(1\le k\le K(X)\) for each fixed integer-valued \(K(X)=o(\log X/\log\log X)\), since the products are increasing in \(k\).

The existence statement and arbitrary fixed \(c<1/(2\rho)\) give
\[
\max_{n\le X}g_r(n)\ \ge\
(1/(2\rho)-o(1))\,\frac{\log X}{\log\log X}.
\]
This is an all-large-\(X\) lower bound on the maximum. It also furnishes infinitely many individual \(n\) with \(g_r(n)\ge(1/(2\rho)-o(1))\log n/\log\log n\): the chosen witnesses tend to infinity since their counts grow, and \(\log t/\log\log t\) is increasing for large \(t\). In the closed-left convention of Problem 942 the only extra term is the left endpoint \(n^2\), an automatic square-full number, so it shifts \(g_2(n)\) by exactly one. The same observation applies to the \(r\)-th-power version.

## 3. Scope, prior bounds, and finite checks

The classical papers use simultaneous approximation to place \(r\)-full numbers near a power, so the approximation mechanism itself is not new. De Koninck–Luca's Theorem 1 for squares and De Koninck–Luca–Shparlinski's Theorem 1 for fixed \(r\ge2\) gave the \((\log n/\log\log n)^{1/3}\)-scale construction. Hughes's repository records the optimized Dirichlet/primorial construction with denominator \(\log\log n\,\log\log\log n\) in its \(\log n\)-scale lower bound, for general fixed \(r\). Its more recent main note separately gives a square-case frequency lower bound \(X^{1-o(1)}\) uniformly for \(2\le k\le(\log X)^{1/2-\varepsilon}\). We compare only with those stated bounds; the latter note also gives a worst-case upper bound by a different method. Fixed-level limiting distributions and earlier unboundedness, including van Doorn's Kronecker approach recorded in the Problem 942 discussion, are not new conclusions of this note.

The improvement in frequency comes from counting near-zero **differences**, not from equidistribution or independence of the one-sided box hits. In particular, it does not give an asymptotic for the count, an upper bound on \(\max g_r\), or the optimal leading constant. The doubling from \(k\) to \(2k\) is used only to choose one of the two windows; (1) states explicitly the undivided two-window result.

As finite checks, 72 triples \((r,k,X)\) were tested with \(2\le r\le7\), \(1\le k\le4\), and \(X=200,1200,10000\). Floors for the bin indices were computed by exact integer \(r\)-th roots, and window membership and the valuation criterion were checked by integer powers and small factorizations. The checks covered 273,672 index vectors, 23,393,527 unordered index pairs in a common box, 21,671 distinct positive differences across the tests, and 45,494 associated placements. All 24 tests with \(X\ge2B_{r,2k}\) met the lower count bounds, and no selected window was assigned more than two distinct differences. For a short numerical placement example at \(r=2\), \(q=280\), the first four squarefree cores \(2,3,5,6\) have integer multipliers \(99,54,25,19\) respectively. The last two products \(25^2\cdot5^3=78125\) and \(19^2\cdot6^3=77976\) are both between \(279^2\) and \(280^2\); the other two are in the upper window. These checks are illustrative, not hypotheses in the proof.

- P. Erdős, *Problems and results on number theoretic properties of consecutive integers and related questions*, Proceedings of the Fifth Manitoba Conference on Numerical Mathematics, 25–44, 1976, p. 35; [Erdős Problem 942](https://www.erdosproblems.com/942) and its [discussion](https://www.erdosproblems.com/forum/thread/942).
- J.-M. De Koninck and F. Luca, [*Sur la proximité des nombres puissants*](https://doi.org/10.4064/aa114-2-4), *Acta Arith.* 114 (2004), 149–157, Théorèmes 1–2.
- J.-M. De Koninck, F. Luca, and I. E. Shparlinski, [*Powerful numbers in short intervals*](https://doi.org/10.1017/S0004972700037953), *Bull. Austral. Math. Soc.* 71 (2005), 11–16, Theorem 1.
- S. D. Hughes, [*Powerful numbers between consecutive squares* and accompanying repository](https://github.com/scottdhughes/erdos942), README descriptions of the main frequency result and the older Dirichlet/primorial rate. The lower results here use no asserted multiquadratic or discrepancy axiom.
