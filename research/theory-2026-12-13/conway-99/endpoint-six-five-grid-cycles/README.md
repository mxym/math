# The zero line and high corners force at least six five-grid cycles

**Endpoint theorem.** If a strongly regular graph with parameters $(99,14,1,2)$ has exactly 64 induced three-by-three rook grids, then the number $J$ of conflicts of the [two-turn path model](https://github.com/mxym/math/commit/f27942034f20398e087f0dc9756cf17d8ec4a6be) is at least **26**. There must be at least **six** actual five-grid cycles of the indicated kind: four or five hinges, no aligned consecutive hinges and no chord. This remains a necessary condition at the endpoint; it neither reduces the global grid upper bound nor decides existence.

## 1. What is counted

Use §§1–6 of the preceding path proof, archive conway99-ten-conflicts-v1.tar.gz (SHA256 1fe6bc3ad23da1351c3f28b079c96f8a01d77bb74801f6686acd37548ec2b3bd). Its three Python inputs here are unchanged. $J$ counts unordered terminal path collisions involving the third family. The path row is $F+2W_{\mathrm{tot}}\le2J$. A fixed unoriented cycle contributes at most five conflicts, one per starting grid. We reuse the zero-axis count of the [four-cycle threshold](https://github.com/mxym/math/commit/2fb4b2edd1f124ac423e2c27ae93b1d09295e360) but do not require that threshold itself or any exterior search on the 25 registered charts.

A line is a triangle. Its degree is the number of grids containing it, and it is high if that number is at least three. At any point $x$ the seven incident lines are its axes, joined in the clean graph if they are contained in one grid. Intersecting lines determine at most one grid. For a line through $x$ each grid on that line gives exactly one perpendicular at $x$, and these perpendiculars are distinct. The axis degree therefore equals the physical line degree.

Let $n_0(x)$ be the number of degree-zero axes at $x$. Define the following counts.

* $Z=\sum_x n_0(x)$. Every degree-zero line contributes at its three and only its three points, so **$Z\in3\mathbb Z_{\ge0}$**.
* $r(x)$ is the number of grids with a high-high corner at $x$, meaning that both lines of the grid through $x$ are high. It equals the number of edges of the clean graph at $x$ with both ends high: a grid containing $x$ uses exactly two lines through $x$ and hence exactly one unordered edge. Conversely each such edge determines one actual grid. There is no factor for the order of axes or for a choice of any other neighbour.
* $D=\sum_x n_0(x)r(x)-T$, where $T$ counts the grids having *at least one* high-high corner. For a grid with parallel degree triples $u,v$ the test is $\min(\max u,\max v)\ge3$. Even if it has several high-high corners, the grid contributes **one** to $T$.

**Geometry when $Z=3$.** There is then exactly one degree-zero physical line $L$; $n_0(x)$ is 1 on $L$ and zero elsewhere. A grid cannot contain two points of $L$. Those two points would be adjacent, and their unique common neighbour is the third point of $L$. In the rook grid the edge already has a common neighbour in the grid, which must be that same point. Thus the grid would contain $L$, contradicting degree zero.

Consequently the incidence set of pairs $(G,x)$ where $x\in L$ is a high-high corner of the grid $G$ injects into the $T$ grids by forgetting $x$. No grid has two points on $L$ and the single corner, if present, occurs just once. This proves the necessary inequality
$$
                               D\le0\quad\text{when }Z=3.             \tag{1}
$$
We do not impose this inequality for an arbitrary number of zero lines.

## 2. Two bounds and one difference

Suppose $J\le25$. Keep the old matrix, but use right side 50 for its path **upper bound**. This relaxes $2J\le50$; no equality assumption on $J$ is made. For the third check only, append the equality $Z=3$ justified by the first two checks. The base system has 24,592 retained base columns, 2,701 pair columns and 1,188 rows. No exact B count is prescribed.

For each check write $A,b$ for its rows and right sides, $X\ge0$ for an actual count vector and $qX$ for the specified objective. The three rows $q$ are $Z,-Z,D$ in order. Non-point columns have zero point contributions and only grid columns supply the negative $T$ term of $D$. With $m=100,000,000$, each integer vector $y$ is nonnegative on upper-bound rows and unrestricted on equalities. Exact multiplication yields:

| $qX$ | Rows | $\min_j(y^\top A + m q)_j$ | $y^\top b$ | Path multiplier |
|---:|---:|---:|---:|---:|
| $Z$ | 1,188 | 76 | −544,837 | 943,399 |
| $-Z$ | 1,188 | 93 | 372,795,955 | 2,796,610 |
| $D$ after $Z=3$ | 1,189 | 85 | −117,925,314 | 12,085,310 |

In each case $0\le(y^\top A+m q)X\le y^\top b+m qX$. Thus the first two checks give
$$
                  0<544,837\le mZ\le372,795,955<6m.
$$
By $3\mid Z$ necessarily $Z=3$. The third check now gives $mD\ge117,925,314>0$, contradicting (1). Therefore $J\ge26$, requiring at least $\lceil26/5\rceil=6$ cycles, counted up to rotation and reversal and not necessarily disjoint.

## 3. Replay

Run Python 3.10+ with assertions enabled. No solver is used by the integer check.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S seam.py > verify.out
cmp seam.out verify.out
~~~

Optional findseam.py uses NumPy and SciPy to obtain integer vectors and rewrites seam.json. Run it only on a scratch copy. The proof uses only the checked integer inequalities.


Author: Zhang, Yongxian.

[Original archive](conway99-zero-seam-v1.tar.gz), SHA-256 `1f9c29b8f4c24d4f6aa6b4b4d698d7f769e4eeceb76dd91d7a85f21ab78ee222`. [Separate full replay](root-replay.log) regenerated and matched the stated certificates and checks.
