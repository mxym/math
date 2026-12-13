# A seven-grid obstruction at the 64-grid endpoint

Suppose an SRG$(99,14,1,2)$ has exactly 64 induced three-by-three rook grids. A line is a triangle, its degree counts grids containing it, and a line is high if its degree is at least three. Fix any grid $G$ and any high line $K$.

**Theorem.** At most two paths
$$
      G,\ i,\ E,\ j,\ P,\ K
$$
turn twice at distinct points: $i,j$ meet at $x$ in $E$ and $j,K$ at $y\ne x$ in $P$. As usual $i$ is a line of $G,E$, $j$ a line of $E,P$, and successive grids and successive lines are different. Call these paths C*. There is **no** common-neighbour restriction on the first turn in this assertion.

**Strengthening with the old charges.** Include all the old A/B terminal paths, restricting C* as follows. Write $i'$ for the other line of $G$ at $x$ and $j'$ for the other line of $P$ at $x$. Retain C* only if $i',j'$ are **not** joined in the clean graph at $x$ (two axes joined means they occur together in a grid). Call this version C+. There are at most two terminal paths in total. The same bound holds if the old meeting and first-step charges are included. This adds no restriction to C* when all shared lines in $G$ are parallel, because then $i'$ is private and its only clean neighbour is $i$, not $j'$.

Thus, in the count using C+, repeated pairs for a fixed $(G,K)$ are disjoint as path occurrences: there are either zero pairs or one pair. The result does not rule out a single pair or the 64-grid endpoint.

## 1. Inputs and reductions

Use the [two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8) (pairs.md §§1–4 and its cited results), the [three-family proof](https://github.com/mxym/math/commit/f27942034f20398e087f0dc9756cf17d8ec4a6be) §§1–4, and the [absence of marks](https://github.com/mxym/math/commit/a02d4f18dba49bab29027a51fec65f0bd58262db). In particular the clean graph at each point is triangle-free. A point outside a grid has exactly one neighbour in it, its projection. Two different grids containing a line meet only along it, with parts off that line anticomplete. A pair of intersecting lines determines at most one grid.

In the old count, family A has $i,j$ parallel, then $j,K$ parallel (A0) or meeting (A1); family B has $i,j$ meeting, then $j,K$ parallel. The old charges, including high lines meeting $G$ and high first-step lines $j$ in A, have no repetitions at this endpoint, since the old allowance was entirely for clean triangles.

Here are the exact interfaces with the three-family proof. Its C adds a condition $N(i)\cap N(j')=\{j\}$ in the clean graph. This implies C+ since $i'$ is a neighbour of $i$ other than $j$. That stronger hypothesis is used in §§2–4 only for a different-start, same-last-grid collision with B. Indeed for C* we still have $P\cap G=\{x\}$, the terminal misses $G$, and $y$ is the only point of $K$ seeing $i$, with contact $x$. A meeting charge or A first step cannot collide with it. The same-start arguments there use just the unique contact and absence of marks. Among different starts with a common last grid, A is impossible since its last grid misses $G$; two C* paths would have to use the same $x$ and the unique line there perpendicular to $K$ in $P$, marking the corner at $x$. A B path with that last grid must use start $i'$ and exit $j'$, since the latter is parallel to $K$ in $P$. This is exactly what C+ forbids.

Consequently in any triple to be excluded here:
* Either all three paths are C*, or two paths are C+ and one is old.
* For each pair its starting lines are distinct and its last grids are distinct. The pair gives a cycle of five different grids $G,E_a,P_a,P_b,E_b$ with five different seams $i_a,j_a,K,j_b,i_b$. Its hinges are grids in which the two seams meet. There are at least four hinges by the cited five-cycle exclusions. There is no alignment (adjacent hinges at the same point) or chord (an additional intersection of the neighbours of a hinge beyond its hinge point), by §4 of the three-family proof. The neighbours of a nonhinge are disjoint. These deductions no longer need the first-turn restriction once the same-last-grid case has been settled.
* A0 cannot occur, because with C it gives at most three hinges. Either A1 or B has just one hinge on its arm, so $G$ has to be a hinge in its pair with **each** C+. The two C+ starts must therefore be parallel, with the old start perpendicular to both.

## 2. Common registration of the seven grids

For any two C* arms, write $x_a=i_a\cap j_a$ and $y_a=j_a\cap K$ as above. We have $y_a\ne y_b$ by no alignment on $K$. If the starts meet, neither $x_a$ nor $x_b$ is their meeting point, by no alignment at $G$. The seven grids are all different: any two arms already give five different grids. More precisely $G\cap E_a=i_a$, $E_a\cap P_a=j_a$, $P_a\cap P_b=K$. For the nonconsecutive pairs:
* $G\cap P_a=\{x_a\}$ for C* or B and is empty for A1.
* $E_a\cap E_b=i_a\cap i_b$ (empty when parallel).
* $E_a\cap P_b$ for $a\ne b$ consists of the sole point $j_a\cap K$ for C* or A1, and is empty for B.

The second and third facts follow by applying the no-chord and nonhinge properties pairwise; thus they also forbid identifications between different arms that might otherwise shorten the registration. At an A1 arm write $y_a=j_a\cap K$; at a B arm take $y_a$ to be the point of $K$ matched in $P_a$ to $x_a=i_a\cap j_a$. The A1 value is distinct from the two others by no alignment. The B value is distinct because the two other $y$'s belong to the corresponding first grids and project to the two corresponding $x$'s in $G$, whereas the B value projects to its own $x_a$ outside both those starts. Thus in all cases these three values are the three different points of $K$. In particular neither a repeated contact nor using just two points of $K$ gives an omitted case.

Number the points of $G$ in row-major order $0,\ldots,8$ and those of $K$ by $9+a$ for arms $a=0,1,2$, so that $9+a=y_a$. The first two starts may always be chosen as the first two rows, since among three starts there are two parallel, and in the mixed-family case both C+ starts must be parallel. Interchanging grid directions also covers all-column starts. For C* the recorded index $s_a$ is the position of $x_a$ on its starting line.
* All parallel: the third start is row two (zero-based). By permuting arms/rows and columns, $s$ is $000,001$ or $012$.
* Mixed directions: the third start is column zero. The first two indices are 1 or 2, since their hinges cannot be aligned with $G$. If the third arm is C* or B, its first hinge must be in row two for the same reason. If A1, use instead the position on the third start matched in $E_2$ to $y_2$. It too is in row two: $y_2$ sees $y_0,y_1$ on $K$, already giving its unique projections to $E_0,E_1$ (it is outside both by the intersection list). Thus it cannot see an additional point on either of the first two starts. Swapping the two remaining columns gives $s=112$ or $122$. These choices do not presuppose that a triple with equal indices works.

Here is the registration used by check.py. In every $E_a$ put $i_a$ as first row, in $G$ order; in every $P_a$ put $K$ as first row in the common order.
* C*: put the column $x_a,y_a,z_a$ at index $s_a$ in $E_a$ and the column $y_a,x_a,z_a$ at index $a$ in $P_a$, where $z_a$ is the third point of $j_a$. All other positions are new.
* A1: put $j_2$ in the second row of $E_2$ with $y_2$ at index two. Its two other points fill column two below $y_2$ in $P_2$, in order (this just names the last two rows of $P_2$).
* B: put $j_2$ in column two of $E_2$ starting at $x_2$ and the same line in the second row of $P_2$ ending at $x_2$. Order the two remaining rows of $E_2$ by the positions of their $j_2$ points under $y_0,y_1$ in $P_2$.

This uses nine new points per arm beyond $G,K$, so 39 in total. The intersection list shows these names are distinct. For the diagnostic two-arm cases start with the same $G,K$ but use only two C* arms, with the last starting line column zero in the mixed case. This gives 30 points, with the third point of $K$ still present.

## 3. Exact checks

Use the internal graph induced by the registered points. Start with all grid edges. For an internal point $x$ keep a bit mask of grids not containing $x$ for which it lacks its one required neighbour. Reject any duplicate contact to such a grid. An extra edge $xy$ must account for all grids containing $y$ in the mask of $x$, and conversely; this also prevents adding any edge inside a grid. Choose one unsatisfied point-grid pair and try every possible contact, branching on fewest choices among the first missing grid for each point. In addition require
$$
      c(x,y)=\mathbf1_{x\sim y}+|N(x)\cap N(y)|\le2
$$
for all distinct points throughout. This is necessary since $\lambda=1,\mu=2$. On adding $xy$ the increasing values are precisely for $xy$, pairs of $x$ with old neighbours of $y$, and pairs of $y$ with old neighbours of $x$. At termination all masks are empty, so no further internal edge is possible.

For each internal graph the demands for exterior neighbours are $14-|N(x)|$ for a singleton and $2-c(x,y)$ for a pair. An exterior point's trace $T$ is its set of internal neighbours. It meets each grid exactly once, enumerated by choosing a point in the first unmet grid and deleting all grids containing that point, never overlapping a deleted grid. All traces have length at least two in the two searches that need them. A trace of length two is allowed **two copies**, not one, and longer traces at most one, since the number of common neighbours of two distinct vertices is at most two. Delete traces spending zero-demand entries or having $|T\cap(N(x)\cup\{x\})|>2$ for any internal point $x$: the latter sum is the number of internal common neighbours of $x$ and the exterior point plus their adjacency indicator.

We need a subcollection of the remaining copies meeting every singleton and pair demand exactly. If the number of supporting copies is smaller than a demand, reject. Otherwise choose a positive demand of least slack $s$ (number of available copies minus demand), and branch by the first selected available copy for it. Only the first $s+1$ positions can be first, since otherwise the remaining supply is too small. Remove the earlier copies and the selected one, debit its entries by one and disable all copies hitting any now exhausted entry. Recurse until failure or all entries are filled. There is no node or time cutoff. No consistency test on pairs of exterior points is needed beyond the initial multiplicity bound.

## 4. Receipts

The CCC entry point requires no A1 or B registrations. At two arms the parallel positions $00$ already fail at initialization, $01$ give 24 internal graphs (78 nodes), and mixed $11$ gives one (11 nodes), agreeing in count with the earlier five-grid diagnostics. These are positive controls for internal adjacency only, not graph realizations. The three-arm receipts are:

| Entry | Starts | $s$ | Internal nodes | Internal graphs | Short of a demand immediately | Exact-fill nodes | Solutions |
|---|---|---:|---:|---:|---:|---:|---:|
| CCC | parallel | 000, 001 | 0 each | 0 | | | 0 |
| CCC | parallel | 012 | 1679 | 352 | 320 | 634 | 0 |
| CCC | mixed | 112, 122 | 0, 1 | 0 | | | 0 |
| CC-old (A1) | mixed | 112, 122 | 0, 1 | 0 | | | 0 |
| CC-old (B) | mixed | 112, 122 | 0, 100 | 0, 20 | 0 | 225 | 0 |

The parallel 012 case uses 7,851 trace sets (minimum length three); 32 graphs reach exact fill. The B case uses 11,411 sets (minimum length two), with all 20 graphs reaching exact fill. No terminal for CCC depends on the CC-old exclusion. The log gives the SHA256 of each nonempty ordered list of adjacency-mask tuples and the nontrivial per-graph receipts, with zero-based internal graph indices.

## 5. Consequences and replay

For each relevant ordered pair of grids $E,P$ on line $j$, each $x\in j$ and the perpendiculars $i,j'$ there, the C+ count of possible starting grids on $i$ is
$$
                         d_i-|N(i)\cap N(j')|.
$$
Indeed the excluded neighbour $j$ accounts for $E$ itself; each other common neighbour forbids exactly the grid on it and $i$, and every other choice supplies one start. Now choose a high perpendicular $K$ in $P$ meeting $j$ away from $x$. This relaxation does not require treating different starts or different corners as identical. In particular if all shared lines in $G$ are parallel, C* never collides with an old charge (a different-start collision with an old terminal would have at most three hinges). Each C* path from such a $G$ can therefore be charged **one half** in addition to all its old charges. For general $G$ a single C+ can still collide with one old terminal; the same extra half cannot be used unconditionally.

Use Python 3.10+ with assertions.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py CCC > first.out
cmp CCC.out first.out
python3 -B -S check.py CC-old > second.out
cmp CC-old.out second.out
~~~
