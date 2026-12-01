# The secondary term in the square-product rigidity problem

Research manuscript. The written proof received an independent internal mathematical review. It has not been externally peer reviewed. This is a written proof, not a formal verification or a priority claim.

## 1. Statement and provenance

Let $F(n)$ be the maximum size of a set $A\subseteq\{1,\ldots,n\}$ such that if $a\le b\le c\le d$ are entries of $A$ and $abcd$ is a square, then $ad=bc$. Repetitions are allowed. Let $Q_2(n)$ be the number of products $p q\le n$ of two distinct primes $p<q$. Then there is a finite constant $\kappa$ such that
$
F(n)=Q_2(n)+(\kappa+o(1))\,\frac{n}{\log n}.
$
One has $\kappa\ge1+1/210$. The constant is characterized by the finite variational problems $\kappa_C$ in Section 5; specifically,
$
|\kappa-\kappa_C|\ll(\log C)^{-2/5}\qquad(C\to\infty,\ C\in\mathbb Z).
$
No numerical value for $\kappa$ is asserted. This concerns the secondary term relative to the exact count of squarefree semiprimes, not a second-order expansion of that latter count.

The question is recorded as #888 (https://www.erdosproblems.com/888), citing P. Erdős, “Some of my new and almost new problems and results in combinatorial number theory,” in Number Theory (Eger, 1996), pp. 169–180, de Gruyter, 1998, p. 178 (https://doi.org/10.1515/9783110809794.169). The 24 April 2026 draft “A square-product rigidity problem of Erdős, Sárközy and Sós” (https://www.ulam.ai/research/erdos888.pdf) establishes the order of magnitude, credits the primes and squarefree semiprime construction, and provides the underlying two-largest-prime encoding, the colored supersaturation bound, and the two exceptional terms used below. The September Rogerhu repository note (https://raw.githubusercontent.com/Rogerhu12/erdos888-sharp/main/paper/note.md), Theorem 1.1 and §4, states the leading-constant asymptotic. Its Lemma 2.2, equation (2.3) and proof, gives the alternating-rectangle obstruction for arbitrary positive multipliers, expressly without coprimality or distinct entries, and counts the union of finitely many colors using pairwise $C_4$-free intersections. Its (4.1)–(4.2) let the truncation grow after dividing by $n\log\log n/\log n$. The public repository (https://github.com/Rogerhu12/erdos888-sharp) also reports a Lean proof of its leading-constant statement; that formalization has not been independently run for this manuscript. The present proof instead bounds color *excess* outside a large-prime region at the smaller $n/\log n$ scale, then identifies the secondary constant via a finite compatibility problem. No direct secondary-scale statement was found in the checked sources.

## 2. Color excess and two bounds

Write $\operatorname{sf}(m)$ for the squarefree kernel of $m$, the product of primes occurring to an odd power. A rigid set has at most one representative per squarefree kernel: if $a\ne b$ have the same kernel, the tuple $a,a,a,b$ (sorted) has square product and fails the required equality. This is where permitting repetitions is essential.

If $\operatorname{sf}(m)$ has at least two prime factors, let $p<q$ be its two largest. Write $m=k^2 c p q = b p q$, $b=k^2c$, with $c$ squarefree and $P^+(c)<p$; put $P^+(1)=1$. This representation is unique; the square part $k$ can be divisible by either endpoint. Use dyadic blocks $p\in(X,2X],q\in(Y,2Y]$, with $1\le X\le Y$, $XY\le n$, where $X,Y$ are powers of $2$. For each allowed color $b$ the block defines a simple graph of endpoint pairs. Let $T=T(X,Y;n)$ count *all* positive integer colors $b=k^2c\le z=n/(XY)$ with $P^+(c)<2X$, and let $m_e$ be the number of colors actually present on edge $e$. The excess beyond one element per occupied edge is $E=\sum_e(m_e-1)_+$. The same definitions apply to any subcollection of the edges, using all allowed colors for upper bounds.

If $X<Y$, the prime vertex classes are disjoint. If $X=Y$, randomly bipartition the prime vertices of this block: each edge crosses with probability $1/2$, regardless of its color multiplicity. Some bipartition keeps at least $E/2$. Apply bipartite bounds there; this factor of $2$ affects only the excess, not the count of all occupied pairs. By a prime upper bound, with $\lambda(t)=1+\log t$ on $t\ge1$ (and extended to $1+\max(0,\log t)$ if needed), the vertex classes can be padded to sizes $M\ll X/\lambda(X)$ and $N\ll Y/\lambda(Y)$.

Rogerhu's Lemma 2.2, equation (2.3) and proof, gives the following obstruction for arbitrary positive multipliers. A rectangle on distinct left primes $p_1,p_2$ and distinct right primes $q_1,q_2$ cannot be complete in two colors $b\ne b'$. In fact the four entries
$
b p_1q_1,\quad b p_2q_2,\quad b'p_1q_2,\quad b'p_2q_1
$
have square product, but the three partitions of them into pairs could have equal pair products only if respectively $b^2=b'^2$, $p_1^2=p_2^2$, or $q_1^2=q_2^2$. The common positive integer factors cancel even if a color has a square divisible by one of these primes. This is also valid if entries repeat; the rigidity requirement implies at least one equality of pair products even with repetitions. Therefore each two-color intersection is $C_4$-free and the sum of the monochromatic rectangle counts is at most $M^2N^2$.

The standard double-Cauchy–Schwarz estimate for a bipartite graph $H$ is $e(H)\ll N+M\sqrt N+\sqrt{MN}\,C_4(H)^{1/4}$. Indeed if $e$ dominates $N$, the number of length-two paths between distinct vertices on the left is $\gg e^2/N$, by convexity in the degrees of the right vertices. If $e$ also dominates $M\sqrt N$ by a sufficiently large constant, the average common-neighbor count over left pairs dominates $1$; the second convexity estimate then gives $C_4(H)\gg e^4/(M^2N^2)$. If there are fewer than two left vertices, the estimate follows from the $N$ term. Applying this to each color and using Hölder gives $E\ll T(N+M\sqrt N)+T^{3/4}MN$, as in Lemma 6.2 and (13) of the April draft. Also $E\le\sum_{b<b'}e(H_b\cap H_{b'})\ll T^2(N+M\sqrt N)$. Thus
$
E\ll T\left(\frac{Y}{\lambda(Y)}+\frac{X\sqrt Y}{\lambda(X)\sqrt{\lambda(Y)}}\right)+
\min\!\left\{\frac{n z^{-1/4}}{\lambda(X)\lambda(Y)},\;
z^2\left(\frac{Y}{\lambda(Y)}+\frac{X\sqrt Y}{\lambda(X)\sqrt{\lambda(Y)}}\right)\right\}. \tag{1}
$
Here $T\le z$, since distinct $(k,c)$ yield different integers $b$, and the constants are absolute. The minimum in (1), not just either bound separately, is needed at the secondary scale.

## 3. Linear-color estimates and their tails

Define $T_{\rm sf}(X,Y;s)=\#\{c\ {\rm squarefree}:P^+(c)<2X,\ cXY\le s\}$, for real $s\ge1$. The sum of the first linear-color term for squarefree colors,
$
S_2(s)=\sum_{X\le Y,\ XY\le s}T_{\rm sf}(X,Y;s)\,Y/\lambda(Y),
$
is $O(s/\lambda(s))$ uniformly. Moreover its restriction $S_{2,>A}(s)$ to $X>A$, for any fixed real $A\ge2$, satisfies
$
\limsup_{s\to\infty}\frac{\log s}{s}S_{2,>A}(s)\ll \frac{\lambda(A)}A. \tag{2}
$
Here and below these sums are dyadic. To prove this, fix $c$ and exchange sums. Summing in $Y$ up to $s/(cX)$ costs $O(s/(cX\lambda(s/(cX))))$; this follows by splitting the geometric sequence at the square root of its endpoint. Nonempty blocks have $X\le\sqrt{s/c}$ and $X>P^+(c)/2$. For $P^+(c)\le A$, only finitely many squarefree $c$ occur when $A$ is fixed. Then $\lambda(s/(cX))\ge\tfrac12\lambda(s/c)$ and $\sum_{X>A}1/X\ll1/A$. After taking the limsup, these $c$ cost at most $O(A^{-1}\prod_{p\le A}(1+1/p))=O(\lambda(A)/A)$, by Mertens' estimate. The same tail argument for $c=1$ is included here.

For $c>1$, in the unrestricted bound write $c=rd$, $r=P^+(c)$ prime, $P^+(d)<r$. Since $r/2<X\le\sqrt{s/c}$, the block requires $dr^3\le4s$. Summing the preceding bound in $X$ gives
$
\ll \frac{s}{d r^2\,\lambda(s/(d r^2))}.
$
Indeed put $u=s/(cr)$; $X\le\sqrt{s/c}$ implies $s/(cX)\ge\sqrt{s/c}=\sqrt{ur}$, so $\lambda(s/(cX))\ge \tfrac12\lambda(u)$, and $\sum_{X>r/2}1/X\ll1/r$. If $r\le\eta\log s$ with an absolute sufficiently small $\eta>0$, the Chebyshev bound gives $d\le\prod_{p<r}p\le e^{O(r)}\ll s^{1/3}$ and hence $dr^2\le s^{1/2}$ for large $s$. Use $\sum_d 1/d\le\prod_{p<r}(1+1/p)\ll\lambda(r)$. The cost divided by $s/\log s$ is $\ll\sum_{r}\lambda(r)/r^2$, and for $r>A$ only its tail $O(\lambda(A)/A)$ is needed. If $r>\eta\log s$, $s/(dr^2)\ge r/4$ gives a denominator $\gg\lambda(r)$, so after summing over $d$ the cost is $\ll s\sum_{r>\eta\log s,\ r\ {\rm prime}}1/r^2\ll s/(\log s\log\log s)$. The last step uses the elementary prime upper bound in dyadic intervals. This proves (2) and the full $O(s/\lambda(s))$ bound, including small $s$ by adjustment of constants. In particular the prime restriction in the final $r$-sum makes this part little $o$, which is useful for the tail; merely summing over integers would not suffice. This is a refinement of the estimates in §7.2 (especially (16)–(18)) of the April draft.

The sum of the second linear-color term for squarefree colors is $S_3(s)=o(s/\log s)$, and $O(s/\lambda(s))$ uniformly on $s\ge1$. For completeness, discard the square root of $\lambda(Y)$ in the denominator and set $U(X)=\#\{c\ {\rm squarefree}:P^+(c)<2X,\ c\le s/X^2\}$. Then $T_{\rm sf}\le\min(U(X),s/(XY))$. Splitting geometrically at $Y=s/(XU(X))$ shows
$
S_3(s)\ll\sqrt{s}\sum_{X\le\sqrt{s}}\frac{\sqrt{XU(X)}}{\lambda(X)}.
$
For $X\ge(\log s)^4$, use $U(X)\le s/X^2$, giving $O(s/(\log s)^2)$ after dyadic summation. For smaller $X$, Rankin with exponent $3/4$ gives $U(X)\le(s/X^2)^{3/4}\prod_{p<2X}(1+p^{-3/4})$. Partial summation of the prime upper bound gives $\sum_{p<2X}p^{-3/4}\ll X^{1/4}/\lambda(X)$. For $X\le(\log s)^4$ this is $O(\log s/\log\log s)$ uniformly; thus the product is $s^{o(1)}$. This part of $S_3(s)$ is $\ll s^{7/8+o(1)}\sum_X X^{-1/4}/\lambda(X)\ll s^{7/8+o(1)}$. This records the little-$o$ implicit in §7.3 (19)–(21) of the April draft.

For all colors we use the exact decomposition $T(X,Y;n)=\sum_{k\le\sqrt n}T_{\rm sf}(X,Y;n/k^2)$. Write $s=n/k^2$. The two global $O(s/\lambda(s))$ bounds, after normalizing by $n/\log n$, are bounded by $O(k^{-2})$ on $k\le n^{1/4}$. The remaining $k>n^{1/4}$ contribute at most $O(n^{3/4})$ unnormalized, using $s/\lambda(s)\le s$. For each fixed $k$, $\log n/\log s\to1$. Applying the fixed-$k$ estimates first and bounding the remaining $k$ by the summable tail just stated shows that (2) holds with $T$ instead of $T_{\rm sf}$, now with $s$ replaced by $n$, and the all-color second linear term remains $o(n/\log n)$. This does not assume uniform convergence of the fixed-$s$ asymptotics for $k$ growing with $n$.

## 4. Low-column excess is tight

Let $E_{\le C}(A,n)$ denote the sum of excess for edges with $q\le n/C$, for a rigid set $A$. This cutoff is on the larger of the two largest kernel primes; it need not be the largest prime factor of $m$ if a prime occurs only in the square part. For all sufficiently large fixed integers $C$, we prove
$
\limsup_{n\to\infty}\frac{\log n}{n}
  \sup_{\substack{A\subseteq[n]\\ A\ {\rm rigid}}} E_{\le C}(A,n)
   \ll (\log C)^{-2/5}. \tag{3}
$
The estimate uses only the dyadic blocks intersecting this set of edges. Such a block has $Y<q\le n/C$, so $z>C/X$.

For the first linear term and $X>A_0$, use (2) with $A_0$ in place of $A$. For $X\le A_0$, one has
$
 T\le \sqrt z\sum_{c:\,P^+(c)<2X,\ c\ \mathrm{sf}}c^{-1/2}
 \le \sqrt z\,\exp(O(\sqrt{A_0})),
$
by bounding the product $\prod_{p<2X}(1+p^{-1/2})$ using the sum over integers. If $z\ge n^{1/10}$ this makes each such block $O_{A_0}(n^{19/20})$ for the first linear term, and $O((\log n)^2)$ blocks cause an $o(n/\log n)$ contribution for fixed $A_0$. If $z<n^{1/10}$, then $Y\ge \sqrt{n/z}$, so $\lambda(Y)\asymp\log n$. The term is $\ll (n/\log n)\exp(O(\sqrt{A_0}))/(X\sqrt z)$. For fixed $X$ the $z$'s run over a geometric grid (ratio 2); imposing $z>C/X$ and $C\ge A_0$ and then summing in $X\le A_0$ gives $\ll (n/\log n)\exp(O(\sqrt{A_0}))/\sqrt C$, since $\sum_{X\ {\rm dyadic}}X^{-1/2}<\infty$. The second linear term is $o(n/\log n)$ without any cutoff.

For the minimum in (1), discard $z\ge n^{1/10}$ by summing the first bound $O(n^{39/40})$ per block. For $z<n^{1/10}$ we may drop the $M\sqrt N$ contribution inside the minimum at additive cost $O(n^{9/10})$ per block: in fact $z^2X\sqrt Y\le z^{3/2}\sqrt{nX}\le n^{9/10}$ because $X\le\sqrt n$. Use $\min(a,b+c)\le\min(a,b)+c$. Apart from these negligible sums the minimum is
$
\ll \frac n{\log n}
       \min\!\left\{\frac{z^{-1/4}}{\lambda(X)},\frac zX\right\}.
$
Without imposing $z>C/X$, the geometric $z$-sum is $O(X^{-1/5}\lambda(X)^{-4/5})$, by splitting at $z=(X/\lambda(X))^{4/5}\ge1$. The $X>A_0$ tail is $O(A_0^{-1/5})$ after normalization. For $X\le A_0$, use the first bound and $z>C/X$ instead. The normalized sum over $X\le A_0$ is then $O((A_0/C)^{1/4})$. After fixing $C$, choose $A_0=c_*(\log C)^2$, with $c_*>0$ an absolute constant sufficiently small that the absolute exponent constant $c_1$ in $\exp(c_1\sqrt{A_0})$ satisfies $c_1\sqrt{c_*}\le1/4$. For sufficiently large $C$, $2\le A_0\le C$; the normalized small-$X$ first linear term is then $O(C^{-1/4})$. The large-$X$ first linear term $O(\lambda(A_0)/A_0)$ and small-$X$ minimum $O((A_0/C)^{1/4})$ are $o((\log C)^{-2/5})$. The remaining $O(A_0^{-1/5})$ is $O((\log C)^{-2/5})$. This proves (3) with an absolute implied constant. Neither (3) nor the conclusion requires a bound uniform for $C=C(n)$. The same estimates without $q$-cutoff or $X$-tail give the global $O(n/\log n)$ excess bound if needed separately.

## 5. Large-prime columns and the finite problem

Fix an integer $C\ge2$ and take $n>C^2$. Define the large-prime region by prime **divisors** $q>n/C$, which are larger than $C$. Every number in this region has one and only one such prime divisor, it occurs to the first power, and the number is $a q$ with $1\le a\le j(q)=\lfloor n/q\rfloor<C$. In particular it is also the largest kernel prime. Let $\mathcal B(q)\subseteq[j(q)]$ be its coefficient label.

Two subsets $S,T\subseteq[C-1]$ are compatible if for every $a,b\in S,c,d\in T$, with repetition permitted,
$
abcd\ {\rm a\ square}\quad\Longrightarrow\quad
a/b=c/d\ \text{or}\ a/b=d/c. \tag{4}
$
For any two distinct primes $q,r>n/C$ this is exactly the rigidity condition for all tuples with two entries from each of those columns. The square condition removes the factor $q^2r^2$. Equal products cannot come from pairing the two $q$-entries against the two $r$-entries: their $q$-valuations are $2$ and $0$. The other two partitions are exactly the equalities in (4). For four positive numbers *any* equal-products partition implies the required equality of the outer and inner products after sorting: in $x\le y\le z\le w$, $xy=zw$ forces all equal and $xz=yw$ forces $x=y,z=w$. Thus the order of numbers between distinct columns does not matter.

A label is self-compatible if (4) holds for $S=T$, which also suffices for the tuples with all four entries in a single column. For clarity, self-compatibility is equivalent to both (i) distinct entries of $S$ having distinct squarefree kernels and (ii) no four mutually distinct entries of $S$ having square product. Indeed (i) follows by using the repeated pair $c=d=a$ if distinct $a,b$ have the same kernel. If four distinct entries have square product, at most one of the three partitions can have equal products, since two equalities would force a repeat. If no partition works then (4) fails for that quadruple; otherwise use the partition with equal products as the two within-label pairs, leaving both crossing equalities false. This proves (ii). Conversely, (i)–(ii) leave only all-equal or two-each tuples as square-product tuples, where (4) follows for each choice of the two pairs. In particular one must not impose distinctness in (4) itself.

Any label that fails self-compatibility can be used in at most one large-prime column. Removing all such columns loses at most $O_C(C\,2^C)$ entries. The other labels occur in a family $\mathcal F$ of pairwise compatible, self-compatible subsets of $[C-1]$. Allow the empty label, which has no constraints. Conversely, any such family allows an arbitrary independent choice of label from the family in each column, with rigidity throughout the large-prime region: any square-product tuple has an even number of occurrences of each large prime, hence can meet only one column or two columns twice each. Define
$
 L_C=\max_{\mathcal F}
 \sum_{j=1}^{C-1}\frac{1}{j(j+1)}
      \max_{\substack{S\in\mathcal F\\ S\subseteq[j]}}|S|,
 \qquad W_C=\sum_{j=1}^{C-1}\frac{\pi(j)}{j(j+1)},
 \qquad \kappa_C=L_C-W_C.
$
The $j$-th column interval is $(n/(j+1),n/j]$, with endpoints exactly as shown. For fixed $C$, the prime number theorem gives $n/(\log n)\cdot 1/(j(j+1))+o_C(n/\log n)$ primes in each interval. The maximum over the finite palette space commutes with this common $o_C$ estimate (the weights are a finite set, and label sizes at most $C-1$). Thus the large-prime-only extremum is $(L_C+o_C(1))n/\log n$. Exactly $(W_C+o_C(1))n/\log n$ of the squarefree semiprimes $p q\le n$ have $q>n/C$, since their smaller prime $p$ can be any prime at most $j(q)$ and is then distinct from $q$.

As a finite sanity check, independently compared (4) via squarefree pair kernel and unordered ratio to literal sorted quadruples in the two columns of primes 101 and 103. For subsets of $[10]$, the 1,024 diagonal comparisons and 82,944 ordered off/diagonal comparisons on the 288 self-compatible labels agreed. Also for capacities $j=1,\ldots,10$, the largest self-compatible label sizes are $1,2,3,3,4,4,5,5,5,5$, exactly $\pi(j)+1$, attained simultaneously by the truncations of the 1-and-primes label. Hence $L_C-W_C=1-1/C$ for $2\le C\le10$. These checks are independent of the asymptotic proof and no inference depends on them.

## 6. Pasting, squeezing, and strict lower bound

For the upper bound, after removing the large-prime region from any rigid $A$, the remaining numbers have no prime divisor $>n/C$. Among them those with squarefree kernel $1$ or prime number at most $1+\pi(n/C)$, by uniqueness of the kernel in a rigid set. All remaining entries map to pairs with $q\le n/C$, so they contribute at most the number of those squarefree semiprimes, plus their color excess bounded by (3). Therefore, if
$
D(n)=\frac{F(n)-Q_2(n)}{n/\log n},
$
then $\limsup_{n\to\infty}D(n)\le\kappa_C+1/C+O((\log C)^{-2/5})$. In applying (3) to the complement, there is no requirement that the cutoff on the largest *divisor* be equivalent to the kernel cutoff; the containment in the kernel cutoff is sufficient. Primarily for this reason the two cutoffs were described separately.

For the lower bound take an optimal compatible family and maximize allowed label size at each large column. Paste into this set all squarefree semiprimes $p q\le n$ with $C<p<q\le n/C$. There are no mixed violating tuples. The number of large-region entries must be even, since each exterior number has no prime divisor $>n/C$. If two large-region entries are present, they must come from the same column; their coefficient parts use only primes $<C$. Both exterior entries use only primes $>C$, so their product must separately be a square. The exterior entries are squarefree, so they are equal; the two local entries are also equal, by the square-kernel injectivity of the label. This gives the required equality. Four local entries were already checked by compatibility. Four exterior entries have the squarefree semiprime property: if an edge repeats, the remaining edges must coincide by even parity of all prime degrees; if the four edges are distinct, they form a four-cycle and its two alternate products are equal. Thus the pasted set is rigid. Its omissions among exterior squarefree semiprimes are at most $\pi(C)\pi(n/C)$, and hence $\liminf_{n\to\infty}D(n)\ge\kappa_C-\pi(C)/C$.

For fixed $C$ the lower and upper bounds are finite. They imply that the limsup and liminf of $D(n)$ differ by at most $(1+\pi(C))/C+O((\log C)^{-2/5})$. Taking $C$ to infinity (after both limits in $n$) proves the existence of the finite constant $\kappa$. The same inequalities also bound $|\kappa-\kappa_C|$ by $O((\log C)^{-2/5})$, since $\pi(C)/C\ll1/\log C$. The finite reductions give the secondary coefficient independently of the lower construction below.

Finally, put $u=210=2\cdot3\cdot5\cdot7$. The infinite set consisting of $1$, all primes, and $u$ satisfies (4) when compared with itself: a pair of distinct baseline entries $1$/prime has a squarefree kernel with one or two prime factors and its kernel determines the pair. The pairs $\{u,a\}$, with $a=1$ or a prime, have distinct kernels with respectively 4, 3 (if $a\mid u$), or 5 prime factors, disjoint from the previous kernels. Repeated pairs have kernel 1 and unordered ratio 1. Consequently all finite truncations form a compatible family. For $C>210$ this gives
$
 \kappa_C\ge \sum_{j=1}^{C-1}\frac{1+\mathbf 1_{\{j\ge210\}}}{j(j+1)}
       =1+\frac1{210}-\frac2C.
$
The coefficient characterization then yields $\kappa\ge1+1/210$. This argument does not assert that simply adding all $210q$ to the unmodified set of primes and semiprimes is rigid; the cutoff and exterior omissions in the lower bound are part of the construction.
