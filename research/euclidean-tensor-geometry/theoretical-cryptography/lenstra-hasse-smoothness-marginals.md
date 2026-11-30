# Lenstra (1987): interval and congruence laws do not determine the smooth-order mass

This is a mathematical audit of the probability premise in §§1.9, 1.16 and 2.8–2.10 of Lenstra's [1987 paper](https://annals.math.princeton.edu/1987/126-3/p09) ([original pages](https://pages.cs.wisc.edu/~cs812-1/Lenstra1987.pdf)). It does not change the method in the paper, give a factoring or recovery procedure, or estimate the performance of an implementation. The construction below changes only an abstract probability law on known integers.

## 1. What the paper uses

Corollary (2.8) uses the **uniform-integer** smooth proportion in the inner Hasse interval, with center $p+1$ and radius $\sqrt p$. Its hypothesis requires at least three smooth integers there. The subtraction of two in Proposition (1.9)(b), carried through the affine-marked count in (1.16)(a), accounts for the possible exceptional fundamental discriminant, not for an interval endpoint. In (2.9), the theorem of [Canfield, Erdős and Pomerance, Corollary to Theorem 3.1](https://math.dartmouth.edu/~carlp/PDF/paper39.pdf) is about all positive integers up to a bound; the asserted analogue in the short interval is a separate unproved premise in Lenstra's argument. The printed bit count in (2.9) explicitly sets aside random-number generation. Conjecture (2.10) is not an unconditional bit-complexity theorem.

These are three distinct objects: an arithmetic count of smooth integers in a short interval, a law of curve orders, and the law obtained by weighting those orders by the number of affine marks. The marked law has the additional factor $s-1$ by the orbit count in Proposition (1.16). The pointwise upper bound from (1.9)(a), after normalization, is $O(p^{-1/2}\log p(\log\log p)^2)$ for the curve-order law and for its affinely marked variant: in the latter, $s-1=p+O(\sqrt p)$ uniformly on the support. The pointwise lower bound on the inner interval, apart from the two exceptions, is a different and stronger input than any macroscopic interval distribution.

## 2. A finite perturbation lemma

Let $J$ be an interval of positive integers containing at least $h$ points. Partition $J$ into consecutive blocks of lengths in $[h,2h-1]$, for example by merging any final short remainder into its predecessor. Let $1\le M\le h$ be an integer. A cell is one block intersected with one residue class modulo $M$; each nonempty cell has at least $n_0=\lfloor h/M\rfloor$ points.

Call an integer $y$-smooth if all its prime divisors are at most $y$. Take a nonempty finite set $\mathcal P$ of primes larger than $y$, none dividing $M$, and put
$
R=|\mathcal P|,\qquad D=\sum_{\ell\in\mathcal P}\frac{1}{\ell},
\qquad e=\frac1D+\frac{3R^2}{D^2 n_0}.
$
If $e<1$, then for every probability law $\mu$ on $J$, with $B=\max_s\mu(s)$, there is a law $\nu$ on $J$ with all of the following properties.

1. It assigns probability zero to $y$-smooth integers.
2. Its joint law of block index and residue modulo $M$ is exactly the original one. It admits a coupling with $\mu$ with displacement less than $2h$, and residue unchanged.
3. $\max_s\nu(s)\le B/(1-e)$.
4. $d_{\rm TV}(\mu,\nu)=\mu(\{s:s\text{ is }y\text{-smooth}\})$. This is the smallest possible TV distance even without the other constraints.
5. Uniformly over integer intervals $I$, the joint laws of $(\mathbf 1_{\{s\in I\}},s\bmod M)$ differ in TV by at most $4hB$.

**Proof.** In a particular cell of $n$ points let $X$ be uniform and $W=\sum_{\ell\in\mathcal P}\mathbf 1_{\{\ell\mid X\}}$. As the step $M$ is invertible modulo every $\ell$ and every product of two distinct selected primes, the one-prime and two-prime divisibility probabilities differ from $1/\ell$ and $1/(\ell\ell')$ by at most $1/n$. These are counts in consecutive progression indices, not a heuristic assumption that divisibility events are independent. The first and second raw moments therefore differ from those of the independent Bernoulli model by at most $R/n$ and $R^2/n$. In the independent model the mean is $D$, and the variance is at most $D$. Consequently
$
\mathbb E(W-D)^2\le D+(R^2+2DR)/n\le D+3R^2/n .
$
A $y$-smooth point has $W=0$, giving a smooth fraction at most $e$ in every cell.

Leave the original mass on nonsmooth points in place, and move the smooth mass of each cell uniformly to its nonsmooth points. At most $enB$ mass is spread over at least $(1-e)n$ points, giving the cap. This provides the coupling and the exact block–residue law. All the loss is on smooth points and all the gain is off them, which gives exact TV and optimality by testing the smooth set. For any interval test, only blocks that contain a boundary between points inside and outside the interval can contribute a discrepancy under the coupling. At most two blocks, each of length less than $2h$, contribute. This proves the last assertion even jointly with the full residue. $\square$

## 3. Application at the Hasse scale

Fix $0<\delta<1/2$, and take $\log y=o(\log p)$ with $y\ge2$ (so this includes every fixed exponent $\alpha>0$ in Lenstra's §2.9). Put
$
h=\lfloor p^\delta\rfloor,\quad m=\lfloor\delta\log p/16\rfloor,\quad
M=\operatorname{lcm}(1,\ldots,m),\quad Q=\lfloor p^{\delta/8}\rfloor .
$
For all sufficiently large $p$, $M\le p^{\delta/8}$ by the prime number theorem in the form $\log\operatorname{lcm}(1,\ldots,m)\le 2m$. Use the primes in $(\max(y,m),Q]$ as $\mathcal P$. The [prime reciprocal estimate of Mertens](https://gdz.sub.uni-goettingen.de/id/PPN243919689_0078?tify=%7B%22view%22%3A%22info%22%2C%22pages%22%3A%5B50%5D%7D) gives $D\to\infty$, since $\log Q/\log\max(y,m)\to\infty$. Also $R^2/n_0=O(p^{-5\delta/8})$, so $e=o(1)$.

This applies to either the full or the inner integer Hasse interval, and to any law on the chosen interval, without making it flat. The full vector of residues for all moduli $1\le r\le m$ is preserved **jointly**, not just one coordinate at a time. The same holds jointly with the block index. If $\mu$ has the curve-style pointwise upper bound in §1, all interval tests jointly with those residues change by at most
$
O\big(p^{-1/2+\delta}\log p(\log\log p)^2\big),
$
the cap changes by a factor $1+o(1)$, and the normalized trace changes by at most $2p^{-1/2+\delta}$ in the coupling. In particular, choosing $\delta<1/4$ preserves any $O(p^{-1/4})$ uniform-in-interval error bound that the original law satisfies. Any fixed-resolution limiting trace law is preserved.

For scale and prior art, [Birch's trace law](https://doi.org/10.1112/jlms/s1-43.1.57), the [effective interval version](https://arxiv.org/abs/1906.03534), [Kaplan–Petrow's torsion-family trace moments](https://arxiv.org/abs/1510.03980), and [Ma's short-interval and point-count refinements](https://arxiv.org/abs/2310.08791) concern genuine curve families. The construction here compares the information in specified interval, joint congruence and upper-bound statistics with the information needed to bound a smooth-event probability from below. Even those statistics together cannot certify positive smooth mass in an abstract law. The synthetic law is not claimed to be realized by elliptic curves, to preserve pointwise isogeny-class statistics, or to contradict the lower bound of (1.9)(b), the short-interval conjecture or any factoring theorem. In particular this is not a new result about the actual count of smooth integers in the short interval.

## 4. Fixed exact checks

The finite calculations were checked with rational arithmetic on 7,434 synthetic progressions and 837 finite input laws (17,484 cells and 21,744 interval–residue comparisons). For one flat toy law on the full interval at $p=1009$, with $h=13$, $M=6$, and $y=5$, there are 127 points and 54 cells, the largest smooth fraction of a cell is $2/3$, and the removed mass and TV are both $4/127$. The maximum atom moves from $1/127$ to $3/127$, attaining the cap with the exact cell fraction. These checks are only of the finite counting and mass identities.
