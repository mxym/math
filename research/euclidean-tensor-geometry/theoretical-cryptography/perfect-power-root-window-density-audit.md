# What “typical” can mean for a perfect-power root screen

[Bernstein–Lenstra–Pila (Math. Comp. 76, 385–388)](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/2007b/art.pdf) prove an unconditional, deterministic $b(\log b)^{O(1)}$ bit-time bound for **perfect-power classification**, where $b=\log_2 n$. The output is the largest $k$ such that $n$ is a $k$th power, not a prime factorization of $n$. The use of a computed coprime basis is not a factoring oracle. The paper tests prime-power exponents, not just prime exponents; these are different promises for a single batch when the required output is the maximal exponent. For example, a batch for the synthetic input $2^{p^2}$ that only contains the one exact prime-index root $2^p$ along with the input can have the one-element coprime basis $\{2^p\}$, which exposes exponent $p$ rather than the maximal exponent $p^2$. The earlier [Bernstein (1998), Theorem 1](https://cr.yp.to/papers/powers-ams.pdf) has finer bound $b\exp(O(\sqrt{\log b\log\log b}))$; the 2007 paper's comparison section includes the factor $b$, although its PDF abstract's more precise expression omits it.

The 2007 paper's “Performance in the typical case” paragraph suggests absolute accuracy $2^{-32}/b$ when discussing whether initial approximations suffice. We audit the **exact mathematical root-window predicate**, not any particular implementation of an approximation or its tie convention. The sharp distinction is that at radius $c/b$ the union of surviving windows has **logarithmic density zero but does not have natural density zero**. For a fixed absolute radius, there is a different limit both for how many exponents survive and for their ideal bit-weighted size. None of the statements below is a new way to classify, split, or find factors of an integer, a bound on the actual floating-point candidate list, or a runtime estimate.

## 1. Shrinking windows: logarithmic and natural density differ

Let $\mathcal Q=\{p^j:p\text{ prime},~j\ge1\}$, considered as a set of distinct positive integers greater than one. Write $\|t\|_{\mathbb R/\mathbb Z}$ for distance to an integer. For fixed $c>0$, let $E_c$ consist of positive integers $n\ge2$ for which some $q\in\mathcal Q$, $q\le b(n)=\log_2 n$, satisfies
$
                  \|n^{1/q}\|_{\mathbb R/\mathbb Z}\le c/b(n).
$
Define the local frequency $f_j=2^{-j}|E_c\cap[2^j,2^{j+1})|$ for integer $j\ge1$. Then
$
 \frac{1}{B}\sum_{j=B}^{2B-1} f_j
       =\Theta_c(1/\log B),\qquad
 \limsup_{j\to\infty} f_j\ge \min(1,e^{c/2}-1).
 \tag{1}
$
As a consequence,
$
 \frac{1}{\log X}\sum_{\substack{n\le X\\ n\in E_c}}\frac1n
       =\Theta_c(1/\log\log X), \qquad
 \liminf_{X\to\infty}\frac{|E_c\cap[1,X]|}{X}=0,\quad
 \limsup_{X\to\infty}\frac{|E_c\cap[1,X]|}{X}
       \ge \tfrac12\min(1,e^{c/2}-1).
 \tag{2}
$
The same conclusions hold if $\mathcal Q$ is replaced throughout by the primes alone.

**Upper bound.** Use the real coordinate $t=\log_2 n$ on $[B,2B)$ and enlarge the radius to $\delta=c/B$. For each $q\le2B$, restrict first to $t\ge q$, so $r=2^{t/q}\ge2$. Its range is an interval $[L,U]$ with $\log(U/L)\le (B/q)\log2$; the range is discarded if empty. The $t$-length of the event $\|r\|_{\mathbb R/\mathbb Z}\le\delta$ is at most
$
  \frac{q}{\log2}\sum_{a\in\mathbb Z:\,[a-\delta,a+\delta]\cap[L,U]\ne\varnothing}
                 \int_{a-\delta}^{a+\delta}\frac{dr}{r}
       \ \ll\ \delta q(1+\log(U/L))\ \ll_c\ 1.
 \tag{3}
$
Here $B$ is sufficiently large that $\delta\le1/4$; each integral costs $O(\delta/a)$, and the sum over consecutive positive $a$'s is bounded by the logarithmic range plus a constant. The number of $q$'s in $\mathcal Q$ up to $2B$ is $O(B/\log B)$ by the prime number theorem; the prime powers of exponent at least two contribute at most $O(\sqrt B\log B)$.

For transfer to integers on one shell, the normalized continuous $n$-measure is $2^{t-j}\log2\,dt$, bounded by a constant times $dt$. For fixed $q\ge2$, its enlarged event on that shell is a union of $O(1+2^{(j+1)/q})$ intervals in $n$, with endpoints allowed. Replacing length by integer count costs at most two per interval. Sum this error over $q\le2B$ and $B\le j<2B$, dividing each shell by $2^j$: the resulting error is $O(B\,2^{-B/2})$. A union bound followed by (3) proves the first upper bound in (1).

**Prime shells.** Take arbitrarily large prime $j$, use only $q=j$, and put $n=2^j u$ with $1\le u<2$. The nearest integer to this $q$th root is $2$ for all sufficiently large $j$. Uniformly in $u$,
$
          (j+\log_2 u)\big(2 u^{1/j}-2\big)
                              =2\log u+O(1/j).
$
Consequently the fraction of this shell in the event for this one exponent tends to $\min(1,e^{c/2}-1)$: the grid of $u$'s is uniform and the limiting threshold boundary has measure zero. This yields the lower bound in (1), using the prime number theorem for their number in $[B,2B)$.

For the logarithmic weight, the contribution of one full shell to the numerator in (2) is between $f_j/2$ and $f_j$. Summing (1) over dyadic ranges of $j$ gives $\Theta_c(J/\log J)$ up to shell index $J$: the lower bound uses the last full half-range, and for the upper bound the indices below $\sqrt J$ cost $O(\sqrt J)$ outright. For ordinary density take $X=2^{j+1}$ on prime shells to get the stated positive limsup. Conversely the ordinary density at $2^m$ differs by at most $O(2^{-m})$ from $\sum_{j<m}2^{j-m}f_j$. Average over $B\le m<2B$; the indices $j<B$ have total weight $O(1/B)$ and the rest average $O_c(1/\log B)$ by (1). Thus there is a subsequence tending to zero, as claimed.

This resolves which literal “almost all” claim is available for the **exact** window at $c/b$, including $c=2^{-32}$. For example, the stated precision by itself permits an approximation equal to the integer $2$ on the surviving part of a prime shell; no certificate excluding $2$ follows from that precision guarantee alone. Different approximation choices can behave differently. This is not a counterexample to the paper's classification correctness or worst-case bit-time theorem.

## 2. Fixed windows: frequency across exponents for every input

For $0\le\varepsilon\le1/2$ put $I_\varepsilon(r)=\mathbf 1_{\{\|r\|_{\mathbb R/\mathbb Z}\le\varepsilon\}}$. For each $n$, consider the fraction of tested exponents in the exact window:
$
  \frac{\sum_{q\le b,\,q\in\mathcal Q} I_\varepsilon(n^{1/q})}
       {|\mathcal Q\cap[2,b]|}
       =\mu_\varepsilon+O((\log b)^{-1/2}),\qquad
  \mu_\varepsilon=\int_2^\infty
       I_\varepsilon(r)\frac{\log2}{r(\log r)^2}\,dr .
 \tag{4}
$
The error is absolute and uniform in $\varepsilon$, as $b=\log_2 n\to\infty$ along any integers. Indeed $q/b\in(0,1]$ and $n^{1/q}=2^{1/(q/b)}$. The classical unconditional [de la Vallée Poussin effective PNT](https://arxiv.org/abs/2105.05317v5) has absolute error $O(z e^{-a\sqrt{\log z}})$ for the counting function at $z$, relative to $\operatorname{li}(z)$; including higher prime powers has the same error order. Truncate at root value $M=\exp(\gamma\sqrt{\log b})$ with $\gamma>0$ sufficiently small. This discards $q<b\log2/\log M$, at an $O((\log b)^{-1/2})$ cost in both normalized counting and uniform $dq/b$ measure. On the rest, the window is a union of $O(M)$ intervals, including truncated ones; counting closed rather than half-open endpoints changes the numerator by at most $O(M)$. The uniform endpoint error in the PNT is $O(b e^{-a'\sqrt{\log b}})$ for some $a'>\gamma$, so summing errors on those intervals and normalizing costs $o((\log b)^{-1/2})$. The normalized $\operatorname{li}$ density differs by $O(\log\log b/\log b)$ relatively from $dq/b$ on this remaining range. Change variables $r=2^{b/q}$ to get (4).

For $0<\varepsilon<1/2$, $2\varepsilon<\mu_\varepsilon<1$. In fact the weight $w(r)=(\log2)/(r(\log r)^2)$ is positive and strictly convex, as follows by writing it as $(\log2)\int_0^\infty t r^{-1-t}\,dt$. On each integer interval $[a,a+1]$, the sum of the paired densities $w(a+x)+w(a+1-x)$ is strictly decreasing for $0<x<1/2$. The window selects the initial fraction $2\varepsilon$ of this paired interval, of strictly greater than proportional mass. In particular, for any fixed positive $\varepsilon$, the window eventually has many surviving exponents for **every** input; this is a different statement from (1), where $\varepsilon=c/b$.

## 3. Fixed windows: bit-weighted fluctuations over inputs

Now keep $0<\varepsilon<1/2$ fixed, put $\rho=2\varepsilon$, and choose $n$ uniformly from the integers $[X,2X)$ as the integer $X$ tends to infinity. The normalized ideal candidate-size statistic
$
 W(n)=\sum_{q\le b(n),\,q\in\mathcal Q}\frac1q I_\varepsilon(n^{1/q})
$
has a different limiting statement:
$
   W(n)-\rho\sum_{q\le b(n),\,q\in\mathcal Q}\frac1q
      \ \xrightarrow{\ \mathrm{law}\ }\ 
      Z_\rho=\sum_{q\in\mathcal Q}\frac{B_q-\rho}{q},
 \tag{5}
$
with convergence of first and second moments. Here the $B_q$ are independent Bernoulli variables of mean $\rho$; the series converges in $L^2$. The weights reflect ideal size, since the binary length of the unique candidate integer within radius $\varepsilon$, when present, is $b(n)/q+O(1)$. Thus dividing the sum of those lengths by $b(n)$ changes $W(n)$ by $O(1/\log b(n))$ uniformly. This accounting excludes any work spent obtaining the approximations, and it refers to the exact window only. The weights of **all** exponents sum to $\log\log b+\mathfrak M+\sum_p1/(p(p-1))+o(1)$, with the usual prime Mertens constant $\mathfrak M$. This uses Mertens' theorem and the absolutely convergent reciprocal sum for higher prime powers. In particular the ratio of the ideal surviving size to the size over all exponents tends to $\rho$ in probability, while the unweighted exponent frequency tends pointwise to $\mu_\varepsilon>\rho$.

To prove (5), let $A_p(u)=I_\varepsilon(u^{1/p})-\rho$, with $p$ here any exponent in $\mathcal Q$. The centered periodic function of the root variable has a bounded primitive. For any interval $J\subset[X,2X]$, substitute $v=u^{1/p}$ and integrate by parts with the monotone weight $p v^{p-1}$. This gives
$
             \left|\int_J A_p(u)\,du\right|
                          \ll pX/X^{1/p}.
 \tag{6}
$
For fixed exponents, any nonempty product of centered indicators has vanishing mean: take its smallest exponent $p$, and partition according to the breakpoints of the other indicators. There are $O(1+\sum_{q>p} X^{1/q}/q)$ intervals for that fixed finite list. On each such interval apply (6). After dividing by $X$ the bound tends to zero, since $q>p$. Passing from real length to integer counting costs $O(X^{-1/2})$ for each fixed list: each threshold contributes at most a constant count error, and all exponents are at least two. Thus the finite vectors converge to independent Bernoulli vectors. The fixed-coordinate phenomenon is classical in the broader [Hardy-field equidistribution theory](https://doi.org/10.1007/BF02835955); we use (6) below also for growing exponents.

For two exponents $2\le p<q$, the same argument gives the following uniform bound over integer $n\in[X,2X)$:
$
  \left|\mathbb E[A_p(n)A_q(n)]\right|
       \ \ll\ pX^{-1/p}(1+X^{1/q}/q)+X^{-1/2}.
 \tag{7}
$
Indeed the $q$-root window changes value only $O(1+X^{1/q}/q)$ times, by the mean value theorem on $[X,2X]$; the $p$-root and $q$-root combined breakpoints have count $O(\sqrt X)$. Changes that happen exactly at integers are covered by the same rounding error.

Put $B=\log_2 X$ and $Y=(\log X)/(10\log B)$, so $X^{1/Y}=B^{10}$. The reciprocal weight of all exponents $Y<q\le B+1$ is $O(\log\log B/\log B)$: partition their range into $O(\log\log B)$ multiplicative dyadic intervals, each having reciprocal weight $O(1/\log B)$ by the upper bound on the prime-power counting function. This part is uniformly $o(1)$ even before centering. For the range $M<p<q\le Y$, the far pairs $q\ge2p$ have the right hand side of (7) uniformly $O(B^{-5})$, because $X^{-(1/p-1/q)}\le B^{-5}$. Their weighted total is $o(1)$. For the near pairs use $|A_p A_q|\le1$ and
$
    \sum_{\substack{p>M\\p\in\mathcal Q}}\frac1p
                   \sum_{\substack{p<q<2p\\q\in\mathcal Q}}\frac1q
       \ll\sum_{\substack{p>M\\p\in\mathcal Q}}\frac1{p\log p}
       \ll 1/\log M .
$
The last bound follows by dyadic intervals and the same prime-power count. The diagonal square weights total $O(1/M)$. This shows that the $L^2$ error on truncating the centered statistic to $q\le M$ can be made arbitrarily small uniformly as $X\to\infty$. Finite-vector convergence followed by this truncation proves (5) and the stated moment convergence.

The limit is non-Gaussian and has a smooth density. Its variance is $\rho(1-\rho)\sum_{q\in\mathcal Q}q^{-2}>0$. The third cumulant is $\rho(1-\rho)(1-2\rho)\sum q^{-3}$, nonzero unless $\rho=1/2$; at that value the fourth cumulant is $-\sum q^{-4}/8$. Cumulants follow by the absolutely locally convergent product of centered moment generating functions. For smoothness the characteristic function has modulus at most $\exp(-c_\rho |t|/\log |t|)$ for large $|t|$, using just the prime exponents $q\in[|t|,2|t|]$: each factor has squared magnitude $1-4\rho(1-\rho)\sin^2(t/(2q))$, at most a constant strictly less than one, and there are $\gg |t|/\log|t|$ such primes. Fourier inversion and integrability after any polynomial weight give the claim.

## Checks and scope

Fixed synthetic checks compared exact integer hit counts to rational interval measures on 448 marginal and 1,568 joint fixtures, with 73,152 individual small predicate comparisons. There were 44 exact rational brackets for the moving prime-shell window and 20 finite independent-law moment checks. The proofs do not rely on those finite checks. They concern only the stated real proximity predicate, not a scheme for learning factors, any implementation of the published classification algorithm, or classical general-integer factoring performance.
