# At most 131 private lines when three lines are unused

Let $\Gamma$ count induced three-by-three rook grids in an SRG$(99,14,1,2)$. Lines are triangles, and $n_d$ counts lines in $d$ grids. Set $Z=n_0$ and $e=n_1-126$.

**Theorem.** At $\Gamma=63,\ Z=3$, we have $e\le5$, hence $n_1\le131$. This does not rule out $Z=3$ or 63 grids.

## 1. Marked points at the threshold

Use the [signed two-page budget](https://github.com/mxym/math/commit/40de0b258672ed3b3c1534bf02f802c50f348311) and its geometric inputs. Each grid has at least two private lines and a marked grid at least three. At a point, the seven lines through it are axes; two axes are joined in the clean graph if some grid contains them. Such a grid is unique, and the point is a **marked corner** of that grid if this clean edge belongs to a clean triangle. Every grid has at most two marked corners, and two such corners are adjacent on a line in that grid. Let $g$ count grids having marks, $m$ all marked corners, and $\tau$ clean triangles over all points. Count each marked grid-point incidence only once.

The previous result gives $e+3Z\le15$. We need only exclude $e=6$, and then $g\le6$. Case 0 of the exact certificate below gives $m>5$ in this case.

Here are the local signatures from the same point tables, verified by local in cases.py. Columns list clean triangles, number of marked grids at the point, and positive incidences of marked corners through its individual axes:
$$
(0,0,()),\quad(1,3,(2,2,2)),\quad
(2,5,(2,2,3,3)),\quad(3,7,(2,2,2,4,4)).
$$
The last is excluded by $g\le6$. Call the remaining marked points **triples** or **fives** according to their numbers of marked grids. A triple uses exactly the three edges of a clean triangle. A five uses two triangles sharing an edge. In particular at either kind of point, if a given line through it is contained in a grid marked at the point, it is one of the two axes of that corner.

For two marked points join them with multiplicity equal to their number of common marked grids (marked at both). Each edge is between adjacent points; all its occurrences use their common line by $\lambda=1$. This multigraph has $m-g$ edges, since a double mark uses one grid instead of two. A pair involving a triple has multiplicity at most two by the signatures, and two fives have multiplicity at most three.

Since $6\le m\le2g\le12$, the only candidates are $6,8,9,10,11,12$. In fact:

* $m=10$ would be two fives sharing at least four grids.
* $m=11$ would be a five and two triples with at least five edges of multiplicity at most two per pair. All pairs would be adjacent, so the three points would lie on a line. Its total incidence capacity $3+2+2$ is less than the ten required ends.
* $m=12$ would be four triples with every marked grid doubly marked. The multigraph is 3-regular on four vertices. Opposite edges have equal multiplicity by the four degree equations. Thus their three multiplicities are $1,1,1$ or $2,1,0$ up to order. The first would give a clique of four, impossible by $\lambda=1$. In the second write the four-cycle $p,p',q',q$ with $pp',qq'$ doubled. The clean triangle at $p$ uses both lines $pp'$ and $pq$ since both have a common marked grid at their ends. These lines are distinct: $p',q$ have two common neighbours $p,q'$ so cannot be adjacent. The grid of these two axes at $p$ is marked at $p$ and contains $q'$ by $\mu=2$ applied to $p',q$. It is also marked at $q$ and at $p'$: their respective clean triangles likewise include both incident lines of the four-cycle, and the grid of each such pair is unique. This contradicts the two-mark rule.

It follows that the possibilities are as follows.

1. $m=6$: two triples, $4\le g\le6$, $\tau=2$.
2. $m=8$: a five and a triple with exactly two common marked grids, so $g=6,\tau=3$. Their common line has degree $d=2,3$ or 4.
3. $m=9$: three triples, $\tau=3$. There are at least three multigraph edges. If every pair is represented, the points lie on a line with total incidence capacity six. Thus each pair occurs once. Call this case **L**. Otherwise there are only two represented pairs, with a common endpoint. Its three marked grids permit just three edges; their multiplicities are two and one. Call this case **V**. Here the points cannot be collinear since the common endpoint would use three occurrences through one line. In either case $g=6$.

## 2. Implementing the geometry

The system starts with exactly the five Python dependencies and cost1.json of the signed two-page budget. In particular it includes marked corners and the two-page restrictions; it does not assume the unmarked cases of earlier arguments.

### 2.1. Common tests

In cases.py, valid imposes the local triangle maximum (one except in $m=8$, where it is two). For a grid, its private excess above two is at least its mark indicator. Their difference is at most $6-g$, hence at most two for $m=6$, zero otherwise. Thus for $m=8,9$ the excess is exactly one on marked grids and zero elsewhere.

On a shared line $j$ use the signed words from the previous proof. Let $W$ be the multiset of signed perpendicular triples, one $X$ per grid on $j$. Negative entries record its marked ends in that grid. In a physical line column, the endpoint words have at most two marked ends (three for $m=9$), each with two negative entries, except that in the case with a five one end may instead have three. Put
$$
 M=\text{total number of negative entries in }W,\qquad
 T=\#\{X\in W:X\text{ has two negative entries}\}.
$$
We have $T\le m-g$, at most two for $m=6,8$ and three for $m=9$. The possible $M$ are $0,2,4$ for $m=6$, $0,2,3,4,5$ for $m=8$, and $0,2,4,6$ for $m=9$.

For a grid on $j$, let $H$ list the degrees of its other shared parallels. Its excess is
$$
        E_X=m_1(X)-|H| ,
$$
as the other parallels include $2-|H|$ private lines. Its value is at most three for $m=6$, one otherwise, and at least the indicator of a negative entry in $X$. Write $E=\sum_X E_X\le6$. A marked grid on $j$ with no negative entry in its row must be marked away from $j$. A single clean triangle at any such point can contribute at most one such grid: any two of its grids already share their axis through that point, so cannot also share $j$. Moreover, a marked point on $j$ cannot contribute in this way: any of its marked grids containing $j$ also marks the corner there. The marked points on $j$ participating in $M$ use at least $\lfloor M/2\rfloor$ of the $\tau$ clean triangles. Indeed a triple supplies two entries if active, and a five at most three from its two triangles. Counting also the $6-g$ excess units beyond mark indicators yields
$$
  \sum_X(E_X-[\min X<0])\le
   6-g+\tau-\lfloor M/2\rfloor\le
   \begin{cases}4-\lfloor M/2\rfloor&m=6,\\
                 3-\lfloor M/2\rfloor&m=8,9 .
   \end{cases}
$$
These tests require no matching of endpoint positions across unrelated lines.

### 2.2. Actual common lines in the last two cases

Here $g=6$, so $E$ counts the marked grids on $j$.

* **Eight corners.** Both marked points use a marked axis of degree $d$, namely their common line. Both double marks use it. When $T>0$ require $T=2$, degree $d$, $M=4$ or 5, and $E=M-2$: each marked grid on that line marks an end, the two doubles being counted twice in $M$. Every other line has $M=0,2$ or 3. For $T=0,M>0$ we have $E\le M+1$. Such a line passes through one marked point; any grid on it marked only at the other contains their common line too. These two axes determine at most one grid.
* **Nine corners, L.** All three double marks use the same line of degree at least three. If $T>0$ require $T=3$, $M=6$, $E=3$. All three marked points use this high line as a marked axis. Every degree-two line active at a marked point therefore has a negative entry of absolute value at least three in that endpoint word: the other axis in the clean triangle is paired with the high common line. For $T=0$ we have $M=0$ or 2. With $M=2$, $E\le3$ by the same unique grid argument: either other marked point requires this same high common line.
* **Nine corners, V.** Name the marked points $p,q,r$ so that $p,q$ have two common marked grids and $p,r$ have one. The two lines $pq,pr$ are distinct. On $pq$ we have $(T,M,E)=(2,4,2)$, and on $pr$ we have $(1,4,3)$ and degree at least three. Indeed at either end of each line, the clean triangle uses the line twice, with the indicated overlap. No extra marked grid on either line can come just from the remaining point: a grid on $pq$ containing $r$ must also contain $pr$, and conversely. The unique grid of these axes is already marked at $p$. Any line with $T=0$ has $M=0$ or 2, since the only further pair $q,r$ is nonadjacent by $\lambda=1$.

### 2.3. Paying for repetitions

Use exactly the pricing by target triangles in the [signed physical-line proof, §3](https://github.com/mxym/math/commit/cad986def82369a1b27506c7489e5acf3434d8f1). A repetition requires two different centre grids doubly marked at the same two points.

In case L this never occurs, so no choose column is needed: the free alternatives suffice for all active triangles. In the eight-corner cases there is only one possible pair of centres. At the five, their two different clean edges determine at most one target triangle. For this target the old proof allows at most one repetition per high line of the target satellite; it has at most three shared lines because it is marked. Thus the total paid allowance at the five can safely be reduced from $3\tau_p=6$ to three. The other marked point is a triple, using the original single-triangle seat rules independently. This is the only coefficient change: coeff replaces $-6$ by $-3$ on the five in the paid upper row for the eight-corner cases only. It does not change the old price used for the preliminary reduction.

## 3. Integer verification

Set $s=10^9$. Before the case tests, use only the old signed price from the preceding budget, on the unmodified 137,709 columns. Its nonnegative slack vector satisfies
$$
                     v_0^\top w\le17704893636-s(e+3Z)
$$
for an actual graph with count vector $w$. We are proving a contradiction under $e+3Z=15$, so any column with price strictly above 2,704,893,636 is absent by integrality. After this and the stated case filters, repeatedly remove columns having a nonzero coefficient on a zero-right-side equality whose remaining coefficients are all weakly of one sign. This uses the original equalities only. These reductions are necessary under the simultaneous hypothesis even when one of the statistics is then used as the objective instead of an equality.

In Case 0 fix $e=6,3Z=9$, without the mark filters, and bound $-m$. In Cases 1–6 fix $e=6$ and the displayed $m,\tau$ as equalities and bound $3Z$. For branch matrix $A$, right hand side $b$ and objective $f$, check.py verifies signed equality and nonnegative upper-row multipliers $y$, zero elsewhere, with the following exact results.

| Case | $m,\tau$ | Additional test | Columns | $\min(A^\top y-sf)$ | $y^\top b$ |
|---|---|---|---:|---:|---:|
| 0 | free | none | 91,304 | 945 | −5422902915 |
| 1 | 6,2 | common tests | 58,873 | 911 | 8896444307 |
| 2 | 8,3 | $d=2$ | 16,605 | 982 | 8501579313 |
| 3 | 8,3 | $d=3$ | 20,047 | 944 | 8966794178 |
| 4 | 8,3 | $d=4$ | 13,373 | 934 | 8360563962 |
| 5 | 9,3 | L | 13,348 | 961 | 8168464164 |
| 6 | 9,3 | V | 18,840 | 919 | 8927865435 |

Since $sf^\top w\le y^\top Aw\le y^\top b$, the first certificate gives $-m<-5$ as used in §1. Each remaining row gives $3Z<9$, impossible. This excludes $e=6$.

The 165-entry rational control in the previous signed two-page budget passes the old relaxation with $Z=3,e=g=6,m=12$. It cannot be a graph by the four-triple argument of §1. It is not used as an input to these seven certificates.

Replay with standard Python 3.10+ and assertions:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

Optional discover.py uses NumPy and SciPy to search for multipliers and can overwrite their JSON files. Verification does not invoke it.

