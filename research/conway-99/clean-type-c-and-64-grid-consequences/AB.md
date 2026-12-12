# Two further consequences at exactly 64 grids

In a hypothetical strongly regular graph with parameters $(99,14,1,2)$, suppose the number of induced three-by-three rook grids is **exactly 64**. Then:

1. At least eight vertices have clean graph **exactly** type A or B.
2. No triangle lies in six grids.

These are necessary conditions. There is no change to the global bound from this statement and no answer to the existence problem.

## Inputs

Use the [published two-family model](https://github.com/mxym/math/tree/b0aab90e4c405de4cf50f34201ca465a470cd9f8/research/conway-99/grid-bound-64) and the [four-type recognition and no-mark result](https://github.com/mxym/math/tree/d0a358415672bccab52b1cc1d4a2c55c4c3b4665/research/conway-99). The files pairs.py and target.py are unchanged. Fix the grid-count row as an equality after setting the endpoint parameter to 64, retaining every other equality and upper bound of pairs.py. In particular the forbidden-pattern upper bound in that checker remains. Append the following three upper bounds, each with right side zero:

* $M$: the number of marked grids with exactly two private lines. The underlying four-line exclusion implies that these have one private line in each direction, and target.py directly checks this split.
* $C$: the number of vertices of the exact clean type $K_{3,3}$ with an isolated axis, excluded in the accompanying type C proof.
* $D$: the number of exact type D vertices, by [the 33-site calculation](https://github.com/mxym/math/tree/c51cfc413047b689e8995078aeb3a781ee467591/research/conway-99).

At any vertex, the clean graph is on its seven lines (triangles), joining two if they occur in a common grid. Write $Q=\{02,03,04,12,13,14\}$. A and B are the orbits of $Q\cup\{05,16\}$ and $Q\cup\{05,56\}$ under relabeling. Recognition tests equality of complete edge sets, not just degrees, as in the four-type checker. Distinct representations of the same vertex are not counted multiple times.

## Integer verification

The two tests use **separate** final upper bounds. Write $x$ for the nonnegative column counts. In the first test append $R x\le7$ where $R$ counts A and B together. In the second append $-I_6 x\le-3$ where $I_6$ counts degree-six axes over all vertices. There is no appeal to conclusion 1 in testing conclusion 2.

Each degree-six line contributes exactly three to $I_6 x$, one for each of its three vertices. Indeed each grid on the line determines a perpendicular line at that vertex, and any two intersecting lines determine at most one grid by the second-common-neighbour property. Hence the axis degree equals the number of grids on the actual line at all three vertices. It therefore suffices to contradict $I_6 x\ge3$, without rounding a numerical estimate.

For the corresponding augmented system with columns of $L$ and right side $b$, [AB.py](AB.py) verifies the two integer multipliers $y$ in AB-certificate.json. Every multiplier of a $\le$ row must be nonnegative; equality multipliers are unrestricted. There are 1,094 rows and 27,750 columns in each test.

| Final bound | Minimum entry of $y^\top L$ | $y^\top b$ | Last four multipliers, order $M,C,D,$ final |
|---|---:|---:|---|
| $R x\le7$ | 9,999,943 | −10,000,017 | 198727764036, 195359552530, 98372840467, 63204357977 |
| $-I_6 x\le-3$ | 9,999,972 | −10,000,054 | 2723565927, 3062545236, 0, 3960728547 |

Each test yields $0\le y^\top Lx\le y^\top b<0$. Since the last multipliers are positive, dropping the last row shows that its left side strictly exceeds the tested bound. The first left side counts vertices and is integral, giving at least eight. The second gives $I_6x<3$, so its nonnegative multiple of three must be zero. The second test actually needs no type D exclusion, since its multiplier there vanishes.

Replay with Python 3.10+ and assertions enabled. No optimizer is used by the verifier. The optional AB_find.py search depends on SciPy and rewrites the certificate; use only on a separate scratch copy.

~~~sh
set -eu
sha256sum -c AB-SHA256SUMS
python3 -B -S AB.py > AB.out
diff -u AB-run.txt AB.out
~~~

