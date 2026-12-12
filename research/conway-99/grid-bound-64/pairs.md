# At most 64 induced three-by-three rook grids

**Theorem.** In any strongly regular graph with parameters $(99,14,1,2)$, the number $\Gamma$ of induced $3\times3$ rook grids is at most **64**.

There is no symmetry assumption. This bound is conditional on graph existence. The proof starts from the [earlier bound of 66](grid-66.md), uses the two finite clean-graph obstructions below, and expands from an arbitrary grid using **two** path families. A five-grid collision can have at most three hinges. No result on cycles with four or five hinges is needed.

## 1. Local inputs

A line is a triangle. At a vertex $x$, the seven lines through it are the vertices of its clean graph; a clean edge joins lines lying in a common grid. Two intersecting lines determine at most one such grid by the second-common-neighbour property. Two parallel lines determine at most one grid, since their matching edges determine the perpendiculars. The degree $d_i$ of a line $i$ counts its grids and is its axis degree at each of its three points. A degree-one line is private, a line of degree at least two is shared (also called nonprivate), and a line of degree at least three is high. A grid corner is marked if its edge in the clean graph belongs to a clean triangle, equivalently if there are extra grids on the two lines using a common perpendicular at this corner.

Use the following previous local inputs.

* At a point, degrees are $0,1,2,3,4,6$, with no pair of degree-four twins and at most ten clean edges **when no degree-six axis occurs** by [the 69-grid proof](grid-69.md). Exclude [a four-clique](grid-bound-12.md), [two triangles meeting at just one vertex](bowtie.md), [disjoint triangles](disjoint-triangles.md), and the [ten-edge graph consisting of a $K_{3,3}$ and a leaf](grid-66.md#1-two-additional-exclusions).
* At a point on a degree-six line the clean graph is the six-edge star with at most one further edge by the [disjoint](saturated-disjoint-rank-free.md) and [incident](saturated-incident.md) exclusions. Thus at such a point only the degree-two neighbours of the central axis make marks with it, and no high line meets it.
* In any grid, if one direction has no private line the other direction is all private, by [the four-line obstruction](chart4-0.md). Marks lie on a common line by [the diagonal obstruction](diagonal.md); there are at most two since a nonprivate line has at least one private perpendicular. With just two private lines, one in each direction, if there is a mark then there are two and the two marked perpendiculars to their common line have degree two. Indeed, choose witnessing extra grids on the two lines at a mark and arbitrary extras on the remaining two nonprivate lines. There must be another agreement by [the single-agreement test](square-one.md). The two agreements exhaust the possible marks. Changing the extra grid on either marked perpendicular alone would destroy just that agreement by uniqueness of a grid on two intersecting lines. Thus no other choice exists.

We now impose two additional forbidden subgraphs of the clean graph, the [diamond with a disjoint edge](diamond-edge.md) and the [spanning tree](exclude-T.md):
$$
 D=\{01,02,03,12,13,45\},\qquad T=\{01,02,03,14,16,25\}.
$$
No other absence assumption is used on top of the listed restrictions. In particular, a clean $K_{2,3}$ is not assumed impossible.

## 2. What to count

A point outside a grid sees exactly one point in it, called its projection. Two distinct grids through a line $i$ meet only in $i$, and their parts off $i$ are anticomplete by projection. Fix a starting grid $G$ and count all high lines meeting $G$. Also use paths
$$
                   G,\ i,\ E,\ j,\ P,\ K,
$$
with distinct successive grids, distinct shared lines $i\in G\cap E$, $j\in E\cap P$, and a high line $K\in P$ different from $j$. Membership of a line means containment. Count as follows.

* **A.** The lines $i,j$ are parallel in $E$. Count $K$, whether parallel or perpendicular to $j$ in $P$. Also count a high $j$ once per first step $(G,i,E,j)$, independently of any choice of $P$.
* **B.** The lines $i,j$ are perpendicular at an unmarked corner $x$ of $E$. Count $K$ only if parallel to $j$ in $P$.

In A, $j$ misses $G$. Every point of $G$ lies on or sees $i$, whereas the part of $P$ off $j$ is anticomplete to $i$. So $P$ misses $G$ too. In B, $P\cap G$ consists just of $x$: a further point would force a line through $x$ in both, by the [chord argument](hinge-rich.md#1-shorter-cycles-and-chords). Together with $i,j$ this would give a clean triangle at $x$, contrary to the unmarked requirement. In B, $K$ misses $G$, and exactly one point $r$ on $K$ projects to a point of $i$, namely to $x$. Indeed $x$ has one contact on $K$ in $P$ and the rest of $i$ is anticomplete to $K$.

Thus all the extra endpoints miss $G$. We next bound their repetitions, distinguishing first-step lines from terminals $K$.

## 3. Same start and first-step lines

Distinct extra grids $E,E'$ through the same starting line share just that line. For different starts $i,i'$ in $G$, the first grids $E,E'$ are disjoint when $i,i'$ are parallel and otherwise meet at $i\cap i'$ and possibly share a line through that point. This follows by projecting any further common point to $G$. First-step lines of A miss $G$, hence cannot repeat as first-step lines.

A B terminal cannot equal any A first-step line. If it did, $P$ would contain $x$ and a line parallel to a starting line $i'$ in $E'$. The contact of $x$ on that line forces $x\in i'$ by projection to $G$. But $P$ and $E'$ would then contain the same line and another common point $x$, hence coincide, impossible as $P\cap G=\{x\}$.

Compare paths starting with the same $i$.

* An A terminal cannot equal an A first-step line via this $i$. Via the same $E$ this gives a second shared line of $E,P$; via a different $E'$ the alleged terminal is anticomplete to $j$. Two A terminals via the same $E$ cannot repeat: for fixed $j$, different $P$ share just $j$, and for different $j,j'$ the next grids are disjoint. For different $E,E'$ the lines $j,j'$ are anticomplete. A common terminal cannot be perpendicular to either, since it would have a point on that line meeting or seeing the other. Being parallel to both would give a [parallel rectangle](isolated-rectangle.md) on $i,j,K,j'$, impossible for high $K$.
* Two B paths with common terminal have the same $x$ by the unique projection from $K$ to $i$. Thus the last grids agree since they share $K$ and $x$. Different exits $j,j'$ would give a clean triangle with $i$ at $x$, forbidden at a B turn. The same $i,j$ already determine $E$.
* Suppose A and B reach the same $K$ through $i$, writing primes for B. In A, $K$ cannot be parallel to $j$, which would make it anticomplete to $i$. It meets $j$ at the unique point $r$ projecting to $i$. So $x,r$ are both in $E$ and $P'$ and the line $L=xr$ belongs to both. The line $L$ is different from $i$ since $r$ misses $G$ and from $j'$ since $r$ belongs to the parallel $K$. Hence $i,j',L$ form a clean triangle at $x$, again contradicting B.

## 4. Different starts

Write primes for a path starting with $i'\ne i$. Then $E\ne E'$. Neither last grid can be the other first grid: the former meets $G$ at most once and the latter contains a line of $G$. If $j=j'$, the common exit in $E,E'$ would have to pass through $i\cap i'$ by projection, so both paths would be B; but $i,i',j$ then form a clean triangle, impossible. Thus $j\ne j'$.

**Different last grids.** A common terminal gives the five distinct grids $G,E,P,P',E'$ and five distinct shared lines $i,j,K,j',i'$. Count hinges, a hinge meaning that the incoming and outgoing shared lines meet in that grid:

| Position | Condition for a hinge |
|---|---|
| $G$ | $i$ meets $i'$ |
| $E$ | first path is B |
| $P$ | first path is A with $K$ perpendicular to $j$ |
| $P'$ | second path is A with $K$ perpendicular to $j'$ |
| $E'$ | second path is B |

Hence each of $(E,P)$ and $(E',P')$ contributes at most one, and $G$ at most one, for a maximum of three. Zero is excluded by the [ten-fiber obstruction](../rook-array-exclusion/partial-k6-10.md); it would give five distinct shared lines with five distinct parallel blocks in cyclic order, a forbidden ten-cycle in the incidence graph. One or two consecutive hinges are excluded by [the first five-cycle test](hinge-five.md), and two separated or three hinges by [the second test](hinge-rich.md).

**Same last grid, with a B path.** Since $P=P'$ meets $G$ in a single point $x$, neither path can be A. Both exits $j,j'$ pass through $x$ in $P$. They are distinct, so $K$ cannot be parallel to both. Thus there is no B/B loss.


**A against A, including shorter paths.** For a common last grid $P$ we have $j,j'\in P$. If an A terminal is just the other first-step line $j'$, again $j,j'$ share the grid $P$ and both paths via it are available. If $i,i'$ are parallel, $j,j'$ are disjoint and $G,E,P,E'$ form a [parallel-block rectangle](isolated-grid-cycle.md); none of the lines of $P$ can be high. Otherwise $i,i'$ meet at a point $x$. The exit lines $j,j'$ intersect at a point $y$; if they were parallel $E,E'$ would be disjoint. Thus $E,E'$ share the line $D=xy$ by projection, with $x$ and $y$ distinct. We have two clean triangles: $i,i',D$ at $x$ and $j,j',D$ at $y$.

For these fixed grids, each high line in $P$ is counted twice: for $j,j'$ themselves as a first and an opposite terminal, and otherwise as two terminals. This costs at most three since $P$ has a mark at $y$: a grid with at least three private lines has at most three high lines, and with two private lines the two marked perpendiculars have degree two. Charge the cost to the clean triangle at $x$. This triangle can pay at most once, even as the starting grid varies. For fixed $E,E'$ the second point $y$ on $D$ is unique: all marks of $E$ are collinear with at most two marks; the perpendiculars $j,j'$ there then determine $P$. A different pair among the three grids of the same clean triangle would force the second mark in a common grid to be on two different lines through $x$, also impossible.

These are bounds on pairwise repetitions, sufficient even if a line is counted more than twice.

## 5. The two-family inequality

Put $h_j=[d_j\ge3]$, $n=\sum_j h_j$. At $x$ let $g_x$ count grids through $x$, $f_x$ high lines through $x$, and $\tau_x$ triangles of the clean graph. For a grid $E$ and a shared line $j$ in it define
* $m,k$: the numbers of high lines in $E$ parallel to $j$ (excluding $j$) and perpendicular to it, respectively;
* $r$: the sum of $d_i-1$ over the other two parallel lines;
* $b$: the sum of $d_i-1$ over the perpendiculars making unmarked corners on $j$;
* $s$: the number of high perpendiculars making unmarked corners on $j$, used only as a matching label.

Sum over the grids containing $j$ to obtain $A_j=\sum(m+k)$ and $V_j=\sum m$. Then
$$
\Gamma n \ge
\sum_x(g_x f_x-3\tau_x)-2\sum_j d_j h_j+
\sum_{E,j}\left[r(h_j+A_j-m-k)+b(V_j-m)\right]. \tag{1}
$$

Indeed, for each $G$ start with the sum of $f_x$ over its nine points. Each contained high line is counted three times, hence the subtraction of two; any line meeting $G$ twice is contained in it. Sum the repetition bound from Section 4 over all starts, deducting at most $3\tau_x$ per point. For fixed $E,j$ there are $r$ choices of $i,G$ for A since $G$ is any other grid on $i$. They earn $h_j$ for the first step and $A_j-m-k$ for terminals. There are $b$ choices for B, earning $V_j-m$ each. These are all the terms, and each starting grid has only $n$ distinct high lines available.

For clarity about scaling and omissions: there is **no** third family taking a perpendicular terminal after a perpendicular first turn. So there is no same-corner correction $D_x$, no mixed-terminal four-cycle loss, and no sum over a choice of starting direction. The certificate merely multiplies (1) by two throughout. It writes $U_j=2V_j$ with no $s$ term, charges $b(U_j-2m)$ without a subtraction of $s$, uses $2r(h_j+A_j-m-k)$, and gives point coefficient $2g_x f_x-6\tau_x$ and high-line coefficient $-4d_j-2\Gamma$.

## 6. Integer certificate

The [verifier](pairs.py) constructs the following nonnegative counts.

1. A clean graph at a point, subject to the listed restrictions and sorted by nonincreasing degrees. There are 99 points. In a separate upper-bound row with right side zero, count all points containing a permutation image of $D$ or $T$; the verifier calls this row `KF`. It checks all permutations of the seven labels.
2. A grid described by two sorted degree triples and its mark set. Match the nine corners per grid against the point edges by unordered pair of degrees and mark indicator.
3. For a line of degree $d=2,3,4$, a $d$-by-three matrix with rows the grids through it and columns its points. Entries describe the perpendicular: 1 for private, 2 or 5 for unmarked degree two or high respectively, 3 or 6 for marked degree two or high respectively. Match multisets of sorted column words to the points and of sorted row words to the grids. To enumerate matrices, sort the three column words, fix the order within the first by permuting rows, and try all orders for the others.
4. A nonprivate line of degree $d$, with its multiset of $d$ triples $(m,k,s)$. Match its three incidences at points by $d$, and for $d\ne6$ match the sorted $k$ list to the matrix (numbers of 5 and 6 entries per row). Each multiset determines $A_j,U_j$.
5. A grid-line incidence. Match to the grid by its parallel degree triple and $k,d,b,s$ (determining $m,r$ too); match to the line by $d,m,k,s,A_j,U_j$. This suffices to evaluate the last sum of (1), with no independence assumption.

In the contradiction for target $q$, first fix $\Gamma=q$ and substitute $2qn$ on the left of twice (1). Only after that substitution relax the grid count equality to $\Gamma\ge q$. The latter inequality alone would not justify the substitution. Take $q=66,65$, exhausting the contrary cases by the previous upper bound.

The [certificate](pairs-certificate.json) has an integer multiplier per constraint, nonnegative on upper bounds. There are 27,750 columns and 1,090 constraints. The minimum combined column and combined right side are, respectively, $99,947$ and $-99,924$ at 66 and $99,994$ and $-99,952$ at 65. Nonnegative counts are impossible in both cases. This proves the theorem.

With Python 3.10 or later and assertions enabled, reproduce the [integer receipt](pairs-run.txt):

~~~sh
set -eu
sha256sum -c PAIRS-SHA256SUMS
python3 -B -S pairs.py > pairs.out
diff -u pairs-run.txt pairs.out
~~~

The optional [generator](pairs_find.py) uses NumPy and SciPy. Run it only on a scratch copy, since it writes a certificate and solver outputs can vary.

