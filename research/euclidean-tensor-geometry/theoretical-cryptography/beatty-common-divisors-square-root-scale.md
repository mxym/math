# Large prime common divisors of an index and its Beatty value

Put \(G(N)=\gcd(N,\lfloor\sqrt2\,N\rfloor)\). The classical coprimality problem studies \(G(N)=1\) for an index and its Beatty value. This note studies a different regime: common prime divisors with size close to \(\sqrt N\), including after removal of all small prime divisors of the index.

All logarithms are natural. For any fixed \(A>0\), put
\[
Y=\sqrt X\,\exp(-(\log\log X)^2), \qquad Z=(\log X)^A .
\]
As \(X\to\infty\), the number of integers \(N\in[X,2X)\) such that \(N\) has no prime divisor \(\le Z\) and \(G(N)\) has a prime divisor in \((Y,2Y]\) is
\[
(1+o(1))\,\frac{e^{-\gamma}X}{2Y\log Y\log Z}.                     \tag{1}
\]
We also prove a matching-order count at a fixed constant times \(\sqrt X\) when the small-prime exclusion is dropped. These are sparse assertions about ordinary integers, not worst-case coverage, a result on balanced semiprimes, or a full prime decomposition.

## 1. Divisibility and elementary rotation estimates

Write \(\alpha=\sqrt2\) and let \(p,d,m\) be positive integers. Directly splitting the integer and fractional parts of \(\alpha d m\) gives
\[
p\mid\lfloor\alpha p d m\rfloor
\quad\Longleftrightarrow\quad
\{\alpha d m\}<1/p .                                               \tag{2}
\]
The interval is half-open. The equivalence does not use any approximation to \(\alpha\).

Every integer \(t\ge1\) satisfies \(\|t\alpha\|\ge1/(4t)\), by taking its nearest integer \(a\) and comparing \(|2t^2-a^2|\ge1\) with \(t\alpha+a\le4t\). Consequently \(\|t d\alpha\|\ge1/(4dt)\). If \(q_i,q_{i+1}\) are consecutive convergent denominators of \(d\alpha\), the convergent bound \(\|q_i d\alpha\|<1/q_{i+1}\) implies \(q_{i+1}\le4d q_i\).

For any arc \(J\) of the circle and \(M\) consecutive integers \(m\), uniformly in the starting index,
\[
\#\{m:\{d\alpha m\}\in J\}=M|J|+O(d\log(2+M)).                   \tag{3}
\]
For the proof, in a block of length \(q_i\) set the initial point of the exact rotation as the phase, and compare subsequent points with the rational grid from the convergent. Their circular distances are at most \(1/q_i\), so membership can change only near the two endpoints, with an absolute bound on the discrepancy. Greedily break an arbitrary block into convergent-length blocks. Each denominator is used at most \(4d\) times because the remainder before using it is less than the next denominator; there are \(O(\log(2+M))\) distinct denominators because \(q_{i+2}\ge2q_i\). This proves (3), including for tiny arcs and arbitrary starts.

There is also a deterministic size cap. Write \(N=g t\), \(\lfloor\alpha N\rfloor=g b\) for \(g=G(N)\). Then \(0<\alpha t-b<1/g\), and
\[
\alpha t-b=\frac{2t^2-b^2}{\alpha t+b}>\frac1{2\alpha t} .
\]
Thus \(g^2<2\alpha N\). In particular, for \(p,p'>Y\) distinct primes and for the scale \(Y\) of (1), \(p\) and \(p'\) cannot both divide \(G(N)\) for \(N\in[X,2X)\) once \(X\) is large: their product exceeds the cap on \(g\).

## 2. Small-prime exclusion at the growing scale

Take a prime \(p\in(Y,2Y]\) and squarefree \(d\) composed of primes \(\le Z\). For all sufficiently large \(X\), \(p>Z\). Applying (2) and (3) on the interval for \(m\) determined by \(pdm\in[X,2X)\) gives
\[
\#\{N\in[X,2X):pd\mid N,\ p\mid \lfloor\alpha N\rfloor\}
 =\frac{X}{d p^2}+O(d\log(2+X)).                                 \tag{4}
\]
The interval-lattice rounding contributes at most \(1/p\). Formula (4) is uniform also as the elementary rotation multiplier \(d\) varies.

Use alternating upper and lower inclusion-exclusion to impose the small-prime exclusion, at consecutive truncation orders around \(h=\lceil100\log\log Z\rceil\). The number of terms at either order and the largest included \(d\) are each at most \((1+Z)^{h+2}\). The main-term weight in (4) is \(1/d\); the truncation differs from
\[
V(Z)=\prod_{\ell\le Z,\ \ell\ {\rm prime}}(1-1/\ell)
\]
by \(o(1/\log Z)\). Indeed, with \(H=\sum_{\ell\le Z,\ \ell\ {\rm prime}}1/\ell\sim\log\log Z\), the tail of its elementary symmetric sums is bounded in absolute value by \(\sum_{j\ge h-1}H^j/j!\), which is \(O((\log Z)^{-2})\) by the factorial bound and the geometric ratio after that order. By Mertens' product theorem \(V(Z)\sim e^{-\gamma}/\log Z\).

The total absolute error over all \(p\) and all included terms is
\[
O\bigl(Y(1+Z)^{2h+4}\log(2+X)\bigr)
 =Y\,\exp\bigl(O_A(\log\log X\,\log\log\log X)\bigr).
\]
It is \(o(X/(Y\log Y\log Z))\) since \(X/Y^2=\exp(2(\log\log X)^2)\). By the size cap in §1 there are no repeated indices between distinct primes in the band. Finally \(\sum_{Y<p\le 2Y}p^{-2}\sim 1/(2Y\log Y)\) by partial summation from the prime number theorem. This proves (1). The same argument works whenever \(Y/\!X^{1/4}\to\infty\) and the displayed error is \(o(X/(Y\log Y\log Z))\); no uniform assertion is made about shorter scales with the small-prime exclusion.

## 3. The true square-root scale without sieving

There is a fixed \(c>0\) such that for every sufficiently large \(X\), writing \(Y=c\sqrt X\), the number of \(N\in[X,2X)\) having a prime \(p\in(Y,2Y]\) dividing \(G(N)\) is \(\asymp_c\sqrt X/\log X\).

For the lower bound choose one \(m\in[X/Y,(11/10)X/Y]\) with \(\{\alpha m\}<1/(2Y)\). To see it exists, the interval of integers has length \(M\sim X/(10Y)\). A convergent denominator \(q\) of \(\alpha\) with \(q\le M<q_{\rm next}\) satisfies \(q>M/4\) by the above ratio bound. Over an initial block of length \(q\), the rational grid and single-block argument show a count \(q/(2Y)+O(1)\). Its main term is at least a fixed multiple of \(1/c^2\), so a sufficiently small constant \(c\) guarantees a positive count, with no preference required on the starting phase. For each prime \(p\in[(4/3)Y,(5/3)Y]\), \(pm\in[X,2X)\), and (2) gives \(p\mid G(pm)\). Those indices are distinct, and the prime number theorem gives the lower bound.

For the upper bound, for each \(p\in(Y,2Y]\) the possible \(m\) lie in a block of length at most \(2X/Y+1\). Their circular angles are separated by at least \(1/(4(2X/Y+1))\) by the norm bound, so the arc \([0,1/Y)\) contains \(O_c(1)\) of them. Sum over primes for the upper bound. This proof does not require \(m\) to be prime or lack small prime divisors, and makes no such assertion.

## 4. Exact bit cost and relation to earlier work

For \(L\) the binary length of \(N\), the integer square root of \(2N^2\) is exact and has \(O(L)\) bits. Binary search with elementary multiplication computes it in \(O(L^3)\) bit operations. The integer gcd has the same conservative cost: \(O(L)\) Euclidean divisions of at most \(O(L)\)-bit integers. For \(N\ge3\) the Beatty value lies strictly between \(N\) and \(2N\), so a common divisor exceeding 1 is always proper. All integers in (1) therefore give a genuine divisor with a prime factor of size \(N^{1/2-o(1)}\) from this quantity alone. This is not a claim that arbitrary inputs yield information, and the intervals in (1) do not imply a fixed ratio between the prime and its cofactor.

[Watson, *On integers n relatively prime to [αn]* (1953)](https://doi.org/10.4153/CJM-1953-050-9) proves the limiting gcd-one density for irrational slopes and already uses floor divisibility; [Bergelson–Richter](https://arxiv.org/abs/1611.08044) gives coprimality laws for many further functions. These fixed-gcd results are not the assertion here. The argument concerns a growing prime band with shrinking rotation targets, retains the small-prime sieve almost up to square-root scale, and gives a direct unsieved bound at that scale. It does not claim priority across all shrinking-target or Beatty-sequence literature.
