# At most 30 exact B vertices at the 64-grid endpoint

Suppose an SRG$(99,14,1,2)$ has exactly $\Gamma=64$ induced three-by-three rook grids. A line is a triangle. At a vertex take the seven incident lines as axes, with a clean edge when two are in a common grid. Let $b$ count vertices whose **entire** clean graph, up to relabeling, is
$$\{02,03,04,12,13,14,05,56\}.$$
Then **$8\le b\le30$**. Neither the number of grids nor existence is decided here. Read the included [first argument](README.md) for the previously pinned inputs, exact-type definitions, the bound $8\le b\le31$ and the line price $e\ge10b-Q$. The new step excludes $b=31$, without any assumption that all B vertices are adjacent.

## 1. Three inputs at 31

Use the same 24,592 columns, signs and 1,090 rows as in the first argument. We append three rows:

1. $b=31$ as an equality for a contradiction.
2. $-Z\le-16$ where $Z$ counts degree-4 lines. A B vertex is on one such line. Each such line $L$ contains at most two B vertices: in any grid on $L$, its perpendicular at a B vertex is a degree-2 line, since every clean neighbour of its degree-4 axis has degree two. The three perpendiculars are distinct. If all three points were B, three shared perpendiculars would coexist with the shared $L$. This is forbidden by the [four-line theorem](https://github.com/mxym/math/blob/90c12b533fd07b10e99a6eed1fcd008b43d963d9/research/conway-99/grid-bound-66/conway99-grid69-extra.tar.gz) (full-column, double-column, single-column, chart4-0), also encoded in pairs.py by rejecting zero private lines in one direction whenever fewer than three in the other. Thus $Z\ge\lceil31/2\rceil=16$. Each physical line is counted once in the line variables of degree 4, not once per endpoint or grid.
3. $-Q\le-212$. Indeed the first argument's integer smoothing for the B-neighbour counts gives $e\le98$: the inside and outside groups have sizes 31,68 and sums $2e,434-2e$, and their combined sum of squares is $2294-2e$. The checker tests all integers $0\le e\le217$. Since $e\ge310-Q$, the new bound follows.

## 2. Counting marks by their actual supporting points

A grid line is private if it lies in no other grid. A **mark** is a pair $(G,x)$ consisting of a grid and one of its points whose two lines in the grid have a common neighbour in the clean graph at that point. This is an indicator, not the number of possible witnesses. A point with at least one such mark is called a marked point, and a grid carrying at least one mark a marked grid.

Write $a=\sum_G(\#\text{private lines of }G-2)$ and $M=\#\{(G,x)\text{ marked}\}$. The four-line theorem gives at least two private lines in each grid. The [two-private-line result](https://github.com/mxym/math/tree/d0a358415672bccab52b1cc1d4a2c55c4c3b4665/research/conway-99) gives no marks on such a grid. The earlier grid model allows at most two marks per grid; this is also checked on all retained grid columns. Thus there are at most $a$ **marked grids**.

At a marked point the two axes of a mark and one common neighbour form a triangle in the clean graph. Each of its three clean edges gives a **different grid** with a mark at that same point. Indeed the two incident grid lines determine the grid by second common neighbours, and a grid through a point has precisely two incident grid lines there. Two different clean triangles at one point have at most one edge in common, hence would give at least five distinct marked grids. When $a\le4$ this is impossible. As every mark at the point must come from such a triangle, each marked point therefore contributes exactly three marks on its three grids.

Two distinct marked points cannot have the same triple of grids. If nonadjacent they are together in at most one grid: in such a grid their two common neighbours are fixed by $\mu=2$, and the lines from one point to these neighbours determine that grid. If adjacent, every grid containing the pair must contain the unique line through the pair by $\lambda=1$. Among the three grids of the clean triangle at the first point, any given line through that point occurs in at most two: a vertex of the triangle lies on two of its three edges, and every other axis on none.

It follows that:
* At $a=2$, at most two grids could be marked, so there are no marks.
* At $a=3$, any marked point needs all three of the available grids; no second marked point can have this triple. Thus $M=0$ or $3$.
* At $a=4$, there are at most eight marks, in packets of three per marked point. Thus $M=0,3$ or $6$. In the last case the two triples are distinct subsets of the same four grids, so use all four, intersecting in exactly two.

In all three cases **$M\le2a-2$**. This deduction is about shared point identities across grids, not just independent counts on single grids.

## 3. Exact arithmetic

The functionals $a,M$ are read from the two private counts and the list of marked positions of each retained grid column. The same grid counts as in the earlier model are used. The [three certificates](cap30-certificate.json) are independent: on the augmented system $Ax\le r$ with its specified equality rows, for each indicated objective $c$ we verify $y^\top A-Dc\ge0$ entrywise, with nonnegative multipliers on all inequality rows. The three last multipliers correspond in order to $b=31,-Z\le-16,-Q\le-212$. The denominator $D=100,000,000$ is positive. The [integer receipt](receipt30.txt) gives:

| Objective | Minimum column | $y^\top r$ | Floor | Last three multipliers |
|:--|--:|--:|--:|:--|
| $-a$ | 977 | −138,781,298 | −2 | −111764271, 264858610, 0 |
| $a$ | 962 | 444,344,619 | 4 | −18573466, 37782699, 15803341 |
| $2a-M$ | 926 | 172,703,780 | 1 | −125198318, 237702119, 0 |

Hence $2\le a\le4$ and $2a-M\le1$, contradicting §2. Floors are applied to integer-valued counts in an actual graph; in particular the first floor is toward negative infinity. Thus $b=31$ is impossible.

## 4. Verification

This archive retains README.md and the original B31-SHA256SUMS unchanged. Python 3.10+ with assertions, no optimizer or external libraries needed:

~~~sh
set -eu
sha256sum -c --status B30-SHA256SUMS
sha256sum -c --status B31-SHA256SUMS
python3 -B -S cap30.py > fresh.txt
cmp receipt30.txt fresh.txt
~~~

The optional search scripts find.py and find30.py require SciPy and overwrite their respective certificate files; they are not used in verification.

Author: Zhang, Yongxian.

[Original archive](conway99-B30.tar.gz), SHA-256 `cdaa3bcd8fb69b22fad484bd7b1b3e3d696587640c6497bbd61e1bf56b8554d3`. Extract it to follow the relative links above. [Separate replay](root-replay.log) matched all three integer certificates.
