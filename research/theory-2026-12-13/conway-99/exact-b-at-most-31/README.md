# At most 31 exact B vertices at the 64-grid endpoint

**Statement.** Suppose an SRG$(99,14,1,2)$ has exactly 64 induced three-by-three rook grids. At a vertex the seven triangles through it are called axes; two axes are joined in its clean graph if a grid contains both. Let $B$ be the set of vertices whose **entire** clean graph is isomorphic to
$$\{02,03,04,12,13,14,05,56\},\qquad b=|B|.$$
Then $8\le b\le31$. The new conclusion here is the upper bound; $b=32$ needs a coupling not supplied by the raw bound on the single count. This does not exclude type B in general, lower the global bound of 64, or answer the existence question.

## 1. Pinned inputs and scope

The following results are applied at exactly 64 grids:

* The [two-family model](https://github.com/mxym/math/tree/b0aab90e4c405de4cf50f34201ca465a470cd9f8/research/conway-99/grid-bound-64) supplies the column-count system, including the forbidden-subgraph row. In pairs.py take ag.model(64), making its grid-count row an equality, not merely a lower bound.
* Use the [four exact types and no mark on a two-private-line grid](https://github.com/mxym/math/tree/d0a358415672bccab52b1cc1d4a2c55c4c3b4665/research/conway-99) as implemented in target.py, the [exclusion of D](https://github.com/mxym/math/tree/c51cfc413047b689e8995078aeb3a781ee467591/research/conway-99), the [exclusion of C and the two endpoint certificates](https://github.com/mxym/math/tree/51594ab710313fe2087a0e9ad64685ff7c3ca684/research/conway-99), and the [exclusion of A](https://github.com/mxym/math/tree/82d1201c486d95b6236bc93b62f2fc474d8be54f/research/conway-99). The endpoint results give at least eight A or B vertices and no line lying in six grids; hence $b\ge8$.
* Delete precisely the columns with nonzero KF (the forbidden-subgraph indicator), a tag in A,C,D,M (M is a marked grid with two private lines), or a point axis of degree six. All these columns have count zero. Keep all remaining constraints, including those now redundant. The residual system has 1,090 rows and 24,592 nonnegative column counts. No restriction on adjacent or nonadjacent B pairs is imposed in that system.

The two imported scripts are included unchanged and their hashes checked in [cap31.py](cap31.py). The proof does not rely on a partial search for type B completions.

## 2. Counting B edges on actual lines

Call a graph triangle a line, of degree $d$ if it lies in $d$ grids. Each edge belongs to exactly one line by $\lambda=1$. At any vertex on a line $L$, grids on $L$ correspond bijectively to the clean neighbours of that axis. In fact the perpendicular through the vertex specifies a second intersecting line, and these two lines determine the four remaining sites by the second common neighbours. Thus the degree of the axis equals the degree of the **same actual line** at all three vertices.

Let $e$ be the number of adjacent unordered pairs in $B$. Write $n_L=|L\cap B|$. Then
$$e=\sum_L\binom{n_L}2.$$
In particular, if two vertices occur together in several grids on their line, their edge is still counted only once. Three B vertices on one line contribute three distinct edges, not three copies of the same one. Different lines may meet at a B vertex but cannot share an edge.

For $d=2,3,4$ use the column words from pairs.py, not the sets of degrees alone. Each line has one matrix with its three endpoint words, built from perpendicular axes at each of its $d$ grids. We use only its **column** data. At a B point the clean graph has no triangle, so the incident axes have no marked pairs. A perpendicular of degree 1, 2, or at least 3 then encodes as letter 1, 2, or 5, respectively (pairs.py, letter). Therefore the degree-4 and degree-3 axes have respectively words $2222$ and $222$. Of the four degree-2 axes, the three tips $2,3,4$ have word $55$ and axis $5$ has word $15$. The last axis $6$ has degree one. The checker confirms these exact word counts in every B point column.

Call an endpoint **eligible** on a degree-2 line if its word is either $55$ or $15$, and on a degree-3 or degree-4 line if its word is all 2's. This is only a necessary condition. Let $c_L$ count eligible endpoints, with multiplicity among the three places, so $n_L\le c_L\le3$. In particular a point cannot be counted twice as both a tip and a tail. For any line of one of these degrees put
$$
q_L=\begin{cases}
0,2,3,3\ \text{for }c_L=0,1,2,3\text{ respectively},&d=2,\\
[c_L>0],&d=3,4.
\end{cases}
$$
For $d=2$ the maximum of $2n-\binom n2$ over integers $0\le n\le c_L$ is exactly $q_L$. For $d=3,4$ the analogous maximum of $n-\binom n2$ is $q_L$. These are simultaneous bounds on each line even if every eligible position is taken. There is no fractional choice of $n$ in this step: the inequality is first proved on the actual graph. For other degrees discard the nonnegative edge contribution. Summing and writing $Q=\sum_{L:d=2,3,4}q_L$, the point incidence counts just proved give
$$
 e\ \ge\ 2(4b)+b+b-Q=10b-Q.
$$
The weights on individual matrix columns compute exactly this $Q$ by summing the multiplicities of the relevant column words. No extra variables, endpoint identifications across abstract matrices, or assumptions that specified pairs are adjacent are needed. This new inequality charges all six nonprivate axes at the **same** B vertex and uses the total of actual B edges.

## 3. Integer dual certificates

Let $x$ be the residual column counts, let the rows $A$ have right side $r$ with their specified equalities and upper bounds, and write $b=B_0x,\ Q=Q_0x$ for the two row functionals. The [two stored multipliers](cap31-certificate.json) each consist of integers $(D,s,y)$, with $D>0$ and $y$ nonnegative on the upper-bound rows, unrestricted on equalities.

For the first multiplier the checker verifies $y^\top A-D B_0\ge0$ entrywise. For the second it checks $y^\top A+s B_0-D Q_0\ge0$ entrywise. Consequently $D b\le y^\top r$ for the first; if $b=32$, then $D Q\le y^\top r+32s$ for the second. The unrestricted shift $s$ in the latter is valid because the tested count is fixed **as an equality**. The [integer receipt](receipt.txt) is:

| Objective | $D$ | $s$ | Minimum residual column | $y^\top r+32s$ | Floor |
|:--|--:|--:|--:|--:|--:|
| $b$ | 100,000,000 | 0 | 967 | 3,218,464,146 | 32 |
| $Q$ at $b=32$ | 100,000,000 | −1,027,949,265 | 935 | 21,594,734,327 | 215 |

Each floor is on a quantity known to be integral in the actual graph. Thus $b\le32$, and equality would give $e\ge320-215=105$.

## 4. Independent edge upper bound

Write $P$ for the adjacency matrix and $t=P{\bf1}_B$ for the number of neighbours in B at each vertex. From $P^2=12I-P+2J$, at $b=32$ we have
$$
 \sum_{v\in B}t_v=2e,\qquad
 \sum_{v\notin B}t_v=448-2e,\qquad
 \sum_v t_v^2=2432-2e.
$$
For $n$ integers of sum $m=an+r$ with $0\le r<n$, their sum of squares is at least $(n-r)a^2+r(a+1)^2$, by smoothing. At $e=104$, the inside bound is 1,360 and the outside bound is 876, totaling 2,236, larger than the allowed 2,224. Moving further units from outside to inside only increases the combined lower bound, since the inner mean is already at least $6.5$ and the outer mean at most $240/67$; the permitted sum decreases. At $e=103$ the lower bound is $2,224\le2,226$. The verifier checks the entire possible interval $0\le e\le224$ (degree 14). Thus $e\le103$ at $b=32$, a contradiction.

## 5. Replay

Python 3.10+ with assertions enabled. No solver or floating-point computation is used in verification.

~~~sh
set -eu
sha256sum -c --status B31-SHA256SUMS
python3 -B -S cap31.py > fresh.txt
cmp receipt.txt fresh.txt
~~~

The optional find.py uses SciPy to search for multipliers and rewrites the certificate. Run it only in a fresh copy. The proof checks all resulting entries by integer arithmetic; it does not trust the optimizer, the perturbation used to obtain strict margins, or floating-point rounding.

Author: Zhang, Yongxian.

## Archive and separate run

The [original reproducibility archive](conway99-B-cap.tar.gz) has SHA-256 `7e891ca0374225892c44f0e168f5f070897155d392ac0c53b2e5767ddf193c37`. Extract it to follow the relative links above. The [separate replay](root-replay.log) completed with every verification and scripted comparison passing.
