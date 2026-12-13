# Six unused lines force exactly 126 private lines at 63 grids

Assume an SRG$(99,14,1,2)$ contains exactly 63 induced three-by-three rook grids. Let $n_d$ count triangle lines contained in $d$ grids. If $Z=n_0=6$, then
$$
 n_1=126,\qquad 5\le n_4\le9 .
$$
In particular every grid then has one private (degree-one) line in each direction. The six-unused-line case is **not** excluded. Four integer controls below illustrate the remaining freedom of the count equations; none is a graph.

## 1. Geometric assumptions

Use the [weighted bound](https://github.com/mxym/math/commit/1c49247ac971d50c72da658cd174c2f8c76cd433). At $Z=6$ we have $e=n_1-126\in\{0,1\}$ and no marked corners. Thus each clean graph, joining lines at a point if they occur together in a grid, has no triangle. Use the original [signed physical-line model](https://github.com/mxym/math/commit/cad986def82369a1b27506c7489e5acf3434d8f1), §§1–4. In particular degrees are in $\{0,1,2,3,4\}$, high means degree three or four, and shared means degree at least two.

The following count uses the geometry of the [seven-grid theorem](https://github.com/mxym/math/commit/914012f), the [six-grid fold](https://github.com/mxym/math/commit/d1b9fcc) §§1–3, and the [reversal lemma](https://github.com/mxym/math/commit/92a692d) §§1–2, with the earlier overlap lemmas they cite. Their earlier numerical endpoint assumptions are **not** used. We spell out the scope:

* A terminal path $G,i,E,j,P,K$ uses $i$ in $G,E$, $j$ in $E,P$, a high line $K$ in $P$, distinct successive grids and distinct successive lines. The old charges are meetings of $G,K$, parallel first steps $G,i,E,K$, and terminals turning parallel-parallel (A0), parallel-perpendicular (A1), or perpendicular-parallel (B). They are distinct at fixed $(G,K)$ by the old overlap proof: its sole source of repetitions requires a mark. The B turn is unmarked automatically.
* Count C* for two perpendicular turns at **different** points $x=i\cap j$ and $y=j\cap K$. There are at most two C* paths at $(G,K)$, at most one with an old charge, and none with a meeting, first step or A0. Indeed the pairwise overlap proof uses absence of marks to force the contact at $x$, to exclude same-start repetitions and to exclude two C* with the same last grid. A different-start conflict with different last grids gives the unaligned, chord-free five-cycle with at least four hinges. These intersection statements give the seven-grid registration (or, if B and C* have a common last grid, the six-grid registration). Both finite exclusions only count internal edges, projection, common-neighbour requirements and traces. They use neither an ambient grid count nor a rule prohibiting unused axes or intersections of degree-four lines.
* Restrict an ordered C* core $(i,E,j,P,K)$ to $d_i,d_K\ge3$ and $d_j=2$. For a possible start $G$ keep the path if the other line of $G$ at $x$ is not a clean neighbour of the other line of $P$ there. Write $c_x$ for the number of common clean neighbours of the two perpendiculars to $j$ at $x$ in $E,P$, and similarly $c_y$ at $y$. Each neighbour corresponds to exactly one grid; the neighbour $j$ already removes $E$. Thus there are $a=d_i-c_x$ retained choices and $b=d_K-c_y$ in reverse.
* By reversal, conflicting retained choices inject into conflicting retained reverse choices. In fact the retention test excludes the folded B case. With the other arm $G,i',R,a',Q,K$, reverse both paths to $Q,K,P,j,E,i$ and $Q,a',R,i',G,i$. The hinge table uses only turn types and no alignment: the second path is B, C* or A1. If the first reverse path failed retention, the alternative common neighbour would give a further B with last grid $E$, different from $G$; this violates either old uniqueness or the six-grid fold. Thus reversal preserves retention and reverses back by uniqueness of the conflict. No unused line is a seam or an extra neighbour in this argument; the proof imposes no separate condition on intersections of high lines or on the number of private lines in a grid.

For each $K$ there are consequently at least $U(K)$ isolated C* paths, where $U(K)$ sums $(a-b)_+$ over these ordered cores. Distinct isolated paths use distinct pairs $(G,K)$ free of old charges. Let $T(K)$ be the number of old charges over $G$. This gives the three rows for each $h=3,4$, summed over $d_K=h$:
$$
\begin{aligned}
 \mathrm{load}_h&=3\sum (T(K)-63)\le0,\\
 \mathrm{single}_h&=\mathrm{load}_h+3\sum U(K)\le0,\\
 \mathrm{proj}_h&=2\mathrm{load}_h+
 3\sum\big(C^*(K)-A_1(K)-B(K)+U(K)\big)\le0 .
\end{aligned}
$$
For the last row, the $63-T(K)$ free pairs allow at most two C* each, but at most one at the isolated pairs. The old pairs allow at most $A_1(K)+B(K)$ in total. Only here and in load do we use the numerical capacity **63**. There is no use of the previous restrictions on exact B counts, no zero lines, or private-column A1 matches.

## 2. Records and completeness

Run priced.py unchanged. Use a single reduced list for both $e$ values, imposing $3Z=18$ and $e$ as exact equalities. At a physical shared line $j$ each of its $d_j$ grids contributes a row $X_i$ of three perpendicular degrees and the list $H_i$ of the other shared parallel degrees. Its three points give the column words $V$.

1. Keep point records with no clean triangle, grid records with no mark and at most one excess private line, and line and assignment records with positive entries only. In an assignment the number of private lines of grid $i$ is $m_1(X_i)+2-|H_i|$ where $m_a$ is multiplicity of $a$. Since at most one grid has more than two private lines and rows on a physical line are distinct actual grids, at most one row may have this number greater than two. Both possible distributions of three private lines are allowed. The signed-model payment records all have zero count: there are no marked corners and no clean triangles, so neither the seats, choices nor paid losses are available. The paid upper row is now vacuous.
2. Repeatedly delete columns with a nonzero entry on a zero-right-side equality having entries of only one nonzero sign. Such columns cannot have a positive count. The original 126,390 columns become $4159\to3026\to2158$ after step 1 and the two simultaneous rounds of step 2. There remain 67 point, 34 grid, 318 line and 1,739 assignment records.
3. The old load rows remain. Put $t(X)=\sum_{s\in X}(s-1)$ and $r_i=\sum H_i-|H_i|$. Before adding $U$, the new term for $\mathrm{proj}_h$ divided by three, in addition to twice the old load divided by three, is the sum over physical $j$ of
$$
 \sum_{i\ne l}\big[(t(X_i)-r_i)m_h(X_l)-t(X_i)m_h(H_l)\big]
 -\sum_{Q\in V}m_h(Q)\big(t(Q)-h+1\big).
$$
For the order $E=i,P=l$, C* before dropping coincident turns has $t(X_i)m_h(X_l)$ choices. Each degree-$h$ perpendicular on a point removes all starts in its column except its own row, giving the subtraction on $V$. The A1 and B terms use parallel starts and parallel terminals respectively. All entries are positive, so the negative-degree count in the code is zero.
4. For every surviving point record recover every compatible graph in the original point generation, including zeros. For each degree-two axis supply a ticket consisting of its two neighbour degrees in sorted order and their number of common neighbours computed in the actual clean graph. Use one new record for each ticket multiset on that point, matching the old point record exactly. On a physical line of degree two, try every permutation of its second row consistent with $V$, then every supplied common-neighbour count at each position. Consume these three tickets and match the old line. In both orientations, at every ordered pair of distinct positions $x,y$, let $s$ be the first-row entry at $x$ and $h$ the second-row entry at $y$. If both are high, add $3(s-c_x-h+c_y)_+$ to each of $\mathrm{single}_h,\mathrm{proj}_h$. The aggregation key also stores four retained-path totals for possible later use; **there is no bound on those totals**.

This gives 2,471 columns, 4,584 equality rows (including vacuous rows), six upper bounds and seven unused rows. No candidate is removed by solver output.

## 3. Integer multiplication

For each $e$, use $Aw=r$ on the equalities and $Aw\le r$ on the upper bounds. The counts $w$ are nonnegative integers. Write $f^\top w=n_4$. With scale $s=10^9$ the verifier checks for each signed objective $t n_4$ the minimum of $A^\top y-st f$ and the right side $y^\top r$. The multipliers on load3, load4 and proj3 are zero in all four certificates. The others on upper bounds are listed below, the inactive multipliers are zero and equality multipliers may have either sign.

| $e$ | $t$ | proj4 | single3 | single4 | Minimum | Right side | Strict target |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | −1 | 5529220 | 2764610 | 37914654 | 954 | −7210393296 | $-7s$ |
| 1 | +1 | 24356642 | 13020846 | 22977964 | 935 | 7762915824 | $8s$ |
| 0 | −1 | 0 | 0 | 22988483 | 988 | −4965008274 | $-4s$ |
| 0 | +1 | 11957483 | 7158426 | 9557955 | 984 | 9757358415 | $10s$ |

In each row $st n_4\le y^\top Aw\le y^\top r$ is strictly below the target. At $e=1$ this forces $7<n_4<8$, an impossibility. At $e=0$ we have $4<n_4<10$. Every grid has exactly two private lines, hence one per direction by the earlier four-line obstruction. Counting lines and incidences gives $n_2=45+n_4$, $n_3=54-2n_4$.

Four nonnegative integer vectors at $e=0$ satisfy the full system with $n_4=6,7,8,9$ respectively. They give no graph realization and make no assertion either way for $n_4=5$.

## 4. Replay

Use standard Python 3.10+ with assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > audit.out
cmp check.out audit.out
~~~

The optional discover.py uses numerical linear and integer programming in SciPy to find trial multipliers and controls. Use only in a scratch copy since it overwrites proof.json. Only the independent integer operations above are used in checking.
