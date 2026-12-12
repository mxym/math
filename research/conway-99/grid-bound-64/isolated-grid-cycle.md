# A parallel-block rectangle is also isolated in the grid graph

In a hypothetical SRG$(99,14,1,2)$ let the **grid graph** have the induced three-by-three rook grids as vertices, adjacent when they share a line (triangle). Each rectangle of parallel blocks in [the line-block theorem](isolated-rectangle.md) gives an **entire connected component isomorphic to the four-cycle** in the grid graph. We do not rule out a rectangle or exclude other grids intersecting it at isolated points.

Use the notation and 1,959 records of that theorem, with complete 24-site chart on lines $A,B,C,D,U,V,W,X$ and multiset of 75 exterior traces. The original lines $A,B,C,D$ have degree exactly two and $U,V,W,X$ are private. We show that all twelve transversals are private, too.

## 1. All choices for a shared transverse

By renaming the rectangle, we need consider only the three transversals of $ABU$. Fix any of them, $L=(A_i,B_i,U_i)$. The [checker](tr8.cpp) tries all three $i$, after the simultaneous conjugation quotient in the original generator. A second grid through $L$ shares no other point with $ABU$. Its other six points lie in three adjacent pairs by their projection to $L$. At each projection centre they form one of the remaining edges of its matching neighbourhood.

* At $A_i$ the pair can be $C_i,W_i$, and at $B_i$ it can be $D_i,X_i$. These are the only possibilities using another chart site at the respective centres: all chart neighbours outside $ABU$ at that centre have now been taken into account, and the two are already paired.
* At $U_i$ the only other chart neighbour is its mate on $V$. This forces the remaining member of the pair to be their cap. Conversely if the cap occurs, its $V$ mate is forced.
* In every other case at a centre both points are exterior, with non-cap traces meeting precisely in that centre. They cannot share another chart neighbour as their edge is in a unique triangle. Choose the two traces in increasing order, without duplicate choices of identical masks.

The six selected sites cannot include two copies of any one exterior trace: their common contacts would include a site in the 24-site chart off $L$, which either projects uniquely to the new grid or is an old member of the grid with already prescribed adjacencies. More explicitly, two copies must have the same projection centre and their shared second chart neighbour was just excluded. Fix the first pair's orientation and try both orientations of each other pair. Between different pairs only corresponding positions are adjacent. Check every prescribed adjacency or nonadjacency involving an old selected site, and require every other old site off the grid to see the new grid exactly once. In the code, a singleton represents a selected chart site and a larger mask is the trace of a selected exterior site.

## 2. Filling the remaining traces

Add only the newly selected exterior sites to the chart. For each unselected trace count its contacts with the old part of the new grid, including $L$. Two or more contacts give no options, one contact leaves the trace unchanged, and zero contacts require adding exactly one new site, tried in all ways. As in the line-block theorem, old traces of size at least three have individual multiplicity demands when unselected; for two-site traces the old pair deficit enforces the remaining multiplicity. An unchanged two-site trace can have its original number of copies in the catalogue, but an extended copy with the same new site cannot recur since that would give three common neighbours.

Apply the exact-cover search and outside-star test of [Sections 4–5](isolated-rectangle.md#4-exact-cover-and-outside-star-tests) on the variable chart, here with at most 75 remaining outside sites. All stars fail. The four original grids thus each have only their two original lines in more than one grid. Opposite grids are disjoint, so these four grids form the claimed component.

| New sites | Oriented charts after projection | Initial support | Covers | Cover nodes |
|---:|---:|---:|---:|---:|
| 0–3 | 0 | 0 | 0 | 0 |
| 4 | 272 | 272 | 7,180 | 177,273 |
| 5 | 377 | 377 | 5,988 | 225,918 |
| 6 | 162,120 | 55,085 | 1,972,844 | 44,295,566 |
| Total | 162,769 | 55,734 | 1,986,012 | 44,698,757 |

Of these covers 1,337,544 fail at the pivot and 648,468 fail to admit a simultaneous star. The first line of the [receipt](tr8-run.txt) follows the same format as the line-block theorem, with 41,913,837 initial pair selections before checking orientations. The subsequent lines give rows of the table above.

Reproduce in the same directory as that theorem:

```sh
set -eu
sha256sum -c RECT8PLUS-SHA256SUMS
sha256sum -c TR8-SHA256SUMS
python3 -B rect8gen.py > rect8clean.dat
g++ -std=c++17 -O3 -march=native tr8.cpp -o tr8
./tr8 < rect8clean.dat > tr8.out 2> tr8.log
diff -u tr8-run.txt tr8.out
```
