# A deterministic square-root growth obstruction for squarefree property Q

Mathematical note, 2026-12-01.

**Abstract.** We construct an admissible sequence of squarefree integers with \(a_j\ge\exp(c\sqrt j)\) for all sufficiently large \(j\), but no sufficiently large shift \(n\) makes all \(n+a\), \(a<n\), squarefree. The construction improves the counterexample scale of van Doorn–Tao by batching residue prescriptions and matches the exponent in the companion sufficient condition, up to absolute constants. It does not determine the optimal constants.

### Statement

There is an absolute \(c>0\) and an infinite sequence \(A=\{a_1<a_2<\cdots\}\) of squarefree positive integers such that
\[
a_j\ge \exp(c\sqrt j)\quad\hbox{for all sufficiently large }j,
\]
but \(A\) does **not** have squarefree property Q. In fact, for every sufficiently large integer \(n\), some \(a\in A\) with \(a<n\) has \(p^2\mid n+a\) for a prime \(p\).

A set is admissible when its image omits a residue modulo every prime square. Every subset of the squarefree integers is admissible (zero is omitted). Property Q in van Doorn–Tao means that there are infinitely many positive integers \(n\) for which \(n+a\) is squarefree for every \(a\in A\) with \(a<n\). The new construction separates different absolute constants at the \(\sqrt j\) scale: the [upper companion](squarefree-property-q-growth.md) proves property Q whenever an admissible \(A\) has \(a_j\ge \exp(C\sqrt j)\) for infinitely many \(j\), for an absolute sufficiently large \(C\). In combination the exponent of \(j\) is \(1/2\) on both sides. This does not determine any optimal constant, or the between-consecutive-terms version of property Q.

### 1. A finite covering lemma from CRT batches

For all sufficiently large integers \(x\), there is a finite set \(F_x\) of \(O((\log x)^2)\) squarefree integers from \([x/2,x)\) that meets every **nonzero** residue class modulo \(p^2\) for every prime \(p\le 2\log x\).

**Partition the primes.** Write \(y=2\log x\). The sum of weights \(2\log p\) over \(p\le y\) is \(O(\log x)\), by Chebyshev (and asymptotic to \(4\log x\) by PNT). Each weight is at most \(2\log y<(\log x)/8\) for large \(x\). Traverse the primes in order and fill a group until adding the next prime would take it above total weight \((\log x)/4\), then start another group. Each closed group except possibly the last has weight \(>(\log x)/8\), whereas the total is \(O(\log x)\). Thus there are \(O(1)\) groups, and the product \(M=\prod_{p\text{ in group}}p^2\) for each is at most \(x^{1/4}\).

**Cover one group by rows.** For every integer \(t=1,\ldots,\lfloor y^2\rfloor\), prescribe the residue
\[
b_{p,t}=1+\bigl((t-1)\bmod(p^2-1)\bigr)\pmod{p^2}
\]
for each prime \(p\) in the group. All prescribed residues are nonzero, and each nonzero residue modulo any of these prime squares is attained in some row because \(p^2-1\le\lfloor y^2\rfloor\). Since the group prime squares are pairwise coprime, one CRT class modulo \(M\) satisfies a given row. There is no constraint on the rows being mutually distinct.

**Choose a squarefree representative of each row.** A given row progression has \(T=x/(2M)+O(1)\) integers in \([x/2,x)\), none divisible by the square of a group prime. For a prime \(q\) outside the group the parameter of the progression has precisely one bad class mod \(q^2\), so there are at most \(T/q^2+1\) bad integers in that progression segment. Only \(q\le\sqrt x\) can matter. Therefore the number of nonsquarefree candidates is at most
\[
T\sum_{q\ \mathrm{prime}}q^{-2}+\sqrt x\le \frac34 T+\sqrt x<T
\]
for large \(x\), since \(M\le x^{1/4}\), hence \(T\gg x^{3/4}\). The elementary bound on the sum follows from \(1/n^2\le 1/[n(n-1)]\) for \(n\ge2\), with a saving of \(1/4\) already at \(n=2\), and the telescoping sum \(\sum_{n\ge2}1/[n(n-1)]=1\). Thus every row has a squarefree representative, with no requirement that the prescribed residue be a unit modulo \(p\); nonzero modulo \(p^2\) is enough. Choose one such representative for each row and each group. Their union has size at most \(O(1)\lfloor y^2\rfloor\); duplicates do not affect the coverage requirement. This proves the finite lemma.

This grouping step is essential to the scale: prescribing all primes in a single row would give an enormous modulus, while independently sampling all representatives without residue control introduces a logarithmic coupon-collector loss.

### 2. Join the tiers without a logarithmic cardinality loss

Let \(x_i=2^{2^i}\) for \(i\) large enough that the finite lemma applies and that the estimates below hold. Put \(A=\bigcup_i F_{x_i}\). The tiers lie in pairwise disjoint \([x_i/2,x_i)\) and are nonempty, so \(A\) is infinite, squarefree and admissible. Whenever \(x\ge2\), only tiers with \(x_i/2\le x\) can contribute to \(A\cap[1,x]\); if \(i\) is the last such tier, then
\[
|A\cap[1,x]|\ll\sum_{h\le i}(\log x_h)^2\ll(\log x_i)^2\le(\log(2x))^2.
\]
The middle estimate is the geometric series with ratio \(1/4\). Evaluating at \(x=a_j\) gives \(a_j\ge\exp(c\sqrt j)\) with an absolute \(c>0\).

For any sufficiently large integer \(n\), take \(i\) with \(x_i\le n<x_{i+1}=x_i^2\). Every member of \(F_{x_i}\) is strictly below \(n\), including at \(n=x_i\). If all its translates by \(n\) were squarefree, then for each \(p\le2\log x_i\) the residue \(-n\bmod p^2\) must be zero, because every nonzero class is represented in \(F_{x_i}\). Thus
\[
\prod_{p\le 2\log x_i}p^2\mid n.
\]
By the prime number theorem, the logarithm of this product is \(2\vartheta(2\log x_i)=(4+o(1))\log x_i\), larger than \(\log x_{i+1}=2\log x_i\). Consequently the positive integer \(n<x_{i+1}\) cannot be divisible by the product. This proves failure of property Q for all sufficiently large \(n\).

### 3. Comparison with the published lower construction

Wouter van Doorn and Terence Tao, [*Growth rates of sequences governed by the squarefree properties of their translates*](https://doi.org/10.4064/aa251207-28-5), Acta Arith. 224 (2026), 173–195, [Theorems 4 and 6, with the latter proved in §4.4](https://arxiv.org/html/2512.01087), give the sufficient condition \(a_j\ge\exp(Cj/\log j)\) infinitely often, and a squarefree counterexample with \(a_j\ge\exp(c\sqrt{j/\log j})\) for all sufficiently large \(j\). The published obstruction's structural observation is the same: covering the nonzero residues modulo many \(p^2\) forces every possible good shift to be a multiple of their product. Their construction uses independent samples and a coupon-collection union bound. The new steps are assigning simultaneous residues in CRT batches with controlled moduli, choosing squarefree representatives inside the legal tier, and using geometrically increasing logarithmic tiers, removing the factor \(\log j\) under the square root.

The final result only matches the square-root growth **scale up to absolute constants**. It does not contradict the positive statement for sufficiently large constants \(C\) or settle the other properties in the cited paper. It is separate from the initial-prefix problem Erdős #675(c).
