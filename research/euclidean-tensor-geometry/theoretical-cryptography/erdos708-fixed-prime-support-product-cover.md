# The Erdős–Surányi product-cover problem with a fixed prime support

**Research note, 1 December 2026. Author-checked.** The results are for the restricted-support version of Erdős #708, not the unrestricted asymptotic conjecture.

For a nonempty finite fixed set \(S\) of primes, an \(S\)-smooth integer is a positive integer with all prime factors in \(S\). For \(A\subseteq\{2,3,\ldots\}\) a set of \(n\) distinct \(S\)-smooth integers, put \(M=\max A\). In any interval \(I\) of \(M\) consecutive positive integers, let \(\tau(A,I)\) be the minimum cardinality of a subset \(B\subseteq I\) with \(\prod_{a\in A} a\mid\prod_{b\in B} b\). Let \(g_S(n)\) be the worst-case minimum. The at-most convention is used. The signed-interval version agrees: reflect a negative interval, or use zero when present. The minimum exists, since for each prime power \(p^k\) the interval contains at least as many multiples as \([1,M]\); its full product is therefore divisible by \(M!\).

**Theorem.**
1. If \(1\le |S|\le2\), then \(g_S(n)=n\) for every \(n\). The upper bound works for every choice of the two primes without any uniformity restriction, and also guarantees simultaneous supply of their two valuations for an arbitrary input \(A\).
2. For every fixed \(r=|S|\ge3\),
\[
 g_S(n)=n+\Theta_S\!\left(n^{(r-2)/(r-1)}\right)\qquad(n\to\infty).
\]
Both constants in the second assertion depend only on \(S\). The lower bound holds for all sufficiently large \(n\), not just a subsequence.

**Prior positioning.** [Erdős–Surányi, Mat. Lapok 10 (1959), 39–48, archive and review](https://emis.muni.cz/classics/Erdos/cit/09325702.htm) posed the interval product-cover problem; [Erdős (1992), p. 34](https://hrj.episciences.org/125/pdf) restated it. Their unrestricted lower bound is \((2-o(1))n\) with growing support; the classical three-input counterexample uses three primes. Their result for two *inputs* is not the same as the two-*prime* statement for arbitrary \(n\). Recent distinct regimes include [Hu, November 2026](https://aixiv.science/pdf/aixiv.261127.000002v1.0.pdf), with near-\(2n\) bounds for specific ranges of \(M\) or high-demand factors and for products of a fixed number of primes in a moving interval; and [Tripodo, November 2026](https://hexagonmath.org/pdf/2611.01306v1), with the unrestricted \(6n+\pi(12n)\) bound. We do not claim an improvement to the unrestricted conjecture. The simultaneous selection argument below uses the classical rank characterization of permutation Bruhat order (see [Björner–Brenti, 1996](https://geodesic.mathdoc.fr/articles/10.37236/1246/)) and related fixed-margin rectangle moves (see [Stembridge, Example 1.7(b)](https://public.websites.umich.edu/~jrs/papers/affine.pdf#page=7)). A short proof is included; no order-theoretic result is assumed.

## 1. A planar integral subset-sum transfer

For a finite multiset \(P\) of nonnegative points in the plane and any real \(u,v\), write \(F_P(u,v)=\#\{(x,y)\in P:x\ge u,\ y\ge v\}\) with multiplicity. If two such multisets \(P,Q\) have equal size and \(F_P\le F_Q\) at all thresholds, then every choice of \(k\) points of \(P\) has a choice of \(k\) points of \(Q\) whose two coordinate sums both dominate. Points are counted with their individual occurrences. The conclusion is about integral selections and not just their convex hull.

### 1.1 Equal-margin reduction

Let \(D\ge0\) bound all original coordinates and \(m=|P|=|Q|\). Choose \(H>mD+1\). For each nonnegative x-coordinate value, take the maximum of its multiplicities in the two x-marginals, and add points \((x,-H)\) to each multiset to reach that maximum. For each nonnegative y-value, similarly add \((-H,y)\). The total number of added points of each type is identical for both lists, since the original sizes coincide; the final x- and y-marginals agree, including the sentinel \(-H\). For both thresholds above \(-H\), the augmented relation is the original one, because a dummy cannot be counted; when either threshold is at most \(-H\), the relation follows from equality of the other marginal. A \(k\)-point dominating selection in the augmented \(Q\) cannot contain a dummy: in at least one coordinate its sum would be at most \(-H+(k-1)D<0\), whereas the original target totals are nonnegative.

### 1.2 Canonical rank lift, including ties

In the equal-margin setting order the x-coordinate values by decreasing size, with row block boundaries \(s_0=0<s_1<\cdots\), and the y-values similarly with column boundaries \(t_0=0<t_1<\cdots\). Marginal equality gives common boundaries for both multisets. Within each row block, place the occurrences with larger y-value earlier. Within each column block, assign its individual column ranks in order of the row positions just established. The resulting list \(w\) of distinct column ranks is a permutation. The construction simply labels equal-coordinate copies without changing the multiset.

For this padding, let \(R(a,b)\) count points in the first \(a\) fine rows and first \(b\) fine columns. For \(s_{i-1}\le a\le s_i\), put \(A=a-s_{i-1}\). For every column block boundary \(t_j\),
\[
 R(a,t_j)=\min\{R(s_i,t_j), R(s_{i-1},t_j)+A\},
\]
because the columns through \(t_j\) come first within each row block. For \(t_{j-1}\le b\le t_j\),
\[
 R(a,b)=\min\{R(a,t_j),R(a,t_{j-1})+b-t_{j-1}\},
\]
because the occurrences in column block \(j\) are ranked in increasing row order. Hence each fine rectangle count is a coordinatewise increasing function of its four relevant boundary counts. The upper-orthant relation at coordinate values gives the boundary order and thus the rank inequalities \(R_P(a,b)\le R_Q(a,b)\) for every \(a,b\) in the canonical lifts.

### 1.3 From rank order to preservation of sums

Let \(w\) be the current fine permutation for the first multiset and \(v\) be the target one. Inductively keep \(R_w\le R_v\). At the first mismatched row \(i\), \(v_i<w_i\) because earlier positions agree and the rank inequality holds at prefix \(i\). Let \(j>i\) be the earliest index with \(v_i\le w_j<w_i\), which exists since \(v_i\) must appear after \(i\) in \(w\). Exchange \(w_i,w_j\). The only rectangles whose counts increase are those with row threshold \(k\in[i,j-1]\) and column threshold \(b\in[w_j,w_i-1]\), and they increase by one. Among positions \(i,\ldots,k\), no value of \(w\) belongs to \([v_i,w_i)\). Thus the \(w\)-count from those rows through column \(b\) equals its count through column \(v_i-1\). The \(v\)-count from those rows through column \(b\) exceeds its own count through \(v_i-1\) by at least one because of \(v_i\) itself. The old rank dominance at \(v_i-1\), subtracting the agreeing rows before \(i\), says there was room for the increase. All other rectangles are unaltered. Repeating decreases \(w_i\) until \(w_i=v_i\), fixes this position for good, and terminates with \(w=v\).

At the level of the original coordinates, each exchange takes two points with \(x_1\ge x_2,\ y_1\le y_2\) and changes them to \((x_1,y_2),(x_2,y_1)\). If a selection includes both exchanged points, their combined sums are unchanged. If it includes just one, replace it by the point \((x_1,y_2)\), which dominates either of the old points coordinatewise. If neither is selected nothing changes. The same cardinality can therefore be transferred through the whole exchange sequence. Section 1.1 removes the dummies, proving the planar theorem.

**Why dimension two is special.** In dimension 3, take \(P=\{(1,1,0),(1,0,1),(0,1,1),(0,0,0)\}\) and \(Q=\{(1,1,1),(1,0,0),(0,1,0),(0,0,1)\}\). Every upper-orthant count for \(Q\) is at least its counterpart for \(P\): on the Boolean cube, marginals and all pair counts are equal, and the triple count is larger by one. But the three nonzero points of \(P\) sum to \((2,2,2)\), and no three points in \(Q\) dominate that sum. This is a counterexample to the abstract transfer, independent of realizability by integer-interval valuations.

## 2. Exact cover with two primes

For any distinct primes \(p,q\), apply the transfer with \(P=\{(v_p(x),v_q(x)):1\le x\le M\}\) and \(Q=\{(v_p(x),v_q(x)):x\in I\}\), with a distinct occurrence for each integer. The upper quadrant with integral thresholds \(a,b\ge0\) counts multiples of \(p^a q^b\); its size on \(P\) is \(\lfloor M/(p^a q^b)\rfloor\). Any \(M\) consecutive integers have at least that many multiples, by division into consecutive complete residue blocks. For other real thresholds use the corresponding nonnegative ceilings. Thus \(Q\) dominates. Selecting the \(n\) occurrences indexed by \(A\) and transferring them gives exactly \(n\) distinct indices in \(I\) meeting both valuation demands. This suffices if all prime factors are \(p,q\), or if only one is used. More generally for arbitrary \(A\) it meets both demands simultaneously, without claiming anything at any additional prime. In particular, if there are at most four primes in the entire support, group them into two pairs or singleton groups. The union of the two selections covers the full product with at most \(2n\) sites, uniformly in the primes. This does not imply such a bound for growing support.

For a lower bound valid for any nonempty \(S\), choose a prime \(p\in S\), take \(A=\{p^K,p^{K+1},\ldots,p^{K+n-1}\}\), and use \(I=[1,p^{K+n-1}]\). The demand in \(p\) is \(nK+n(n-1)/2\) while any \(n-1\) selections supply at most \((n-1)(K+n-1)\); \(K=n^2\) makes the latter strictly smaller (the case \(n=1\) is immediate). Hence \(g_S(n)\ge n\), completing the exact case.

## 3. For fixed support, only a narrow top strip needs repair

Now let \(r=|S|\ge3\) be fixed. Write \(P_*=\max S\), \(L=\log M\), and let \(\Psi_S(t)\) count \(S\)-smooth integers at most \(t\), including 1. Direct exponent boxes give
\[
 \Psi_S(t)\ll_S(1+\log t)^r.
 \tag{1}
\]
For every fixed \(C>1\) the strip \(M/C<a\le M\) contains at most \(O_{S,C}((1+L)^{r-1})\) \(S\)-smooth integers: choose the first \(r-1\) exponents, each \(O_S(1+L)\), and observe that the last exponent then lies in an interval of length at most \(\log C/\log p\) for the last prime \(p\in S\).

### 3.1 Hall assignment after bounded shrinking

Choose an integer \(E\ge1\) so that \(\sum_{p\in S}p^{-E}\le1/4\), and a sufficiently large integer \(C\ge4r\) so that
\[
 C/2\ \ge E^r\Psi_S(CP_*).
 \tag{2}
\]
Such a constant exists by (1), because \(E,S\) are held fixed. For large \(n\) we have \(M>C\).

For every \(a\in A\) choose a divisor \(q_a\) as follows. If \(a\le M/C\), take \(q_a=a\). Otherwise repeatedly remove one prime factor in \(S\) until for the first time the remaining divisor is \(\le M/C\). It is then \(>M/(CP_*)\), since the last division was by at most \(P_*\). In both cases
\[
 q_a\le M/C,\qquad a/q_a\le CP_*.
\]
Only the \(m\) inputs in the thin strip \(a>M/C\) may have been reduced. In particular
\[
 m\ll_S \min(n,(1+L)^{r-1}).
 \tag{3}
\]
For any fixed \(q_a=q\), at most \(\Psi_S(CP_*)\) of the distinct \(a\)'s map to it, as \(a/q\) is \(S\)-smooth and bounded by \(CP_*\).

Call \(b\in I\) a good choice for \(a\) if \(q_a\mid b\) and \(v_p(b/q_a)<E\) for every \(p\in S\). There are \(t\ge C\) multiples of \(q_a\) in the interval; the quotients are \(t\) consecutive integers. At most \(\sum_{p\in S}(t/p^E+1)\le t/4+r\) fail the conditions, leaving at least \(t/2\ge C/2\) good choices. Conversely, for a fixed \(b\), let \([b]_S=\prod_{p\in S}p^{v_p(b)}\). Any eligible \(q=q_a\) arises as \([b]_S/u\) where \(u\) is one of at most \(E^r\) \(S\)-smooth numbers with all exponents \(<E\). Accounting for multiplicities of \(q_a\), \(b\) has at most \(E^r\Psi_S(CP_*)\) neighbors. By (2), for every subset \(A'\subseteq A\), counting the edges from \(A'\) to its neighborhood gives \(|N(A')|\ge|A'|\). Hall's theorem gives \(n\) distinct choices \(b_a\), with \(q_a\mid b_a\).

### 3.2 Repair and optimize

Let \(B_0=\{b_a:a\in A\}\). At any \(p\in S\) the positive deficit
\[
 D_p=\max\big(0,\sum_{a\in A}v_p(a)-\sum_{b\in B_0}v_p(b)\big)
\]
is \(O_S(m)\) because each unreduced \(a\) contributes no loss and each removed \(a/q_a\le CP_*\) has bounded valuation. From (1), \(n\ll_S(1+L)^r\), so \(L/\log(2n)\to\infty\) as \(n\to\infty\), uniformly over the interval choices. For each \(p\in S\), let \(h_p=\lfloor \log(M/(2n))/\log p\rfloor\), which is \(\asymp_S L\) for large \(n\). There are at least \(2n\) multiples of \(p^{h_p}\) in \(I\), leaving at least \(n\) outside \(B_0\). At most \(\lceil D_p/h_p\rceil\le n\) such multiples are needed for this prime. Take these choices independently outside \(B_0\) for each prime and use their union (an overlap between two primes can only help). By (3) the total number of additions is at most
\[
 O_S(1+m/L)
 \ \ll_S\ 1+\min\{n/L,\ L^{r-2}\}.
\]
The two terms balance at \(L=n^{1/(r-1)}\); the displayed minimum is at most \(n^{(r-2)/(r-1)}\) for every positive \(L\). This proves the desired upper bound. The thin-strip count is essential: counting a valuation loss for all \(n\) inputs would only give \(n/L\), with a weaker conclusion for dense \(S\)-smooth inputs.

## 4. A centered interval forces the matching excess

Let \(d=\log(4/3)<\log2\). We use that the interval \([3M/4,M]\) contains \(\gg_S L^{r-1}\) \(S\)-smooth integers for \(M=p_r^K\) with \(p_r\in S\) fixed and \(L=K\log p_r\to\infty\). To see this, write \(S=\{p_1,\ldots,p_r\}\) and allow \(0\le e_i\le L/(2(r-1)\log p_i)\) for the first \(r-1\) exponents. Set
\[
 e_r=\left\lfloor\frac{L-\sum_{i<r} e_i\log p_i}{\log p_r}\right\rfloor\ge0.
\]
The resulting \(a=\prod_{i=1}^r p_i^{e_i}\) satisfies \(3M/4\le a\le M\) precisely when the fractional part inside the floor is at most \(d/\log p_r\). With \(e_2,\ldots,e_{r-1}\) fixed, varying \(e_1\) gives a rotation by the irrational \(-\log p_1/\log p_r\) on the circle. A single finite initial segment of this rotation meets every arc of length \(d/\log p_r\), uniformly under translation: a sufficiently small nonzero multiple of the rotation modulo 1 produces a finite net by taking successive multiples of it. Hence each block of a fixed bounded number (depending only on \(S\)) of \(e_1\)-indices has at least one hit. There are \(\gg_S L\) hits for each of \(\gg_S L^{r-2}\) choices of the other exponents. Different tuples give different integers by unique factorization.

For any large \(n\) choose \(K\asymp_S n^{1/(r-1)}\) large enough that this strip has at least \(n\) integers, and choose a set \(A\) of \(n\) such integers including \(M=p_r^K\). Then \(L\asymp_S n^{1/(r-1)}\), \(M=\max A\), and
\[
 \log\prod_{a\in A}a\ge n(L-d).
\]
Define the center and the interval
\[
 C_0=\prod_{p\in S}p^{\lceil L/\log p\rceil},\qquad
 I=\{C_0-\lfloor(M-1)/2\rfloor,\ldots,C_0+\lceil(M-1)/2\rceil\}.
\]
The interval is positive and has length \(M\). For \(b=C_0+t\in I\) with \(t\ne0\), \(|t|\le M/2\) and every \(p\)-power in the center is at least \(M>|t|\), so \(v_p(b)=v_p(t)\) for \(p\in S\). Hence \([b]_S=[|t|]_S\le M/2\). The sole center has \(\log[C_0]_S\le rL+O_S(1)\). Thus for any \(k\)-element \(B\subseteq I\),
\[
 \log\prod_{b\in B}[b]_S
 \le k(L-\log2)+(r-1)L+O_S(1).
\]
This also holds if the center is absent, in which case the inequality only becomes easier. If the product covers \(A\), the right side must be at least \(n(L-d)\). It follows that
\[
 k\ \ge n+\frac{n(\log2-d)}{L-\log2}-O_S(1)
     \ \ge n+c_S n^{(r-2)/(r-1)}
\]
for sufficiently large \(n\). This proves the matching-order lower bound for every such \(n\).

## 5. Supplementary finite checks

The planar transfer was verified directly by enumerating all pairs of equal-size multisets on \(\{0,1,2\}^2\) with size at most 4. There are 57,435 ordered pairs satisfying the upper-orthant dominance, including unequal-margin and tied-copy examples. For each, enumerate subset sums of each positive cardinality and test every distinct source sum for a dominating output sum of the same size: 600,294 comparisons pass. The 3D obstruction was separately checked on the eight possible Boolean orthants and all 3-point outputs.

For \(S=\{2,3,5\}\) and \(M=5^K\), take all \(S\)-smooth \(a\in[3M/4,M]\). An integer-only specialization of the centered construction compares \(\prod A\) with \(C_0\lfloor M/2\rfloor^{k-1}\) for nonempty covers. It gives the following lower bounds, not claims of exact minimal cover sizes:

| \(K\) | \(|A|\) | forced minimum at least |
|---:|---:|---:|
| 20 | 133 | 134 |
| 40 | 511 | 514 |
| 80 | 1992 | 1999 |
| 120 | 4449 | 4460 |

To reproduce the table, enumerate exponent tuples with \(3M\le4\prod p_i^{e_i}\) and \(\prod p_i^{e_i}\le M\), take their product, and find the least \(k\ge1\) with \(C_0\lfloor M/2\rfloor^{k-1}\ge\prod A\). These finite checks are supplementary to the proofs.
