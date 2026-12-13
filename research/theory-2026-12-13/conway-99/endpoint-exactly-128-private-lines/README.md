# If there are 64 grids, each has exactly two private lines

**Theorem.** In an SRG$(99,14,1,2)$ with exactly 64 induced $3\times3$ rook grids, precisely 128 of the 231 triangle lines are private (contained in just one grid), and each grid has one private line per direction. In particular the former alternative of a single exceptional grid with three private lines is impossible.

The proof uses a six-grid configuration to remove a folded three-path overlap. It then adds one inequality for degree-four terminal lines to the unsplit physical count model. It does **not** exclude the case of 128 private lines, reduce the upper bound 64 or settle existence.

## 1. Inputs and path definitions

A line is a triangle; its degree $d_i$ counts the grids containing it. It is shared if the degree is at least two and high if at least three. The clean graph at a point joins two of the seven incident lines when a grid contains them both.

Use the following results in this repository:

* The [two-family count](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8), pairs.md §§1–4 and the cited shorter-cycle and five-cycle exclusions, the [three-family overlap table](https://github.com/mxym/math/commit/f27942034f20398e087f0dc9756cf17d8ec4a6be) §§2–4, and [absence of marked corners](https://github.com/mxym/math/commit/a02d4f18dba49bab29027a51fec65f0bd58262db). In particular the clean graphs are triangle-free, a point outside a grid sees exactly one point in it, two distinct grids on a line intersect only along it, and two intersecting lines determine at most one grid.
* The seven-grid obstruction (commit 914012f, §§1–4), including its separate CC-old registration. Its unchanged check.py is included as arms.py. Its necessary conclusion for the present argument is stated just below.
* The [all-lines theorem](https://github.com/mxym/math/commit/3dcd8578f9c256818e21cba5f3a58b04b5000c10) §§1–3. Every line has positive degree at most four, there are either 128 or 129 private lines, and every grid has at least two private lines, one per direction if exactly two. We use its verify.py unchanged, not a strengthened matrix from a later window.

Fix a grid $G$ and a high line $K$. Terminal paths are
$$
                         G,\ i,\ E,\ j,\ P,\ K,
$$
with $i$ in $G,E$, $j$ in $E,P$, $K$ in $P$, distinct successive grids and distinct successive lines. We use these families (the turns are in $E$ and $P$, respectively):

| Family | First turn | Last turn |
|---|---|---|
| A0 | parallel | parallel |
| A1 | parallel | perpendicular |
| B | perpendicular | parallel |
| C* | perpendicular at $x$ | perpendicular at $y\ne x$ |

In C* there is **no** exclusion for a clean quadrangle at $x$. The old charges are A0, A1, B, a meeting of $G$ with $K$, or a first step $G,i,E,K$ with $i,K$ parallel. At most one old charge occurs for fixed $(G,K)$. There are at most two C* paths by the seven-grid theorem.

Here are the collision facts we need. A C* misses meetings and first steps; a collision of C* with another terminal requires different starts. With different last grids a pair forms a cycle of five distinct grids on five distinct lines, with at least four hinges (positions whose successive lines meet), no aligned adjacent hinges and no chord. Thus it cannot be C* with A0. For C* with A1 or B, the starting lines must meet in $G$ to supply the fourth hinge. These facts are the cited overlap proof after settling the common-last-grid case. Two C* paths have different last grids: with a common last grid the turn at its unique point on $G$ and the perpendicular there to $K$ are fixed, forcing a mark on different starts. A last grid in A does not meet $G$ and cannot equal that in C*. A B path can have the same last grid as C*, but then they share the same $x$, and B uses the other line through $x$ in $G$ and the other line through $x$ in $P$.

In particular if there are two C* paths and an old A1 or B with **three distinct last grids**, this is precisely the CC-old seven-grid exclusion. The earlier statement used the restricted family C+ to rule out equal last grids, but the actual CC-old registration once they are different does not impose the C+ test: the pairwise collision facts above give the same intersections, its first two starts are parallel and the third transverse, and its coordinate and exterior checks use no clean quadrangle test. We now handle the remaining case.

## 2. The folded case

Suppose two C* paths, numbered $0,1$, end at $K$, with a B path having the same last grid $P_0$ as path 0. Write their first and last grids $E_a,P_a$, their starting and exit lines $i_a,j_a$, and their turn points $x_a,y_a$. Write $F$ for the first grid of B, and $i',j'$ for its start and exit. They are the other lines at $x_0$ in $G,P_0$, respectively. The B path and path 1 have different last grids, so $i'$ meets $i_1$. Thus $i_0,i_1$ are parallel in $G$.

The two C* arms now have the parallel two-arm registration of the seven-grid proof. The case where $x_0,x_1$ are in the same column has no internal chart there. In the remaining case order the rows and columns to put $x_0=0,x_1=4$ in row-major order, and name the points of $K$ by $9,10,11$ with $y_0=9,y_1=10$. The six grids, each string of three blocks giving its three rows, are:
~~~
G    0  1  2 |  3  4  5 |  6  7  8
E0   0  1  2 |  9 13 14 | 12 15 16
P0   9 10 11 |  0 17 18 | 12 19 20
E1   3  4  5 | 22 10 23 | 24 21 25
P1   9 10 11 | 26  4 27 | 28 21 29
F    0  3  6 | 17 30 31 | 18 32 33
~~~
The last row of the table is forced up to naming new points. In fact $i'=036$ and $j'=(0,17,18)$, so $F$ meets $G,P_0$ in those lines. It meets $E_0$ just in 0: any further common point outside $G$ would project to $i'\cap i_0=\{0\}$ in $G$, giving a common line through 0. But the two lines through 0 in $E_0$ are $i_0,j_0$, distinct from both $i',j'$. The unaligned, chord-free cycle $G,F,P_0,P_1,E_1$ gives $F\cap E_1=\{3\}$ at the hinge in $G$, and $F\cap P_1=\varnothing$ at the nonhinge in $P_0$. Hence the four additional points really are new. The choice of their names just uses the row and column order fixed by the two known lines.

### Internal and exterior coverage

The five-grid positive control has 30 points, 78 recursion nodes and 24 internal charts; it is not a graph witness. With the sixth grid the identical internal rule on the 34 points gives 1,712 nodes and 366 distinct charts, whose restrictions belong to 12 of those 24 charts. There is no deletion by graph isomorphism. The code in charts.py calls arms.internal. It starts with the required grid edges. Each internal point outside any of the six grids must acquire a single neighbour in that grid. Recursively pick a missing projection and try each possible contact. Additional edges must fill all their endpoint projection requirements simultaneously without duplicating any. Enforce $c(u,v)=\mathbf1_{u\sim v}+|N(u)\cap N(v)|\le2$ for distinct points, where $N$ is the current internal neighbourhood. This tests just the changed pairs on insertion: the edge itself and the pairs of either endpoint with existing neighbours of the other. All edges of a final internal graph are accounted for, since each internal point belongs to at least one grid.

An exterior point's trace is its set of neighbours among the 34 points. It must meet each grid exactly once. Branching on a point in the first unmet grid, setting aside every grid containing the chosen point, gives 2,543 distinct traces. Two have size two and get **two copies each**, since a pair has at most two common neighbours. All others have size at least three and get one copy, since two exterior points cannot have three common neighbours.

For each chart, fill.cpp requires a subcollection of these copies with the following exact demands, where an entry is spent once by each trace containing it:
$$
            D(u)=14-|N(u)|,\qquad D(u,v)=2-c(u,v).
$$
Delete a trace touching an entry of demand zero or having more than two points in $N(u)\cup\{u\}$ for some $u$ (the count is the internal common neighbours of $u$ and the exterior point plus their adjacency indicator). Two selected traces cannot intersect in three or more points. The only pair incompatibilities used are these intersections.

The entry index for a singleton is $u$ and for $u<v$ is $(u+1)34+v$; these are disjoint and all below $34^2$. Each trace has size at most six, hence at most 21 entries. The list of at most 2,545 copies fits the allocated 6,000 slots. At each node a positive remaining demand is chosen (slack and a history penalty affect order only). Branch on its first selected available copy in list order. Subtract its entries, hide that copy, and tentatively hide all copies touching exhausted entries or incompatible with it. If the number of available copies for any entry falls below its remaining demand, this branch is impossible. On returning, undo the tentative hides and restore the demands but leave this copy hidden for the later first choices. After restoring the demands only entries of this copy can now be undersupplied compared with the previous iteration; if so all later choices are impossible as well. Finally undo the whole node's hides. No cutoff, multiplicity symmetry reduction or solver status is used. Reaching an exact fill stops the verifier with a nonzero exit.

The SHA256 of the ordered adjacency tuple list (as printed by charts.py) is 198d3b1c93f1af0aa60c8af10d3eef525c8a62c13c147c702cf67fb487d1af1c. Of the 366 charts, 16 have an initial shortage, and the remaining 350 require 298,377 recursive nodes in total, maximum 14,500 on one chart. None has an exact fill. The rows of fill.out are zero-based chart index, retained copies, reached recursion, nodes, solutions. This excludes the folded configuration.

## 3. The extra charge inequality

For a high $K$ let $T(K)$ count all old charges over $G$, and let $A_1(K),B(K),C^*(K)$ count the respective terminal paths. Then
$$
           C^*(K)\ \le\ A_1(K)+B(K)+2(64-T(K)).                \tag{1}
$$
Indeed at an old A1 or B charge there can be at most one C* by the distinct-grid exclusion and §2, and no C* occurs with any other old charge. At a grid without old charge there are at most two C* by the seven-grid result. The $T(K)$ old charges concern $T(K)$ **different** grids, by absence of marks and the two-family result. This argument does not charge an unconditional extra half to each C*.

Use the all-lines notation for a shared line $j$ of degree $d$:
* $W_i$ is the triple of degrees of the perpendiculars in its $i$-th grid, $S_i$ the list of degrees of the other shared parallels, $r_i=\sum S_i-|S_i|$, $t_i=\sum W_i-3$.
* $V$ is the multiset of three point lists. Each list $X$ gives the degrees of all perpendiculars at that single point on $j$, one in each grid.
* $m_4(S)$ is the number of entries equal to four in any list $S$.

For each ordered pair $i,l$ of different grids through $j$, taking the first as $E$ and the second as $P$, the numbers of A1 and B paths ending at degree four are $r_i m_4(W_l)$ and $t_i m_4(S_l)$. For C* first count $t_i m_4(W_l)$: choose a perpendicular in $E$ and any of its other grids as $G$, and a degree-four perpendicular in $P$ as terminal. Delete exactly the coincident turns $x=y$. At a fixed point on $j$, each of the $m_4(X)$ choices of the last grid leaves a total of $\sum X-d-3$ choices of first grid and start there, since its own perpendicular of degree four is omitted. Thus the coefficient of $C^*-A_1-B$ contributed by this physical $j$ is
$$
 u_j=\sum_{i\ne l}\big((t_i-r_i)m_4(W_l)-t_i m_4(S_l)\big)
           -\sum_{X\in V}m_4(X)(\sum X-d-3).                    \tag{2}
$$
There is no bit for common neighbours in (2), and the subtracted term uses the actual point lists, not independent orderings of two rows. No other terms (points or grids) contribute to this difference.

The old row load4 is three times $\sum_{d_K=4}(T(K)-64)$. Hence (1) gives the single extra row
$$
                 3\sum_j u_j+2\,\mathrm{load4}\le0 .          \tag{3}
$$

## 4. Exactly 128 private lines

Assume there are 129. Use verify.model(0,1,0) from the all-lines proof, i.e. no zero line, one excess private line, and **no split** on the exceptional grid. Here $p=0$ turns off the split: it permits both distributions $(2,1)$ and $(3,0)$ of private lines across directions, even formal fractional mixtures. It does not impose a third distribution. This original model has 92 coordinates and 1,383 columns (32 point, 27 grid, and 576, 240, 508 physical records of respective degrees two, three, four). Only row (3) is added.

The integer checker bounds.py verifies the three upper-bound multipliers for load3, load4, (3) are respectively $0,4270,940$, and the unused statistics have zero multiplier. On the 93-coordinate system with nonnegative counts $z$ it verifies
$$
        \min_j(y^\top A)_j=0,\qquad y^\top b=-72420.
$$
Thus $0\le y^\top Az\le y^\top b<0$. For a positive control on the unsplit system **before** (3), the earlier 37-column fractional vector, with denominator 116, has zero residual at every required equality and load numerators $-11808,0$. Its numerator for (3) is $14202$, strictly positive. The vector is not a graph.

This contradicts 129 private lines, leaving exactly 128. Since each grid contains at least two and a private line belongs to just one grid, all 64 grids have exactly two each. The earlier four-line obstruction gives one in each direction.

## 5. Replay

Use Python 3.10+ and C++17 with assertions enabled. The file in.txt is regenerated, not stored. The optional discover.py uses SciPy and rewrites multipliers.json; it is unnecessary for verification.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S charts.py > in.txt 2> generation.txt
cmp charts.out generation.txt
sha256sum -c INPUT-SHA256
g++ -O3 -std=c++17 fill.cpp -o fill
./fill < in.txt > actual.txt
cmp fill.out actual.txt
python3 -B -S bounds.py > checked.txt
cmp bounds.out checked.txt
~~~
