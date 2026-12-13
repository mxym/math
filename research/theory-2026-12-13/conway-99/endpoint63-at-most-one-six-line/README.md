# At most one six-grid line if the Conway graph has 63 grids

Let $\Gamma$ be the number of induced $3\times3$ rook grids in a strongly regular graph with parameters $(99,14,1,2)$. A line is a triangle; its degree is the number of grids containing it. Write $n_6$ for the number of lines of degree six.

**Theorem.** If $\Gamma=63$, then $n_6\le1$. If $n_6=1$, at least 132 lines are private (degree one).

This is a restriction at the [63-grid upper bound](https://github.com/mxym/math/commit/cbcff0f789a8d22728c9cb3348279f1950c63814), not a proof that the bound is attained or that the graph exists.

## 1. Which inputs are independent of the grid count?

Use the [two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8) (pairs.md §§1–6, including the cited geometric inputs). Its two-family inequality is valid with the actual $\Gamma$, and its point, grid, line, matrix and service descriptions do not require $\Gamma=64$. At each point the clean graph on the seven incident lines joins lines occurring together in a grid. Its axis degrees are the physical line degrees. As in that proof:

* The degrees are in $\{0,1,2,3,4,6\}$; in particular the degree-five exclusion is **not** inferred from our 64-grid analysis. At a point of a degree-six line the clean graph is a six-edge star plus at most one extra edge. No two degree-six lines can intersect, since the other six axes there have degree at most two.
* A marked corner is an edge of the clean graph belonging to a triangle of that clean graph. Every grid has at least two private lines. We also use the [two-private no-mark obstruction](https://github.com/mxym/math/commit/d0a358415672bccab52b1cc1d4a2c55c4c3b4665). The four-line obstruction forces one private line per direction **only for grids with exactly two private lines**.
* Use the local exclusions of [exact A](https://github.com/mxym/math/commit/82d1201c486d95b6236bc93b62f2fc474d8be54f), [exact C](https://github.com/mxym/math/commit/51594ab710313fe2087a0e9ad64685ff7c3ca684) and [exact D](https://github.com/mxym/math/commit/c51cfc413047b689e8995078aeb3a781ee467591) only, not exclusions of larger graphs containing those shapes. In particular we do **not** use the degree-six exclusion at 64 grids in the exact-C paper.

No assumption is made that clean graphs are triangle-free, that all lines occur in a grid, that there are 128 private lines, that lines of degree four are disjoint, or that a prescribed number of points of exact type B must occur.

## 2. The pair correction

Let $q$ be the total number of degree-six axes over the 99 points, and $j_R$ the number of degree-six lines in a grid $R$. Define
$$
 q=3 n_6,\qquad p=\sum_R \binom{j_R}{2}.
$$
Each line has three points. Any pair counted in $p$ consists of parallel lines, by the point restriction above. Two parallel lines determine at most one grid: within a grid the cross edges form a matching, so the induced graph fixes them, and each such edge fixes the entire perpendicular triangle by $\lambda=1$. Those three perpendiculars already give all nine points. Consequently $p\le\binom{n_6}{2}$. We use $p\le1$ **only after** the first test below proves $n_6\le2$.

If there is one degree-six line, consider its six grids. At each of its points the perpendicular in such a grid is a leaf of the clean star. Either it has degree one, or it has degree two and the corner is marked because of the extra edge between two leaves. Hence a grid containing the line either has all three perpendiculars private or is marked and therefore has at least three private lines. The six grids contribute at least six extra private lines over the baseline two in each of 63 grids. Each private line is counted exactly once, so there are at least $126+6=132$.

## 3. Two integer multiplications

The included pairs.py and target.py are unchanged. The checker uses the latter for its shape tags, **not** its endpoint-specific model call. In pairs.py set the two-family parameter to 63 and impose grid-count equality. Remove just the columns counted by the zero-bound row KF and those with tags A, C, D or M (a marked grid with exactly two private lines). This gives 1,090 rows and 24,594 columns. No point or grid column is removed for the presence of degree six.

Let $z\ge0$ count the records, let $c$ count degree-six axes on point columns and $r$ count degree-six pairs on grid columns. These satisfy $c^\top z=q$, $r^\top z=p$. Write $A,b$ for the old coefficient matrix and right side. In each test the checker verifies the signs of the integer row multipliers $y$ (nonnegative for upper bounds, unrestricted for equalities), a nonnegative pair multiplier $w$, and
$$
             A^\top y+w r-10^8 c\ \ge 0
$$
column by column. Thus $10^8 q\le b^\top y+w p$.

| Test | Assumption on $p$ | $w$ | Minimum column slack | Upper bound on $10^8q$ | Contradicted threshold |
|---|---|---:|---:|---:|---:|
| $n_6\ge3$ | none | 0 | 37 | 620245458 | 900000000 |
| $n_6=2$ | $p\le1$ | 46961738 | 44 | 517826861 | 600000000 |

These tests leave only $n_6=0,1$. A nonnegative rational control on 96 columns, denominator 1326, satisfies all old rows with $q=3,p=0$. Its other statistics are four marked grids, six extra private lines, two seven-edge stars-with-extra-edge at points of the degree-six line, no degree-zero line and six marked corners. This is a feasible point of a relaxation, not a graph.

## 4. Replay

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S six.py > audit.out
cmp six.out audit.out
~~~

Python 3.10+ with assertions suffices. The optional discover.py uses SciPy and rewrites arithmetic.json. The checked integers and rational control do not rely on a numerical solver status.
