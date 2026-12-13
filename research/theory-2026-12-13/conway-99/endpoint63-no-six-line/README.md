# A six-grid line costs at least sixteen units of private-line excess and unused lines

Let $\Gamma$ count induced $3\times3$ rook grids in an SRG$(99,14,1,2)$. A physical line is a triangle. Write $n_d$ for the number of lines lying in $d$ grids, and set $e=n_1-2\Gamma$ and $Z=n_0$. A private line has degree one.

**Theorem.** If there is a line of degree six then $e+Z\ge16$. In particular **at $\Gamma=63$ every line has degree at most four**.

The first statement is independent of the grid count. The second eliminates the last six-line case in the [preceding note](https://github.com/mxym/math/commit/5f09ada). The [bound on $\Gamma$](https://github.com/mxym/math/commit/cbcff0f789a8d22728c9cb3348279f1950c63814) remains 63. Neither existence nor attainability is established.

## 1. Twenty residual lines

Fix a degree-six line $L$. Let $R_1,\ldots,R_6$ be its six grids, with **wings** $H_i=R_i\setminus L$. Use the geometry and local restrictions of the [two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8), including the [isolated-rectangle theorem](https://github.com/mxym/math/tree/08aa76b1bf8930a5745eb02af9cf49525ec1d5f9/research/conway-99/grid-isolated-rectangles) (isolated-rectangle.md), and the [no mark on a two-private grid](https://github.com/mxym/math/commit/d0a358415672bccab52b1cc1d4a2c55c4c3b4665).

Every vertex outside a grid has exactly one neighbour in it. Indeed every pair inside already has its common-neighbour quota filled there, and the grid sends $9(14-4)=90$ edges to the 90 outside vertices. The wings are disjoint: a point in one wing sees a point of $L$ and cannot belong to another wing, since then the two grids would contain the same pair of intersecting lines. Distinct wings are anticomplete, by the same unique projection into a grid. Each point of $L$ has two neighbours on $L$ and two in each wing, exhausting its degree.

Thus $H=\bigcup H_i$ has size 36 and $W=V\setminus(L\cup H)$ has size 60. A point $w\in W$ misses $L$ and has one neighbour in each wing. These six neighbours in $H$ are independent. Edges at $w$ come in seven pairs forming its seven lines, since $\lambda=1$. The six neighbours in $H$ belong to six different such pairs, each paired with a neighbour in $W$. The last pair gives **one and only one** line entirely inside $W$ through $w$. These lines partition $W$ into twenty triples. Call them residual lines.

## 2. Each residual line occurs in at most one grid

Suppose a grid $P$ contains a residual line $F$. Each of the three perpendiculars to $F$ contains one point of $H$ and two of $W$, by the preceding pairing. Hence $P$ has no point of $L$ and exactly three points of $H$. The other two parallels to $F$ cannot split the three $H$ points as $2+1$, since no line contains exactly two $H$ points and a $W$ point. Thus one parallel is another residual line and the other is a line $C$ entirely in $H$. The points of $C$ must lie in one wing $H_i$, as different wings are anticomplete. Inside this wing the only triangles are the two rows parallel to $L$ in $R_i$.

If a second grid $P'$ contains $F$, let its wing row be $C'\subset H_j$. We cannot have $C=C'$ since two given parallel lines determine their grid: each matching edge determines its unique third triangle point. Nor can $i=j$ and $C\ne C'$, since each $w\in F$ has only one neighbour in $H_i$ and would have to see both disjoint rows. For $i\ne j$ the four distinct lines
$$
                          L,\ C,\ F,\ C'
$$
are cyclically joined by the parallel blocks of $R_i,P,P',R_j$, respectively. These are four distinct blocks: the first and last contain $L$ with rows in different wings, and the middle two contain $F$ and their distinct sole wing rows. They form exactly a parallel-block rectangle (a Berge four-cycle). The isolated-rectangle theorem forces all four lines to have degree two, impossible for $L$.

## 3. Counting private lines and unused lines

Let $r$ be the number of grids containing a residual line. Each uses two such lines by §2, each used line has degree one, and thus
$$
                     r\le10,\qquad Z\ge20-2r.
$$
Each such grid has its two private residual lines parallel. There is a third private line: the wing row $C$ is shared with $R_i$, and if no perpendicular were private, the four-line obstruction would make all three parallels private.

Each of the six base grids $R_i$ also has at least three private lines. At each point of $L$ the clean graph on incident lines is a six-edge star plus at most one additional edge. The perpendicular there in $R_i$ is private or else makes a marked corner with $L$. Thus either all three perpendiculars are private or $R_i$ is marked and has at least three private lines by the two-private no-mark result.

These six grids and the $r$ grids are distinct as the former contain no $W$ point. All grids have at least two private lines, and each private line occurs once. Therefore
$$
             e\ge6+r,\qquad e+Z\ge26-r\ge16.
$$
No hypothesis on how many degree-six lines exist was used.

## 4. Exact contradiction at 63 grids

Suppose now $\Gamma=63$. Use the unchanged six.py data from the preceding note (and its pairs.py and target.py). This is the 1,090-row, 24,594-column two-family system at 63, with the universal forbidden shapes and the marked two-private columns removed. No 64-grid endpoint restriction is used. In particular this system still permits marks, unused lines and degree-six lines. The prior proof that $n_6\le1$ and its pair correction are unnecessary here.

For counts $w\ge0$ write $q^\top w=3n_6$ by counting degree-six axes at points. Add just the row $-q^\top w\le-3$. The vector $f$ counting $3(e+Z)$ adds three times the excess over two private lines on each grid column, and the number of unused axes on each point column. Thus an unused line is correctly counted three times.

For this extended system with matrix $A$ and right side $b$, the signed integer multipliers $y$ in six-end.json are nonnegative on all upper bounds, with last multiplier 332409527. The checker verifies
$$
          \min_j (A^\top y-10^8 f)_j=70,\qquad b^\top y=4718971830 .
$$
Consequently $10^8\cdot3(e+Z)\le4718971830<48\cdot10^8$, contrary to §3. Degree five was already universally excluded in the two-family inputs, so all degrees are now at most four at this grid count.

For comparison the 96-column rational control from the preceding note (denominator 1326) satisfies the original system and the added inequality with $q^\top w=3$, $e=6$, $Z=0$. It fails §3, as it must. It is not a graph.

## Replay

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S exclude.py > audit.out
cmp exclude.out audit.out
~~~

Use Python 3.10+ with assertions enabled. Only the new integer test and control are replayed, not the earlier geometry. The optional discover.py uses SciPy to search for multipliers and overwrites six-end.json.
