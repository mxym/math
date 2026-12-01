# Power-free integers under coordinate queries: exact positive subcubes and nearly full reading

2026-12-01. Proof and finite arithmetic checks.

## 1. Scope and results

Fix an integer $r\ge2$. An odd positive integer is called $r$-free if it is not divisible by $p^r$ for any prime $p$. The $m$ input coordinates are the binary digits of $x\in[0,2^m)$, and the represented positive integer is $N=2x+1$. All the conclusions also hold in the exact-bit-length model $N=2^{m+1}+2x+1$ with the leading and odd bits fixed, and $m$ remaining variable bits.

* **Exact positive certificates.** Every coordinate subcube consisting entirely of $r$-free integers has at most $3^r-2$ free bits. For every sufficiently large $m$ this bound is attained, for a fixed set of free positions whose allowable high prefixes have positive natural density. For $r=2$ the maximum is seven, so the minimum positive certificate size is exactly $m-7$ for all sufficiently large $m$. There is an exact local criterion on any one fixed set of positions for attainment somewhere, and a simple necessary classification of the extremal positions modulo the order of 2.
* **Uniform observations.** Consider a coordinate decision tree, deterministic or randomized, whose paths read at most $m-d$ distinct bits. If $d\to\infty$, its transcript cannot distinguish uniform inputs conditioned on $r$-freeness from uniform inputs conditioned on non-$r$-freeness with any fixed advantage. In particular the best average error under uniform input tends to the error of the constant majority prediction, and fixed worst-case error $\varepsilon<1/2$ requires $m-O_{r,\varepsilon}(1)$ queries. For every fixed $d$, in contrast, there is a positive improvement over the uniform majority rule with $m-d$ queries.
* **Exact trees.** The minimum number of leaves of an exact coordinate decision tree is $\Theta_r(2^m)$. Under uniform input, every exact tree has expected queried depth at least $m-O_r(m/(\log m)^{r-1})$.

The model concerns observations of individual coordinates only. A coordinate certificate is a set of fixed bits with all completions valid, not a general proof of an integer property. There is no corresponding lower bound here for bit running time after the full input is read, for parity or other aggregate queries, for circuits, or for recovering prime factors.

## 2. The largest positive coordinate subcube

For an odd modulus $q$, a nonempty proper subset $S$ of $\mathbb Z/q\mathbb Z$ cannot equal its translate $S+a$ by a unit $a$, because that translation generates the whole group. Therefore $|S\cup(S+a)|\ge |S|+1$ unless $S$ is already full. If the free positions in the binary expansion of $N$ form a set $J$ of $k$ positive exponents, its values are
$
 a+\Sigma_J,\qquad
 \Sigma_J=\left\{\sum_{j\in J}\epsilon_j2^j:\epsilon_j\in\{0,1\}\right\},
$
where the base $a$ is odd and has zeros at the free positions. Using the translate bound $k$ times, $\Sigma_J$ occupies at least $\min(k+1,q)$ residues. Take $q=3^r$. If $k\ge q-1$, some completion is divisible by $q$. This proves the uniform upper bound.

There is a sharper description at $k=q-2$. If two free weights are neither equal nor opposite modulo $q$, adding those two first produces the four distinct residues $0,b,c,b+c$; the remaining additions then make the set full. Conversely, if all weights are in $\{c,-c\}$ for one unit $c$, and $u$ are negative while $v$ are positive, with $u+v=q-2$, the subset sums are the $q-1$ residues $-uc,(-u+1)c,\ldots,vc$. The omitted residue is $(v+1)c$. Thus a maximum positive subcube must have such a collection of weights and satisfy $a\equiv-(v+1)c\pmod q$. Since $2$ has order $2\cdot3^{r-1}$ modulo $3^r$, this weight condition says that all the exponents in $J$ agree modulo $3^{r-1}$. The order assertion follows from the order two modulo 3 and $v_3(4^{3^j}-1)=j+1$, obtained by repeated cubing. The modulo-$3^r$ conditions alone do not guarantee avoidance of the other powers.

## 3. Which fixed position sets actually occur?

For an arbitrary fixed finite $J$, write $\nu_p=|\Sigma_J\bmod p^r|$ for odd primes $p$. A necessary and sufficient condition for some positive cube with these free positions, without fixing the overall bit length, is
$
 \nu_p<p^r\quad\text{for every odd prime }p.
$
Necessity follows from coverage at any prime. Only the primes with $p^r\le 2^{|J|}$ can fail the test.

For sufficiency, choose $B>\max J$ and fix all other low bits except bit 0 to zero, so the bases have the shape $a=2^B t+1$. For $t\in[0,X)$, exclusion of the prime powers with $p\le Y$ leaves a proportion $\prod_{3\le p\le Y}(1-\nu_p/p^r)+O_{J,r,Y}(1/X)$, by the Chinese remainder theorem and invertibility of $2^B$. The omitted large-prime failures, summed over all fixed shifts, have count at most
$
 |\Sigma_J|\left(X\sum_{p>Y}p^{-r}+O_{J,r}(X^{1/r})\right).
$
Each shift excludes at most one residue class modulo $p^r$, and for a positive value of size $O_J(X)$ only primes $p=O_{J,r}(X^{1/r})$ can occur. The count of these possible primes can be bounded by the count of all integers in that range. Taking $X\to\infty$ then $Y\to\infty$ yields the density
$
 \prod_{p\ge3}(1-\nu_p/p^r)>0.
$
The product converges to a positive value because every factor is positive, $\nu_p\le|\Sigma_J|$, and $\sum_p p^{-r}<\infty$. Taking differences of the counts for $t<X$ and $t<2X$ shows the existence of such cubes in every sufficiently large exact bit length.

To attain $k=3^r-2$, choose $k$ distinct positive exponents congruent modulo each $\varphi(p^r)$ for odd $p$ with $p^r\le2^k$. For those primes the weights are all equal modulo $p^r$, so $\nu_p=k+1\le p^r-1$; for the other primes the number of shifts is too small to cover. This gives the claimed matching construction. A small local illustration for $r=2$: $J=\{1+3i:0\le i<7\}$ has $(\nu_3,\nu_5,\nu_7,\nu_{11})=(8,25,44,97)$ and fails even though its modulo-9 structure is extremal; $J=\{1+15i:0\le i<7\}$ gives $(8,19,44,60)$ and is admissible. These sizes follow by starting at $\{0\}$ and adjoining each unit translate.

For a fixed $N$ with $f(N)=1$, any positive coordinate certificate fixes at least $m-(3^r-2)$ bits, regardless of how it was found. The number of odd $r$-free integers in the input space is $(\delta_r+o(1))2^m$ with $\delta_r=\prod_{p\ge3}(1-1/p^r)>1/2$, either by the above argument for no free positions or by the truncation in §4. Since positive leaves each contain at most $2^{3^r-2}$ inputs, there must be at least $(\delta_r+o(1))2^{m-(3^r-2)}$ leaves; querying everything gives at most $2^m$.

## 4. Arbitrary free bits mix modulo all fixed small powers

Let $f$ be the true Boolean predicate and $g_Y$ the predicate excluding just $p^r$ with $3\le p\le Y$. Put $M=\prod_{3\le p\le Y}p^r$ and $\delta_Y=\prod_{3\le p\le Y}(1-1/p^r)$, where both products range over primes and $Y\ge3$. On any coordinate subcube with $e\ge d$ free bits, under the uniform distribution there, $N=a+\sum_{j\in J}\epsilon_j2^j$ with independent fair bits. For each nontrivial additive character $\chi_t(s)=\exp(2\pi i t s/M)$, one has
$
 \big|{\mathbb E}\chi_t(N)\big|=\prod_{j\in J}\left|\frac{1+\chi_t(2^j)}2\right|
 \le \cos(\pi/M)^e.
$
Indeed $2^j$ is a unit modulo the odd $M$, so $t2^j$ is nonzero even for a character index $t$ not coprime to $M$. Hence for every residue the discrepancy from $1/M$ is at most $(M-1)M^{-1}\cos(\pi/M)^d$ by Fourier inversion. Summing the discrepancies over the $g_Y=1$ residues gives, uniformly over all such subcubes,
$
 |\Pr(g_Y=1\mid\text{subcube})-\delta_Y|\le\eta,\qquad
 \eta=(M-1)\exp(-d/M^2).
$
Here the weaker exponential bound follows from $\cos z\le\exp(-z^2/2)$ for $0\le z<\pi/2$.

For the large primes only the **unconditional** error is needed. On uniform odd inputs within either bit-length convention,
$
 \lambda_Y=\Pr(f\ne g_Y)
 \le \sum_{p>Y}p^{-r}+O_r(2^{-m(1-1/r)}).
$
Each $p^r$ excludes one class of $x$, with rounding error at most $2^{-m}$; only $p<2^{(m+2)/r}$ can divide an input to that power. These bounds also show $\Pr(f=1)\to\delta_r$. The inequality $\delta_r>1/2$ follows, for example, from $\sum_{n\ge3}n^{-2}\le 1/9+\int_3^\infty s^{-2}ds=4/9$. Also $1-\delta_r>0$, already from prime 3.

Take $d$ sufficiently large and $Y=\lfloor c_r\log d\rfloor$ with a sufficiently small fixed $c_r>0$. Then $M\le d^{1/4}$: the elementary bound $\sum_{p\le Y}\log p=O(Y)$ follows by using $\prod_{h<p\le2h}p\le\binom{2h}{h}\le 4^h$ on dyadic $h$. Therefore
$
 \eta+\lambda_Y\ll_r (\log d)^{1-r}+2^{-m(1-1/r)}.
$
This use of a growing cutoff is optional for qualitative convergence: first fix $Y$, let $d,m\to\infty$, then increase $Y$.

## 5. Query consequences

For a deterministic tree of path depth at most $m-d$, every transcript leaf is a coordinate subcube with at least $d$ free bits. On the whole cube and on each such leaf the $g_Y$ density differs from $\delta_Y$ by at most $\eta$. If $A$ is the indicator of any event determined by the transcript and $p_m=\Pr(f=1)$, then
$
 \left|\mathbb E\big[A(f-p_m)\big]\right|\le2(\eta+\lambda_Y).
$
Indeed split into $A(f-g_Y)$, $A(g_Y-\delta_Y)$, and $A(\delta_Y-p_m)$, bounded respectively by $\lambda_Y,\eta,\eta+\lambda_Y$. The calculation is also valid for randomized trees and any event of the coins and transcript, by conditioning on the coins and averaging the common bound. Thus the difference of event probabilities conditioned on $f=1$ and $f=0$ is at most $2(\eta+\lambda_Y)/(p_m(1-p_m))$. This holds for all events, so it is an upper bound on total variation between the two transcript distributions. Since $p_m\to\delta_r\in(1/2,1)$, fixed worst-case error $\varepsilon<1/2$ forces $d=O_{r,\varepsilon}(1)$: the event of outputting 1 would otherwise have conditional probability gap at least $1-2\varepsilon$, contradicting the bound. Under uniform input the improvement over constant 1 is at most $2(\eta+\lambda_Y)$: error against $g_Y$ is at least $1-\delta_Y-\eta$ on each leaf, $\Pr(f=0)\le1-\delta_Y+\eta+\lambda_Y$ on the whole cube, and changing the target from $g_Y$ to $f$ costs at most $\lambda_Y$.

For each fixed $d$ there is a positive improvement over constant 1 with depth $m-d$. Leave the lowest $d$ variable bits unread. For the $2^d$ completions of the form $N=2^{d+1}t+1+2s$, $0\le s<2^d$, choose a different fixed odd prime $p_s$ and require $2^{d+1}t+1+2s\equiv0\pmod{p_s^r}$ for each $s$. By the Chinese remainder theorem, this is one congruence class of the known prefix $t$ modulo the fixed product. When that class occurs all completions are not $r$-free, and outputting 0 there, otherwise 1, improves the average error by a proportion tending to the reciprocal of the product. In the exact-bit-length model the prefix ranges over a shifted interval, with the same limiting proportion.

For an exact tree, let $D$ be its number of unread bits on the uniform input. For $d\ge3^r-1$, every leaf with at least $d$ unread bits is negative by §2. On such leaves, $g_Y=1$ on at least $\delta_Y-\eta$ of the uniform conditional inputs. Thus
$
 (\delta_Y-\eta)\Pr(D\ge d)\le\Pr(f\ne g_Y)=\lambda_Y.
$
With the choice of $Y$ in §4, the denominator is bounded below for all sufficiently large $d$, so $\Pr(D\ge d)\ll_r (\log d)^{1-r}+2^{-m(1-1/r)}$. Split the tail sum for $\mathbb E D$ at $d=\lfloor\sqrt m\rfloor$; the resulting bound is $O_r(m/(\log m)^{r-1})$. The same conclusions hold for a zero-error randomized tree by averaging, since for a finite input set almost every seed is correct on every input.

## 6. Comparison and checks

[Bernasconi, Damm and Shparlinski, *Circuit and Decision Tree Complexity of Some Number Theoretic Problems*, §5 and preprint Theorem 11](https://doi.org/10.1006/inco.2000.3017) study prescribed-bit square-free counts and obtain a subexponential-in-$m$ lower bound on the number of leaves of an exact decision tree. Their [average-sensitivity paper](https://researchers.mq.edu.au/en/publications/the-average-sensitivity-of-square-freeness/) already obtains a linear lower bound on the average depth by a different method. [Dietmann, Elsholtz and Shparlinski, *Prescribing the binary digits of squarefree numbers and quadratic residues*, Theorem 3.1](https://arxiv.org/abs/1601.04754) prove a pointwise density asymptotic after fixing an arbitrary set of fewer than $(2/5-\varepsilon)m$ of the digits, for fixed $\varepsilon>0$, with the odd bit fixed, a stronger uniform statement about the untruncated predicate in that range. The proof here does not extend their pointwise asymptotic to almost fully prescribed inputs. It uses uniformity for the small-prime truncation at every sufficiently large-dimensional leaf and only total variation of the remaining failures on the full input cube. The dimension cap uses an elementary modular translate, and the matching existence uses a fixed finite tuple and its local-density product.

Finite checks enumerated 282,904 unit-weight configurations for $q=9,27$, including every ordered seven-tuple of units modulo 9, checking the equality classification and full-coverage tests. An independent brute evaluation of the $r=2,3$ Boolean predicates for $5\le m\le11$ checked 531,198 coordinate-subcube states, including optimal finite error counts under a depth cap by direct tree recursion. These checks support, but do not replace, the asymptotic arguments.
