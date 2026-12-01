# Exact largest gaps for finitely many translated square branches

2026-12-01. Research note with author proof and finite arithmetic checks.

## 1. Statement

Fix a nonempty finite set $Q$ of distinct squarefree integers greater than 1. For positive integers $N$, form the set
$
 S_Q(N)=\{x^2:0\le x,\ x^2<N\}
 \ \cup\!
 \bigcup_{k\in Q}\{x^2-(k-1)N:x\ge0,\ (k-1)N\le x^2<kN\}
 \subset \mathbb Z/N\mathbb Z .
$
The variables $x$ here are integers, and the representatives all lie in $[0,N)$. Let $G_Q(N)$ be the maximum circular gap between successive members (a singleton has gap $N$). For $Q=\{2,3\}$ the set is exactly $\{x^2\bmod N:x\ge0,\ x^2<3N\}$. It is not, in general, the full set of squares modulo $N$.

Put $m=\lfloor\sqrt{N-1}\rfloor$. There is a constant $K=K(Q)$ such that for all sufficiently large $N$ the maximum occurs among the last $K+1$ internal intervals between successive unshifted squares, or in the interval from $m^2$ to $N$ which wraps to 0. Other branches can cut these intervals, but they cannot change this localization. Each candidate interval contains at most one strict interior point from each additional branch. Thus $G_Q(N)$, and endpoints of a maximizing gap if desired, are computed exactly in deterministic bit-polynomial time from the binary integer $N$, with $Q$ fixed. None of the primes dividing $N$ enter the calculation.

Define $D_Q(N)=2m-1-G_Q(N)$. This integer has a finite limiting distribution, the same within each fixed arithmetic progression of $N$. For $\alpha_k=1/\sqrt{k}$ and a Haar-uniform vector $U$ in the $|Q|$-dimensional torus, let $J$ be the least $j\ge0$ such that
$
 0<\{U_k-(j+1)\alpha_k\}<1-\alpha_k\qquad(k\in Q).
$
Then the limiting law is that of $2J$. The support of $J$ is bounded for fixed $Q$, and $\Pr(J=0)=\prod_{k\in Q}(1-\alpha_k)$ lies strictly between 0 and 1. In particular the limiting variation of the deficit cannot be accounted for by residue classes modulo any fixed integer.

For $Q=\{2,3\}$, one can take $K=46$. The limiting support of $D_Q$ is exactly $\{0,2,\ldots,92\}$; the exact probabilities are in §4. The last 47 internal intervals cannot be replaced by the last 46 in a statement for all sufficiently large $N$, even if the wrap is also checked.

## 2. Uniform localization and the exact finite calculation

Let $T=\sqrt N$ and $\theta=T-m$, so $0<\theta\le1$, including when $N$ is a square. The $j$-th internal base interval from the top, numbered from 0, is
$
 B_j=[(m-j-1)^2,(m-j)^2],
 \qquad |B_j|=2m-2j-1\quad(0\le j<m).
$
The wrap is $B_*=[m^2,N]$, with $N$ treated as a copy of 0. Every actual circular gap is contained in one of these intervals.

For branch $k$, an interior point of $B_j$ corresponds exactly to an integer between the strict square-root endpoints $\sqrt{(k-1)N+(m-j-1)^2}$ and $\sqrt{(k-1)N+(m-j)^2}$. For $0\le r\le K+1$, write $s=\theta+r$. Comparing squares gives
$
 \sqrt{(k-1)N+(m-r)^2}
 =T\sqrt{k}-s/\sqrt{k}+E,\qquad
 0\le E\le (K+2)^2/T
$
when $T\ge2(K+2)$. In detail the difference of the squares is $s^2(1-1/k)$, and for this range $T\sqrt{k}-s/\sqrt{k}\ge T$, so the claimed bound follows by rationalizing the difference. Thus the ideal lower endpoint is $T\sqrt{k}-(\theta+j+1)\alpha_k$, and the ideal upper endpoint exceeds it by $\alpha_k$.

The numbers $1,\alpha_k$ are rationally independent: multiplying each square root by its own nonzero rational scalar does not change the independence of distinct squarefree radicals including $\sqrt1=1$ (Besicovitch). Choose a strictly smaller nonempty open subinterval of each $(0,1-\alpha_k)$, at some common positive distance $\delta$ from both endpoints. The positive Kronecker orbit $j\mapsto ((j+1)\alpha_k)_{k\in Q}\bmod1$ is dense. The translates of the product subinterval by these orbit points cover the whole torus: for any vector, an appropriate orbit point lies in its translate of the negative of this open product. Compactness supplies a finite prefix $0\le j\le K$ whose translates still cover. This is uniform in the starting phase. Equivalently, with $U_k=T\sqrt{k}-\theta\alpha_k\bmod1$, one such $j$ makes every ideal interval lie inside two consecutive integers, with margin at least $\delta$ from either. For large $N$ the displayed error is smaller than $\delta$, so no branch cuts $B_j$ in its interior. This interval has full gap at least $2m-2K-1$. Earlier intervals, those with index greater than $K$, are strictly shorter even before being cut.

For exact comparisons, if $[A,B]$ is any internal base interval or the wrap, branch $k$ contributes the point $u^2-(k-1)N$, if it is strictly below $B$, where
$
 u=1+\lfloor\sqrt{(k-1)N+A}\rfloor .
$
Indeed this is the first square strictly above the lower endpoint. No second strict interior point can follow it: the branch starts at $x\ge m+1$, so its spacing is at least $2m+3$, whereas the wrap has length at most $2m+1$ and all internal base intervals are shorter. Points exactly at endpoints are duplicates and cannot split a gap. Take successive differences after sorting these at most $|Q|$ interior points and the two endpoints. There are only constantly many candidate intervals for large $N$. The finitely many small $N$ can be treated by inspecting all base intervals, and $N=1$ by the singleton convention. These are exact integer comparisons and integer square roots of integers of $O_Q(\log(N+1))$ bits. The constants are effective for fixed $Q$: rational shrunk margins and finite-prefix coverage can be verified by an endpoint grid with algebraic comparisons, testing successively longer prefixes until compactness applies. There is no claim of a uniform polynomial bound when $Q$ grows as part of the input.

In particular $-2\le D_Q(N)\le2K$ for every sufficiently large $N$: the wrap is at most $2m+1$ and the uncut interval above supplies the lower bound on $G_Q$.

## 3. Deficit law and fixed arithmetic progressions

The sequence
$
 (\{T\},(\{\sqrt{k}\,T\})_{k\in Q}),\qquad T=\sqrt N,
$
is equidistributed in its full torus, also on any fixed arithmetic progression with positive $N$. Indeed, a nontrivial integer character is $e(c\sqrt N)$ with $c\ne0$, by radical independence. For the first $X$ terms of any such fixed progression the difference from the corresponding integral is $O_c(\sqrt X)$, with a constant also depending on the progression, by integrating the absolute derivative. The integral itself is $O_c(\sqrt X)$ by substituting the square root as variable and integrating once by parts. Weyl's criterion applies. Square values of $N$ have zero relative density in each progression. Off those values $\theta=\{T\}$. The map from the displayed torus coordinate fundamental domain to $(\theta,U)$ translates each $\{\sqrt{k}T\}$ coordinate by $-\theta\alpha_k$ at fixed $\theta$, and hence preserves product Haar measure. The possible discontinuity at the fundamental-domain boundary has measure zero.

For fixed $0\le j\le K$, exclude an arbitrarily small fixed neighborhood of the points where $\{U_k-(j+1)\alpha_k\}$ equals 0 or $1-\alpha_k$; also exclude an arbitrarily small neighborhood of $\theta=1$. These exclusions have arbitrarily small limiting measure by equidistribution. On the remaining set and for all sufficiently large $N$, each ideal root test and actual strict root test agree, by the uniform error bound. If $B_j$ is cut, a cutting point from at least one branch is separated from both endpoints by a fixed positive distance in the root coordinate. After squaring this implies separation by at least $c_Q T$ in the original coordinate, where the positive constant is allowed to depend on the chosen exclusions. Consequently no subgap of a cut $B_j$ in this last window can reach $2m-2K-1$. The wrap also cannot reach that size when $\theta$ is bounded away from 1, since its length is $\theta(T+m)$. Thus on this set the maximum is the whole $B_J$, where $J$ is exactly the least successful ideal index. Removing arbitrarily small neighborhoods proves the law at each integer value. It does not assert that odd or negative deficits are impossible on every individual input.

Equivalently, let $A_{k,j}$ be the open circular interval from $\{(j+1)\alpha_k\}$ to $\{j\alpha_k\}$ in positive direction, of length $1-\alpha_k$. The probability $\Pr(J=j)$ is the Haar measure of
$
 \left(\prod_{k\in Q} A_{k,j}\right)
 \setminus\bigcup_{i<j}\prod_{k\in Q}A_{k,i}.
$
This is a finite box expression, not a claim of independent trials. Its exact value is obtained by the coordinate endpoint decomposition. Open, closed, and half-open conventions agree in the law because the omitted boundaries have Haar measure zero.

## 4. Certificate and exact law for $Q=\{2,3\}$

Write $\alpha=1/\sqrt2$ and $\beta=1/\sqrt3$. The following calculation uses only integer comparisons. On each axis of slope $\gamma=1/\sqrt{k}$ form the cuts $\{t\gamma\}$, $0\le t\le47$, and write a final copy at 1. These are sorted by representing each cut as $a+b\gamma$, with $b=t$ and $a=-\lfloor t/\sqrt{k}\rfloor$; the floor is characterized by $k(-a)^2\le t^2<k(1-a)^2$. To compare two such expressions, first resolve equal or same-signed terms; for opposite signs compare $k a^2$ with $b^2$. The same comparisons handle rational representatives after clearing denominators.

For each of the 48 open intervals use its midpoint, and use each of the 48 circle endpoints as a separate representative. Give any representative the set of indices $j\in\{0,\ldots,46\}$ for which it lies strictly in the positive circular interval from cut $j+1$ to cut $j$. To test that interval, compare with both ends using ordinary strict inequalities if the initial cut lies below the terminal cut; if not, use the union of the two strict outer segments. Each of the $96^2=9{,}216$ pairs of representatives has a nonempty intersection of its index sets. Every adjacent cut separation on both axes, including the last one to 1, is $>1/125$; this is checked by the same sign comparison applied to 125 times the cut difference minus 1. The representative-pair check proves coverage even on boundaries, since each rectangular open cell or lower-dimensional face has constant memberships. Moreover for any real torus point, replace each coordinate within $1/400$ of a cut by that cut, and otherwise by its open-cell representative. A common rectangle for this pair contains the original point with margin at least $1/400$ on both axes: near a cut, any endpoint of the chosen arc is a different cut at distance $>1/125$; away from cuts, the rectangle contains the whole open cell. Thus the proof in §2 applies as soon as $T\ge 800(48)^2$, for example.

For the limiting law just use the $48^2$ open rectangles obtained from pairs of adjacent cuts. Let an axis interval have length $a+b\alpha$ and the other $c+d\beta$. Assign the product cell to the least common index of its two midpoint representatives, and add $(ac,bc,ad,bd)$ to that index. The table lists the resulting coefficient vector in $1,\alpha,\beta,\alpha\beta$, giving the probability for **each** $j$ in the indicated range.

| $j$ | coefficient vector |
|---:|:---|
| 0–2 | $(1,-1,-1,1)$ |
| 3 | $(4,-5,-7,9)$ |
| 4–6 | $(10,-14,-17,24)$ |
| 7–9 | $(18,-26,-29,42)$ |
| 10–16 | $(58,-82,-99,140)$ |
| 17–22 | $(98,-138,-169,238)$ |
| 23 | $(-140,198,239,-338)$ |
| 24–29 | $(-236,334,407,-576)$ |
| 30–39 | $(-20,28,35,-49)$ |
| 40–46 | $(96,-136,-168,238)$ |

These exact weighted vectors sum to $(1,0,0,0)$ with the range multiplicities. All entries of the law are positive, either from the open-cell areas or by rational brackets on $\alpha,\beta$. In particular $\Pr(J=46)>0$; the proof of the law shows that on this positive-density set, apart from arbitrarily small boundary exclusions, the wrap and every earlier split interval have smaller gaps than $B_{46}$. This proves the sharp number of localized internal intervals for this example.

A separate finite check compared the localized maximum with direct sorting of all squares $x^2<3N$ reduced modulo $N$ for 9,000 inputs (the first 6,000 integers and 3,000 further small to medium values). A check on 10,000 large integers, including both ends of square intervals, found an actual uncut interval among the last 47, and found examples reaching index 46. These are checks, not the proof of the uniform localization.

## 5. Context

[Besicovitch](https://doi.org/10.1112/jlms/s1-15.1.3) gives the classical radical independence. [Marshall and Steinerberger, §5.4](https://arxiv.org/abs/1706.04170) explicitly employ Besicovitch and Kronecker for radical alignment in a different lattice-point problem. [Kurlberg and Rudnick](https://arxiv.org/abs/math/9812047) study spacings of the complete set of squares modulo a modulus, in a different regime and with a different statistic. The constant-window exact evaluation here concerns only the specified truncated square branches and the largest circular gap. The squarefree hypothesis is on the fixed branch numbers, not on $N$. No computation of the full residue set, representation by squares, or integer factorization is asserted.
