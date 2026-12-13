# A forced local graph when six lines are unused

Assume an SRG$(99,14,1,2)$ contains exactly 63 induced three-by-three rook grids and precisely six triangle lines belong to no grid. Let $n_d$ count triangle lines belonging to $d$ grids. Then
$$
            6\le n_4\le9 .
$$
Moreover, at **three or more different points** the graph on the seven incident lines, joining those contained together in a grid, is exactly a $K_{3,3}$ with one edge deleted, together with an isolated vertex. Call this local type **F**. These are necessary conditions, not an exclusion of the case or a graph realization.

## 1. The five types with a 3–3 edge

By the [six-unused-line count](https://github.com/mxym/math/commit/8dc9df24792f470fd6defdbe47abf2def954e0c7), $n_1=126$ and $5\le n_4\le9$. The local graphs are triangle-free. The degree of an axis (an incident line) in this graph is the degree of the physical line. Write $A$ for the total number of edges with both degrees three in the local graphs, $H$ for the number of points with at least one such edge, and $F$ for the number with type F. These statistics do not count any one point twice in $H$ or $F$.

Fix such an edge $uv$. The two other neighbours of $u$ and the two of $v$ are all distinct. The seventh vertex cannot see $u,v$, already saturated. If it sees any of the four neighbours, then the double star with that one additional edge contains the forbidden spanning tree $01,02,03,14,16,25$, using $u,v$ as 0 and 1 in the appropriate order. This is the T exclusion in [pairs.md §1](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8). Thus the seventh axis is isolated.

Only cross edges in a two-by-two array between the two sets of neighbours remain possible. All four would give the [excluded exact type C](https://github.com/mxym/math/commit/51594ab710313fe2087a0e9ad64685ff7c3ca684). With three we get exactly type F: four degree-three axes form a four-cycle and yield four 3–3 edges. With zero, one or two disjoint cross edges, $uv$ is the only 3–3 edge. With two cross edges sharing an endpoint, only that endpoint is additionally of degree three and there are two 3–3 edges. This gives the five types and the inequality
$$
                    A\le 4F+2(H-F)=2F+2H.                   \tag{1}
$$
In the original zero-based count columns the five types are 48, 51, 56, 57, 63, with respectively 1, 1, 2, 4, 1 such edges. Column 57 is type F; no assumption about an unknown completion of the graph is used to make that identification. In particular each occurrence lies on exactly one unused line.

## 2. Three bounds at five and an unrestricted bound

Use exactly the 2,471 columns, 4,584 equality rows and six upper bounds of the six-unused-line count with $e=n_1-126=0$, and no new geometry. In the first three rows below fix $n_4=5$ as an extra equality; the final row does **not** fix $n_4$. Write $Mw=r$ on equalities and $Mw\le r$ on upper bounds with nonnegative counts $w$. For objective $f^\top w$ as signed in the table, the checker verifies that $\min_j (M^\top y-10^9 f)_j$ and $y^\top r$ are as shown. The upper-bound multipliers on load3 and proj3 vanish; all inactive multipliers are zero.

| Objective | load4 | proj4 | single3 | single4 | Fixed $n_4$ multiplier | Minimum | Right side |
|---|---:|---:|---:|---:|---:|---:|---:|
| $F$ | 0 | 0 | 0 | 111111111 | 2333334333 | 993 | 14667175734 |
| $H$ | 0 | 0 | 0 | 222222222 | 9666667667 | 988 | 15333842404 |
| $-A$ | 222222222 | 0 | 0 | 0 | 14666667667 | 988 | −58666157596 |
| $-F$ | 0 | 26455037 | 8818346 | 35273383 | not fixed | 942 | −2618535699 |

Thus $10^9 f^\top w\le y^\top Mw\le y^\top r$. At $n_4=5$ this gives $F<15$, $H<16$, $A>58$. Since the counts are integers, (1) yields $59\le A\le2\cdot14+2\cdot15=58$, impossible. The last row gives $F>2$ independently of the preceding contradiction.

## 3. Replay

The [previous model](https://github.com/mxym/math/commit/8dc9df24792f470fd6defdbe47abf2def954e0c7) and its four relaxed integer controls are included unchanged. The controls at $n_4=6,7,8,9$ have $(F,H,A)$ equal to $(15,15,60)$, $(12,15,54)$, $(9,16,49)$ and $(10,15,46)$, respectively. They do not certify attainability.

Use Python 3.10+ without optimization. The optional discovery script uses SciPy and rewrites coefficients.json, and is not used for the proof check.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > audit.out
cmp check.out audit.out
~~~
