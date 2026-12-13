# Marked grids at the 64-grid endpoint

Assume a strongly regular graph with parameters $(99,14,1,2)$ has exactly 64 induced three-by-three rook grids. No symmetry is assumed. We show:

* There are **zero, three or four** grids with a marked corner. In the nonempty cases they form either a triangle or two triangles sharing an edge in the grid graph (adjacency means sharing a line).
* In any of the unaligned chord-free four- or five-hinge five-grid cycles of the [conflict theorem](https://github.com/mxym/math/commit/f27942034f20398e087f0dc9756cf17d8ec4a6be), there are at most two marked grids. If there are two, they are consecutive. Thus at least three consecutive grids are unmarked.

These are conditional structural conclusions. They do not assume that the entire five-grid cycle is unmarked, and they do not settle the 64-grid case or existence.

## 1. A single integer certificate

Use the [two-family model](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8), archive conway99-grid64-direct.tar.gz (SHA256 ca117749469a484fa61164bf920fcdfedadb0f04f37aa33c6e0feff383ee4d18), pairs.md §§1–6. A line is a triangle. At each point the clean graph joins the incident lines lying together in a grid. A grid corner is marked if its two lines have a common clean neighbour there. A mark counts a grid-point occurrence once, irrespective of the number of witnesses. By pairs.md §1, citing the diagonal obstruction and private-line bound, a grid has at most two marks and any two marks are on one line, hence adjacent. In particular this adjacency conclusion is **not** just a consequence of belonging to a common grid.

Keep the two-family inequality, not a three-family inequality. Fix grid-count equality at 64. As in the [ten-conflict package](https://github.com/mxym/math/commit/f27942034f20398e087f0dc9756cf17d8ec4a6be), eliminate columns known to be zero from the old forbidden row, [the two-private no-mark result](https://github.com/mxym/math/commit/d0a358415672bccab52b1cc1d4a2c55c4c3b4665), [exact D](https://github.com/mxym/math/commit/c51cfc413047b689e8995078aeb3a781ee467591), [exact C and no degree six](https://github.com/mxym/math/commit/51594ab710313fe2087a0e9ad64685ff7c3ca684), and [exact A](https://github.com/mxym/math/commit/82d1201c486d95b6236bc93b62f2fc474d8be54f). The two pinned input files are unchanged. No exact B count, lower bound on conflicts or exterior search of five-grid charts is used.

Write $g$ for the number of grids with at least one mark and $m$ for the total number of marked corners. The objective $qX=5g-m$ takes value 5 minus the number of marks on each marked grid column and zero elsewhere. For the 1,090 rows and 24,592 retained columns of the old model, the supplied integer vector $u$ is nonnegative on upper-bound rows and unrestricted on equality rows. The exact verifier checks
$$
 \min_j (u^\top A-10^8q)_j=972,\qquad
 u^\top b=1,731,604,365<18\cdot10^8.
$$
Thus $10^8 qX\le u^\top AX\le u^\top b$ for the nonnegative actual counts $X$. By integrality,
$$
                5g-m\le17,\qquad m\le2g,\qquad g\le5.          \tag{1}
$$

## 2. At most two marked points

A point with any mark has a triangle of axes in its clean graph. Each of its three edges gives a different marked grid through that point: the two lines at one corner determine their grid, and a grid has exactly two lines through a given point. Conversely every mark comes from such a triangle.

If three distinct points were marked, choose one such triple of grids at each. The nine grid-point occurrences are on at most five grids, with at most two occurrences per grid. At least four grids must therefore occur twice. If any two of the points never share a grid in their chosen triples, every repeated grid must use one of the three occurrences of the remaining point. This would give at most three repetitions, even allowing both other pairs to overlap. Thus each pair of points shares a grid **marked at both points**, even if its two triples intersect in only one grid.

By collinearity of any two marks on a grid, the three points are pairwise adjacent and so form one physical line $L$, using $\lambda=1$. Any grid containing two points of $L$ contains $L$: the grid already contains the unique third vertex of the triangle on that edge. At each of the three points, its chosen clean triangle must therefore use $L$ as one of its axes. Exactly two of its three grid occurrences contain $L$. These six occurrences on $L$ require at least three grids, since a grid has at most two marks. The three remaining occurrences give three **different** grids not containing $L$: if one grid served two of them it would contain two points of $L$ and hence $L$. This requires at least six grids, contrary to (1).

## 3. The possible marked subgraphs

At a point, two different clean triangles give at least five different marked grids, as their edge sets have at most one common edge. If a point has five marked grids, these exhaust the available grids, so another marked point would have three chosen grids all containing both points. Since each of these grids is marked at both, the points are adjacent. All three grids would contain their common line; at the second point a triangle of axes uses any fixed axis at most twice, a contradiction.

If $g=5$, then (1) requires $m\ge8$. There are at most two marked points. A point with five marks would be the only marked point, and otherwise each marked point has at most three marks. Neither possibility supplies eight. This proves $g\le4$. Now each marked point has exactly one clean triangle and precisely three marked grids. With two marked points the triples overlap in at least two grids and cannot overlap in all three, by the same common-line argument. Hence either $g=0$, or $g=3$ with one marked point, or $g=4$ with two marked points and a two-grid overlap.

For $g=3$ the three grids are pairwise adjacent since any pair of the three clean edges shares an axis. For $g=4$ denote the common grids by $A,B$, the marked points by $p,q$ and their line by $L$. The other grids $C,D$ are marked only at $p,q$ respectively, and do not contain $L$. The triples are $A,B,C$ and $A,B,D$, and $A\cap B=L$. Write $AC$ for the unique shared line of $A,C$ and similarly for other adjacent grids. In $A$, the lines $AC,AD$ are distinct perpendiculars to $L$ through $p,q$, hence parallel to each other in **the same grid $A$**. Likewise $BC,BD$ are parallel in $B$. In $C$ the two lines $AC,BC$ are perpendicular at $p$, and in $D$ the lines $AD,BD$ are perpendicular at $q$.

In fact $C,D$ cannot share a line. If they did, $p$ could not lie on it, for then $D$ would contain $p,q$ and so $L$. Nor could $q$ lie on it. The point $p$ would see a point on that shared line within $C$ and would also see $q$ in $D$, violating unique outside projection to $D$. Thus the four marked grids induce exactly the two triangles with common edge $AB$.

## 4. Consequences for the five-grid cycles

Use the original projection and short-cycle facts of the same archive, especially hinge-rich.md §1 and isolated-grid-cycle.md. A hinge is a grid in which the two shared cycle lines meet. In the cycles at issue at least four positions are hinges, consecutive hinge points are different and no chord occurs. Nonconsecutive grids in the cycle cannot share a line: the neighbours of a nonhinge are disjoint, and a line shared across a hinge would be a chord. The cycle is therefore induced in the grid graph. In particular it cannot contain all three grids of either marked triangle, which already proves the bound of two for $g=3$.

### 4.1. Three marked grids cannot occur on the cycle

If a cycle includes three marked grids when $g=4$, the selections $A,B,C$ and $A,B,D$ are triangles, hence impossible. The only remaining selections are $C,A,D$ and $C,B,D$ and the three must occur consecutively, since the two edges to the middle grid are present. By symmetry write the putative cycle as
$$
                        C,A,D,F,E.
$$
As proved in §3, $AC,AD$ are parallel, so $A$ is a nonhinge. Thus $C,D,F,E$ are hinges. The other centre $B$ does not occur in this cycle. In $C$, both $CE$ and $CB$ are perpendicular to $CA$, so $CE$ either equals $CB$ or is parallel to it. Likewise $DF$ equals or is parallel to $DB$ in $D$.

* If both are distinct from the respective lines, replace $A$ by $B$. In $C,B,D,F,E$ the first three positions are nonhinges, and only $F,E$ remain hinges. Its five cycle lines are distinct: the two new lines $BC,BD$ are disjoint, and each differs from all the retained lines. For example $BC$ cannot equal $DF$ since $C,D$ have no common line, or $FE$ since that would put $CE=CB$; the remaining case is symmetric. This contradicts the published exclusion of two consecutive hinges (hinge-five.md).
* If $CE=CB$ but $DF\ne DB$, the four grids $E,F,D,B$ have cycle lines $EF,FD,DB,BE$, the last being $BC$. They are distinct by the old cycle, by $DF\ne DB$ and because $DB$ is disjoint from $BC$ whereas $EF$ meets $BC$ in $E$. Their only hinges are the adjacent $E,F$, contrary to the four-cycle opposite-position criterion. The case of just $DF=DB$ is symmetric.
* If both are equal, $E,F$ are distinct grids meeting $B$ in the two parallel lines $BC,BD$. They must be disjoint, contrary to their common cycle line.

Thus at most two marked grids occur.

For clarity, $C,D,F,E$ are distinct original cycle grids and $B$ is not one of the five originals. Hence the replacement grids in both of the first two cases are distinct. The explicit turns, in cyclic order, are:

| Case | Grid | Incoming | Outgoing | Turn |
|---|---|---|---|---|
| Both parallel | $C$ | $EC$ | $CB$ | parallel by assumption |
| | $B$ | $CB$ | $BD$ | parallel in $B$ |
| | $D$ | $BD$ | $DF$ | parallel by assumption |
| | $F$ | $DF$ | $FE$ | original hinge |
| | $E$ | $FE$ | $EC$ | original hinge |
| Only $EC=CB$ | $E$ | $BE=EC$ | $EF$ | original hinge |
| | $F$ | $EF$ | $FD$ | original hinge |
| | $D$ | $FD$ | $DB$ | parallel by assumption |
| | $B$ | $DB$ | $BE=BC$ | parallel in $B$ |

### 4.2. Two marked grids on the cycle must be consecutive

Any two marked grids sharing a line must be consecutive by chord-freeness. It only remains to check the two outer grids $C,D$ for the case $g=4$. Suppose both occur. They are not adjacent, so in the direction with just one intervening grid they occur as $C,U,D$. By §4.1 the grid $U$ is neither $A$ nor $B$. Consider $C,A,D,U$.

The seams $CA,AD$ are parallel in $A$. Also $CU,UD$ are distinct by the original cycle; no cross equality such as $CU=AD$ is possible since $C,D$ share no line. If $CU=CA$, then $A,U$ share $CA$. Every point of $UD$ is off $A$: a point in $UD\cap A$ would belong to both $AD$ and $CA$. But a point of $UD$ must then see a point of $AD$ within $D$, contradicting anticompleteness of the off-line parts of $A,U$. The case $UD=AD$ is symmetric. Thus the four seams of $C,A,D,U$ are distinct.

Since $A$ is a nonhinge, so is $U$. If $C,D$ are nonhinges too, this is a parallel-block rectangle, an isolated four-cycle in the grid graph by isolated-grid-cycle.md. This is impossible, since $A$ is adjacent to $B$ outside these four grids. Otherwise $C,D$ are both hinges. By the four-cycle fact, $A,U$ share a line through their two hinge points. The two adjacent grids at each hinge together with that hinge grid form a clean triangle there, so $U$ has a mark. This contradicts §4.1 again. This proves the consecutive-pair conclusion, hence the three consecutive unmarked grids.

## 5. Reproduction

Use Python 3.10+ with assertions enabled. The integer check uses only the standard library.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S marks.py > verify.out
cmp marks.out verify.out
~~~

The optional findmarks.py uses NumPy and SciPy and rewrites marks.json. Its numerical output is not used for rounding.


Author: Zhang, Yongxian.

[Original archive](conway99-marks-v1.tar.gz), SHA-256 `b7c0fcaaf2714ef89551b74020dadb001307e63bc0650f1852701ebbcdcf6b38`. [Separate full replay](root-replay.log) regenerated the columns and matched the exact multiplier check.
