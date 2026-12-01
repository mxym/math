# Exact word censuses in the reciprocal quotient staircase

2026-12-01. Proof and finite arithmetic checks.

## 1. Statements

Put $F_N(n)=\lfloor N/n\rfloor$ for positive integers $N,n$, and put $d_N(n)=F_N(n)-F_N(n+1)$. A window $[L,R]$ always refers to **starts**: a length-$k$ word is defined there even if some letters occur after $R$.

**Cumulative-band count.** Given positive binary integers $N,L,R$, $L\le R$, and an explicitly written list of $k$ integer intervals $[l_j,u_j]$ for $1\le j\le k$, the number of $n\in[L,R]\cap\mathbb Z$ satisfying
$
 l_j\le F_N(n)-F_N(n+j)\le u_j\qquad(1\le j\le k)
$
is deterministically computable in bit time polynomial in the total binary input length. There is no restriction on the initial window or on the magnitudes of the signed integer band endpoints. The number of starts may be exponential in the input length; the method uses at most $2k+1$ pieces with two fixed extremal offsets, and only boundary evaluations of the integer quotient on each piece. In particular, putting $l_j=u_j=w_1+\cdots+w_j$ counts any prescribed length-$k$ word $w$ in $d_N$, without a binary-alphabet restriction.

**Complete binary-tail census.** If $L\ge\lceil\sqrt N\rceil$, the full list of distinct length-$k$ words that occur, with their exact multiplicities, is computable in bit time polynomial in $k+\log(N+1)+\log(R+1)$, where the numeric $k$ is charged as written word length. The number of listed words is $O(k^3)$, uniformly in $N,L,R$. In the entire tail $n\ge \lceil\sqrt N\rceil$, there are $\Theta(k^3)$ distinct words for every $N\ge (40000)^2 k^{10}$; every length-$k$ balanced binary word already occurs in that range. The tail also has unbalanced words for infinitely many $N$. The theorem does not compute general summatory divisor functions, arbitrary sparse offset constraints with exponentially large spread, or any prime factors.

## 2. The one-phase formula and the two envelopes

For real $x>0$, define
$
 \Delta_j(x)=\frac{N}{x}-\frac{N}{x+j},\qquad
 \Delta_j(x)-\Delta_h(x)=\frac{N(j-h)}{(x+h)(x+j)}\quad(j>h).
$
At an integer $n$, write $\theta=\{N/n\}$, so the $j$-th cumulative drop is $-\lfloor\theta-\Delta_j(n)\rfloor$. With $l_0=u_0=0$, the full condition is the single phase interval
$
 A(n)\le\theta<B(n),\qquad
 A(x)=\max_{0\le j\le k}(\Delta_j(x)-u_j),\quad
 B(x)=\min_{0\le j\le k}(\Delta_j(x)-l_j+1).
$
In particular, $A\ge0$ and $B\le1$; an empty or reversed phase interval contributes zero. Vacuous $k=0$ gives $R-L+1$; assume $k\ge1$ below.

Choose the largest offset in every tie. If $j>h$, the difference of their terms in either envelope decreases strictly with $x$. It follows that the maximizing index for $A$ is nonincreasing with $x$, and the minimizing index for $B$ is nondecreasing: in the first case a later larger index would have had still larger relative value earlier, and the argument reverses for the second case. Hence the ordered pair of indices has at most $2k+1$ successive runs on the integers. Any run can be determined by evaluating the pair at its first integer and binary-searching to find the last integer where it remains the same. Each evaluation is $O(k)$ rational comparisons. If $j,h$ are the fixed active indices, $B-A$ is a constant plus one signed difference $\Delta_j-\Delta_h$, and so is monotone or constant on the run. Intersect it with the **strict** feasibility condition $A<B$ by a second binary search; retain at most one contiguous integer subinterval $[a,b]$.

On a retained subinterval, $0\le A<B\le1$ and $0\le\theta<1$, so the exact indicator is
$
 \begin{aligned}
 1_{\{A\le\theta<B\}}
 &=\lfloor\theta-A\rfloor-\lfloor\theta-B\rfloor\\
 &=F_N(n+j)-F_N(n+h)+u_j-l_h+1.
 \end{aligned}
$
This accounts for both half-open endpoints, even when the phase is zero. If $j<h$, the finite sum of the first two terms becomes
$
 \sum_{r=j}^{h-1}\big(F_N(a+r)-F_N(b+1+r)\big).
$
When $j>h$, swap $j,h$ and negate; when equal it disappears. This identity remains valid when the window is shorter than the offset difference, by cancellation in the two boundary expressions. Add $(b-a+1)(u_j-l_h+1)$. Thus there are $O(k^2)$ quotient evaluations at boundaries and $O(k^2\log(R-L+2))$ rational comparisons, on integers and rational numerators/denominators of polynomial bit length. The expression does not need the value $F_N(n)$ in the interior of the retained window.

## 3. The entire language and exact counts in the binary tail

If $x\ge\sqrt N$, the positive difference $\Delta_j(x)-\Delta_h(x)$ is less than $j-h$ for $j>h$, since $(x+h)(x+j)>N$. In particular all letters of $d_N$ in the stated tail are 0 or 1. Consider all real phases $0\le\theta<1$ for each real $x\in[L,R]$. A candidate word is the sequence of differences of the $k+1$ quantities $C_j=-\lfloor\theta-\Delta_j(x)\rfloor$, with $C_0=0$. The boundary curves in the open strip $0<\theta<1$ are
$
 \theta=\Delta_j(x)-q,\qquad 1\le j\le k,\quad 0\le q\le j-1.
$
Each nonempty curve in the interior rectangle $(L,R)\times(0,1)$ is a single arc (its domain is an interval because $\Delta_j$ decreases strictly). A meeting of curves of different offsets $j>h$ requires $\Delta_j(x)-\Delta_h(x)=s$ for a positive integer $s<j-h$; there is at most one $x$ for each such $s$. At that $x$ there is at most one meeting in $0<\theta<1$, since for each offset there is only one integer translate in this open phase interval. Curves of the same offset do not meet. Counting intersections with pairwise multiplicity gives at most $\sum_{j>h\ge1}(j-h-1)=O(k^3)$. The arrangement of $O(k^2)$ simple arcs has at most one plus the number of arcs plus their number of intersections (counted by pairs) of open regions: insert the arcs successively and divide each new arc at its meetings with the earlier arcs, with each piece increasing the region count by at most one. The vector $C_j$ is constant on each region. A word at the rectangle boundary or exactly at a cut is also realized in an interior region when $L<R$: first slightly increase $\theta$, preserving all floors because their intervals are left-closed and it lies below 1, and then perturb $x$ slightly towards the interior. When $L=R$ directly evaluate the single start. This proves the $O(k^3)$ bound for all candidates as well as for actual words.

One need not construct a planar arrangement to enumerate the candidates at **integer** starts. For $j>h\ge0$ and integer $1\le s<j-h$, partition the integers in the window according to the three possible signs of
$
 N(j-h)-s(n+h)(n+j).
$
Each changes sign at most once, with any exact equality a separate singleton, and two binary searches suffice to find its discrete cuts. The case $h=0$ detects where $\Delta_j$ passes an integer and its phase boundary is at zero. In a resultant discrete subinterval, the integer parts of all $\Delta_j$, the order of their fractional parts, and all ties are constant. Indeed, a comparison of two fractional parts with fixed integer parts is precisely a comparison of $\Delta_j-\Delta_h$ to the difference of their integer parts, and outside the tested range such comparisons have constant strict sign. Therefore at just one sample integer in each discrete subinterval, enumerate the at most $k+1$ candidate words by placing $\theta$ between successive distinct phase cuts (including cuts 0 and 1). Exact ties or $\theta=0$ have the same words as the open gaps immediately to their right. Deduplicate, count each candidate with §2, and drop zero counts. The enumeration considers $O(k^4)$ samples of phase intervals, but the deduplicated candidates satisfy the sharper $O(k^3)$ bound. This is an exact census, not a numerical phase approximation.

## 4. Sharp order and the role of curvature

A balanced binary word is one whose two equally long contiguous factors never differ by more than one in the number of ones. Every finite balanced word is a factor of an irrational mechanical word. Equivalently, putting $S_j=w_1+\cdots+w_j$, $S_0=0$, it has an interior realization
$
 -S_j<\theta-\alpha j<1-S_j\qquad(0\le j\le k),\qquad 0<\alpha,\theta<1.
$
For this formulation one can shift the intercept of a finite lower mechanical factor slightly upward to make each floor comparison strict, then reflect the intercept. These strict inequalities describe the positive-width region between the upper and lower phase constraints. Its projection onto $\alpha$ is an open interval given by pairwise linear inequalities, with endpoints rationals in $[0,1]$ of reduced denominator at most $k$, since their nonzero slopes are differences of offsets. Choose their mediant $P/Q$ in lowest terms, so $Q\le2k$. The permitted phase interval at this slope has endpoints in $Q^{-1}\mathbb Z$, hence width at least $1/Q$. Its midpoint $\theta_0$ has distance at least $1/(2Q)$ from every forbidden boundary, including $0,1$.

Take $M=Q\lceil16k/Q\rceil$, $Q'=QM$, and $\alpha'=(PM+1)/Q'$. Since $Q\mid M$, the numerator is coprime both to $M$ and $Q$, so $\alpha'$ has reduced denominator $Q'\le36k^2$. It is still in $(0,1)$, and
$
 |\alpha'-P/Q|=1/Q',\qquad k/Q'\le1/(16Q).
$
Put $n_0=\lceil\sqrt{N/\alpha'}\rceil\ge\lceil\sqrt N\rceil$. The $Q'$ fractional phases $N/n_0-\alpha' r$ for $0\le r<Q'$ form a translated equally spaced grid, so some $r$ gives circular distance at most $1/(2Q')$ from $\theta_0$. Since $\theta_0$ is at least $1/(2Q)$ from 0 and 1, this corresponds to an ordinary distance after subtracting an integer $z$.
For $0\le t\le Q'+k$, elementary expansion gives
$
 \left|\frac{N}{n_0+t}-\left(\frac{N}{n_0}-\alpha' t\right)\right|
 \le \frac{2t+t^2}{\sqrt N}.
$
Indeed $0\le\alpha'-N/n_0^2\le2/\sqrt N$ by the denominator rounding, and the exact second-order remainder is $Nt^2/(n_0^2(n_0+t))\le t^2/\sqrt N$. Since $Q'+k\le37 k^2$, $N\ge (40000)^2 k^{10}$ ensures this error is less than $1/(8Q)$. Then for each $j$ the value $N/(n_0+r+j)-z$ is within $1/(2Q')+k/Q'+1/(8Q)<1/(2Q)$ of $\theta_0-(P/Q)j$. Its floor is $-S_j$, whence $n_0+r$ realizes $w$ in the actual staircase.

[Mignosi's length-$k$ Sturmian-factor count](https://doi.org/10.1016/0304-3975(91)90172-X) is $1+\sum_{j=1}^k(k+1-j)\varphi(j)$, asymptotic to $k^3/\pi^2$. This supplies the lower bound, with finite realizability in this nonlinear staircase as above. The upper bound applies to the entire tail by taking any finite window holding witnesses, and eventually all letters are zero. The language does not consist only of balanced words: for every even $n\ge4$, let $N=n(n+4)/2$, so $n\ge\sqrt N$; writing $A=(n+4)/2$, the five floors at $n,\ldots,n+4$ are $A,A-1,A-2,A-2,A-2$. This gives $1100$, which contains the equally long factors $11,00$. Also a single-letter census cannot generally determine the higher-word census: for $N=7$, the four-letter blocks starting at 3 and 4 are $1000$ and $0001$, with equal counts of each letter.

## 5. Nearby work and finite verification

The elementary **single-drop** argument that an integer floor increment is one of two adjacent integers and the number of carries telescopes occurs, for example, in [Jaume's proof for quadratic staircases](https://mathoverflow.net/questions/514570/exact-multiplicities-for-the-increments-of-the-staircase-floor2j2-n-known/514807). It uses a single difference slab; §2 uses two ordered envelopes for arbitrarily many simultaneous cumulative conditions. [Berstel and Pocchiola's geometric work on finite Sturmian factors](https://doi.org/10.1016/0012-365X(95)00125-G) uses a related slope/intercept partition for linear profiles; [De Luca and Fici](https://arxiv.org/abs/2211.09417) treat digital straight segments and balanced-word counts. Their linear profile and Mignosi's count supply the comparison and lower-bound language in §4, rather than the exact census of the changing reciprocal profile. No priority is claimed for the telescoping identity, phase coding, or balanced-word formula.

Finite exact arithmetic compared §2 with direct evaluation on 16,000 cumulative-band windows (1,990 nonzero answers) and compared the full discrete enumeration with direct word counts on 1,000 binary-tail windows (44,085 candidate counts, 21,347 positive). A separate test enumerated all balanced words for $1\le k\le12$, obtaining 860 words in total, and checked the rational realization in §4 at three exact binary inputs per word, including the stated polynomial threshold (2,580 checks). It separately checked the $1100$ family for 999 even indices. These checks are supplementary to the exact identities and inequalities.
