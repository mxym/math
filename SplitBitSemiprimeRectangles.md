# Monochromatic rectangles for exact split-bit semiprime recognition

Consider the \(n\)-bit integers, with the leading bit fixed to one. The two parties receive consecutive blocks: the high block (with \(n-t-1\) variable bits) and the low block (with \(t\) variable bits). Thus, writing \(h=2^t\), an input is the cell \((a,b)\) with integer value \(ha+b\), where \(a\) ranges over an interval of \(U=2^{n-t-1}\) integers and \(0\le b<V=2^t\). Set
\[
 M=\min(U,V),\qquad W=\max(U,V),\qquad m=\log_2 M.
\]
We use two exact predicates:
* **Ordinary:** the value is the product of two primes, including a prime square.
* **Boxed:** the value is the product of two distinct primes in \([3\cdot 2^{n/2}/4,2^{n/2}]\).

For either predicate, a \(1\)-rectangle is a Cartesian product \(\mathcal A\times\mathcal B\) of subsets of the two input blocks on which the predicate is always true. Let \(C_1\) be the minimum number of \(1\)-rectangles covering all true cells.

**Theorem.** The area of any \(1\)-rectangle is
\[
 \begin{cases}
 O\!\left(W\log^2(2M)\right),&\text{ordinary predicate},\\
 O(W),&\text{boxed predicate}.
 \end{cases}
 \tag{1}
\]
The constants are absolute, uniformly in the cut and the rectangle. Consequently, for both predicates, uniformly in \(t\) and for all sufficiently large \(n\),
\[
 m-O(\log n)\ \le\ \log_2 C_1\ \le\ m.
 \tag{2}
\]
In particular the exact \(1\)-certificate communication cost (the logarithm of the cover size, up to rounding and constant overhead), and the exact deterministic two-party communication cost, agree with the smaller block length up to \(O(\log n)\). The ordinary rectangle estimate in (1) does not impose a fixed factor, exclude either parity, or discard the prime squares.

The proof of the ordinary estimate rests on the following independent first-moment inequality.

**Additive approximation lemma.** For \(Q\ge2\) let \(\mathcal D(Q)\) be the positive odd squarefree integers \(d\le Q\), including \(1\). Uniformly for nonnegative real weights \(x_p\) on the odd primes \(p\le Q\), put \(g(d)=\sum_{p\mid d}x_p\). Then
\[
 \inf_{(x_p)\ge0} \sum_{d\in\mathcal D(Q)} |1-g(d)|
     \asymp Q/\log(2Q).
 \tag{3}
\]
The nonnegative weights are allowed to depend on \(Q\) without any size or regularity constraint.

## 1. The odd squarefree first-moment inequality

Write \(S(y)=|\mathcal D(y)|\) and \(T=\sum_{d\in\mathcal D(Q)}|1-g(d)|\). The elementary Möbius expansion of the squarefree indicator restricted to odd integers gives
\[
 S(y)=c_*y+O(\sqrt y),\qquad c_*=4/\pi^2.
 \tag{4}
\]
Indeed, sum over odd \(a\le\sqrt y\) the weight \(\mu(a)\) times the number of odd multiples of \(a^2\), which is \(y/(2a^2)+O(1)\). This also gives \(S(y)\asymp y\) uniformly for \(y\ge1\), after treating a bounded range.

Take a fixed \(\alpha\in(e^{-1},1/2)\), for example \(9/20\). A positive proportion of \(\mathcal D(Q)\) has all its prime divisors at most \(Q^\alpha\). For by a union bound, (4), and the prime harmonic sum,
\[
 \#\{d\in\mathcal D(Q):P^+(d)>Q^\alpha\}
  \le \sum_{Q^\alpha<p\le Q} S(Q/p)
  =c_*Q\log(1/\alpha)+o(Q).
\]
The main coefficient is strictly below \(c_*\). The cumulative error in (4) is \(O(\sqrt Q\sum_{p\le Q}p^{-1/2})=O(Q/\log Q)\), using the prime counting upper bound and partial summation. Here \(P^+(1)=1\). Denote this positive-density smooth subset by \(\mathcal D_0\).

If \(T\ge|\mathcal D_0|/2\), the required lower bound is immediate. Otherwise
\[
 Q\sum_{\substack{p\le Q^\alpha\\p\ {\rm odd}}}\frac{x_p}{p}
  \ \ge\ \sum_{d\in\mathcal D_0}g(d)
  \ \ge\ |\mathcal D_0|-T\ \gg Q.
 \tag{5}
\]
The first inequality uses the nonnegativity of \(x_p\) and at most \(Q/p\) multiples of \(p\).

For sufficiently large \(Q\), let
\[
 J=\left\lfloor\tfrac12\log_2 Q\right\rfloor-2,\qquad
 u_j=\frac{1}{S(2^j)}\sum_{d\in\mathcal D(2^j)}g(d)
      \quad(1\le j\le J).
\]
We have \(u_1=0\) and \(2^J\in(\sqrt Q/8,\sqrt Q/4]\). For every odd prime \(p\le Q^\alpha\), the number of odd squarefree \(d\le 2^J\) divisible by \(p\) is
\[
 \#\{e\in\mathcal D(2^J/p):p\nmid e\}
 \ge S(2^J/p)-(2^J/p)/p \gg 2^J/p.
\]
In the last inequality use \(c_*-1/3>0\), (4), and \(2^J/p\gg Q^{1/2-\alpha}\) uniformly. Consequently (5) and \(S(2^J)\asymp 2^J\) give \(u_J\gg1\).

For \(2\le j\le J\), let \(p\) run over the primes in the half-open interval
\[
 (Q/2^{j+1},\,Q/2^j].
\]
All these primes exceed \(2\sqrt Q\). For each \(d\in\mathcal D(2^j)\), the product \(pd\) belongs to \(\mathcal D(Q)\), because \(p>d\) and \(p\,2^j\le Q\). Its error in \(T\) is \(|g(d)-(1-x_p)|\). Comparing the normalized means \(u_j,u_{j-1}\) to the same constant \(1-x_p\), the triangle inequality gives
\[
 \begin{aligned}
 |u_j-u_{j-1}|
 &\le \left(\frac{1}{S(2^j)}+\frac{1}{S(2^{j-1})}\right)
       \sum_{d\in\mathcal D(2^j)}|g(d)-(1-x_p)|\\
 &\ll 2^{-j}\sum_{d\in\mathcal D(2^j)}|g(d)-(1-x_p)|.
 \end{aligned}
\]
Each dyadic prime interval contains \(\gg Q/(2^j\log Q)\) primes by the prime number theorem, uniformly in \(j\) since its lower endpoint tends uniformly to infinity. All the products \(pd\) used in this sum are distinct as triples \((j,p,d)\): a product \(\le Q\) cannot contain two primes exceeding \(\sqrt Q\), and the prime intervals are disjoint. Hence
\[
 T\gg \frac{Q}{\log Q}\sum_{j=2}^J |u_j-u_{j-1}|
   \ge \frac{cQ}{\log Q}\,|u_J-u_1|
   \gg \frac{Q}{\log Q}.
\]
This proves the lower bound, with a constant uniform over the weights. For the upper bound take \(x_p=\log p/\log Q\); on \(\mathcal D(Q)\) the error is \(\log(Q/d)/\log Q\), and \(\sum_{1\le d\le Q}\log(Q/d)=O(Q)\). The bounded range of \(Q\) can be absorbed using the \(d=1\) term.

## 2. Averaged Ramanujan sums on a rectangle

Put \(e(s)=\exp(2\pi i s)\), and for an integer \(d\ge1\) let \(c_d(N)=\sum_{v\bmod d,\ (v,d)=1}e(vN/d)\). Let \(\mathbb E_{\mathcal R}\) denote the uniform average on a nonempty rectangle \(\mathcal R=\mathcal A\times\mathcal B\), and \(N=ha+b\) the cell's integer value. For \(d\in\mathcal D(Q)\) the identity
\[
 \mu(d)c_d(N)=\prod_{p\mid d}\bigl(1-p\,\mathbf 1_{p\mid N}\bigr)
 \tag{6}
\]
follows from multiplicativity in \(d\) and \(c_p(N)=p-1\) if \(p\mid N\), and \(-1\) otherwise. The convention \(c_1(N)=1\) makes (6) include \(d=1\).

Now suppose that \(\mathcal R\) is a true rectangle for ordinary semiprimes and \(Q<2^{n-1}\). If \(N\) is the product of two distinct primes and both divide \(d\), their product \(N\) divides \(d\), which is impossible. If \(N=p^2\), at most one *distinct* prime divides both \(N\) and \(d\) without any further restriction. Thus in both cases (6) simplifies exactly and
\[
 \mu(d)\mathbb E_{\mathcal R}c_d(N)
       =1-\sum_{p\mid d}x_p,\qquad
 x_p=p\,\Pr_{\mathcal R}(p\mid N)\ge0.
 \tag{7}
\]
Neither the parity of \(N\) nor a condition on the size of either factor is used. The restriction to *odd* \(d\) is for the Fourier argument below.

Write \(A(s)=\sum_{a\in\mathcal A}e(as)\) and \(B(s)=\sum_{b\in\mathcal B}e(bs)\). Since \(h=2^t\) is invertible modulo every odd \(d\), the map \(v\mapsto hv\bmod d\) permutes the reduced residues. Cauchy–Schwarz over \((d,v)\) and the [additive large sieve](https://www.math.tugraz.at/~elsholtz/WWW/papers/papers22wirsing04.pdf#page=8) on each of the two ambient intervals give
\[
 \begin{aligned}
 \sum_{d\in\mathcal D(Q)}\bigl|\mathbb E_{\mathcal R}c_d(N)\bigr|
 &\le \frac1{|\mathcal R|}
    \sum_{d\in\mathcal D(Q)}\sum_{v\bmod d,\ (v,d)=1}
       |A(hv/d) B(v/d)|\\
 &\ll \left(\frac{(U+Q^2)(V+Q^2)}{|\mathcal R|}\right)^{1/2}.
 \end{aligned}
 \tag{8}
\]
The ambient high-block interval does not begin at zero, but translating an interval only multiplies its Fourier sum by a unit-modulus phase. We do not apply the sieve to the sparse set of high-block contributions \(ha\) in the much longer interval where those contributions lie.

Take \(Q=\sqrt M\) for \(M\ge4\). This is \(<2^{n-1}\). Combining (3), (7) and (8) gives
\[
 |\mathcal R|\ll \frac{(U+Q^2)(V+Q^2)}{Q^2}\log^2(2Q)
           \ll W\log^2(2M),
\]
as asserted. For the boxed predicate all the prime factors exceed \(Q\) for sufficiently large \(n\); here \(Q\le 2^{(n-1)/4}\). Hence \(c_d(N)=\mu(d)\) throughout (8), and the left side is \(S(Q)\gg Q\). This removes the squared logarithm and gives \(|\mathcal R|\ll W\). Bounded \(M\) or bounded \(n\) is covered by \(|\mathcal R|\le MW\).

## 3. The exact communication consequence

For the boxed predicate the two fixed positive-width disjoint intervals
\[
 (3/4,4/5)\,2^{n/2},\qquad (9/10,19/20)\,2^{n/2}
\]
give \(\gg 2^n/n^2\) distinct accepted products by the prime number theorem and unique factorization. All lie strictly inside \([2^{n-1},2^n)\). The same lower bound for the number of true cells suffices for the ordinary predicate, since it contains these products. Thus (1) yields \(C_1\gg M/n^2\) in the boxed case and \(C_1\gg M/(n^2\log^2(2M))\) in the ordinary case. These give the lower bounds in (2) because \(\log(2M)=O(n)\).

The upper bound uses at most one true rectangle for each value of the smaller block. In the deterministic protocol model, each complete transcript defines a rectangle, by intersecting the local constraints on each party's input. The true transcripts cover the true cells, so deterministic communication cost is at least \(\log_2 C_1\); sending the smaller block and, if both parties must output, one answer bit gives the upper bound \(m+1\). These are statements about a fixed contiguous partition and exact correctness on the full input matrix, not about arbitrary partitions or other computation models.

## 4. Prior work and scope

- The coprime case of (8) follows the **Wirsing** additive-decomposition argument as presented by [Elsholtz, *Additive decomposability of multiplicatively defined sets*, §3.1](https://www.math.tugraz.at/~elsholtz/WWW/papers/papers22wirsing04.pdf). That argument uses moduli coprime to every sum and a fixed Möbius main term. For ordinary semiprimes the main term in (7) varies with the whole rectangle, and (3) gives the required uniform lower bound despite this variation. The sharper boxed bound is the coprime mechanism, not a new large-sieve theorem.
- [Erdős–Ruzsa–Sárközy](https://doi.org/10.4064/aa-24-1-1-9) study exact value sets of additive functions, including questions where the function can vary with the cutoff. [Elliott, *A local Turán–Kubilius inequality*](https://matwbn.icm.edu.pl/ksiazki/aa/aa49/aa4922.pdf) discusses Ruzsa's inverse second-moment estimate and the role of the logarithm. These are closely related background, but the finite absolute-error minimum on odd squarefree integers in (3) is not their stated statistic.
- [Schlage-Puchta](https://arxiv.org/abs/2307.11745) uses sieve bounds for the alternating online state complexity of primes and squarefree integers. [Shparlinski, *Communication complexity of some number theoretic functions*](https://doi.org/10.1016/j.aml.2006.05.024) gives lower bounds for the communication complexity of digit-sum and prime-divisor parity functions. Neither is the exact \(1\)-rectangle theorem for products of two primes on the contiguous high/low split.

The [fixed-order digit-stream note](./RoughDigitStreamWidth.md) addresses distinct continuation rows in a sequential model. Here certificates may cover arbitrary Cartesian products and deterministic communication may be interactive.

The optimal order in (3) is for its first-moment minimization problem. We do not claim that the logarithmic factors in the ordinary rectangle bound are necessary, or that the exact rectangle bound extends to approximate acceptance.
