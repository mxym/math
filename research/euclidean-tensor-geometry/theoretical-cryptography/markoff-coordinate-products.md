# Coordinate products on positive Markoff-type surfaces

## The inverse problem

Fix an integer $C\ge1$. Given an ordinary positive integer $N$, let $L$ be its binary length. Put $B=(L+2)^C$. A representation consists of integers
$$
1\le D\le B,\qquad |k|\le B,\qquad
1\le x\le y\le z,\qquad x^2+y^2+z^2=Dxyz+k,                            \tag{1}
$$
and two distinct coordinate positions whose entries are both greater than one and have product $N$. The entries themselves may coincide. Neither $D,k$, the triple, nor the marked positions are supplied.

**Theorem.** With $C$ fixed, all representations of $N$ in (1) can be listed deterministically in a polynomial in $L$ bit operations. In particular, if there is a representation, the procedure produces a verified proper divisor of $N$ using only $N$. The count and complexity include the cases where the two chosen coordinates do not include the largest coordinate, where $k$ is negative, and where (1) has an infinite family of parabolic starting points.

The proper-divisor statement is restricted to (1); the coordinate entries are not assumed prime. No bound for factoring general odd or general composite integers follows. The parameter restriction is a **numerical** bound on $D,|k|$ by a fixed polynomial in $L$, not merely a polynomial bound on the lengths of a supplied $D,k$.

## 1. A height bound and descent to explicit roots

For each possible $D,k$, use the integer height cutoff
$$
U=DN+|k|+1.                                                            \tag{2}
$$
If a marked coordinate is $z$, then $z\le N$. Otherwise $xy=N$ and (1) gives
$z(z-DN)=k-x^2-y^2\le |k|$. For $z>DN$ this implies $z-DN\le\sqrt{|k|}$, so every representation has $z\le U$. The third coordinate may greatly exceed the marked coordinates, but its binary size is still $O_C(L)$.

The replacement of the largest coordinate is $z'=Dxy-z$, the other root of
$$
P(S)=S^2-DxyS+x^2+y^2-k.
$$
Call a sorted triple hyperbolic when $Dx\ge3$. Set $H=6+\lfloor\sqrt{2|k|+9}\rfloor$. If the triple is hyperbolic and $y>H$, then $x^2+y^2-k>0$, and
$$
P(y)=(2-Dx)y^2+x^2-k<0.
$$
Indeed, if $Dx\ge4$, use $x\le y$ to bound this by $-y^2+|k|$. If $Dx=3$, then $x\le3$ and the bound is $-y^2+9+|k|$. Since $z$ is an integer root at least $y$, we have $z>y$ and $0<z'<y$. Thus replacing $z$ by $z'$ and sorting gives a strictly smaller maximum.

All solutions with $y\le H$ are obtained by enumerating $1\le x\le y\le H$ and computing the at most two integer roots of $P$ at least $y$, retaining only those within (2). This is a finite list of $O(H^2)$ triples; there is no need to decide which of them is a minimal representative. If $Dx=1$, then
$$
y^2+z^2-yz=k-x^2\ge (y^2+z^2)/2,
$$
so this elliptic case is entirely in the finite list. These are the only positive solutions with $Dx<2$.

If $Dx=2$, then $x=x_0=2/D$ is $1$ or $2$, and the equation is exactly $(z-y)^2=k-x_0^2$. If the right side is not a nonnegative integer square, there are no such solutions. Otherwise write $d=\sqrt{k-x_0^2}$, and all the sorted solutions here are
$$
(x_0,u,u+d),\qquad u\ge x_0.                                            \tag{3}
$$
A marked product for (3) is linear or quadratic in $u$. It can be solved by exact integer root finding in those degrees without enumerating $u$. Marked entries equal to one are rejected.

Suppose a hyperbolic triple outside the finite list is repeatedly descended using the largest coordinate. This either reaches a finite-list hyperbolic triple or first reaches a nonhyperbolic triple. It cannot first reach an elliptic triple outside the finite list: a descending step out of $y>H$ leaves maximum $y>H$, whereas the elliptic case has all entries at most $H$. The other possibility is (3). Its only possible entrance into the hyperbolic set by the reverse step is replacing $x_0$: replacing either other coordinate leaves a coordinate at most $x_0$ so the new minimum times $D$ cannot reach 3. For $u<3$, check the finite choices of $u$ and retain any resulting positive hyperbolic entrance as an additional concrete root of height at most $U$. For all $u\ge3$ the entrance is
$$
\bigl(u,\ u+d,\ D u(u+d)-x_0\bigr), \qquad u\ge3.                         \tag{4}
$$
It is sorted and hyperbolic, with the last entry strictly largest. These arguments give an exhaustive list of roots, concrete or parametrized, with which to reverse the descent. Extra roots or duplicates are harmless.

## 2. The two forward choices and a path bound

At a sorted hyperbolic triple, replace one of the smaller two positions. For example replacement of $x$ gives $w=Dyz-x$. Since $x\le z$ and $Dy\ge3$,
$$
w\ge (Dy-1)z\ge 2z,\qquad
w\ge \tfrac{2D}{3}\,yz.                                                  \tag{5}
$$
Replacement of $y$ gives the same bounds with $x$ in place of $y$ in the product. The new maximum is strict; the two surviving entries are the next smaller pair, even if they tied before a move. Reversing any of the strict descents of §1 is one of these forward moves, because the coordinate replaced in the reverse step is strictly below the predecessor maximum $y$. Thus the generated forward descendants include every needed triple. Paths need not be unique as paths through numerical triples, and no Markoff unicity assertion is required.

For positive $v$ in such a triple put $h(v)=\log_2((2D/3)v)$. Every $h(v)$ is at least one because $Dv\ge3$. By (5) the new maximum has $h$ at least the sum of the two surviving $h$ values. This gives the following elementary path-count bound. Enter a child of a concrete root, label its smaller two entries by $(1,0)$ and $(0,1)$, and label its largest entry by their sum. From then on the unchanged entries retain their labels and the new largest gets the sum of the two surviving labels. Whether one chooses the first or the second smaller entry, unordered endpoint labels undergo one of the two usual subdivisions of a Stern–Brocot interval. Explicitly the pair $(v,w)$ goes to $(v,v+w)$ or $(v+w,w)$ after arranging the endpoints by slope. Its endpoint determinant has absolute value one and the new slope lies strictly inside. The two children occupy disjoint interiors; the old mediant becomes an endpoint, so the maximum label at an interior node is not repeated in any of its deeper descendants. These facts prove that interior maximum labels are distinct within one such subtree. Interchanging tied numerical entries does not affect this bound on labelled paths.

The $h$ of each entry is at least the sum of the two components of its label, by (5) and induction from the initial labels. Let
$$
M=\operatorname{bits}(2DU).
$$
If all entries are at most $U$, the component sum of the maximum label is at most $M$. There are $O(M^2)$ nonnegative integer pairs of sum at most $M$. A concrete root has just two initial children, and one may stop exploring each increasing path above height $U$. Including the two failed-child checks per retained node, this is $O(M^2)$ work items per concrete root. No real logarithm needs to be computed: the bound is used in analysis, while the concrete search compares integer entries with $U$.

## 3. An infinite parabolic family as a single polynomial tree

It is not appropriate to enumerate (4) numerically: there may be many values of $u$ below any numerical height cutoff. Instead retain $u$ as an indeterminate. The three initial integer polynomials in (4) have degrees $(1,1,2)$ and positive leading coefficients. A forward replacement of a smaller entry is
$$
F_{\rm new}=D F_jF_k-F_i.
$$
If the degree order before the move is nondecreasing, then $\deg F_j+\deg F_k>\deg F_i$ for either permitted move. The new maximum has the sum degree, positive leading coefficient, and the degree order is again nondecreasing. This proves the stated rule for every path. It does not require division by a polynomial, or a test that a numerical order holds at only one parameter: for **every** $u\ge3$ the numeric evaluations are sorted as specified by (5). At the entrance (4), the inequalities used in (5) already imply
$$
h(u)\ge1,\qquad h(u+d)\ge1,\qquad h(Du(u+d)-x_0)\ge2.
$$
In the final inequality use $x_0\le u+d$ and $Du\ge3$. Consequently the $h$ of each evaluated entry is at least its polynomial degree, uniformly in $u\ge3$, by induction.

Label the two smaller entries of (4) by $(1,0),(0,1)$ and the largest by $(1,1)$. As above the maximum labels are all distinct in the symbolic path tree, and now their component sums are exactly the degrees. Any path representing a triple of height at most $U$ therefore has maximum degree at most $M$. Terminate a symbolic path as soon as this degree exceeds $M$, since future maximum degrees strictly increase. This enumerates $O(M^2)$ polynomial triples for the **entire** infinite family (4), not $O(M^2)$ separately for each $u$.

The coefficient sizes are controlled as well. Write $\|F\|_1$ for the sum of absolute values of its coefficients. Fix an integer $R\ge D+1$ large enough that $(D+1)\|F\|_1\le R^{\deg F}$ for the three entrance polynomials; for example take $R=(D+1)(2+D(1+d)+x_0)$. Given this bound at a node, submultiplicativity and the strict degree gap show
$$
\begin{aligned}
(D+1)\|D F_jF_k-F_i\|_1
&\le \frac{D}{D+1}R^{\deg F_j+\deg F_k}+R^{\deg F_i}\\
&\le R^{\deg F_j+\deg F_k}.
\end{aligned}
$$
The last inequality uses $R^{-1}\le1/(D+1)$. Thus degrees are $O_C(L)$ and coefficient lengths are $O_C(L\log(L+2))$ in the retained symbolic family. The first pruned child before this check also has at most twice the degree bound, so no hidden high-degree construction is needed.

## 4. Imposing the product and accounting for all operations

For each concrete triple, test its three possible marked products directly. For a symbolic triple, for each pair of positions $i,j$ form the nonzero polynomial
$$
F_i(T)F_j(T)-N.
$$
It is nonzero because both factors have positive degree. Exact rational polynomial factorization lists all its integer roots; only linear rational factors with integral roots are relevant, and repeated roots need not be separately listed. Keep only the roots $u\ge3$, evaluate the triple, and check that it satisfies (1), has height at most $U$, and has two marked values greater than one with product $N$. The linear/quadratic test from (3) is handled again by exact ordinary integer arithmetic. A root of a polynomial in this step is not itself automatically a valid representation: the exact checks are part of the procedure. Different paths or seeds can yield the same representation; compare the sorted triple, the marked positions, and $(D,k)$ to remove duplicates.

There are $O(B^2)$ parameter choices. For each, $H^2=O(B+1)$, and there is at most one symbolic entrance (4) plus at most a constant number of small parameter exceptions. Concrete and symbolic work items per root are $O(M^2)$, and $M=O_C(L)$. At fixed $C$, all bit sizes and the number of arithmetic operations before the polynomial root calls are polynomial in $L$. Only integer roots are needed; deterministic factorization of integer polynomials over the rationals, polynomial in dense degree and coefficient length, suffices. The product polynomials have degree $O_C(L)$ and coefficient length $O_C(L\log(L+2))$. Every potential root can be represented with polynomial bit length even before it is checked, for example by the elementary Cauchy bound. Each successful marked entry lies strictly between 1 and $N$ by the two-entry product and positivity. Thus the output size and bit running time, including construction and exact verification, are polynomial. The descent, root, height and degree arguments prove that no representation covered by (1) was lost.

## 5. Scope and checks

This is an inverse problem for a visible product, not an enumeration theorem claiming a short complete list of all small-height tuples. For example $D=2,k=1$ has every $(1,u,u)$ as a parabolic point, so such a numerical list itself is long. The inverse procedure retains an arbitrary large parameter by imposing the product *after* building a degree-bounded polynomial tree. It also genuinely includes nonconstant descendants: for $D=2,k=5$ start with $(1,u,u+2)$ and entrance (4), and then preserve $u$ while repeatedly replacing the other smaller entry. This yields an unbounded sequence of polynomial degrees; the families are not merely the parabolic line. For odd $u\ge3$ all three entries on these paths are odd. These examples do not assert primality of any coordinate.

For perspective, the class of **odd** $N$ covered here has at most $X^{1/2}(\log X)^{O_C(1)}$ elements up to $X$. Use the common bounds $D,|k|\le (\operatorname{bits}(X)+2)^C$ and $U\le DX+|k|+1$. Each concrete height-bounded tree has polylogarithmically many nodes in $X$. In a symbolic tree all entries are at least $u$ for $u\ge3$, because the initial two smaller ones are and forward updates preserve this; thus $u\le\sqrt X$ for any marked pair. On (3), marking $x_0=1$ is disallowed and marking $x_0=2$ makes $N$ even, so an odd output there also has $u^2\le N$. Count all parameters and all admissible paths to obtain the stated upper bound. No such sparsity claim is made for even $N$, some of which are trivially covered by a marked 2.

**Relation to prior work.** Vieta descent and additive path labelling are classical ideas. Zagier, [On the Number of Markoff Numbers below a Given Bound](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.2307/2007348/fulltext.pdf), obtains the much sharper numerical count for the ordinary Markoff tree. Gamburd–Magee–Ronan, [An asymptotic formula for integer points on Markoff–Hurwitz varieties](https://annals.math.princeton.edu/2019/190-3/p02), already describe the fundamental exceptional solutions, including the one-dimensional families in (3), in Definition 15 of the [full preprint](https://arxiv.org/pdf/1603.06267); their asymptotic theorem counts outside the exceptional orbits. We do not claim either the parabolic families or the ordinary tree count as new. The scoped increment here is a uniform inverse-product theorem, including all hyperbolic descendants of those infinite families through one symbolic degree-bounded construction. The underlying exact univariate polynomial algorithm can be taken from [Lenstra–Lenstra–Lovász](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf).

**Small exact checks.** For each of the 846 panels $1\le D\le6$, $-50\le k\le90$, and height at most 52, compare literal triples $1\le x\le y\le z\le52$ with the triples from the finite and symbolic types. This matched all 1,897 sorted triples and 2,809 panel-distinct marked product values. The finite hyperbolic descendant unions contain 905 panel triples; the symbolic part checked 380 nodes, including coefficient norms, degree order, the equation after substitution, and 52 height-admissible evaluations. There were 940 direct parabolic tuples checked. The literal panel totals include 426 triples with $k<0$, 343 with an equality between adjacent sorted entries, and 296 with $x,y>1$ and $z>xy$. The complexity is proved above, not inferred from these finite controls.
