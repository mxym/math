# Transfer of the prime matching threshold to quasipolynomial start intervals

This companion note extends the [full-period prime matching theorem](https://github.com/mxym/math/blob/9f0fa9ae88de30687e120805d60e5da8a459fb84/research/euclidean-tensor-geometry/theoretical-cryptography/prime-distinct-multiples-primorial-period-typical-threshold.md). Its two conclusions also hold uniformly when \(m\) is an integer sampled uniformly from **any** interval of \(X=X(n)\) consecutive starts with
\[
 X\ge \exp(C(\log n)^2)
 \tag{1}
\]
for a sufficiently large absolute \(C\). Thus, with \(D=n^{2/3}(\log n)^{2/3}\), the probability that the shortest right interval matching all primes \(p\le n\) has length at most \(2n-tD\) tends to \(e^{-t^3/24}\) for fixed \(t\ge0\) and to 1 for \(t<0\); its expectation is \(2n-24^{1/3}\Gamma(4/3)D+o(D)\). The primorial period is much larger (\(\exp((1+o(1))n)\)). There is no claim that (1) is necessary, that polynomial-length sampling suffices, or that the result addresses the worst start. All rounding of lengths is to integers; the (O(1)) changes do not affect the limits or the tail bounds. This extension has been checked by the author.

## 1. A bounded configuration costs one CRT class

For distinct prime labels \(p_i\le n\), prescribing their first positive offsets \(U_{p_i}\) in their residue classes fixes one class of \(m\) modulo \(\prod_i p_i\). Hence the probability over any interval of \(X\) starts differs from the exact full-period product-model probability by at most \(1/X\), no matter how large that product is. The same is true when the variable start is shifted by the deterministic length reserved for small primes: the shifted start still ranges over \(X\) consecutive values.

A concrete edge of the first-two-choice graph in the companion proof specifies one label \(p\), one exact lower endpoint \(U_p\), and the known admissibility \(U_p+p\le H\). A concrete mark specifies \(p\), its exact vertex \(U_p\), and the known \(U_p\in J_p\). Thus any valid embedding of a labelled collection of edges and marks is one class as above. A repeated label is impossible if it is assigned to two distinct graph edges or to an edge and a mark; the upper bounds below discard those invalid embeddings. When two pair-collision indicators share a label, their prescribed values must agree, and one class remains after identifying all shared labels.

For the fixed-order factorial moments in the companion proof, a \(j\)-tuple of pair indicators uses at most \(2j\) prime labels and prescribes a position within \([1,2n]\) for each of at most \(j\) connected components of its pair graph. There are at most \(O_j(n^{3j})\) such configurations to sum, so their aggregate moment error is \(O_j(n^{3j}/X)=o(1)\) for each fixed \(j\). This comparison is simultaneous for \(H=\lfloor2n-tD\rfloor\) and the tail length after a small-prime reserve. In particular the limiting probability of no singleton collision is unchanged. For \(t=0\), compare first moments or use the same fixed-\(\eta\) monotonicity as in the companion proof.

## 2. Truncate long graph paths before the arithmetic transfer

Let \(\Lambda=\sum_{p>T}1/p\), over primes up to \(n\), with \(T\) as in the corresponding application of the companion proof. In the critical window \(T=\lfloor n^{1/2}(\log n)^{1/4}\rfloor\); for the upper excess tail the chosen \(T_u\)'s only increase the available lower cutoff up to harmless constants. In both cases \(\Lambda<0.8\) for large \(n\). The product model bound for a simple path with \(K\) edges is \(2n\Lambda^K\) after summing all possible roots and distinct prime labels: for each fixed label and current vertex there is at most one other endpoint and probability at most \(1/p\). Choose \(K=\lceil100\log n\rceil\), to make \(2n(0.8)^K=O(n^{-20})\). (Any sufficiently large constant in front of \(\log n\) works.)

On the event of no such simple path, each non-singleton obstruction from the companion proof admits a witness with at most \(3K+O(1)\) vertices: in a bicyclic subdivision each of its at most three constituent paths or cycles must have fewer than \(K+1\) vertices, in a marked lollipop both constituent parts have this bound, and in two distinct connected marks the joining simple path has fewer than \(K\) edges. It is therefore enough to detect an explicit path of length \(K\) or one of the bounded-size shapes.

For each shape with at most \(3K+O(1)\) vertices, there are at most \((2n)^{3K+O(1)}\) choices of positions and the at most two mark labels, times a polynomial in \(K\) for the possible combinatorial shapes: every two-choice edge label is determined by the positive distance between its endpoints, so has no extra choice. If an assigned position lies beyond \([1,2n]\), the configuration is impossible (this includes larger \(H\) with only the first two choices). This deliberately coarse count also covers the length-\(K\) path. By the single-class bound of §1, the total rounding in the union estimate is at most
\[
 \frac{\exp(O((\log n)^2))}{X}=O(n^{-15})
 \tag{2}
\]
if \(C\) in (1) is large enough. All constants here are absolute and do not depend on the chosen start interval, on any fixed critical parameter \(t\), or on the upper-excess parameter \(u\).

In the full-period model the sum of witness probabilities over the bounded-size shapes is bounded by exactly the same \(\Lambda\)-weighted union bounds already proved, since they were sums of probabilities even before restricting sizes. The long-path term is \(O(n^{-20})\). Consequently the graph sufficiency probabilities and all the small-reserve sandwiches in the full-period argument transfer to intervals satisfying (1). In the upper-excess regime \(u\ge1\), one keeps the bound \(O(n/T_u^2)\) with the same added \(O(n^{-15})\) (there are then no marks).

## 3. First and second moments give an integrable lower tail without Chernoff transfer

For \(D\le\Delta\le n\), use the same top prime set \(S=\{p:n-\Delta/4\le p\le n\}\) and a common singleton interval \(J\) of cardinality \(\asymp\Delta\) from the companion proof. By the short-interval prime number theorem \(|S|\asymp\Delta/\log n\) uniformly in this range. Write \(W\) for the number of unordered pairs in \(S\) whose first offsets are equal in \(J\). Any such pair is a genuine matching obstruction. In the product model its mean satisfies
\(\lambda\asymp |S|^2|J|/n^2\asymp\Delta^3/(n^2(\log n)^2)\).
Distinct pairs with no label in common are independent; the probability of two different pairs sharing a label is \(O(|J|/n^3)\). Thus
\[
 \operatorname{Var}_{\rm model}W
 \ll \lambda+ |S|^3|J|/n^3.
\]
The separate arithmetic rounding in \(\mathbb EW\) is \(O(n^3/X)\), and that in \(\mathbb EW^2\) is \(O(n^6/X)\): at most \(n^2\) or \(n^4\) label choices respectively, and at most \(n\) or \(n^2\) slot choices, each one CRT class when admissible. In passing to the variance the squared mean changes by no more than \(O(n^6/X)\) as well, even using the upper bound \(n^2\) for the mean. Because \(\lambda\gg1\), the actual \(\mathbb EW\asymp\lambda\) uniformly under (1). Applying Chebyshev after division by \(\lambda^2\) gives for \(v=\Delta/D\ge1\),
\[
 \Pr(H_{\mathbb P}\le2n-\Delta)\le\Pr(W=0)
 \ll v^{-3}+n^{-1/3}(\log n)^{-1/3}v^{-2}+n^6/X.
 \tag{3}
\]
Indeed the overlap term divided by \(\lambda^2\) is \(O(n/(|S||J|))=O(n\log n/\Delta^2)\). Both power tails are integrable, and the additive rounding integrates to \(o(1)\) over \(v\le2n/D\). For \(n\le\Delta\le2n\), use monotonicity and (3) at \(\Delta=n\); multiplying the resulting bound by the length \(O(n/D)\) still gives \(o(1)\). For \(\Delta>2n\) the event is empty. This proves the needed uniform integrability of the positive normalized deficiency for the transferred model.

For the negative normalized deficiency, §2 gives the original \(O(u^{-3/2}(\log n)^{-3/2})\) bound with a uniform \(O(n^{-15})\) added. The deterministic cap \(h_{\mathbb P}(n)\ll n^{4/3}/(\log n)^{1/3}\) makes the possible scaled range \(O(n^{2/3}/\log n)\), so the added error integrates to \(o(1)\). The integral over \(0\le u\le1\) converges as before. Combining the transferred distribution with these two tail controls gives the same mean formula. This argument compares individual witnesses and moments, not the total variation of the full vector of all prime residues over the shorter sample.
